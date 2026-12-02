// Package ledger implements the deterministic NextLedger application state machine.
package ledger

import (
	"bytes"
	"crypto/ed25519"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"math"
	"regexp"
	"time"
)

const MaxTxBytes = 4096

const (
	Register = "register"
	Record   = "record"
	Revise   = "revise"
)

type Payload struct {
	Version       uint32 `json:"version"`
	ChainID       string `json:"chain_id"`
	Kind          string `json:"kind"`
	EventID       string `json:"event_id"`
	ApplicationID uint64 `json:"application_id"`
	Name          string `json:"name"`
	PublicKey     string `json:"public_key"`
	Commitment    string `json:"commitment"`
	PreviousTxID  uint64 `json:"previous_tx_id"`
}

type Transaction struct {
	Payload   Payload `json:"payload"`
	Signature string  `json:"signature"`
}

type Application struct {
	ID        uint64 `json:"id"`
	Name      string `json:"name"`
	PublicKey string `json:"public_key"`
}

type ReceiptFields struct {
	Version       uint32 `json:"version"`
	ChainID       string `json:"chain_id"`
	Kind          string `json:"kind"`
	EventID       string `json:"event_id"`
	ApplicationID uint64 `json:"application_id"`
	TransactionID uint64 `json:"transaction_id"`
	Height        int64  `json:"height"`
	Timestamp     string `json:"timestamp"`
	Commitment    string `json:"commitment"`
	PreviousTxID  uint64 `json:"previous_tx_id"`
	PayloadHash   string `json:"payload_hash"`
}

type Receipt struct {
	ReceiptFields
	Hash string `json:"hash"`
}

type State struct {
	ChainID      string                 `json:"chain_id"`
	AdminKey     string                 `json:"admin_public_key"`
	Height       int64                  `json:"height"`
	NextAppID    uint64                 `json:"next_application_id"`
	NextTxID     uint64                 `json:"next_transaction_id"`
	Applications map[uint64]Application `json:"applications"`
	Names        map[string]uint64      `json:"names"`
	Receipts     map[uint64]Receipt     `json:"receipts"`
	Events       map[string]uint64      `json:"events"`
	Superseded   map[uint64]uint64      `json:"superseded"`
}

var namePattern = regexp.MustCompile(`^[a-z][a-z0-9-]{0,63}$`)

func canonical(v any) []byte {
	b, err := json.Marshal(v)
	if err != nil {
		panic(err)
	} // Only fixed, JSON-serializable types are used.
	return b
}

func hash(domain string, b []byte) string {
	h := sha256.New()
	h.Write([]byte(domain + "\x00"))
	h.Write(b)
	return hex.EncodeToString(h.Sum(nil))
}

func decodeHex(s string, n int) ([]byte, bool) {
	b, err := hex.DecodeString(s)
	return b, err == nil && len(b) == n && hex.EncodeToString(b) == s
}

// ContentCommitment is used off-chain with exact canonical content bytes and a
// fresh, secret random 32-byte nonce. Neither the nonce nor content is sent.
func ContentCommitment(content, nonce []byte) (string, error) {
	if len(nonce) != 32 {
		return "", errors.New("nonce must be 32 bytes")
	}
	h := sha256.New()
	h.Write([]byte("nextledger.content.v1\x00"))
	h.Write(nonce)
	h.Write(content)
	return hex.EncodeToString(h.Sum(nil)), nil
}

func signingBytes(p Payload) []byte {
	return append([]byte("nextledger.tx.v1\x00"), canonical(p)...)
}

// Sign produces the exact wire encoding accepted by the consensus application.
func Sign(p Payload, key ed25519.PrivateKey) ([]byte, error) {
	if len(key) != ed25519.PrivateKeySize {
		return nil, errors.New("invalid private key")
	}
	return canonical(Transaction{Payload: p, Signature: hex.EncodeToString(ed25519.Sign(key, signingBytes(p)))}), nil
}

func parse(raw []byte) (Transaction, error) {
	var tx Transaction
	if len(raw) == 0 || len(raw) > MaxTxBytes {
		return tx, errors.New("invalid transaction size")
	}
	if err := json.Unmarshal(raw, &tx); err != nil {
		return tx, errors.New("invalid transaction JSON")
	}
	// Exact comparison rejects unknown, omitted, duplicate and reordered fields.
	if !bytes.Equal(raw, canonical(tx)) {
		return tx, errors.New("noncanonical transaction")
	}
	return tx, nil
}

func NewState(chainID, adminKey string) (*State, error) {
	if chainID == "" || len(chainID) > 50 {
		return nil, errors.New("invalid chain ID")
	}
	if _, ok := decodeHex(adminKey, ed25519.PublicKeySize); !ok {
		return nil, errors.New("invalid admin key")
	}
	return &State{ChainID: chainID, AdminKey: adminKey, NextAppID: 1, NextTxID: 1,
		Applications: map[uint64]Application{}, Names: map[string]uint64{},
		Receipts: map[uint64]Receipt{}, Events: map[string]uint64{}, Superseded: map[uint64]uint64{}}, nil
}

func (s *State) Bytes() []byte { return canonical(s) }

func (s *State) Hash() []byte {
	h := sha256.New()
	h.Write([]byte("nextledger.state.v1\x00"))
	h.Write(s.Bytes())
	return h.Sum(nil)
}

