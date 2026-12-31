import os
import re
import unittest

CUCKOOML_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "modules", "processing", "cuckooml.py")
)

NAIVE_CONCAT_PATTERNS = [
    r'CUCKOO_ROOT\s*\+\s*"/"',
    r'directory\s*\+\s*"/"',
    r'os\.path\.dirname\([^)]+\)\s*\+\s*"/"',
    r'save_location\s*\+=\s*"/"',
]


class TestCuckooMLPathJoining(unittest.TestCase):
    def setUp(self):
        with open(CUCKOOML_PATH, encoding="utf-8") as fh:
            self.source = fh.read()

    def test_no_naive_slash_concatenation(self):
        matches = []
        for pattern in NAIVE_CONCAT_PATTERNS:
            for m in re.finditer(pattern, self.source):
                matches.append(m.group(0))
        self.assertEqual(matches, [], f"Found naive path concatenation: {matches}")

    def test_uses_os_path_join_for_cuckoo_root_and_binaries(self):
        self.assertIn("os.path.join(CUCKOO_ROOT, cfg.cuckooml.data_directory)", self.source)
        self.assertIn("os.path.join(CUCKOO_ROOT, cfg.cuckooml.test_directory)", self.source)
        self.assertIn(
            "os.path.join(CUCKOO_ROOT, cfg.cuckooml.clustering_results_directory)",
            self.source,
        )
        self.assertIn("os.path.join(directory, f)", self.source)



    def test_no_unjoined_root_dir_concat(self):
        with open("modules/processing/cuckooml.py", "r") as fh:
            content = fh.read()
        self.assertNotIn("root_dir+self.name", content)
        self.assertNotIn("root_dir + self.name", content)

if __name__ == "__main__":
    unittest.main()
