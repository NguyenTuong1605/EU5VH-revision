#!/usr/bin/env python3

import tempfile
import unittest
from pathlib import Path

from check_localization_integrity import SOURCE, TARGET, check


class IntegrityTests(unittest.TestCase):
    def run_check(self, source: dict, target: dict) -> list[str]:
        with tempfile.TemporaryDirectory() as directory:
            for tree, files in ((SOURCE, source), (TARGET, target)):
                for name, keys in files.items():
                    path = Path(directory) / tree / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    body = "".join(f' {key}:0 "x"\n' for key in keys)
                    path.write_text("l_english:\n" + body, encoding="utf-8-sig")
            return check(Path(directory))

    def test_mirrored_trees_pass(self):
        files = {"a.yml": ["one", "two"]}
        self.assertEqual(self.run_check(files, files), [])

    def test_extra_file_with_duplicate_and_extra_keys(self):
        problems = self.run_check(
            {"a.yml": ["one"]}, {"a.yml": ["one"], "old/a.yml": ["one", "stale"]}
        )
        self.assertEqual(len(problems), 3)

    def test_missing_file_and_key(self):
        problems = self.run_check({"a.yml": ["one"]}, {})
        self.assertEqual(problems, ["missing file: a.yml", "missing key: one (a.yml)"])


if __name__ == "__main__":
    unittest.main()
