# Local pilot validation — 2026-12-02

This is implementation evidence, not independent approval or a production readiness claim.
AI assistance: Codex prepared the source-center tools, routing changes, migration and this report.

- Forgejo 17.0.2 rootless image pinned to digest `sha256:39362ab93a94c0c9b8b330d2a877ddbb3f02fa8c0cba1b8d686d437b39f36a04`.
- Docker Compose validation and container health passed; local ports are 8220 (HTTP), 2224 (SSH).
- Private local organization/repository created; registration disabled; host SSH key verified through Docker.
- Real feature branch pushed to local Forgejo. With GitHub SSH deliberately blocked by a process-scoped
  failing proxy, comparison reported `github-unavailable` and `localSaved=true`.
- Service restart/container recreation followed by a fresh SSH clone returned the exact source-center
  commit `1df02c818685e39012004f9cdecca4366955ae44`; NextLife source and NextDeveloper bridge bytes checked.
  This tests persistence and clone recovery, not a separate-disk backup/restore.
- Explicit synchronization of `feat/application-code-center` subsequently succeeded to GitHub without force.
- Host bridge performed a real local HEAD read and synthetic local-only publication on
  `nd/nextcode-offline-smoke`; output reported `LOCAL_NEXTCODE`, GitHub sync pending and security scan passed.
  This transport test used the initial local main baseline, not a generated production application.
- Exact-commit repository guard on source-center commit `1df02c818685e39012004f9cdecca4366955ae44` passed
  with zero configured-pattern findings. This is not a full vulnerability or license audit.
- NextCode tools: 3 tests passed (path/symlink rejection, snapshot isolation/permissions/blocked-file atomicity,
  equal/ahead/diverged history classification).
- Original NextDeveloper working directory: Maven verify passed, 39 tests (14 core + 25 service),
  including 3 uncommitted Gemini gateway tests; Python 27 tests passed;
  JavaScript syntax and changed Python module compilation passed.
- Canonical `nextcode/NextDeveloper` folder: Maven verify independently passed, 36 tests
  (14 core + 22 service). The uncommitted gateway tests were correctly excluded from this snapshot.
- 14 committed application snapshots imported; see import-status.json and each application's source manifest.
  NextOpenSource's large vendor archive contains symbolic links and was left for separate review.
- Existing uncommitted Gemini work remains in the original directories, excluded from snapshot commits.

Not validated: production server access/TLS/DNS, NextID SSO, independent backup restore, offline package/AI
availability, every imported application's build from its new location, live factory reconfiguration,
complete offline specialist workflow or independent human release approval. The previously identified
synthetic factory baseline, approval/revision binding and Docker false-positive checks remain follow-up work.

## NextLife / NextID local integration update

- Local NextCode menu and quick-access entry verified through trusted HTTPS and the real Chrome UI.
- Existing muratdelen identity: 288 realm roles and 58 client roles across 6 clients reconciled;
  NEXTCODE_SUPERADMIN was then explicitly added for the trusted NextCode administrator mapping.
- Clicking NextCode reused NextID SSO, created the matching muratdelen Forgejo account and opened
  the administrator dashboard without entering or resetting a password. MFA remained unchanged.
- NextCode stays on loopback host ports; ingress uses the existing institution Docker network.
- NextDeveloper in the canonical NextCode folder passed Maven verify after the Core source-policy update.
- NextCode tool tests: 3 passed; identity configuration script compiled; Compose overlay validation passed.
- Forgejo upstream v17.0.2 is registered in NextOpenSource/Core/NextCode-Core at exact commit
  eea4b0052f24f5ee986b46c00ebf30bdbbf654cb. Source build/security/production review remains pending.
- These observations supersede the earlier pending-local-SSO statement only; remote server deployment,
  independent backup restore and full offline specialist workflow remain unverified.
