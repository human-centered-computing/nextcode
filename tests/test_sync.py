import importlib.util
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import sys
from pathlib import Path

spec=importlib.util.spec_from_file_location('sync',Path(__file__).resolve().parents[1]/'tools/sync_git.py')
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

class SynchronizationTests(unittest.TestCase):
    def test_equal_ahead_and_divergence_never_lose_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo=Path(tmp)
            def git(*args):
                return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.DEVNULL).decode().strip()
            git('init');git('config','user.name','Test');git('config','user.email','test@example.invalid')
            (repo/'app').write_text('base');git('add','.');git('commit','-m','base');base=git('rev-parse','HEAD')
            git('checkout','-b','feat/local');(repo/'app').write_text('local');git('commit','-am','local')
            local=git('rev-parse','HEAD')
            self.assertEqual(s.classify(repo,local,local),'equal')
            self.assertEqual(s.classify(repo,local,base),'local-ahead')
            self.assertEqual(s.classify(repo,base,local),'github-ahead')
            git('checkout','-b','feat/github',base);(repo/'app').write_text('remote');git('commit','-am','remote')
            self.assertEqual(s.classify(repo,local,'HEAD'),'diverged')
            self.assertEqual(git('show',local+':app'),'local')
            self.assertEqual(git('show','HEAD:app'),'remote')

    def test_publish_uses_exact_reviewed_commit_and_canonical_push_url(self):
        review = 'a' * 40
        url = 'https://github.com/human-centered-computing/nextcode.git'
        commands = []
        def git(argv, **kwargs):
            command = argv[3:]
            commands.append(command)
            if command[:1] == ['rev-parse']:
                return subprocess.CompletedProcess(argv, 0, review+'\n', '')
            if command[:2] == ['remote','get-url']:
                return subprocess.CompletedProcess(argv, 0, url+'\n', '')
            return subprocess.CompletedProcess(argv, 2 if command[:1] == ['ls-remote'] else 0, '', '')
        with patch.object(sys, 'argv', ['sync_git.py','publish','--branch','feat/demo','--reviewed-revision',review]), \
                patch.object(s.subprocess,'run',side_effect=git):
            s.main()
        self.assertIn(['push','local',review+':refs/heads/feat/demo'],commands)
        self.assertIn(['push',url,review+':refs/heads/feat/demo'],commands)
        self.assertFalse(any('--force' in command for command in commands))

    def test_changed_revision_or_unapproved_effective_origin_blocks_before_push(self):
        review = 'a' * 40
        for actual, origin in [('b'*40,'https://github.com/human-centered-computing/nextcode.git'),
                (review,'https://github.com/unapproved/nextcode.git')]:
            commands=[]
            def git(argv, **kwargs):
                command=argv[3:]
                commands.append(command)
                if command[0]=='rev-parse':
                    return subprocess.CompletedProcess(argv,0,actual+'\n','')
                return subprocess.CompletedProcess(argv,0,origin+'\n','')
            with self.subTest(actual=actual,origin=origin), patch.object(sys,'argv',
                    ['sync_git.py','publish','--branch','feat/demo','--reviewed-revision',review]), \
                    patch.object(s.subprocess,'run',side_effect=git), self.assertRaises(SystemExit):
                s.main()
            self.assertFalse(any(command[0]=='push' for command in commands))

    def test_local_save_never_queries_origin_or_needs_a_reviewed_sha(self):
        commands=[]
        def git(argv, **kwargs):
            commands.append(argv[3:])
            return subprocess.CompletedProcess(argv,0,'','')
        with patch.object(sys,'argv',['sync_git.py','save-local','--branch','feat/demo']), \
                patch.object(s.subprocess,'run',side_effect=git):
            s.main()
        self.assertEqual(commands,[['push','local','refs/heads/feat/demo:refs/heads/feat/demo']])
