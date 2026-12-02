# Synthetic Pilot & Acceptance

> **Current pilot:** [Four-validator CometBFT lab](../deploy/testnet/README.md) and [NLEDGER-R01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md) supersede Fabric-specific test cases below, retained as historical design. Three of four votes finalize blocks; two online nodes cannot finalize. Product-specific authorization, receipt proofs and durable pending queue remain future work. No execution result claimed.

**Status:** Proposed test plan; no tests or network have run. No real data, institution connection, node appointment, key issuance or production deployment authorized by this repository foundation.

## Pilot Sequence

1. NextRoadmap records source types, data classification, independent owners, threat model, safeguards, alternative no-chain baseline, costs and user benefit. NextArchitecture reviews the protocol and pins components; NextOpenSource verifies exact version, license and dependencies.
2. Test deterministic canonicalization, commitments and signatures using synthetic records and ephemeral test keys. Build a standalone evidence prototype only after authorized implementation scope. Compare local append-only signed log with a Fabric sandbox; no real accounts or traces.
3. If authorized, run a permissioned synthetic network under distinct test administrative domains; explicitly document endorsement and ordering assumptions. Compare latency, availability, operational overhead, recovery and independent verification.
4. NextSecurity tests independently; NextAudit verifies exact artifact and evidence revision; NextApproval records human decision; adoption/production requires a separate decision, review of retention and privacy, operational safeguards, rollback/recovery and authorized independent nodes.

## Required Cases

| Case | Expected outcome |
|---|---|
| Same revision and nonce | Repeatable commitment; valid proof accepted |
| Change one byte or metadata under signed envelope | Verification fails |
| Drop, reorder, truncate or fork history | Independent checkpoint reconciliation flags inconsistency; omission beyond evidence policy remains explicit |
| Replay same event or conflicting replay | Idempotent original receipt; conflict rejected |
| Failed commit, outage or retry | Pending/invalid distinct from valid; no duplicate or false success |
| Old revision corrected | Linked new revision and provenance preserved; prior evidence not rewritten |
| Unauthorized tenant, signing key or module | Rejected; no cross-tenant leakage |
| Key rotation/revocation | Verification checks time/policy; old historical proofs remain appropriately verifiable or explicitly uncertain |
| Sensitive content, low-entropy hash guessing, vote linkability | Rejected by classification contract; no raw personal information or voter linkage |
| Single administrator compromise, replica outage and restore | Explicit limitations; verify separately managed checkpoints, quorum assumptions, restoration and reconciliation |
| Lawful off-chain deletion | Data removed according to approved policy; retained minimal evidence does not recover private content; unverifiable status disclosed |

Measure false acceptance of tampered fixtures (target zero in defined suite, not a proof of universal security), false rejection, missing event detection, manual verification time, latency and resource cost. Predeclare baseline, sample, target and acceptance before the pilot; independently document errors, limitations and affected people. No deployment based solely on passing synthetic tests.

## Consortium Acceptance

Run the proposed [two-organization topology](NETWORK-TOPOLOGY.md) in an explicitly authorized synthetic environment only.

| Case | Required observation |
| --- | --- |
| One of four orderers stops | Remaining three can make progress in the healthy synthetic network; measure latency and verify ledger consistency |
| Both orderers of one organization stop | Ordering cannot reach quorum; no newly finalized receipt; pending state is visible and recoverable |
| One organization's only peer unavailable or endorsement absent | New evidence cannot receive both required endorsements; do not bypass the policy |
| Unauthorized or unilateral membership/configuration update | Rejected under the applicable initial dual-organization approval/policy rules |
| Approved third lab organization joins with a limited peer role | Authorized history replay/sync verified against checkpoints; access reviewed; no implicit endorsement or ordering authority |
| Revocation, healthy BFT reconfiguration and recovery | Authorized certificate/role changes, health checks, documented supported procedure, ledger convergence; no ledger rewrite |
| Independence and privacy | Explicitly label single-operator simulation; no actual institutional credentials or raw personal/source data; assess historic disclosure before any admission |

No pilot result is asserted in this plan.
