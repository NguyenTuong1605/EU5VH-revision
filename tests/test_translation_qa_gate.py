#!/usr/bin/env python3

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "tests" / "translation_qa_gate.py"


class TranslationQaGateTests(unittest.TestCase):
    def run_gate(self, audit: dict, review: dict | None = None) -> tuple[int, dict]:
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            audit_path = temp / "audit.json"
            audit_path.write_text(json.dumps(audit), encoding="utf-8")
            review_path = None
            if review is not None:
                review_path = temp / "review.json"
                review_path.write_text(json.dumps(review), encoding="utf-8")
            status_path = temp / "status.json"
            csv_path = temp / "status.csv"
            command = [
                "python3",
                str(GATE),
                "--audit",
                str(audit_path),
                "--changed-files",
                "effects_l_english.yml",
                "--json",
                str(status_path),
                "--csv",
                str(csv_path),
            ]
            if review_path is not None:
                command.extend(["--review", str(review_path)])
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            status = json.loads(status_path.read_text(encoding="utf-8"))
            return result.returncode, status

    def base_audit(self) -> dict:
        return {
            "report_commit_sha": "a" * 40,
            "source_commit_sha": "b" * 40,
            "source_tree_sha": "c" * 40,
            "file_missing": [],
            "file_extra": [],
            "key_missing": [],
            "target_empty_values": [],
            "protected_token_mismatches": [],
        }

    def test_passes_when_changed_file_has_no_findings(self):
        rc, status = self.run_gate(self.base_audit())
        self.assertEqual(rc, 0)
        self.assertEqual(status["status"], "PASS — TRANSLATION QA")

    def test_blocks_missing_key_in_changed_file(self):
        audit = self.base_audit()
        audit["key_missing"] = [{
            "file": "effects_l_english.yml",
            "key": "MISSING_KEY",
            "source_line": 1,
            "source_value": "Missing",
        }]
        rc, status = self.run_gate(audit)
        self.assertEqual(rc, 1)
        self.assertEqual(status["counts"]["key_missing_in_changed_files"], 1)
        self.assertEqual(status["status"], "BLOCKED — TRANSLATION QA")

    def test_blocks_unreviewed_empty_but_accepts_approved_review(self):
        audit = self.base_audit()
        audit["target_empty_values"] = [{
            "file": "effects_l_english.yml",
            "key": "EMPTY_KEY",
            "target_line": 2,
            "source_value": "Source",
        }]
        rc, status = self.run_gate(audit)
        self.assertEqual(rc, 1)
        self.assertEqual(status["counts"]["target_empty_unreviewed"], 1)

        rc, status = self.run_gate(
            audit,
            {"reviews": [{
                "file": "effects_l_english.yml",
                "key": "EMPTY_KEY",
                "category": "*",
                "status": "APPROVED",
            }]},
        )
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
