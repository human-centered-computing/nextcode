package abciapp

import (
	"bytes"
	"context"
	"crypto/ed25519"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"testing"
	"time"

	"github.com/cometbft/cometbft/abci/types"
	"github.com/human-centered-computing/NextLedger/app/ledger"
)

func TestABCIReplicasAndRestart(t *testing.T) {
	ctx := context.Background()
	admin := ed25519.NewKeyFromSeed(bytes.Repeat([]byte{1}, 32))
	pk := hex.EncodeToString(admin.Public().(ed25519.PublicKey))
	genesis := &types.RequestInitChain{ChainId: "pilot", InitialHeight: 1, AppStateBytes: []byte(fmt.Sprintf(`{"admin_public_key":"%s"}`, pk))}
	dirs := []string{t.TempDir(), t.TempDir()}
	apps := make([]*App, 2)
	payload := ledger.Payload{Version: 1, ChainID: "pilot", Kind: ledger.Register, EventID: fmt.Sprintf("%064x", 1), Name: "contribution", PublicKey: pk}
	tx, err := ledger.Sign(payload, admin)
	if err != nil {
		t.Fatal(err)
	}
	stamp := time.Date(2026, 11, 30, 12, 0, 0, 0, time.UTC)
	var hashes [][]byte
	for i, dir := range dirs {
		a, err := Open(dir)
		if err != nil {
			t.Fatal(err)
		}
		apps[i] = a
		if _, err = a.InitChain(ctx, genesis); err != nil {
			t.Fatal(err)
		}
		check, err := a.CheckTx(ctx, &types.RequestCheckTx{Tx: tx})
		if err != nil || check.Code != 0 {
			t.Fatal("check failed")
		}
		prepared, err := a.PrepareProposal(ctx, &types.RequestPrepareProposal{Height: 1, Time: stamp, Txs: [][]byte{[]byte("invalid"), tx}, MaxTxBytes: 4096})
		if err != nil || len(prepared.Txs) != 1 || !bytes.Equal(prepared.Txs[0], tx) {
			t.Fatal("proposal filtering failed")
		}
		p, err := a.ProcessProposal(ctx, &types.RequestProcessProposal{Height: 1, Time: stamp, Txs: prepared.Txs})
		if err != nil || p.Status != types.ResponseProcessProposal_ACCEPT {
			t.Fatal("proposal rejected")
		}
		p, err = a.ProcessProposal(ctx, &types.RequestProcessProposal{Height: 1, Time: stamp, Txs: [][]byte{[]byte("invalid")}})
		if err != nil || p.Status != types.ResponseProcessProposal_REJECT {
			t.Fatal("bad proposal accepted")
		}
		f, err := a.FinalizeBlock(ctx, &types.RequestFinalizeBlock{Height: 1, Time: stamp, Txs: prepared.Txs})
		if err != nil || len(f.TxResults) != 1 || f.TxResults[0].Code != 0 {
			t.Fatal("finalize failed")
		}
		q, err := a.Query(ctx, &types.RequestQuery{Path: "/receipt", Data: []byte("1")})
		if err != nil || q.Code == 0 {
			t.Fatal("uncommitted receipt visible")
		}
		if _, err = a.Commit(ctx, &types.RequestCommit{}); err != nil {
			t.Fatal(err)
		}
		hashes = append(hashes, f.AppHash)
	}
	if !bytes.Equal(hashes[0], hashes[1]) {
		t.Fatal("replicas diverged")
	}
	restarted, err := Open(dirs[0])
	if err != nil {
		t.Fatal(err)
	}
	info, err := restarted.Info(ctx, &types.RequestInfo{})
	if err != nil || info.LastBlockHeight != 1 || !bytes.Equal(info.LastBlockAppHash, hashes[0]) {
		t.Fatal("restart failed")
	}
	q, err := restarted.Query(ctx, &types.RequestQuery{Path: "/receipt", Data: []byte("1")})
	if err != nil || q.Code != 0 || len(q.Value) == 0 {
		t.Fatal("committed receipt unavailable")
	}
	summary, err := restarted.Query(ctx, &types.RequestQuery{Path: "/summary"})
	if err != nil || summary.Code != 0 {
		t.Fatal("committed source summary unavailable")
	}
	var totals struct {
		Applications []struct {
			ID   uint64 `json:"id"`
			Name string `json:"name"`
		} `json:"applications"`
		ReceiptCount int `json:"receipt_count"`
	}
	if json.Unmarshal(summary.Value, &totals) != nil || len(totals.Applications) != 1 || totals.Applications[0].Name != "contribution" || totals.ReceiptCount != 1 {
		t.Fatal("incorrect public source summary")
	}

	p, err := restarted.Query(ctx, &types.RequestQuery{Path: "/receipt", Data: []byte("1"), Prove: true})
	if err != nil || p.Code == 0 {
		t.Fatal("unsupported proof claimed")
	}
}
