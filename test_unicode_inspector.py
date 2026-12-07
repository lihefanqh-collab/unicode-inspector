import unittest
from unicode_inspector import inspect

class Tests(unittest.TestCase):
    def test_controls(self):
        r = inspect('a\u200b\u202e')
        self.assertIn('control/format', r['characters'][1]['flags'])
        self.assertIn('bidirectional control', r['characters'][2]['flags'])
    def test_compatibility(self):
        r = inspect('６⑦')
        self.assertEqual(r['normalization']['NFKC'], '67')
        self.assertIn('compatibility variant', r['characters'][0]['flags'])
    def test_combining(self):
        self.assertEqual(inspect('e\u0301')['normalization']['NFC'], 'é')
    def test_empty(self):
        self.assertEqual(inspect('')['characters'], [])

    def test_cli_flagged(self):
        import subprocess, sys, json
        result = subprocess.run([sys.executable, '-m', 'unicode_inspector', 'a６', '--only-flagged', '--json'], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        self.assertEqual(data['length'], 2)
        self.assertEqual(data['reported_characters'], 1)
        self.assertEqual(data['characters'][0]['codepoint'], 'U+FF16')

    def test_file_preserves_newlines(self):
        import tempfile, subprocess, sys, json
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'sample.txt'
            p.write_bytes(b'a\r\nb')
            result = subprocess.run([sys.executable, '-m', 'unicode_inspector', '--file', str(p), '--json'], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)['length'], 4)

    def test_cli_version(self):
        import subprocess, sys
        result = subprocess.run([sys.executable, '-m', 'unicode_inspector', '--version'], capture_output=True, text=True, check=True)
        self.assertIn('0.2.0', result.stdout)
