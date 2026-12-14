# NextCode · Local work and GitHub publication

[English](WORKFLOW.md) · [Türkçe](WORKFLOW.tr.md) · [Module page](../README.md)

The local Git/Forgejo pilot can store committed feature work before it goes to GitHub. Publication and review have separate states. A local save, a GitHub push, a merged pull request, and a release are different events.

![Workflow stages and stop condition](../assets/workflow.en.svg)

## Algorithm

1. **Commit in an application branch.** Select the application and feature branch. Review the worktree and commit only the intended files.
2. **Save in local NextCode.** Save the selected branch to the authorized local remote. Store the exact local commit. Local save does not contact GitHub.
3. **Compare with GitHub.** Fetch the authorized remote. Compare commit ancestry; report equal, new, local ahead, GitHub ahead, divergent, or unavailable.
4. **Publish a proposed change.** Only an explicitly selected feature branch may be published. Prepare a pull request with evidence; do not force-push or directly change the default branch.
5. **Review and record the outcome.** An authorized actor decides whether to merge. Record separately the reviewed commit, pull request, merge, and release status.

## Stop conditions

Divergent histories require explicit reconciliation and a new comparison. A failed fetch is `GitHub unavailable`, not evidence that the branch does not exist. Do not push if credentials, intent, source revision, or scope cannot be verified.

## Acceptance criteria (proposed checks)

- Save a synthetic feature branch with GitHub unreachable; the local ref changes and publication does not occur.
- Compare an intentionally divergent pair of branches; no force push or automatic merge occurs.
- Publish an eligible feature branch and verify the remote SHA before calling it published; a pull request or release must not be implied.

This documentation change does not claim a runtime check or a deployment.

## Sources and scope

- Reviewed `main` commit: `f2656585584705ba7c997786e2cd3499cc513353`.
- [Operations](OPERATIONS.md)
- [Deployment](DEPLOYMENT.md)
- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper)

### Exact revision for the canonical NextCode source workspace

The existing `tools/sync_git.py publish` command is narrowly for code feature branches
on the canonical NextCode source repository, not analysis export or arbitrary institution
repositories. It requires the explicitly reviewed 40-character local commit via
`--reviewed-revision`, verifies both effective remote URLs, and pushes the exact commit
without force. A different origin, changed local revision, unavailable remote or
divergent history does not grant permission to continue. Saving locally still needs
neither a GitHub account nor an origin.
