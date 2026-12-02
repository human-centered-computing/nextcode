import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('workspace', Path(__file__).resolve().parents[1] / 'tools/nextcode.py')
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)

class WorkspaceTests(unittest.TestCase):
    def test_rejects_traversal_reserved_names_and_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ('../NextApp', '/NextApp', 'docs', 'a/b', '.git'):
                with self.assertRaises(ValueError):
                    w.application_path(root, name)
            (root / 'NextApp').symlink_to('/tmp')
            with self.assertRaises(ValueError):
                w.application_path(root, 'NextApp')

    def test_snapshot_preserves_modes_and_dirty_source_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / 'source'
            source.mkdir()
            def git(*args):
                subprocess.run(['git', '-C', str(source), *args], check=True, capture_output=True)
            git('init')
            git('remote', 'add', 'origin', 'git@github.com:human-centered-computing/example.git')
            (source / 'app.py').write_text('print("committed")\n')
            (source / 'app.py').chmod(0o755)
            git('add', '.')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'baseline')
            (source / 'app.py').write_text('uncommitted work')
            w.import_application(root, 'NextExample', source)
            self.assertIn('committed', (root / 'NextExample/app.py').read_text())
            self.assertEqual((source / 'app.py').read_text(), 'uncommitted work')
            self.assertTrue((root / 'NextExample/app.py').stat().st_mode & 0o111)
            with self.assertRaises(ValueError):
                w.import_application(root, 'NextExample', source)
            (source / '.env').write_text('synthetic-test-value')
            git('add', '.env')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'restricted file')
            with self.assertRaises(ValueError):
                w.import_application(root, 'NextBlocked', source)
            self.assertFalse((root / 'NextBlocked').exists())
