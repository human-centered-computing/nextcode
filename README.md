[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCode

![Two people compare local revision sketches with published notebooks.](assets/module-cover.jpg)

[Workflow and algorithm](docs/WORKFLOW.md)

> This private repository is initialized from the Framework specification. Implementation, release and operational readiness require separate review. The original Framework material and history are preserved.
>
> [Source specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextCode/README.md) · [Planning and analysis](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode)

> **Localization standard:** English is the canonical and fallback language; German, Turkish and Arabic are selectable translations. See [HCC policy](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design).

NextCode is the proposed provider-independent source-code and version-management component of NextLife. GitHub is the first operational backend; local infrastructure is a continuity and future integration option, not an optional publication-only destination.

## Repository and module dependencies

- **Independent product repository:** [NextCode](https://github.com/human-centered-computing/nextcode)
- [Framework repository catalog](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.md)

**Related modules and repositories (design references; not proof of runtime integration):**

- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextDeveloper/README.md)
- [NextID](https://github.com/human-centered-computing/nextid) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.md)
- [NextRole](https://github.com/human-centered-computing/nextrole) · [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.md)

## Scope

- Independent product repositories, Git history, branches, tags, pull requests, review evidence and release metadata.
- Initially use GitHub Repositories and Pull Requests under Human-Centered Computing. Retain project visibility and access controls; only approved releases become public.
- Define stable repository/revision IDs, adapter contracts and contribution events for NextDeveloper and NextContribution.
- Evaluate Forgejo or self-managed GitLab for authorized local operation; neither is selected as a mandatory backend. Keep GitHub integrated when NextCode's local services are ready.
- Securely mirror Git history and LFS; separately export issues, reviews, project metadata and attachments. Test recovery, independent CI and dependency caches, and reconcile divergent updates with explicit conflict resolution rather than blind overwrite.

## Delivery stages

1. GitHub-first workflows and provider-neutral contracts.
2. Local backup and restore pilot; offline build/test and controlled resynchronization.
3. Develop independent NextCode services and integrate GitHub and the validated local backend.

**Status:** Documentation and planning only; no NextCode service or local forge installation is claimed. See [factory architecture](https://github.com/human-centered-computing/nextlife-framework/blob/main/docs/software-factory-architecture.md).

## Implemented local pilot: application source center

NextCode now includes application-name source folders, validated committed-snapshot import tools and a Docker-based private Forgejo Git server. Local Git remains available without GitHub; explicit synchronization preserves divergent history. Existing repositories and original material are preserved. This changes the earlier independent-product-repository source layout. See [operations, commands and limitations](docs/OPERATIONS.md) and [import status](docs/import-status.json). Production deployment, NextID SSO and complete offline factory execution are not yet verified.

## NextLife access update

The local NextLife menu and NextID SSO are now connected. `muratdelen` administrator access was verified in the real browser, including the NextCode administration panel. This remains a local deployment. Third-party source is registered in [NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core); application adaptations stay in NextCode. See [operations](docs/OPERATIONS.md).

## Collaboration

[Local and private GitHub collaboration selections](docs/GITHUB-COLLABORATION.md)

## Deployment

[Deployment guide](docs/DEPLOYMENT.md)
