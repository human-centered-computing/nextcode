> **2026-12-02 update:** The real four-node application/API integration now lives in [deploy/local](../docs/LOCAL-DEPLOYMENT.md). The older demo recipe remains separate. The historical P2 baseline and limitations below are preserved.

# NextLedger P2 — application core (pilot)

This is the first **synthetic** application layer for the pinned CometBFT v0.40.0
engine from NextOpenSource/Core/NextLedger-Core. It does not replace the
consensus engine or change its validator set. The existing four-node testnet
still runs the upstream sample application. P2 multi-node integration and
operational acceptance are separate, pending local tasks.

## Local build and tests

Requires Go 1.25.0 or newer compatible toolchain, and access to the Go module
repository for verified dependencies. From this directory:

    go mod download
    go test ./...
    go build ./cmd/nextledger-abci

To start a private ABCI socket server:

    go run ./cmd/nextledger-abci -state-dir ./ledger-state -listen tcp://127.0.0.1:26658

Each node needs its **own** state directory and service instance. A fresh
CometBFT genesis must use the same chain ID and app_state
`{"admin_public_key":"<64 lowercase hex characters>"}`, with initial height 1.
Only the public key belongs in genesis; generate a disposable Ed25519 key for
local experiments. Configure CometBFT proxy_app to the private ABCI server,
socket transport and stock mempool. Do not reuse the demo testnet's state or
validator keys. Do not publish the unauthenticated ABCI socket.

## Transaction protocol v1

Clients send the exact compact JSON encoding of the Go `ledger.Transaction`
struct (all fields present in declaration order), signed using `ledger.Sign`.
This is a deliberately constrained Go JSON protocol, not a claim of RFC 8785
compatibility. Other clients must match the exact canonical encoding. The
signature is Ed25519 over UTF-8 `nextledger.tx.v1`, a zero byte, and the compact
JSON encoding of the payload. Version = 1; chain ID must match genesis. An
event ID is 32 random bytes encoded as 64 lowercase hex digits; applications
must generate it off-chain. Public keys, signature, commitments and IDs are
validated. Maximum transaction wire size is 4096 bytes.

- `register`: administrator signs; client uses Application ID 0; name and
  application public key are set. Assign a new application ID and receipt.
- `record`: application signs; use registered Application ID, blank name
  and key, nonempty SHA-256 commitment, PreviousTxID 0.
- `revise`: application signs; same fields as record, but PreviousTxID
  identifies an existing, active evidence receipt for the same application.
  The original receipt remains available. A second conflicting successor is
  rejected.
- `ContentCommitment`: SHA-256 of domain `nextledger.content.v1`, a zero byte,
  a fresh 32-byte secret nonce and exact permitted content bytes. Use a
  cryptographically random nonce in the source system; retain it and the
  schema/canonical source bytes there. Do not send raw content, raw source
  IDs, nonce, or private key to NextLedger.

Every distinct accepted transaction gets an increasing global Transaction ID
in block order; valid retries of the same event return the original receipt
without assigning another ID. Conflicting reuse of the event ID, malformed
transactions, wrong-chain payloads and invalid signatures are rejected.
The receipt binds chain ID, application ID, transaction ID, event ID, block
height, UTC block time, payload digest, commitment and any parent receipt
ID. Timestamp comes from the agreed block, not local system time. It is not
a certified legal timestamp or an independently verified event time.

`CheckTx` is preliminary, `PrepareProposal` filters, `ProcessProposal` validates,
`FinalizeBlock` computes the candidate state and `Commit` persists it atomically.
The exposed queries read **committed local state**, not pending transactions.

| ABCI query path | Data |
| --- | --- |
| /application | decimal application ID |
| /receipt | decimal transaction ID |
| /event | exact opaque event ID |

## Pilot limitations and outstanding acceptance

- JSON snapshot persistence and whole-state hash are intentionally simple
  and not suitable for large production logs. Local state disk tampering,
  resource bounds, key rotation/revocation, per-schema authorization, historical
  proof APIs, backups and formal security review require further work.
- An application receipt is **not** a validator-signed inclusion proof.
  Clients must independently verify commit/inclusion through trusted
  CometBFT evidence; the current query rejects proof requests.
- Only the stock CometBFT mempool is supported. It is not a durable intake
  queue. P3 will add authenticated API, authorization, queue and independent
  verification. Source truth, legality or entitlement is not proven.
- Block replay is the planned catch-up route; ABCI snapshot restore is not
  implemented and snapshot offers are rejected.
- Tests use disposable synthetic keys only. Local real four-node acceptance
  must demonstrate identical state, receipts and IDs, 3/4 quorum, no new
  finality at 2/4, and recovery. Do not automatically trigger GitHub jobs.
- No institutional endpoint, actual records, real keys or production
  deployment are included.