func Restore(b []byte) (*State, error) {
	var s State
	if err := json.Unmarshal(b, &s); err != nil {
		return nil, err
	}
	if _, err := NewState(s.ChainID, s.AdminKey); err != nil {
		return nil, err
	}
	if !bytes.Equal(b, s.Bytes()) || s.Height < 0 || s.NextAppID == 0 || s.NextTxID == 0 ||
		s.Applications == nil || s.Names == nil || s.Receipts == nil || s.Events == nil || s.Superseded == nil {
		return nil, errors.New("invalid state encoding")
	}
	return &s, nil
}

func (s *State) Clone() *State {
	cloned, err := Restore(s.Bytes())
	if err != nil {
		panic(err)
	}
	return cloned
}

// Apply is deterministic. All validation happens before state mutation. Valid
// retries return the original receipt and do not consume a transaction ID.
func (s *State) Apply(raw []byte, height int64, timestamp time.Time) (Receipt, error) {
	var zero Receipt
	if height != s.Height+1 {
		return zero, errors.New("invalid block height")
	}
	tx, err := parse(raw)
	if err != nil {
		return zero, err
	}
	p := tx.Payload
	if p.Version != 1 || p.ChainID != s.ChainID {
		return zero, errors.New("invalid version or chain")
	}
	if _, ok := decodeHex(p.EventID, 32); !ok {
		return zero, errors.New("invalid event ID")
	}
	var key string
	switch p.Kind {
	case Register:
		if p.ApplicationID != 0 || !namePattern.MatchString(p.Name) || p.Commitment != "" || p.PreviousTxID != 0 {
			return zero, errors.New("invalid registration")
		}
		if _, ok := decodeHex(p.PublicKey, ed25519.PublicKeySize); !ok {
			return zero, errors.New("invalid application key")
		}
		key = s.AdminKey
	case Record, Revise:
		if p.Name != "" || p.PublicKey != "" {
			return zero, errors.New("unexpected application metadata")
		}
		if _, ok := decodeHex(p.Commitment, 32); !ok {
			return zero, errors.New("invalid commitment")
		}
		app, ok := s.Applications[p.ApplicationID]
		if !ok {
			return zero, errors.New("unknown application")
		}
		key = app.PublicKey
		if (p.Kind == Record && p.PreviousTxID != 0) || (p.Kind == Revise && p.PreviousTxID == 0) {
			return zero, errors.New("invalid previous transaction ID")
		}
	default:
		return zero, errors.New("unknown operation")
	}
	pub, ok := decodeHex(key, ed25519.PublicKeySize)
	sig, sigOK := decodeHex(tx.Signature, ed25519.SignatureSize)
	if !ok || !sigOK || !ed25519.Verify(pub, signingBytes(p), sig) {
		return zero, errors.New("invalid signature")
	}
	digest := hash("nextledger.payload.v1", canonical(p))
	if id, ok := s.Events[p.EventID]; ok {
		old := s.Receipts[id]
		if old.PayloadHash != digest {
			return zero, errors.New("event ID conflict")
		}
		return old, nil
	}
	if s.NextTxID == math.MaxUint64 {
		return zero, errors.New("transaction IDs exhausted")
	}
	appID := p.ApplicationID
	if p.Kind == Register {
		if _, ok := s.Names[p.Name]; ok {
			return zero, errors.New("duplicate application name")
		}
		if s.NextAppID == math.MaxUint64 {
			return zero, errors.New("application IDs exhausted")
		}
		appID = s.NextAppID
	}
	if p.Kind == Revise {
		parent, ok := s.Receipts[p.PreviousTxID]
		if !ok || parent.ApplicationID != appID || parent.Kind == Register {
			return zero, errors.New("invalid revision target")
		}
		if _, ok := s.Superseded[p.PreviousTxID]; ok {
			return zero, errors.New("record already revised")
		}
	}
	fields := ReceiptFields{Version: 1, ChainID: s.ChainID, Kind: p.Kind, EventID: p.EventID,
		ApplicationID: appID, TransactionID: s.NextTxID, Height: height, Timestamp: timestamp.UTC().Format(time.RFC3339Nano),
		Commitment: p.Commitment, PreviousTxID: p.PreviousTxID, PayloadHash: digest}
	r := Receipt{ReceiptFields: fields, Hash: hash("nextledger.receipt.v1", canonical(fields))}
	if p.Kind == Register {
		s.Applications[appID] = Application{ID: appID, Name: p.Name, PublicKey: p.PublicKey}
		s.Names[p.Name] = appID
		s.NextAppID++
	}
	if p.Kind == Revise {
		s.Superseded[p.PreviousTxID] = r.TransactionID
	}
	s.Receipts[r.TransactionID] = r
	s.Events[p.EventID] = r.TransactionID
	s.NextTxID++
	return r, nil
}

func (s *State) FinishBlock(height int64) error {
	if height != s.Height+1 {
		return fmt.Errorf("expected height %d", s.Height+1)
	}
	s.Height = height
	return nil
}

// DecodeTransaction exposes the canonical wire contract without weakening validation.
// Consensus Apply still validates the signature and registered application policy.
func DecodeTransaction(raw []byte) (Transaction, error) { return parse(raw) }
func PayloadHash(p Payload) string                      { return hash("nextledger.payload.v1", canonical(p)) }
