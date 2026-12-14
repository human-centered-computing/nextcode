#!/usr/bin/env python3
"""Keep local Git available first; publish explicit feature branches without force or auto-merge."""
import argparse
import json
import os
import re
import shlex
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# This legacy CLI operates on the canonical NextCode source checkout only.
# Custom institution workspaces use the separately scoped collaboration contract.
NEXTCODE_URLS = frozenset({
    'https://github.com/human-centered-computing/nextcode',
    'https://github.com/human-centered-computing/nextcode.git',
    'git@github.com:human-centered-computing/nextcode.git',
    'ssh://git@github.com/human-centered-computing/nextcode.git',
})
REVISION = re.compile(r'[0-9a-f]{40}', re.ASCII)


def classify(repo, left, right):
    def ancestor(a, b):
        result = subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor', a, b], capture_output=True)
        if result.returncode not in (0, 1):
            raise ValueError('Cannot compare histories')
        return result.returncode == 0
    if ancestor(left, right):
        return 'equal' if ancestor(right, left) else 'github-ahead'
    return 'local-ahead' if ancestor(right, left) else 'diverged'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['save-local', 'compare', 'publish'])
    parser.add_argument('--branch', required=True)
    parser.add_argument('--reviewed-revision', help='Exact local commit the operator approved for a GitHub code branch')
    args = parser.parse_args()
    if not re.fullmatch(r'(?:nd|feat|fix)/[A-Za-z0-9][A-Za-z0-9._/-]{1,110}', args.branch) or '..' in args.branch or '@{' in args.branch:
        parser.error('Use an explicit nd/, feat/ or fix/ feature branch; main cannot be published here')
    if args.command == 'publish' and (not args.reviewed_revision or not REVISION.fullmatch(args.reviewed_revision)):
        parser.error('GitHub publication requires the exact reviewed local commit with --reviewed-revision')
    key = ROOT / '.runtime/local_git_ed25519'
    env = os.environ.copy()
    env['GIT_SSH_COMMAND'] = ('ssh -i ' + shlex.quote(str(key)) + ' -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes -o ' + shlex.quote('UserKnownHostsFile="' + str(ROOT / '.runtime/known_hosts') + '"'))
    def git(*argv, local=False, required=True):
        result = subprocess.run(['git', '-C', str(ROOT), *argv], env=env if local else os.environ.copy(), capture_output=True, text=True, timeout=45)
        if required and result.returncode:
            raise SystemExit('Git operation failed; local commits retained. No force or merge was attempted.')
        return result
    feature_ref = f'refs/heads/{args.branch}'

    def verify_origin():
        fetch = git('remote', 'get-url', '--all', 'origin').stdout.splitlines()
        push = git('remote', 'get-url', '--push', '--all', 'origin').stdout.splitlines()
        if len(fetch) != 1 or len(push) != 1 or fetch[0] not in NEXTCODE_URLS or push[0] not in NEXTCODE_URLS:
            raise SystemExit('GitHub origin is not the canonical NextCode repository. No GitHub action attempted.')
        return fetch[0], push[0]

    verified_urls = None
    source = feature_ref
    if args.command == 'publish':
        actual = git('rev-parse', '--verify', f'{feature_ref}^{{commit}}').stdout.strip()
        if actual != args.reviewed_revision:
            raise SystemExit('Local branch changed; review the current commit before publishing.')
        verified_urls = verify_origin()
        source = args.reviewed_revision
    # Keep the local copy first. In publish mode both copies use the exact reviewed commit.
    git('push', 'local', f'{source}:{feature_ref}', local=True)
    if args.command == 'save-local':
        print(json.dumps({'status': 'saved-local', 'branch': args.branch}))
        return
    verified_urls = verified_urls or verify_origin()
    github_fetch, github_push = verified_urls
    remote_ref = f'refs/remotes/origin/{args.branch}'
    listing = git('ls-remote', '--exit-code', github_fetch, feature_ref, required=False)
    if listing.returncode == 2:
        status = 'new-branch'
    elif listing.returncode:
        print(json.dumps({'status': 'github-unavailable', 'localSaved': True}))
        raise SystemExit(2)
    else:
        if git('fetch', github_fetch, f'{feature_ref}:{remote_ref}', required=False).returncode:
            raise SystemExit('GitHub fetch failed; local copy retained.')
        status = classify(ROOT, source, remote_ref)
    if args.command == 'publish' and status in ('new-branch', 'local-ahead', 'equal'):
        if verify_origin() != verified_urls:
            raise SystemExit('GitHub destination changed; verify the current repository before publishing.')
        git('push', github_push, f'{source}:{feature_ref}')
        status = 'published'
    print(json.dumps({'status': status, 'localSaved': True, 'branch': args.branch}))
    if status in ('diverged', 'github-ahead'):
        raise SystemExit(3)


if __name__ == '__main__':
    main()
