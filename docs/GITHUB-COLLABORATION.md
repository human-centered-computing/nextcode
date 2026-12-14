# NextCode collaboration: local or private GitHub

NextCode's local Git/Forgejo workspace remains usable without GitHub. The
optional GitHub collaboration helper validates a **read-only selection** for
handoff; it does not configure or contact GitHub. Run from NextCode:

```sh
python3 tools/github_collaboration.py local \
  --workspace NextExample --revision <full-local-commit-id>

python3 tools/github_collaboration.py github \
  --workspace NextExample --policy /private/instance-policy.json \
  --observation /private/reviewed-github-observation.json
```

The institution operator supplies an allowlist with exact, canonical lower-case
repository names and stable numeric GitHub repository IDs. The JSON format is:

```json
{
  "institution": "synthetic-a",
  "approvedRepositories": [
    {"repository": "human-centered-computing/synthetic-project", "repositoryId": 47}
  ]
}
```

An approved read-only inspector may supply the independent observation:

```json
{
  "institution": "synthetic-a",
  "repository": "human-centered-computing/synthetic-project",
  "repositoryId": 47,
  "revision": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "visibility": "private"
}
```

Review the exact proposal and rerun with
`--reviewed-fingerprint <reviewFingerprint>` to acknowledge it for a read-only
handoff. A changed project, institution, repository, or revision invalidates
that acknowledgement. This helper cannot authenticate the operator, verify
the claimed metadata provenance or freshness, or grant access. A consuming
service must verify the signed identity, institution and project permissions,
and re-observe the exact repository/revision through an approved read-only
adapter before using the selection. Never treat a cached tip, operator
acknowledgement, or repository allowlist alone as write approval.

No Git command, credential handling, repository write, sync, merge, or release is
added by this helper. Git work remains the existing reviewed workflow; the
NextDeveloper Git broker is not duplicated. Private is the only supported
GitHub visibility; public release is a separately governed workflow.

## Private analysis workspace

The canonical private analysis, versions, and reviews remain in
NextDeveloper's institution database. NextCode is the collaboration workspace.
A future role-checked integration may display those analyses privately and
allow a scoped draft workflow. It must not copy analysis into Git or Forgejo
by default, or sync it to GitHub. No cross-service analysis binding, storage,
or publication is implemented by this helper.

For an optional analysis export, the explicit decision belongs to
NextDeveloper, not NextCode. Only after independent authorization may
NextCode act as the GitHub-facing interface. A separately reviewed adapter
must accept only the exact reviewed analysis bytes and verify their digest
against the approved destination, private visibility, and inspected revision.
A GitHub collaboration acknowledgement from this tool is not an export
decision and cannot trigger any such transfer.
