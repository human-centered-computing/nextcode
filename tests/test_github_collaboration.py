from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

from tools import github_collaboration as bridge


class GitHubCollaborationTests(unittest.TestCase):
    def setUp(self):
        self.workspace = 'NextExample'
        self.repository = 'human-centered-computing/synthetic-project'
        self.revision = 'a' * 40
        self.policy = {'institution': 'synthetic-a', 'approvedRepositories': [
            {'repository': self.repository, 'repositoryId': 47},
        ]}
        self.observation = {'institution': 'synthetic-a', 'repository': self.repository,
                            'repositoryId': 47, 'revision': self.revision, 'visibility': 'private'}

    def test_local_mode_is_independent_and_does_not_assert_provenance(self):
        selection = bridge.local_selection(self.workspace, 'b' * 64)
        self.assertEqual(selection['provider'], 'local')
        self.assertFalse(selection['networkRequired'])
        self.assertFalse(selection['provenanceVerified'])
        self.assertEqual(selection['actionsExecuted'], [])
        for revision in ('main', 'a' * 39, '0' * 40):
            with self.assertRaises(ValueError):
                bridge.local_selection(self.workspace, revision)

    def test_explicit_review_matches_exact_proposal_without_authority(self):
        result = bridge.github_selection(self.workspace, self.policy, self.observation)
        fingerprint = result['reviewFingerprint']
        self.assertEqual(result['state'], 'awaiting-operator-review')
        acknowledged = bridge.github_selection(self.workspace, self.policy, self.observation, fingerprint)
        self.assertEqual(acknowledged['state'], 'operator-acknowledged-read-only')
        for flag in ('networkRequired', 'provenanceVerified', 'authenticatedApproval', 'permissionsGranted'):
            self.assertFalse(acknowledged[flag])
        self.assertEqual(acknowledged['actionsExecuted'], [])

    def test_changed_commit_or_workspace_invalidates_prior_review(self):
        fingerprint = bridge.github_selection(self.workspace, self.policy, self.observation)['reviewFingerprint']
        with self.assertRaises(ValueError):
            bridge.github_selection(self.workspace, self.policy, {**self.observation, 'revision': 'b' * 40}, fingerprint)
        with self.assertRaises(ValueError):
            bridge.github_selection('NextOther', self.policy, self.observation, fingerprint)

    def test_allowlist_checks_tenant_exact_repo_numeric_identity_visibility_and_revision(self):
        for change in (
            {'institution': 'synthetic-b'}, {'repository': 'other/synthetic-project'}, {'repositoryId': 48},
            {'repositoryId': True}, {'visibility': 'public'}, {'visibility': 'internal'}, {'revision': 'main'},
            {'revision': '0' * 40}, {'extra': 'unreviewed-metadata'},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                bridge.github_selection(self.workspace, self.policy, {**self.observation, **change})
        for policy in ({}, {**self.policy, 'approvedRepositories': []}, {
            **self.policy, 'approvedRepositories': self.policy['approvedRepositories'] * 2,
        }):
            with self.subTest(policy=policy), self.assertRaises(ValueError):
                bridge.github_selection(self.workspace, policy, self.observation)

    def test_oversize_and_duplicate_json_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'input.json'
            path.write_text('{"institution":"first","institution":"second"}')
            with self.assertRaises(ValueError):
                bridge.read_input(path)
            path.write_bytes(b' ' * (bridge.MAX_INPUT + 1))
            with self.assertRaises(ValueError):
                bridge.read_input(path)

    def test_cli_emits_only_descriptor_with_no_file_modification(self):
        script = Path(bridge.__file__)
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp) / 'policy.json', Path(tmp) / 'observation.json']
            payloads = [json.dumps(obj) for obj in (self.policy, self.observation)]
            for p, raw in zip(paths, payloads):
                p.write_text(raw)
            output = subprocess.check_output([
                sys.executable, str(script), 'github', '--workspace', self.workspace,
                '--policy', str(paths[0]), '--observation', str(paths[1]),
            ], text=True, cwd=tmp)
            self.assertEqual(json.loads(output)['revision'], self.revision)
            self.assertEqual([p.read_text() for p in paths], payloads)
            self.assertEqual({p.name for p in Path(tmp).iterdir()}, {'policy.json', 'observation.json'})
