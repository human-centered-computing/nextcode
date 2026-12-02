# NextCode source center and local Git

Status: local Docker pilot, not a production server deployment or independently approved release.
This decision supersedes the earlier independent-product-repository layout: application source belongs
in `nextcode/<ApplicationName>/`, identically on a workstation, the private Forgejo server and GitHub.
The existing independent repositories and their histories remain intact for provenance and transition.

## Local service

`docker compose up -d --wait` starts pinned Forgejo in a non-root container, without the Docker socket.
HTTP is http://127.0.0.1:8220 and SSH is 127.0.0.1:2224. Registration is disabled and repositories are private.
`python3.10 tools/bootstrap_local.py` creates the private `human-centered-computing/nextcode` repository,
a local administrator and dedicated workstation SSH key. Credentials remain in ignored `.runtime/`
with restrictive permissions. The local admin is a pilot bootstrap identity, not NextID SSO.
The `local` Git remote points to Forgejo; `origin` remains GitHub.

After an explicit commit on a feature branch:

```sh
python3.10 tools/sync_git.py save-local --branch feat/my-application
python3.10 tools/sync_git.py compare --branch feat/my-application
python3.10 tools/sync_git.py publish --branch feat/my-application
```

All commands save the selected branch locally first. `save-local` never contacts GitHub.
Comparison reports equal, new branch, local ahead, GitHub ahead, diverged or GitHub unavailable.
Publication never force-pushes, merges or updates main. Resolve divergence with a reviewed merge;
a disconnected fetch is never evidence that a remote branch does not exist. Initial SSH trust is
established by bootstrap validation; subsequent operations require the known host key.
This covers Git commits/branches, not GitHub issues, review metadata, LFS payloads or package caches.
Offline source control does not imply an offline build or AI provider is available.

## Applications

`python3.10 tools/nextcode.py import NextExample --source ../nextexample --revision <commit>` imports
an exact committed snapshot after restricted-path, secret-pattern and archive validation. It never
copies untracked/dirty files or overwrites an existing application. Each `.nextcode-source.json`
records the source repository/revision and dirty-worktree status; `docs/import-status.json` records
this initial migration. Original history is retained at the source URL, not merged into this monorepo.
Review and commit any uncommitted Gemini work separately before migrating it. Source imports are
not a claim that all applications have been built, tested or integrated from the new directory.

Run application commands from their own folder. For an application-owned Compose file use:
`python3.10 tools/nextcode.py compose NextExample config` (or `up -d`). Institution deployment
configuration remains in NextConfig and must point build contexts at NextCode explicitly before
switching an existing service. Existing running NextLife services are not replaced by this pilot.

## NextDeveloper routing

The NextDeveloper change sends code publication to `human-centered-computing/nextcode` under one
validated application folder. For existing tasks the product repository basename determines the
application name; for tasks scoped to NextCode, use a stable application-name title. Explicit
`targetSubdir` is supported on the publication API and must be a single application name.
Specialist analysis/evidence remains in its existing specialist repository. Changing only publication
does not yet make the producer's synthetic baseline a real application checkout.

Configure the host bridge (not a provider container) with:

```sh
NEXTDEVELOPER_NEXTCODE_LOCAL_URL=ssh://git@127.0.0.1:2224/human-centered-computing/nextcode.git
NEXTDEVELOPER_NEXTCODE_SSH_KEY=/absolute/path/nextcode/.runtime/local_git_ed25519
NEXTDEVELOPER_NEXTCODE_KNOWN_HOSTS=/absolute/path/nextcode/.runtime/known_hosts
```

This selects local NextCode as the primary code backend even during a GitHub outage. Local push
results explicitly report `storageBackend=LOCAL_NEXTCODE` and `githubSyncPending=true`; they are
not GitHub publication evidence. Synchronization back to GitHub remains explicit. Other specialist
repositories are still GitHub-backed and can block their own stages during an outage.
The bridge must be restarted with these settings; adding files alone does not reconfigure a live process.

## Server deployment and persistence

Use the same Compose file on the institution server, with reviewed environment overrides for the
public HTTPS root URL, domain, SSH hostname/port and private bind address. Place behind the institution
TLS reverse proxy and firewall; do not expose the bootstrap HTTP service directly to the internet.
Server access, DNS, NextID client registration and a production backup destination are not configured
by the local pilot. NextID SSO and fine-grained project mapping remain deployment work.

`forgejo-data` and `forgejo-config` are named volumes and survive container recreation. They contain
repositories, SQLite, configuration and secret material: never commit/export them into GitHub.
Do not use `docker compose down -v`. Back up both volumes consistently while the NextCode service
is stopped, encrypt the backup outside this checkout, and test restoration into separate volumes
before a production rollout. Same-disk Docker storage is not an independent disaster-recovery backup.

References: [Forgejo Docker installation](https://forgejo.org/docs/latest/admin/installation/docker/).

## Approved NextLife / NextID integration (local)

Use `compose.nextlife.yaml` together with `compose.yaml`, setting `NEXTCODE_NEXTID_CA_FILE` to the
trusted institution NextID certificate. Both published ports remain loopback-only. The institution
Docker ingress network supplies `hcc-nextcode` to the existing local TLS gateway; certificate validation
remains enabled. The public root URL is `https://nextlife.harran.edu.tr/nextcode/` in this local domain setup.

Run `python3.10 tools/configure_nextid.py --config-root ../nextconfig` only as an authorized institution
operator. This creates/updates the confidential `nextcode-web` client and maps signed realm roles to
`nextcode_roles`. Only `muratdelen` receives `NEXTCODE_SUPERADMIN` from this tool; no other user is promoted.
The Forgejo NextID source maps that role to site administrator and the organization's Owners team.
Existing passwords, MFA and user profiles are not reset. First-login account creation is enabled for
NextID-authenticated users; they gain no private organization/repository membership without an assigned
trusted role/team mapping. Email-based automatic account linking is disabled.

The menu uses the healthy module registry. `/nextcode` starts NextID SSO and returns to Forgejo; no
NextID access tokens or SSH private keys are embedded in menu links. Existing local bootstrap identity
remains available for institution-controlled recovery; its credentials stay in ignored `.runtime/`.
Verified in Chrome: NextLife displayed NextCode, Murat DELEN / Super Administrator; clicking NextCode
opened the signed-in `muratdelen` dashboard without password entry and the administrator panel loaded.
This is a local deployment using institution domains, not evidence of a remote server deployment.

## Open-source source of truth

Reusable third-party source belongs in
[NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core),
not inside NextCode application snapshots. NextCode/Forgejo's pinned upstream is registered at
`Core/NextCode-Core/source`; application-specific integration code remains here. Existing Keycloak and
CometBFT registrations are retained. Review provenance, original license/notices, exact commit and
security/build evidence before reuse. Presence in Core alone is not approval or evidence of safety.
