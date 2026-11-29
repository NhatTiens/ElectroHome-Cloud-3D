import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('verify', root / 'scripts/verify_initialization.py')
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)


class VerificationTests(unittest.TestCase):
    def test_failed_prerequisite_blocks_without_execution(self):
        with tempfile.TemporaryDirectory() as tmp:
            v = verify.Verification(Path(tmp) / 'evidence')
            v.record('dependency','FAIL','test fixture')
            self.assertFalse(v.run('dependent',[sys.executable,'-c','raise SystemExit(0)'],requires=('dependency',)))
            self.assertEqual(v.results['dependent']['status'],'BLOCKED')
            self.assertFalse((v.evidence / 'dependent.txt').exists())

    def test_real_subprocess_exit_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            v = verify.Verification(Path(tmp) / 'evidence')
            self.assertTrue(v.run('ok',[sys.executable,'-c','print(123)']))
            self.assertFalse(v.run('bad',[sys.executable,'-c','raise SystemExit(7)']))
            self.assertIn('exit=7',(v.evidence / 'bad.txt').read_text())
            self.assertEqual(v.results['bad']['status'],'FAIL')

    def test_redact(self):
        value = verify.sanitize('https://user:example-fixture@host/path\nPOSTGRES_PASSWORD=fixture-only')
        self.assertNotIn('example-fixture',value)
        self.assertNotIn('fixture-only',value)


if __name__ == '__main__':
    unittest.main()
