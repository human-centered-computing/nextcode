import importlib.util
import subprocess
import tempfile
import unittest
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
