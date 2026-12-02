// Package api provides a node-local, authenticated durable relay. It never signs evidence.
package api

import (
	"bytes"
	"context"
	"crypto/sha256"
	"crypto/subtle"
	"embed"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"time"

	"github.com/human-centered-computing/NextLedger/app/ledger"
)

//go:embed web/*
var assets embed.FS

type Entry struct {
	ID            string          `json:"id"`
	EventID       string          `json:"event_id"`
	PayloadHash   string          `json:"payload_hash"`
	Raw           json.RawMessage `json:"transaction"`
	Status        string          `json:"status"`
	Receipt       *ledger.Receipt `json:"receipt,omitempty"`
	Error         string          `json:"error,omitempty"`
	ProofVerified bool            `json:"proof_verified"`
}
type Server struct {
	mu                sync.Mutex
	dir, token, chain string
	RPC               string
	Peers             []string
	client            *http.Client
	entries           map[string]Entry
}

func Open(dir, token, chain, rpc string, peers []string) (*Server, error) {
	if len(token) < 32 || chain == "" {
		return nil, errors.New("chain and token (>=32 characters) required")
	}
	if err := os.MkdirAll(dir, 0700); err != nil {
		return nil, err
	}
	s := &Server{dir: dir, token: token, chain: chain, RPC: rpc, Peers: peers, client: &http.Client{Timeout: 3 * time.Second}, entries: map[string]Entry{}}
	files, err := filepath.Glob(filepath.Join(dir, "*.json"))
	if err != nil {
		return nil, err
	}
	for _, f := range files {
		raw, e := os.ReadFile(f)
		if e != nil {
			return nil, e
		}
		var v Entry
		if e = json.Unmarshal(raw, &v); e != nil {
			return nil, e
		}
		if filepath.Base(f) != v.ID+".json" {
			return nil, errors.New("invalid queue filename")
		}
		s.entries[v.ID] = v
	}
	return s, nil
}
func (s *Server) persist(e Entry) error {
	b, err := json.Marshal(e)
	if err != nil {
		return err
	}
	f, err := os.CreateTemp(s.dir, ".queue-")
	if err != nil {
		return err
	}
	defer os.Remove(f.Name())
	defer f.Close()
	if _, err = f.Write(b); err != nil {
		return err
	}
	if err = f.Sync(); err != nil {
		return err
	}
	if err = f.Close(); err != nil {
		return err
	}
	if err = os.Rename(f.Name(), filepath.Join(s.dir, e.ID+".json")); err != nil {
		return err
	}
	d, err := os.Open(s.dir)
	if err != nil {
		return err
	}
	defer d.Close()
	return d.Sync()
}
func (s *Server) rpc(ctx context.Context, endpoint, method string, params any, result any) error {
	b, _ := json.Marshal(map[string]any{"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
	req, err := http.NewRequestWithContext(ctx, "POST", endpoint, bytes.NewReader(b))
	if err != nil {
		return err
	}
	req.Header.Set("Content-Type", "application/json")
	resp, err := s.client.Do(req)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	if resp.StatusCode != 200 {
		return errors.New("RPC unavailable")
	}
	var envelope struct {
		Result json.RawMessage `json:"result"`
		Error  json.RawMessage `json:"error"`
	}
	if err = json.NewDecoder(io.LimitReader(resp.Body, 2<<20)).Decode(&envelope); err != nil {
		return err
	}
	if len(envelope.Error) > 0 && string(envelope.Error) != "null" {
		return errors.New("RPC request rejected or record unavailable")
	}
	return json.Unmarshal(envelope.Result, result)
}
func (s *Server) query(ctx context.Context, path, data string, result any) error {
	var r struct {
		Response struct {
			Code  uint32 `json:"code"`
			Value string `json:"value"`
		} `json:"response"`
	}
	if err := s.rpc(ctx, s.RPC, "abci_query", map[string]any{"path": path, "data": hex.EncodeToString([]byte(data)), "prove": false}, &r); err != nil {
		return err
	}
	if r.Response.Code != 0 {
		return errors.New("committed record unavailable")
	}
	raw, err := base64.StdEncoding.DecodeString(r.Response.Value)
	if err != nil {
		return err
	}
	return json.Unmarshal(raw, result)
}
func (s *Server) reconcile(ctx context.Context, e Entry) Entry {
	var receipt ledger.Receipt
	if s.query(ctx, "/event", e.EventID, &receipt) == nil {
		if receipt.PayloadHash != e.PayloadHash {
			e.Status = "REJECTED"
			e.Error = "event ID conflicts with committed payload"
		} else {
			e.Status = "COMMITTED"
			e.Receipt = &receipt
			e.Error = ""
		}
		return e
	}
	var result struct {
		Code uint32 `json:"code"`
		Log  string `json:"log"`
	}
	err := s.rpc(ctx, s.RPC, "broadcast_tx_sync", map[string]any{"tx": base64.StdEncoding.EncodeToString(e.Raw)}, &result)
	if err == nil && result.Code != 0 {
		e.Status = "REJECTED"
		e.Error = "consensus application rejected transaction: " + result.Log
	}
	return e
}
func (s *Server) Run(ctx context.Context) {
	ticker := time.NewTicker(time.Second)
	defer ticker.Stop()
	for {
		select {
		case <-ctx.Done():
			return
		case <-ticker.C:
			s.mu.Lock()
			pending := []Entry{}
			for _, e := range s.entries {
				if e.Status == "PENDING" {
					pending = append(pending, e)
				}
			}
			s.mu.Unlock()
			for _, entry := range pending {
				e := s.reconcile(ctx, entry)
				if e.Status != "PENDING" {
					s.mu.Lock()
					if s.persist(e) == nil {
						s.entries[e.ID] = e
					}
					s.mu.Unlock()
				}
			}
		}
	}
}
func respond(w http.ResponseWriter, status int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.Header().Set("Cache-Control", "no-store")
	w.WriteHeader(status)
	json.NewEncoder(w).Encode(v)
}
func (s *Server) authorized(r *http.Request) bool {
	if !strings.HasPrefix(r.Header.Get("Authorization"), "Bearer ") {
		return false
	}
	supplied := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
	return subtle.ConstantTimeCompare([]byte(supplied), []byte(s.token)) == 1
}
func (s *Server) Handler() http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /health", func(w http.ResponseWriter, r *http.Request) {
		var st any
		if s.rpc(r.Context(), s.RPC, "status", map[string]any{}, &st) != nil {
			respond(w, 503, map[string]string{"status": "unavailable"})
			return
		}
		respond(w, 200, map[string]string{"status": "ok", "module": "nextledger", "mode": "LOCAL_SYNTHETIC_PILOT"})
	})
	mux.HandleFunc("GET /api/v1/network", func(w http.ResponseWriter, r *http.Request) {
		type node struct {
			Index     int  `json:"index"`
			Available bool `json:"available"`
			Status    any  `json:"status,omitempty"`
		}
		results := make([]node, len(s.Peers))
		var wg sync.WaitGroup
		for i, p := range s.Peers {
			wg.Add(1)
			go func(i int, p string) {
				defer wg.Done()
				var status any
				err := s.rpc(r.Context(), p, "status", map[string]any{}, &status)
				results[i] = node{i, err == nil, status}
			}(i, p)
		}
		wg.Wait()
		var summary any
		// Public aggregate/application names only; source records, keys and queue credentials stay private.
		_ = s.query(r.Context(), "/summary", "", &summary)
		respond(w, 200, map[string]any{"chain_id": s.chain, "nodes": results, "ledger": summary, "required_votes": 3, "mode": "LOCAL_SYNTHETIC_PILOT", "independent_institutions": false, "proof_verified": false})
	})
	mux.HandleFunc("POST /api/v1/submissions", func(w http.ResponseWriter, r *http.Request) {
		if !s.authorized(r) {
			respond(w, 401, map[string]string{"error": "unauthorized"})
			return
		}
		raw, err := io.ReadAll(http.MaxBytesReader(w, r.Body, ledger.MaxTxBytes))
		if err != nil {
			respond(w, 413, map[string]string{"error": "transaction too large"})
			return
		}
		tx, err := ledger.DecodeTransaction(raw)
		if err != nil || tx.Payload.ChainID != s.chain {
			respond(w, 400, map[string]string{"error": "invalid canonical transaction or chain"})
			return
		}
		digest := sha256.Sum256(raw)
		id := hex.EncodeToString(digest[:])
		s.mu.Lock()
		defer s.mu.Unlock()
		if old, ok := s.entries[id]; ok {
			respond(w, 200, old)
			return
		}
		if len(s.entries) >= 4096 {
			respond(w, 507, map[string]string{"error": "local pilot queue capacity reached"})
			return
		}
		e := Entry{ID: id, EventID: tx.Payload.EventID, PayloadHash: ledger.PayloadHash(tx.Payload), Raw: json.RawMessage(raw), Status: "PENDING"}
		if err = s.persist(e); err != nil {
			respond(w, 503, map[string]string{"error": "queue persistence unavailable"})
			return
		}
		s.entries[id] = e
		respond(w, 202, e)
	})
	mux.HandleFunc("GET /api/v1/submissions/{id}", func(w http.ResponseWriter, r *http.Request) {
		if !s.authorized(r) {
			respond(w, 401, map[string]string{"error": "unauthorized"})
			return
		}
		s.mu.Lock()
		defer s.mu.Unlock()
		e, ok := s.entries[r.PathValue("id")]
		if !ok {
			respond(w, 404, map[string]string{"error": "not found"})
			return
		}
		respond(w, 200, e)
	})
	mux.HandleFunc("GET /api/v1/receipts/{id}", func(w http.ResponseWriter, r *http.Request) {
		if !s.authorized(r) {
			respond(w, 401, map[string]string{"error": "unauthorized"})
			return
		}
		var receipt ledger.Receipt
		if s.query(r.Context(), "/receipt", r.PathValue("id"), &receipt) != nil {
			respond(w, 404, map[string]string{"error": "committed receipt unavailable"})
			return
		}
		respond(w, 200, map[string]any{"receipt": receipt, "proof_verified": false, "verification": "LOCAL_COMMITTED_STATE_ONLY"})
	})
	mux.HandleFunc("GET /", func(w http.ResponseWriter, r *http.Request) {
		path := r.URL.Path
		if path == "/" {
			path = "/index.html"
		}
		if path != "/index.html" && path != "/app.js" && path != "/styles.css" && path != "/i18n.json" {
			http.NotFound(w, r)
			return
		}
		b, err := assets.ReadFile("web" + path)
		if err != nil {
			http.NotFound(w, r)
			return
		}
		types := map[string]string{"/index.html": "text/html; charset=utf-8", "/app.js": "text/javascript; charset=utf-8", "/styles.css": "text/css", "/i18n.json": "application/json"}
		w.Header().Set("Content-Type", types[path])
		w.Header().Set("Cache-Control", "no-store")
		w.Header().Set("Content-Security-Policy", "default-src 'self'; frame-ancestors 'self'; base-uri 'self'")
		w.Write(b)
	})
	return mux
}
func Serve(ctx context.Context, s *Server, addr string) error {
	server := &http.Server{Addr: addr, Handler: s.Handler(), ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 10 * time.Second, WriteTimeout: 15 * time.Second, IdleTimeout: 30 * time.Second, MaxHeaderBytes: 16 << 10}
	go s.Run(ctx)
	go func() {
		<-ctx.Done()
		shutdown, cancel := context.WithTimeout(context.Background(), 5*time.Second)
		defer cancel()
		server.Shutdown(shutdown)
	}()
	err := server.ListenAndServe()
	if errors.Is(err, http.ErrServerClosed) {
		return nil
	}
	return fmt.Errorf("API: %w", err)
}
