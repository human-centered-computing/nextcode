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
    args = parser.parse_args()
    if not re.fullmatch(r'(?:nd|feat|fix)/[A-Za-z0-9][A-Za-z0-9._/-]{1,110}', args.branch) or '..' in args.branch or '@{' in args.branch:
        parser.error('Use an explicit nd/, feat/ or fix/ feature branch; main cannot be published here')
    key = ROOT / '.runtime/local_git_ed25519'
    env = os.environ.copy()
    env['GIT_SSH_COMMAND'] = ('ssh -i ' + shlex.quote(str(key)) + ' -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes -o ' + shlex.quote('UserKnownHostsFile="' + str(ROOT / '.runtime/known_hosts') + '"'))
    def git(*argv, local=False, required=True):
        result = subprocess.run(['git', '-C', str(ROOT), *argv], env=env if local else os.environ.copy(), capture_output=True, text=True, timeout=45)
        if required and result.returncode:
            raise SystemExit('Git operation failed; local commits retained. No force or merge was attempted.')
        return result
    # Always preserve the explicit local branch before contacting GitHub.
    git('push', 'local', f'refs/heads/{args.branch}:refs/heads/{args.branch}', local=True)
    if args.command == 'save-local':
        print(json.dumps({'status': 'saved-local', 'branch': args.branch}))
        return
    remote_ref = f'refs/remotes/origin/{args.branch}'
    listing = git('ls-remote', '--exit-code', 'origin', f'refs/heads/{args.branch}', required=False)
    if listing.returncode == 2:
        status = 'new-branch'
    elif listing.returncode:
        print(json.dumps({'status': 'github-unavailable', 'localSaved': True}))
        raise SystemExit(2)
    else:
        if git('fetch', 'origin', f'refs/heads/{args.branch}:{remote_ref}', required=False).returncode:
            raise SystemExit('GitHub fetch failed; local copy retained.')
        status = classify(ROOT, f'refs/heads/{args.branch}', remote_ref)
    if args.command == 'publish' and status in ('new-branch', 'local-ahead', 'equal'):
        git('push', 'origin', f'refs/heads/{args.branch}:refs/heads/{args.branch}')
        status = 'published'
    print(json.dumps({'status': status, 'localSaved': True, 'branch': args.branch}))
    if status in ('diverged', 'github-ahead'):
        raise SystemExit(3)


if __name__ == '__main__':
    main()
