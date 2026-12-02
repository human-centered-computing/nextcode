# Network Topology & Consortium Governance

> **Superseded pilot topology (historical reference):** The Fabric/HCC topology below is preserved as design history. For the current CometBFT four-validator pilot, see [testnet](../deploy/testnet/README.md) and [approved roadmap](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md). Harran, Hacettepe, Şanlıurfa Metropolitan Municipality and Almanya Üniversitesi are candidate slots only. Three equal-weight votes are required. No institution has committed.

[Turkish](NETWORK-TOPOLOGY.tr.md)

**Status:** Founder-selected initial logical membership; proposed synthetic pilot design, not an operating consortium. Harran University and Human-Centered Computing (HCC) are the two intended organizations. Their participation, administrators, infrastructure, certificates, data sharing and operation require separate institutional authorization. No third organization is assigned initially.

## Initial Consortium

| Organization | Application MSP | Ordering MSP | Initial peers | Initial orderers |
| --- | --- | --- | ---: | ---: |
| Harran University | HarranMSP | HarranOrdererMSP | 1 | 2 |
| Human-Centered Computing (HCC) | HCCMSP | HCCOrdererMSP | 1 | 2 |
| Total | | | 2 | 4 |

All identifiers and counts are design placeholders. Choose a reviewed, pinned Hyperledger Fabric 3.x release supporting SmartBFT; compare the simpler signed transparency log baseline before production. Each organization is an independent administrative and credential trust domain: its own MSP, certificate authority/trust roots, TLS identities, authorized operators, key custody, backups and independently retained checkpoints. Separate application and ordering identities. A synthetic lab controlled by one operator demonstrates behavior, not independent institutional trust. Start with one peer per organization in the lab; evaluate two peers per organization for production availability.

```mermaid
flowchart TB
    S[NextCollect / Other authorized NextLife modules] --> G[NextLedger evidence API]
    G <-->|Endorsement| H[Harran peer]
    G <-->|Endorsement| C[HCC peer]
    G -->|Endorsed transaction| O[SmartBFT ordering: 4 consenters]
    subgraph HU[Harran University]
      H
      H1[Orderer 1]
      H2[Orderer 2]
    end
    subgraph HC[Human-Centered Computing]
      C
      C1[Orderer 3]
      C2[Orderer 4]
    end
    H1 --- O
    H2 --- O
    C1 --- O
    C2 --- O
    O --> R[Commit validation / receipts]
    R --> V[NextAudit independent verification]
    F[Future institution: approved membership] -.-> G
```

## Consensus, Endorsement & Fault Model

- Ordering: four SmartBFT consenters (two per organization), f = 1 and quorum = 3. The 3f + 1 model tolerates one faulty orderer under the protocol assumptions, not two faulty orderers or the compromise/outage of an entire organization. Both organizations losing connectivity to each other, or either losing both orderers, can stop progress. Do not weaken quorum or bypass validation to restore availability.
- Initial application endorsement: `AND('HarranMSP.peer','HCCMSP.peer')`. Both organizations must endorse authorized evidence changes; endorsement is technical validation, not human approval, ordering consensus or proof of source truth. A peer outage can block writes; separate redundant peers are a later availability improvement.
- Only a successfully validated committed transaction produces a final receipt. Pending or failed submissions remain distinguishable, with bounded retries and idempotent event IDs. No fabricated, prematurely final, or overwritten receipts.
- One independent institution cannot be treated as several independent Byzantine fault domains merely by running additional processes. A complete institutional failure is an explicit initial limitation. Periodic independently verified checkpoints, backup and recovery tests remain necessary.

## Evidence & Channel Isolation

Start with one synthetic shared evidence channel (logical name `nextledger-evidence`). Authorized source modules keep full records, nonce values and mappings off-chain. Submit only approved randomized commitments, signatures, version and opaque references; corrections append linked revisions. Channel peers replicate accessible history: admission is also a data-disclosure decision. If access histories or commitments must be segregated, use reviewed separate channels or purpose-limited privacy measures. No personal data, raw collected records, identifiable ballots, credentials, secrets, or real institutional data in the pilot.

## Membership & Expansion

