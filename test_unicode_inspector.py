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
