# Independent local Docker deployment

The executable application runs stock pinned CometBFT with the real NextLedger ABCI core.
This is a synthetic lab. Preserve the existing upstream-demo recipe in `deploy/testnet/`.

## Fresh standalone setup

From the repository root:

```sh
bash deploy/local/lab.sh build
bash deploy/local/lab.sh init
bash deploy/local/lab.sh fixtures
bash deploy/local/lab.sh up
bash deploy/local/lab.sh test
bash deploy/local/lab.sh status
```

Setup creates a fresh chain ID, four distinct validator key/signing homes, a disposable source
administrator/application key pair and distinct API tokens. Runtime directories are ignored by
Git and mode-restricted; never commit, print, upload or copy these private files into images.
Running init against an existing home fails. Stop without deletion using
`bash deploy/local/lab.sh stop`. Restart using `up`; keys, blocks and pending intake persist.
Do not use `down -v`, remove a home, regenerate genesis, or clone live validator signing state
as an upgrade/repair action. Back up all node state and private client material in a restricted
location while stopped; restore to a single instance of each validator.

| Endpoint | Local address / behavior |
|---|---|
| Standalone node 0 interface | `http://127.0.0.1:18213/` |
| Other independent interfaces/APIs | ports `18214`, `18215`, `18216` |
| Private local RPC | ports `28657`–`28660`, loopback only |
| Institution convenience interface | `http://127.0.0.1:8212/` when using NextConfig |
| NextLife interface | `https://nextlife.harran.edu.tr/nextledger/` when integrated |
| GET `/health` | Node-local RPC availability, not quorum/finality certification |
| GET `/api/v1/network` | Public synthetic node status, quorum threshold and disclosure |
| POST `/api/v1/submissions` | Per-node bearer token + exact canonical signed transaction, max 4096 bytes; durable 202 PENDING |
| GET `/api/v1/submissions/{id}` | Authenticated local queue status; replay returns same item |
| GET `/api/v1/receipts/{id}` | Authenticated committed-state receipt; `proof_verified: false` |

Use `ledger.Sign` and the P2 wire contract in `app/README.md`; signing keys and content/nonce stay
with the source. The browser is a status interface and never handles private keys or API tokens.
The synthetic fixture tool creates sample signatures without external AI/provider calls.

## NextConfig integration

The configuration PR supplies `harran.edu.tr/NextLedger/docker-compose.yml`, a minimal private
runtime env, four separate local homes, ingress aliases, health-aware NextLife discovery and a
read-only gateway route with node failover. NextID/cloud credentials are not mounted in validators.
A single common physical host remains required for this local setup.

This session deploys using the configuration checkout at
`.worktrees/nextconfig-ledger`, preserving the original NextConfig working branch. Configuration
source pinning points to the exact product commit. Use that checkout's NextLedger `run.sh` for
up/status/stop after preparing `.runtime/deployment.env`. Do not run the standalone recipe over
those same homes while the configured four-node network is already running.

Fault acceptance can target that specific configured lab explicitly:

```sh
python3 deploy/local/smoke.py --compose-file /absolute/config/NextLedger/docker-compose.yml --env-file /absolute/config/NextLedger/.runtime/deployment.env
```

The fault script only stops/restarts `node0`–`node3` in the selected Compose project. It restores
all four on failure and never deletes data. Running it causes intentional test-chain outages;
it must never target real institutional validators or a production network.

## Observed verification

The ignored `.runtime/validation.json` records the synthetic chain ID and successful acceptance
checks without private keys or source bytes. A sanitized acceptance summary is committed after
verification. Unit tests and `go vet` are run locally; existing manual-only GitHub workflow policy
is preserved. No automatic GitHub workflows are added.

### Acceptance completed — 2026-12-02

- Seven Go tests passed, including four API durability/authentication/reconciliation/language
  regressions; `go test -race ./...` and `go vet ./...` passed.
- Pinned source Docker build and dependency checksum verification passed.
- Four independent APIs agreed on real application receipts and committed block/application hashes.
- Administrator/application signatures, replay idempotency and changed-source commitment detection passed.
- All four single-node outages preserved new finalization through the remaining three.
- All six two-node outage combinations preserved old receipts, stopped new blocks and retained
  PENDING intake; restored quorum finalized each queued event with identical receipts on all nodes.
- A pending transaction survived a full node/API restart while quorum was unavailable.
- Sixteen HTTP integration checks passed; the gateway rejected writes and private receipt reads
  rejected missing API credentials. Existing NextDeveloper and NextLife routes remained available.
- NextLife gateway failed over when node0 was stopped and kept NextLedger in the healthy menu.
- Browser verified all four languages, Arabic RTL and four synchronized node cards.

See [sanitized acceptance record](LOCAL-ACCEPTANCE-2026-12-02.json). These tests compare receipts
and state; they do not establish independent cryptographic proof verification or institutional
administrative independence. No real institution, personal record, currency or external payment
is part of this installation.
