import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('payload_provenance', ROOT / 'scripts' / 'payload-provenance.py')
provenance = importlib.util.module_from_spec(spec)
spec.loader.exec_module(provenance)


class PayloadProvenanceTests(unittest.TestCase):
    def test_notice_matches_versions(self):
        self.assertEqual(provenance.main(['--check']), 0)

    def test_repository_is_read_from_the_upstream_download_url(self):
        self.assertEqual(provenance.repository({'url': 'https://github.com/a/b/releases/download/v1/x.elf'}), 'a/b')
        self.assertEqual(provenance.repository({'url': 'https://github.com/a/b/releases/download/v1/x.elf',
                                                'upstream_url': 'https://github.com/c/d/releases/download/1/y.elf'}), 'c/d')
        self.assertIsNone(provenance.repository({'file': 'local.elf'}))


if __name__ == '__main__':
    unittest.main()