Use versioned, organization-neutral membership management rather than hard-coded two-member application logic. Initial membership changes require a documented human decision and both initial organizations' authorized application-channel administrators' approvals under the applicable current configuration policy; changes to ordering membership also require the applicable orderer configuration policy and administrator signatures. An API or NextRole assignment does not grant Fabric administration.

1. Review the applicant's institutional authorization, trust roots, data access purpose, data disclosure implications, operating responsibilities, threat/failure domain and incident response.
2. Agree on the role: authorized submitting client, peer/member with channel access, endorsement participant, or separately approved ordering operator. These are distinct privileges; no automatic blockchain-wide access.
3. Review and authorize a versioned configuration update, MSP and certificates. Use separate authorized identities; verify enrollment and revocation.
4. Add an approved peer, synchronize its authorized channel, verify historical commitments and checkpoints, and confirm policy/chaincode compatibility. Test its intended role and failure isolation. Record approvals and configuration evidence.
5. Review and explicitly approve role-appropriate endorsement and lifecycle policies. For ordering changes, check all existing consenters are healthy, follow the supported BFT reconfiguration procedure, synchronize a candidate orderer, and apply only a reviewed change under the current policy. Verify quorum, health and ledger convergence after changes; prepare a supported recovery procedure, never rewrite ledger history.
6. Record membership, active role, effective config version, independent operators, revocation/exit plans and resulting trust boundaries. Maintain a tested registry and audit trail; do not silently make a new member a validator or weaken policy.

## Target Growth

| Stage | Independent organizations | Voting orderer distribution | Fault assumption |
| --- | ---: | --- | --- |
| Initial lab | 2 logical | 2 + 2 (four) | One faulty orderer; no whole-organization tolerance |
| Additional member | 3 or more | Maintain reviewed healthy ordering set until a justified change | No automatic claim of institutional fault tolerance |
| Independent ordering target | 4 | 1 + 1 + 1 + 1 (four) | One independent orderer/organization failure under assumptions |
| Larger network example | At least 7 independent ordering domains | Seven orderers; no more than two controlled by any single fault domain for a two-fault assumption | f = 2, quorum = 5; validate correlated risks |

The target is not a fixed maximum and does not require every organization to operate an orderer. Change membership and policies through supported procedures with current approvals, never an arbitrary in-place reassignment. Review governance thresholds, conflicts of interest, independent control, operational costs and privacy before each expansion. Do not equate transaction count or consensus with correctness, fairness or human benefit.

## Module Responsibilities

| Module | Responsibility |
| --- | --- |
| NextCollect and authorized source modules | Retain source records and submit eligible, authorized evidence events |
| NextLedger | Commitments, append-only revision links, validated receipts and verification interface |
| NextConfig | Private institution-specific endpoints, trust configuration and external secret/key references; no actual secrets in Git |
| NextApproval | Document human authorization for institutional membership, roles and governance changes |
| NextID / NextRole | Application identities and privileges; no implicit Fabric administrator rights |
| NextAudit / NextSecurity | Independent verification, control tests, fault and recovery review |
| NextMonitor / NextLog | Health/lag/quorum alerts and restricted operational evidence, without sensitive payloads |

## Acceptance & References

Use only synthetic data and ephemeral keys in a build authorized separately. Follow [Synthetic Pilot & Acceptance](SYNTHETIC-PILOT.md). Before any connection to a real institution, require approved authority, data-protection review, independent custody, supported version/configuration, tests and signed operational governance.

Primary references: [Fabric BFT configuration](https://hyperledger-fabric.readthedocs.io/en/latest/bft_configuration.html), [Ordering service](https://hyperledger-fabric.readthedocs.io/en/latest/orderer/ordering_service.html), [Adding an organization](https://hyperledger-fabric.readthedocs.io/en/latest/channel_update_tutorial.html), [Channel configuration updates](https://hyperledger-fabric.readthedocs.io/en/latest/config_update.html), [Endorsement policies](https://hyperledger-fabric.readthedocs.io/en/latest/endorsement-policies.html), [Membership](https://hyperledger-fabric.readthedocs.io/en/latest/membership/membership.html).
