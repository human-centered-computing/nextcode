// Package abciapp connects the NextLedger state machine to CometBFT ABCI++.
// Only the stock CometBFT consensus engine determines block finality.
package abciapp

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"sort"
	"strconv"
	"sync"
	"time"

	"github.com/cometbft/cometbft/abci/types"
	"github.com/human-centered-computing/NextLedger/app/ledger"
)

const invalid = 1

type App struct {
	types.BaseApplication
	mu        sync.Mutex
	file      string
	committed *ledger.State
	pending   *ledger.State
}

var _ types.Application = (*App)(nil)

// Open opens a node-local state file. Do not share this directory between nodes
// or processes. This pilot uses a full atomic JSON snapshot, not a scalable DB.
func Open(dir string) (*App, error) {
	if err := os.MkdirAll(dir, 0700); err != nil {
		return nil, err
	}
	a := &App{file: filepath.Join(dir, "state.json")}
	b, err := os.ReadFile(a.file)
	if errors.Is(err, os.ErrNotExist) {
		return a, nil
	}
	if err != nil {
		return nil, err
	}
	a.committed, err = ledger.Restore(b)
	return a, err
}

func (a *App) persist(s *ledger.State) error {
	f, err := os.CreateTemp(filepath.Dir(a.file), ".state-*")
	if err != nil {
		return err
	}
	defer os.Remove(f.Name())
	defer f.Close()
	if _, err = f.Write(s.Bytes()); err != nil {
		return err
	}
	if err = f.Sync(); err != nil {
		return err
	}
	if err = f.Close(); err != nil {
		return err
	}
	if err = os.Rename(f.Name(), a.file); err != nil {
		return err
	}
	d, err := os.Open(filepath.Dir(a.file))
	if err != nil {
		return err
	}
	defer d.Close()
	return d.Sync()
}

func (a *App) Info(_ context.Context, _ *types.RequestInfo) (*types.ResponseInfo, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	r := &types.ResponseInfo{Data: "NextLedger P2", Version: "0.1.0-pilot", AppVersion: 1}
	if a.committed != nil {
		r.LastBlockHeight = a.committed.Height
		r.LastBlockAppHash = a.committed.Hash()
	}
	return r, nil
}

func (a *App) InitChain(_ context.Context, r *types.RequestInitChain) (*types.ResponseInitChain, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if r.InitialHeight > 1 || r.InitialHeight < 0 {
		return nil, errors.New("pilot supports initial height 1")
	}
	var g struct {
		AdminPublicKey string `json:"admin_public_key"`
	}
	d := json.NewDecoder(bytes.NewReader(r.AppStateBytes))
	d.DisallowUnknownFields()
	if err := d.Decode(&g); err != nil {
		return nil, err
	}
	if err := d.Decode(new(any)); err != io.EOF {
		return nil, errors.New("invalid genesis app state")
	}
	s, err := ledger.NewState(r.ChainId, g.AdminPublicKey)
	if err != nil {
		return nil, err
	}
	if a.committed != nil {
		if a.committed.Height != 0 || !bytes.Equal(a.committed.Hash(), s.Hash()) {
			return nil, errors.New("genesis mismatch")
		}
		return &types.ResponseInitChain{AppHash: a.committed.Hash()}, nil
	}
	if err = a.persist(s); err != nil {
		return nil, err
	}
	a.committed = s
	return &types.ResponseInitChain{AppHash: s.Hash()}, nil
}

// CheckTx is advisory, not finality; only finalized blocks assign durable IDs.
func (a *App) CheckTx(_ context.Context, r *types.RequestCheckTx) (*types.ResponseCheckTx, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.committed == nil {
		return &types.ResponseCheckTx{Code: invalid, Log: "not initialized"}, nil
	}
	s := a.committed.Clone()
	_, err := s.Apply(r.Tx, s.Height+1, time.Time{})
	if err != nil {
		return &types.ResponseCheckTx{Code: invalid, Log: err.Error()}, nil
	}
	return &types.ResponseCheckTx{Code: types.CodeTypeOK}, nil
}

func (a *App) PrepareProposal(_ context.Context, r *types.RequestPrepareProposal) (*types.ResponsePrepareProposal, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.committed == nil || r.Height != a.committed.Height+1 {
		return nil, errors.New("unexpected proposal height")
	}
	s := a.committed.Clone()
	var txs [][]byte
	var total int64
	for _, tx := range r.Txs {
		if int64(len(tx)) > r.MaxTxBytes-total {
			continue
		}
		if _, err := s.Apply(tx, r.Height, r.Time); err != nil {
			continue
		}
		txs = append(txs, tx)
		total += int64(len(tx))
	}
	return &types.ResponsePrepareProposal{Txs: txs}, nil
}

