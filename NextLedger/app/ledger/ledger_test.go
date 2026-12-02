package ledger

import (
	"bytes"
	"crypto/ed25519"
	"encoding/hex"
	"fmt"
	"testing"
	"time"
)

func key(b byte) ed25519.PrivateKey      { return ed25519.NewKeyFromSeed(bytes.Repeat([]byte{b}, 32)) }
func public(k ed25519.PrivateKey) string { return hex.EncodeToString(k.Public().(ed25519.PublicKey)) }
func event(n int) string                 { return fmt.Sprintf("%064x", n) }
func signed(t *testing.T, p Payload, k ed25519.PrivateKey) []byte {
	t.Helper()
	b, err := Sign(p, k)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

func TestDeterministicLedger(t *testing.T) {
	admin, appKey := key(1), key(2)
	s, err := NewState("test-chain", public(admin))
	if err != nil {
		t.Fatal(err)
	}
	replica := s.Clone()
	stamp := time.Date(2026, 11, 30, 12, 0, 0, 42, time.UTC)
	register := Payload{Version: 1, ChainID: s.ChainID, Kind: Register, EventID: event(1), Name: "contribution", PublicKey: public(appKey)}
	commitment, err := ContentCommitment([]byte("synthetic evidence"), bytes.Repeat([]byte{3}, 32))
	if err != nil {
		t.Fatal(err)
	}
	record := Payload{Version: 1, ChainID: s.ChainID, Kind: Record, EventID: event(2), ApplicationID: 1, Commitment: commitment}
	revise := record
	revise.Kind = Revise
	revise.EventID = event(3)
	revise.PreviousTxID = 2
	revise.Commitment, _ = ContentCommitment([]byte("corrected"), bytes.Repeat([]byte{4}, 32))
	for _, state := range []*State{s, replica} {
		for i, b := range [][]byte{signed(t, register, admin), signed(t, record, appKey), signed(t, revise, appKey)} {
			r, err := state.Apply(b, 1, stamp)
			if err != nil {
				t.Fatal(err)
			}
			if r.TransactionID != uint64(i+1) || r.ApplicationID != 1 || r.Timestamp != stamp.Format(time.RFC3339Nano) {
				t.Fatalf("unexpected receipt: %+v", r)
			}
		}
		if err := state.FinishBlock(1); err != nil {
			t.Fatal(err)
		}
	}
	if !bytes.Equal(s.Hash(), replica.Hash()) {
		t.Fatal("replicas diverged")
	}
	if s.Superseded[2] != 3 || s.Receipts[2].Commitment != commitment {
		t.Fatal("revision altered history")
	}
	r, err := s.Apply(signed(t, record, appKey), 2, stamp.Add(time.Second))
	if err != nil || r != s.Receipts[2] || s.NextTxID != 4 {
		t.Fatal("retry did not return original receipt")
	}
	old := s.Hash()
	conflict := record
	conflict.Commitment = revise.Commitment
	wrongChain := record
	wrongChain.ChainID = "other-chain"
	wrongChain.EventID = event(4)
	secondRevision := revise
	secondRevision.EventID = event(5)
	duplicateName := register
	duplicateName.EventID = event(6)
	for _, raw := range [][]byte{
		signed(t, conflict, appKey), signed(t, wrongChain, appKey), signed(t, record, admin),
		signed(t, secondRevision, appKey), signed(t, duplicateName, admin),
		append(signed(t, record, appKey), ' '),
	} {
		if _, err := s.Apply(raw, 2, stamp); err == nil {
			t.Fatal("accepted invalid transaction")
		}
		if !bytes.Equal(old, s.Hash()) {
			t.Fatal("invalid transaction mutated state")
		}
	}
	restored, err := Restore(s.Bytes())
	if err != nil || !bytes.Equal(s.Hash(), restored.Hash()) {
		t.Fatal("state restore mismatch")
	}
}

func TestCommitment(t *testing.T) {
	nonce := bytes.Repeat([]byte{7}, 32)
	a, _ := ContentCommitment([]byte("A"), nonce)
	b, _ := ContentCommitment([]byte("B"), nonce)
	c, _ := ContentCommitment([]byte("A"), bytes.Repeat([]byte{8}, 32))
	if a == b || a == c || len(a) != 64 {
		t.Fatal("commitment failed")
	}
	if _, err := ContentCommitment([]byte("A"), nil); err == nil {
		t.Fatal("accepted missing nonce")
	}
}
