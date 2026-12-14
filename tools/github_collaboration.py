#!/usr/bin/env python3
"""NextCode local or private GitHub collaboration selection, with no network or writes."""
import argparse
import hashlib
import json
from pathlib import Path
import re


IDENTIFIER = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,127}')
WORKSPACE = re.compile(r'[A-Za-z][A-Za-z0-9_-]{1,63}')
REPOSITORY = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?/[a-z0-9_][a-z0-9._-]{0,99}')
SHA1 = re.compile(r'[0-9a-f]{40}')
LOCAL_SHA = re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})')
FINGERPRINT = re.compile(r'[0-9a-f]{64}')
MAX_INPUT = 65536


def _matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value)


def _keys(data, expected):
    return isinstance(data, dict) and set(data) == set(expected)


def _revision(pattern, value):
    return _matches(pattern, value) and any(c != '0' for c in value)


def local_selection(workspace, revision):
    if not _matches(WORKSPACE, workspace) or not _revision(LOCAL_SHA, revision):
        raise ValueError('Local selection requires an application name and full commit ID')
    return {
        'schemaVersion': 1, 'provider': 'local', 'workspace': workspace, 'revision': revision,
        'state': 'local-selection', 'visibility': 'institution-private', 'networkRequired': False,
        'provenanceVerified': False, 'permissionsGranted': False, 'actionsExecuted': [],
    }


def _target(row):
    if not _keys(row, ('repository', 'repositoryId')) or not _matches(REPOSITORY, row['repository']):
        raise ValueError('Repository must use a canonical lower-case owner/repository name')
    if type(row['repositoryId']) is not int or not 0 < row['repositoryId'] <= 2**63 - 1:
        raise ValueError('Repository ID must be a positive GitHub numeric ID')
    return row['repository'], row['repositoryId']


def github_selection(workspace, policy, observation, reviewed_fingerprint=None):
    if not _matches(WORKSPACE, workspace):
        raise ValueError('Choose a valid application name')
    if not _keys(policy, ('institution', 'approvedRepositories')) or not _matches(IDENTIFIER, policy['institution']):
        raise ValueError('An explicit institution allowlist is required')
    rows = policy['approvedRepositories']
    if not isinstance(rows, list) or not 0 < len(rows) <= 100:
        raise ValueError('Allowlist must contain between one and 100 repositories')
    allowed = [_target(row) for row in rows]
    if len({name for name, _ in allowed}) != len(allowed) or len({rid for _, rid in allowed}) != len(allowed):
        raise ValueError('Allowlist contains ambiguous repository identities')
    if not _keys(observation, ('institution', 'repository', 'repositoryId', 'revision', 'visibility')):
        raise ValueError('An exact GitHub revision observation is required')
    target = {key: observation[key] for key in ('repository', 'repositoryId')}
    if observation['institution'] != policy['institution'] or _target(target) not in allowed:
        raise ValueError('Observation is outside the approved institution and repository')
    if observation['visibility'] != 'private':
        raise ValueError('Only private GitHub collaboration is supported')
    if not _revision(SHA1, observation['revision']):
        raise ValueError('GitHub selection requires the full observed commit SHA')

    plan = {'schemaVersion': 1, 'provider': 'github', 'workspace': workspace, **observation}
    fingerprint = hashlib.sha256(json.dumps(
        plan, ensure_ascii=True, sort_keys=True, separators=(',', ':')).encode('ascii')).hexdigest()
    if reviewed_fingerprint is not None and (
            not _matches(FINGERPRINT, reviewed_fingerprint) or reviewed_fingerprint != fingerprint):
        raise ValueError('Reviewed fingerprint does not match this exact collaboration proposal')
    return {
        **plan,
        'reviewFingerprint': fingerprint,
        'state': 'awaiting-operator-review' if reviewed_fingerprint is None else 'operator-acknowledged-read-only',
        'networkRequired': False,
        'provenanceVerified': False,
        'authenticatedApproval': False,
        'permissionsGranted': False,
        'actionsExecuted': [],
    }


def _unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError('JSON input contains a duplicate field')
        obj[key] = value
    return obj


def read_input(path):
    try:
        with path.open('rb') as handle:
            raw = handle.read(MAX_INPUT + 1)
        if len(raw) > MAX_INPUT:
            raise ValueError('Collaboration input is too large')
        return json.loads(raw, object_pairs_hook=_unique_object)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        raise ValueError('Cannot read collaboration JSON input') from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='provider', required=True)
    local = commands.add_parser('local', help='Select private local collaboration without GitHub')
    local.add_argument('--workspace', required=True)
    local.add_argument('--revision', required=True)
    github = commands.add_parser('github', help='Validate supplied private GitHub collaboration evidence')
    github.add_argument('--workspace', required=True)
    github.add_argument('--policy', required=True, type=Path)
    github.add_argument('--observation', required=True, type=Path)
    github.add_argument('--reviewed-fingerprint', help='Echo the exact proposed fingerprint after local review')
    cli = parser.parse_args()
    try:
        if cli.provider == 'local':
            result = local_selection(cli.workspace, cli.revision)
        else:
            result = github_selection(cli.workspace, read_input(cli.policy), read_input(cli.observation),
                                      cli.reviewed_fingerprint)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
