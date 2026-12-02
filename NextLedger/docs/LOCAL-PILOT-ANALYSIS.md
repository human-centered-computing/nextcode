# NextLedger local application and blockchain analysis

Date: 2026-12-02. Scope: founder-requested local Docker installation, independent operation,
and NextLife integration. Canonical prior planning remains in
[NextRoadmap](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger).

## Baseline found

Repository main `c9b737ff1b5ec71f00147d39012cf136a5336d94` contains the CometBFT source lock,
a four-node upstream sample testnet and the P2 deterministic registry/evidence ABCI application.
The sample testnet was not wired to that application. There was no independent application API,
durable intake or operator interface, and NextLife only listed NextLedger as planned.

The existing decision selects CometBFT v0.40.0, commit
`0880b4d378f347ab16e54ec677ff50d803f37d62`, tree
`083ecc3cf413b6333ffe47c2b0ce1d91ce84a259`. The Docker build checks the pinned source tree;
consensus code is not modified. See the [upstream release](https://github.com/cometbft/cometbft/releases/tag/v0.40.0)
and [consensus specification](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/consensus/consensus.md).

## Implemented local architecture

Each of four containers owns its CometBFT validator key/signing state, blockchain store,
NextLedger ABCI snapshot, API token and durable submission queue. ABCI listens on loopback
inside its node container. The API has no source signing key and never signs on a caller's behalf.
It accepts a scoped node API token plus a canonical, source-signed transaction; the replicated
application enforces administrator registration and registered application Ed25519 signatures.
Each node has a directly reachable loopback API, without depending on NextLife, NextID or a
central database for consensus or authorized local synthetic submissions.

Transactions persist to disk before the API returns PENDING. A worker retries through the node's
RPC and reconciles by opaque event ID and payload hash. Only committed local ABCI state upgrades
an item to COMMITTED; unavailable consensus leaves it PENDING, and application rejection or
conflicting payload yields REJECTED. Exact retries return the same local submission and canonical
ledger receipt. Reconciliation recovers after API/node restart. Queue JSON writes use temp files,
file synchronization, rename and directory synchronization. The pilot caps retained entries at
4096 per node; production needs a storage/retention design and stronger admission controls.

NextLife exposes the nonsensitive four-language status interface through `/nextledger/` and
healthy module discovery. Its gateway can fail over between all four API instances and permits
only read requests on this portal path. Direct evidence submission and receipt lookup require
private per-node bearer tokens and stay on the independent node endpoints. The portal does not
receive or store those tokens. This is status/navigation integration, not completed NextID/NextRole
identity federation for evidence operations. Existing planned write/delete roles remain planned.

## Trust and acceptance boundary

The four validators and their distinct keys are a **single-host synthetic lab**, not four
independent institutions. Host compromise or failure affects all four. Real institutional
membership, key custody, policy, network isolation, certificate management, resource/rate limits,
key revocation, independent administrators and production data handling require further review.

API receipt responses explicitly set `proof_verified: false`. Cross-node equality and consensus
hash convergence are tested; an application receipt is not a standalone validator-signed
inclusion/execution proof. Independent trusted-checkpoint/header/validator and result proof
verification remains pending. Integrity does not prove source truth, authorship or human benefit.
Source bytes, nonces and private application keys remain off-chain. There is no currency/token.

The existing demo testnet and historical Fabric documentation are preserved. New application
state lives separately under ignored `deploy/local/.runtime`; setup refuses to overwrite an
existing validator home. The product and institution Compose recipes must not run concurrently
against the same home or clone a validator's signing state into simultaneous processes.

## Local acceptance record

Commands and actual results are recorded in [local deployment](LOCAL-DEPLOYMENT.md).
This pilot does not claim production or institutional fault-domain independence.