func (a *App) ProcessProposal(_ context.Context, r *types.RequestProcessProposal) (*types.ResponseProcessProposal, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	reject := &types.ResponseProcessProposal{Status: types.ResponseProcessProposal_REJECT}
	if a.committed == nil || r.Height != a.committed.Height+1 {
		return reject, nil
	}
	s := a.committed.Clone()
	for _, tx := range r.Txs {
		if _, err := s.Apply(tx, r.Height, r.Time); err != nil {
			return reject, nil
		}
	}
	return &types.ResponseProcessProposal{Status: types.ResponseProcessProposal_ACCEPT}, nil
}

func (a *App) FinalizeBlock(_ context.Context, r *types.RequestFinalizeBlock) (*types.ResponseFinalizeBlock, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.committed == nil || r.Height != a.committed.Height+1 {
		return nil, errors.New("unexpected finalized block height")
	}
	s := a.committed.Clone()
	results := make([]*types.ExecTxResult, len(r.Txs))
	for i, tx := range r.Txs {
		receipt, err := s.Apply(tx, r.Height, r.Time)
		if err != nil {
			results[i] = &types.ExecTxResult{Code: invalid, Log: err.Error()}
			continue
		}
		b, err := json.Marshal(receipt)
		if err != nil {
			return nil, err
		}
		results[i] = &types.ExecTxResult{Code: types.CodeTypeOK, Data: b}
	}
	if err := s.FinishBlock(r.Height); err != nil {
		return nil, err
	}
	a.pending = s
	return &types.ResponseFinalizeBlock{TxResults: results, AppHash: s.Hash()}, nil
}

func (a *App) Commit(_ context.Context, _ *types.RequestCommit) (*types.ResponseCommit, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.pending == nil {
		return nil, errors.New("no finalized block")
	}
	if err := a.persist(a.pending); err != nil {
		return nil, err
	}
	a.committed = a.pending
	a.pending = nil
	return &types.ResponseCommit{}, nil
}

// Query exposes locally committed metadata for the private test environment;
// P3 adds authenticated API access and independent finality verification.
func (a *App) Query(_ context.Context, r *types.RequestQuery) (*types.ResponseQuery, error) {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.committed == nil {
		return &types.ResponseQuery{Code: invalid, Log: "not initialized"}, nil
	}
	s := a.committed
	bad := func(msg string) (*types.ResponseQuery, error) {
		return &types.ResponseQuery{Code: invalid, Log: msg, Height: s.Height}, nil
	}
	if r.Prove {
		return bad("proof queries unsupported")
	}
	if r.Height != 0 && r.Height != s.Height {
		return bad("historical queries unsupported")
	}
	var v any
	switch r.Path {
	case "/summary":
		type source struct {
			ID   uint64 `json:"id"`
			Name string `json:"name"`
		}
		sources := make([]source, 0, len(s.Applications))
		for _, app := range s.Applications {
			sources = append(sources, source{app.ID, app.Name})
		}
		sort.Slice(sources, func(i, j int) bool { return sources[i].ID < sources[j].ID })
		v = struct {
			Applications []source `json:"applications"`
			ReceiptCount int      `json:"receipt_count"`
		}{sources, len(s.Receipts)}
	case "/application", "/receipt":
		id, err := strconv.ParseUint(string(r.Data), 10, 64)
		if err != nil || id == 0 {
			return bad("invalid ID")
		}
		if r.Path == "/application" {
			app, ok := s.Applications[id]
			if !ok {
				return bad("not found")
			}
			v = app
		} else {
			rec, ok := s.Receipts[id]
			if !ok {
				return bad("not found")
			}
			v = rec
		}
	case "/event":
		id, ok := s.Events[string(r.Data)]
		if !ok {
			return bad("not found")
		}
		v = s.Receipts[id]
	default:
		return bad("unknown query path")
	}
	b, err := json.Marshal(v)
	if err != nil {
		return nil, fmt.Errorf("marshal query: %w", err)
	}
	return &types.ResponseQuery{Key: r.Data, Value: b, Height: s.Height}, nil
}

// The pilot supports stock node block replay, not application snapshot restore.
func (a *App) OfferSnapshot(context.Context, *types.RequestOfferSnapshot) (*types.ResponseOfferSnapshot, error) {
	return &types.ResponseOfferSnapshot{Result: types.ResponseOfferSnapshot_REJECT}, nil
}

// The experimental application-owned mempool is intentionally not supported.
func (a *App) InsertTx(context.Context, *types.RequestInsertTx) (*types.ResponseInsertTx, error) {
	return &types.ResponseInsertTx{Code: invalid}, nil
}
