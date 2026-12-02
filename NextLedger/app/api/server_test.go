package api

import (
	"bytes"
	"context"
	"crypto/ed25519"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"github.com/human-centered-computing/NextLedger/app/ledger"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

const testToken = "synthetic-api-token-with-32-characters"

func fixture(t *testing.T) []byte {
	t.Helper()
	key := ed25519.NewKeyFromSeed(bytes.Repeat([]byte{1}, 32))
	tx, err := ledger.Sign(ledger.Payload{Version: 1, ChainID: "test", Kind: ledger.Register, EventID: strings.Repeat("a", 64), Name: "synthetic", PublicKey: hex.EncodeToString(key.Public().(ed25519.PublicKey))}, key)
	if err != nil {
		t.Fatal(err)
	}
	return tx
}
func submit(t *testing.T, s *Server, raw []byte, token string) (int, Entry) {
	t.Helper()
	r := httptest.NewRequest("POST", "/api/v1/submissions", bytes.NewReader(raw))
	if token != "" {
		r.Header.Set("Authorization", "Bearer "+token)
	}
	w := httptest.NewRecorder()
	s.Handler().ServeHTTP(w, r)
	var e Entry
	json.Unmarshal(w.Body.Bytes(), &e)
	return w.Code, e
}
func TestDurablePendingAndIdempotentRestart(t *testing.T) {
	dir := t.TempDir()
	s, err := Open(dir, testToken, "test", "http://127.0.0.1:1", nil)
	if err != nil {
		t.Fatal(err)
	}
	raw := fixture(t)
	if code, _ := submit(t, s, raw, ""); code != 401 {
		t.Fatal("anonymous submission accepted")
	}
	code, e := submit(t, s, raw, testToken)
	if code != 202 || e.Status != "PENDING" || e.ProofVerified {
		t.Fatal("false finality")
	}
	e = s.reconcile(context.Background(), e)
	if e.Status != "PENDING" {
		t.Fatal("unavailable RPC lost pending item")
	}
	reopened, err := Open(dir, testToken, "test", s.RPC, nil)
	if err != nil {
		t.Fatal(err)
	}
	code, replay := submit(t, reopened, raw, testToken)
	if code != 200 || replay.ID != e.ID || replay.Status != "PENDING" {
		t.Fatal("retry/restart duplicated or lost submission")
	}
}
func TestCommittedReconciliationAndConflictingPayload(t *testing.T) {
	raw := fixture(t)
	tx, _ := ledger.DecodeTransaction(raw)
	receipt := ledger.Receipt{ReceiptFields: ledger.ReceiptFields{EventID: tx.Payload.EventID, PayloadHash: ledger.PayloadHash(tx.Payload), TransactionID: 1}}
	rpc := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		b, _ := json.Marshal(receipt)
		json.NewEncoder(w).Encode(map[string]any{"result": map[string]any{"response": map[string]any{"code": 0, "value": base64.StdEncoding.EncodeToString(b)}}})
	}))
	defer rpc.Close()
	s, _ := Open(t.TempDir(), testToken, "test", rpc.URL, nil)
	_, e := submit(t, s, raw, testToken)
	result := s.reconcile(context.Background(), e)
	if result.Status != "COMMITTED" || result.Receipt.TransactionID != 1 || result.ProofVerified {
		t.Fatal("incorrect receipt reconciliation")
	}
	receipt.PayloadHash = "different"
	result = s.reconcile(context.Background(), e)
	if result.Status != "REJECTED" {
		t.Fatal("conflicting event credited")
	}
}
func TestRejectsMalformedOversizedAndWrongChain(t *testing.T) {
	s, _ := Open(t.TempDir(), testToken, "other", "http://127.0.0.1:1", nil)
	if code, _ := submit(t, s, fixture(t), testToken); code != 400 {
		t.Fatal("wrong chain accepted")
	}
	if code, _ := submit(t, s, []byte("{}"), testToken); code != 400 {
		t.Fatal("malformed wire accepted")
	}
	if code, _ := submit(t, s, []byte(strings.Repeat("x", 4097)), testToken); code != 413 {
		t.Fatal("oversized wire accepted")
	}
	for _, path := range []string{"/api/v1/receipts/1", "/api/v1/submissions/anything"} {
		w := httptest.NewRecorder()
		s.Handler().ServeHTTP(w, httptest.NewRequest("GET", path, nil))
		if w.Code != 401 {
			t.Fatal("private evidence accessible")
		}
	}
}
func TestLanguageResourcesComplete(t *testing.T) {
	b, err := assets.ReadFile("web/i18n.json")
	if err != nil {
		t.Fatal(err)
	}
	var langs map[string]map[string]string
	if err = json.Unmarshal(b, &langs); err != nil {
		t.Fatal(err)
	}
	for _, lang := range []string{"en", "tr", "de", "ar"} {
		if len(langs[lang]) != len(langs["en"]) {
			t.Fatal("incomplete language", lang)
		}
		for key := range langs["en"] {
			if langs[lang][key] == "" {
				t.Fatal("missing translation", lang, key)
			}
		}
	}
}
