> **Local executable pilot, 2026-12-02:** [analysis](LOCAL-PILOT-ANALYSIS.md), [deployment and actual acceptance](LOCAL-DEPLOYMENT.md). Four real ABCI application nodes, durable authenticated relay APIs and NextLife status integration are implemented locally. The historical foundation below is retained; production and independent cryptographic proof acceptance remain pending.

# Architecture & Evidence Contract

> **Current consensus direction:** The former Fabric candidate and related architecture references below are historical; [NLEDGER-R01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md) selects pinned CometBFT for the next synthetic pilot. The off-chain evidence, privacy and independent verification requirements still apply. The NextLedger ABCI app, API and durable pending queue are not implemented by the sample testnet.

**Status:** Design foundation. Founder approved establishment of NextLedger and the direction of permissioned blockchain integrity. This is not a working chain, implementation proof, final technology selection, legal timestamp service or security acceptance.

## Principles

- Domain modules own authoritative records and access enforcement; expose exact revision and stable, opaque references. NextLedger has no unrestricted read access and no source-record storage obligation.
- A cryptographic receipt is tamper-evidence, not a guarantee about the truth of the original record. An adversary controlling all replicas, writers, signers and verifier checkpoints could rewrite or withhold history. Do not call a single-administrator network independently immutable.
- Correction, retention, deletion of off-chain personal information and appeals must remain possible. Append a signed supersession/revocation event without sensitive rationale or person identifiers on-chain. Never use blockchain to make confidential personal material permanent.

## Proposed Flow

1. Source owner authorizes scope and classification. NextID authenticates human or service principal; NextRole authorizes the specific operation and tenant. NextApproval provides human decision reference where required. The source module commits the record revision and durable transactional outbox event together, not a separate untracked write.
2. Canonicalize a versioned, permitted record snapshot using deterministic encoding (consider RFC 8785 for JSON; compare exact-byte commitments for files); use SHA-256 with explicit domain separation and a cryptographically random 256-bit secret nonce per revision as a proposed commitment scheme. Retain nonce and evidence mapping off-chain under encryption and scoped access. Avoid plain hashes of predictable sensitive fields.
3. Sign a versioned evidence envelope using a managed institution/service signing key. The private key is never committed to Git, the ledger or logs. Include opaque unique event/revision reference, commitment, schema/policy/algorithm version, authorized signer key reference, previous committed revision reference if relevant, and minimal timestamps only if approved. Distinguish claimed source/event time, ingestion time and ordering/commit time. Do not infer legally recognized signature or trusted timestamp merely from application signatures.
4. NextLedger validates authorization, signature and policy, idempotency and revision predecessor. It submits an eligible commitment or policy-approved batch Merkle root to independently governed permissioned peers. Use a durable outbox, retry and reconciliation; same event with identical content returns same receipt, conflicting replay is rejected. Pending/invalid commits are not successful proofs.
5. Record a receipt with evidence reference, algorithm, commitment/root, inclusion proof when batched, transaction/channel reference, commit-validation result and verification policy/version. Verify cryptographic signature and inclusion against an independently held trusted checkpoint. Independent auditors check missing/duplicate/truncated history and fork/equivocation by comparing signed roots/counters and consistency proofs or verified ledger history across separately managed domains.
6. On authorized correction, append a new revision with link to the earlier commitment; keep an explicit current projection as a derived view, not a rewritten history. Off-chain retention, erasure and revocation apply to source data and sensitive mappings. Stale/missing/deleted proof material is reported as unavailable, not falsely verified.

## Candidate Infrastructure

- Preferred permissioned blockchain pilot: Hyperledger Fabric. Compare a signed append-only transparency log with separately witnessed checkpoints and retention-protected storage before production adoption. Independent organization, membership, endorsement, ordering/quorum, certificate rotation/revocation, backup and restore need reviewed architecture. The founder selected Harran University and Human-Centered Computing as the initial logical members, with an extensible consortium model. See [Network Topology & Consortium Governance](NETWORK-TOPOLOGY.md) for the proposed four-orderer SmartBFT pilot (two per member), initial two-organization endorsement, explicit fault limits, and membership expansion. No operational node appointment or institutional participation is claimed.
- Backend contract stays provider-neutral: `registerCommitment`, `getReceipt`, `verifyReceipt`, `supersede`, `getHistory` (proposed semantic operations, not implemented endpoints).
- Off-chain source bytes live in their authorized domain. For approved evidence objects, NextStorage may evaluate retention-protected/WORM storage with policy, restore testing and independent backup; it is not a mandate to permanently retain personal data.
- Fabric chaincode would be minimal: authorize operations via reviewed membership/policy, append unique commitments, enforce linked revision state and prevent overwrite, expose receipts. No cryptocurrency, token, consensus implementation from scratch, smart contract execution of consequential human decisions, or raw sensitive payloads.

## Integration Boundaries

| Module | Responsibility |
|---|---|
| NextData / NextStorage / source module | Authorized data/objects, exact revision, retention, correction and source truth |
| NextLedger | Shared cryptographic evidence, signed receipts and verification interface |
| NextID / NextRole | Human/service identity and scoped permission; no automatic grant of Fabric administrative authority |
| NextConfig | Private institution configuration, endpoint policy and external key/secret references |
| NextAudit / NextSecurity | Independent evidence verification, authorized adversarial tests, findings and retesting |
| NextApproval / NextCouncil | Accountable human decisions and oversight where authorized; no automatic AI or ledger approval |
| NextLog / NextMonitor / NextNotify | Restricted operational telemetry, service health and authorized incident notification |
| NextCollect | Snapshot/batch provenance and collection receipts; not every raw row |
| NextVote | Approved aggregate or unlinkable proof only; preserve voter anonymity/secrecy |
| NextContribution / NextResult | Evidence of contribution/outcome revisions, independent human-benefit assessment; integrity is not proof of contribution or benefit |

## Primary References

- NIST IR 8202: https://csrc.nist.gov/pubs/ir/8202/final
- Fabric endorsement policies: https://hyperledger-fabric.readthedocs.io/en/latest/endorsement-policies.html
- Fabric private data: https://hyperledger-fabric.readthedocs.io/en/latest/private-data/private-data.html
- RFC 9162 Merkle inclusion/consistency proofs: https://datatracker.ietf.org/doc/html/rfc9162
- RFC 8785 JSON Canonicalization Scheme: https://datatracker.ietf.org/doc/html/rfc8785
