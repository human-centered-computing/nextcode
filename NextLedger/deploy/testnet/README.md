# NextLedger four-validator synthetic lab

[Roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md) · [NextLedger-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)

Stock CometBFT v0.40.0 from the exact shared Core commit, built locally. Four neutral validators, one vote each, separate persistent directories, one genesis and dedicated Docker bridge network. Only loopback host RPC ports are published; P2P is not published. Do not use a Docker internal-only network for this host-side test harness, because published RPC ports may become unreachable. The upstream **persistent_kvstore** is a disposable demonstration application; it permits sample validator-update transactions and is not authorization-safe or an evidence API. Never expose RPC externally or submit real data. A single machine simulates four nodes, not four independent institutions.

Prerequisites: Linux host, Docker Engine/Compose v2, Python 3, outbound build access. Use a new directory with no .runtime state. From this directory:
```sh
bash lab.sh init
bash lab.sh up
bash lab.sh test
bash lab.sh status
bash lab.sh stop
```
Init generates all ephemeral test keys locally and checks genesis/equal weights. It refuses to replace existing state. No credentials or generated state are committed. Stop preserves data. Do not duplicate an active validator's keys or discard signing state. To repeat a clean experiment, use a separate clone and archive the prior lab safely; no automatic deletion provided.

| Test slot | Local RPC | Possible institution (not confirmed) |
|---|---|---|
| node0 | 127.0.0.1:27657 | Harran University |
| node1 | 127.0.0.1:27658 | Hacettepe University |
| node2 | 127.0.0.1:27659 | Şanlıurfa Metropolitan Municipality |
| node3 | 127.0.0.1:27660 | Almanya Üniversitesi (provisional) |

Smoke checks: identical committed block/app hash, sample transaction indexed at all nodes, every single outage (three of four keep committing), every pair outage (two of four cannot finalize), recovery and convergence. The checks intentionally do not claim NextLedger durable pending API, authorization, independent proof verification or production readiness. Proposer rotation, signed vote inspection, true network partitions and application-level fault tests are separate acceptance work. No automatic threshold reduction. Upstream mempool may lose submissions on crash; the custom durable outbox remains P3.

**Pilot status:** GitHub CI confirmed the pinned source build, genesis/key validation and four validators starting and finalizing blocks. It did not complete the smoke suite because host RPC published ports were unavailable on the internal-only bridge; this revision switches to a dedicated bridge with loopback binding. Run the complete suite locally; the GitHub workflow is manual only. Execution results after the network fix must be recorded before claiming the complete pilot works. Real institutions need separate consent and private NextConfig settings. No live endpoints or keys are included.
