# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)


## Local application pilot — 2026-12-02

The real NextLedger ABCI core is now wired to four separate CometBFT nodes, each with an
independent API, persistent signed-transaction queue and status interface. English is default;
Turkish, German and Arabic (RTL) are selectable. Standalone and NextLife access use the same app.
See [analysis](docs/LOCAL-PILOT-ANALYSIS.md) and [setup / observed tests](docs/LOCAL-DEPLOYMENT.md).

This is a single-host synthetic pilot. Receipt responses explicitly disclose that independent
cryptographic proof verification is pending. No actual institutions or source records are connected.

## Purpose

NextLedger is the independent, shared record-integrity and permissioned blockchain evidence module of NextLife. It anchors cryptographic commitments to authorized record revisions so tampering, truncation and unauthorized replacement can be detected across independently controlled verification domains. It does not issue a currency or own the source data.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- Create versioned record commitments, signed evidence envelopes, append-only receipts and cryptographically verifiable proofs.
- Preserve authorized corrections as a new linked revision, withdrawal or supersession; do not silently overwrite prior evidence.
- Keep actual documents and structured records off-chain in their authorized source module, NextData or NextStorage; use policy-approved encrypted storage/retention. Never place raw personal data, credentials, votes, or linkable person identifiers on the chain. Even hashes and metadata may disclose or link data; use randomized commitments and approved minimal metadata.
- Use independent verification and multi-organization governance; a single administrator is not independently tamper-resistant. CometBFT v0.40.0 is the selected synthetic pilot candidate, with [pinned Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core). Fabric remains a historical alternative.
- Distinguish pending evidence, committed valid receipt, invalid/conflict and unavailable verification. A successful proof establishes recorded integrity, not the truth, legality, human approval or human benefit of the original record.

## Network Topology

Four equal-weight validators are proposed: Harran University (coordination only), Hacettepe University, Şanlıurfa Metropolitan Municipality and Almanya Üniversitesi (provisional label). Three votes finalize blocks; an offline proposer rotates automatically. With two online, new finality pauses. Durable pending submissions are a planned product feature, not a capability of the sample test app. Returning nodes synchronize. No institution has confirmed participation.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

NextLedger owns evidence commitments, receipts, verification proofs and append-only revision references, not source records, identities, authorization decisions or independent audit conclusions. NextID/NextRole identify and authorize actors, NextApproval records human decisions, NextAudit independently verifies integrity and process, NextLog supplies restricted operational events, NextMonitor tracks health, NextConfig holds private institutional settings and secure key references. NextCollect, NextContribution, NextResult and NextApproval may submit eligible evidence. NextVote must preserve ballot secrecy; use approved aggregate or unlinkable evidence, not voter-linked ballots.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.md)
- [NextRoadmap analysis](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [CometBFT Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [Implementation roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
- [Synthetic Docker testnet](deploy/testnet/README.md)
- [Historical Fabric alternative](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Status:** Executable local synthetic application pilot. See the dated local acceptance record above; production readiness and institutional deployment remain unverified.
