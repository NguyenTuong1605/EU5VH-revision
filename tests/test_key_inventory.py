#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import subprocess
import tempfile
import unittest
import copy
from pathlib import Path

TOOL_PATH = Path(__file__).resolve().parents[1] / "tools/eu5vh_key_inventory.py"
SPEC = importlib.util.spec_from_file_location("eu5vh_key_inventory", TOOL_PATH)
TOOL = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(TOOL)


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def make_repo(root: Path, file_content: bytes) -> tuple[Path, str]:
    repo = root
    repo.mkdir(parents=True)
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "config", "user.name", "EU5VH Test")
    (repo / "source").mkdir()
    (repo / "source" / "sample.yml").write_bytes(file_content)
    git(repo, "add", "source/sample.yml")
    git(repo, "commit", "-qm", "fixture")
    return repo, git(repo, "rev-parse", "HEAD")


class KeyInventoryTests(unittest.TestCase):
    def test_preserves_keys_markers_duplicates_and_tokens(self):
        slash_quote = bytes([92, 34])
        data = (
            b'\xef\xbb\xbf l_english:\n'
            b'# explanatory comment\n'
            + b'KEY:0 "Text [ROOT.GetName] #G +1#! @gold! '
            + slash_quote + b'quoted' + slash_quote + b'\\n"\n'
            + b'KEY: "Second occurrence"\n'
            + b'lower_key:12 "Value"\n'
        )
        records, stats = TOOL.parse_localization(data, "source/sample.yml")
        self.assertEqual([row["key"] for row in records], ["KEY", "KEY", "lower_key"])
        self.assertEqual([row["version_marker"] for row in records], ["0", None, "12"])
        self.assertEqual([row["occurrence"] for row in records], [1, 2, 1])
        self.assertIn("[ROOT.GetName]", records[0]["raw_value"])
        self.assertIn("#G +1#!", records[0]["raw_value"])
        self.assertIn("@gold!", records[0]["raw_value"])
        self.assertEqual(stats["physical_lines"], 5)
        self.assertEqual(stats["comments"], 1)

    def test_key_case_is_preserved_and_duplicates_are_distinct(self):
        records, _ = TOOL.parse_localization(
            b'CaseKey: "first"\ncasekey: "second"\nCaseKey: "third"\n',
            "source/case.yml",
        )
        self.assertEqual([row["key"] for row in records], ["CaseKey", "casekey", "CaseKey"])
        self.assertEqual([row["occurrence"] for row in records], [1, 1, 2])
        self.assertEqual(records[0]["occurrence_id"] != records[2]["occurrence_id"], True)

    def test_cross_file_duplicate_occurrences_remain_separate(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "repo"
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "config", "user.email", "test@example.invalid")
            git(repo, "config", "user.name", "EU5VH Test")
            (repo / "source").mkdir()
            (repo / "source" / "a.yml").write_bytes(b'\xef\xbb\xbf l_english:\nDUP:0 "first"\n')
            (repo / "source" / "b.yml").write_bytes(b'\xef\xbb\xbf l_english:\nDUP:0 "second"\n')
            git(repo, "add", "source/a.yml", "source/b.yml")
            git(repo, "commit", "-qm", "fixture")
            commit = git(repo, "rev-parse", "HEAD")
            inventory = TOOL.build_inventory(repo, "https://example.invalid/repo", commit, "source")
            rows = [
                row
                for file_item in inventory["files"]
                for row in file_item["records"]
            ]
            self.assertEqual([row["key"] for row in rows], ["DUP", "DUP"])
            self.assertEqual(
                len({row["occurrence_id"] for row in rows}),
                2,
            )

    def test_write_new_json_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "existing.json"
            output.write_text("existing", encoding="utf-8")
            with self.assertRaises(TOOL.InventoryError):
                TOOL.write_new_json(output, {"schema": "test"})

    def test_validate_inventory_requires_strict_pass_parse_contract(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "repo"
            repo, commit = make_repo(repo, b'\xef\xbb\xbf l_english:\nKEY:0 "value"\n')
            inventory = TOOL.build_inventory(repo, "https://example.invalid/repo", commit, "source")
            mutations = {
                "missing_parse_status": lambda item: item.pop("parse_status"),
                "missing_parse_errors": lambda item: item.pop("parse_errors"),
                "missing_unresolved_records": lambda item: item.pop("unresolved_records"),
                "null_parse_status": lambda item: item.__setitem__("parse_status", None),
                "null_parse_errors": lambda item: item.__setitem__("parse_errors", None),
                "null_unresolved_records": lambda item: item.__setitem__("unresolved_records", None),
                "pass_with_parse_errors": lambda item: item.__setitem__("parse_errors", ["unexpected"]),
                "pass_with_unresolved_records": lambda item: item.__setitem__("unresolved_records", [{"key": "UNRESOLVED"}]),
            }
            for name, mutate in mutations.items():
                with self.subTest(name=name):
                    candidate = copy.deepcopy(inventory)
                    mutate(candidate["files"][0])
                    with self.assertRaises(TOOL.InventoryError):
                        TOOL.validate_inventory(candidate)

    def test_validate_inventory_enforces_complete_schema_contract(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "repo"
            repo, commit = make_repo(repo, b'\xef\xbb\xbf l_english:\nKEY:0 "value"\n')
            inventory = TOOL.build_inventory(repo, "https://example.invalid/repo", commit, "source")

            mutations = {
                "missing_tool_version": lambda item: item.pop("tool_version"),
                "missing_requested_root": lambda item: item.pop("requested_root"),
                "missing_file_mode": lambda item: item["files"][0].pop("mode"),
                "missing_file_size": lambda item: item["files"][0].pop("size_bytes"),
                "missing_file_stats": lambda item: item["files"][0].pop("stats"),
                "missing_version_marker": lambda item: item["files"][0]["records"][0].pop("version_marker"),
                "wrong_tool_version_type": lambda item: item.__setitem__("tool_version", 1),
                "wrong_file_mode_type": lambda item: item["files"][0].__setitem__("mode", 100644),
                "wrong_file_size_type": lambda item: item["files"][0].__setitem__("size_bytes", "2"),
                "wrong_stats_type": lambda item: item["files"][0].__setitem__("stats", []),
                "wrong_occurrence_type": lambda item: item["files"][0]["records"][0].__setitem__("occurrence", True),
                "extra_top_level_field": lambda item: item.__setitem__("unexpected", True),
                "extra_record_field": lambda item: item["files"][0]["records"][0].__setitem__("unexpected", True),
            }
            for name, mutate in mutations.items():
                with self.subTest(name=name):
                    candidate = copy.deepcopy(inventory)
                    mutate(candidate)
                    with self.assertRaises(TOOL.InventoryError):
                        TOOL.validate_inventory(candidate)

    def test_multiline_quoted_value_preserves_line_range(self):
        records, _ = TOOL.parse_localization(
            b'LONG:0 "first physical line\nsecond line"\n',
            "source/multiline.yml",
        )
        self.assertEqual(records[0]["start_line"], 1)
        self.assertEqual(records[0]["end_line"], 2)
        self.assertEqual(records[0]["raw_value"], "first physical line\nsecond line")

    def test_escaped_quote_does_not_close_value(self):
        slash_quote = bytes([92, 34])
        raw = b'QUOTE:0 "before ' + slash_quote + b'inside' + slash_quote + b' after"\n'
        records, _ = TOOL.parse_localization(raw, "source/quotes.yml")
        self.assertIn(chr(92) + '"inside' + chr(92) + '"', records[0]["raw_value"])

    def test_malformed_key_like_line_fails_closed(self):
        with self.assertRaises(TOOL.InventoryError):
            TOOL.parse_localization(b'BROKEN:0 no-quote\n', "source/bad.yml")

    def test_unterminated_quote_fails_closed(self):
        with self.assertRaises(TOOL.InventoryError):
            TOOL.parse_localization(b'BROKEN:0 "no close\n', "source/bad.yml")

    def test_invalid_utf8_fails_closed(self):
        with self.assertRaises(TOOL.InventoryError):
            TOOL.parse_localization(b'KEY:0 "\xff"\n', "source/bad.yml")

    def test_reads_pinned_git_blob_not_mutable_worktree(self):
        with tempfile.TemporaryDirectory() as temp:
            repo, commit = make_repo(
                Path(temp) / "repo",
                b'\xef\xbb\xbf l_english:\nKEY:0 "committed"\n',
            )
            (repo / "source" / "sample.yml").write_text('KEY:0 "working tree changed"\n', encoding="utf-8")
            inventory = TOOL.build_inventory(repo, "https://example.invalid/repo", commit, "source")
            self.assertEqual(inventory["record_count"], 1)
            self.assertEqual(inventory["files"][0]["records"][0]["raw_value"], "committed")
            self.assertEqual(inventory["snapshot"]["commit_sha"], commit)
            self.assertEqual(inventory["files"][0]["parse_status"], "PASS")
            self.assertEqual(inventory["files"][0]["parse_errors"], [])
            self.assertEqual(inventory["files"][0]["unresolved_records"], [])

    def test_compare_uses_explicit_path_mapping_and_reports_missing_key(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            old_repo, old_sha = make_repo(base / "old", b'KEY_A:0 "old"\n')
            new_repo, new_sha = make_repo(base / "new", b'KEY_A:0 "new"\nKEY_B:0 "added"\n')
            target_repo, target_sha = make_repo(base / "target", b'KEY_A:0 "traduit"\n')
            old = TOOL.build_inventory(old_repo, "old", old_sha, "source")
            new = TOOL.build_inventory(new_repo, "new", new_sha, "source")
            target = TOOL.build_inventory(target_repo, "target", target_sha, "source")
            report = TOOL.compare_inventories(old, new, target, {"source/sample.yml": "source/sample.yml"})
            self.assertEqual(report["source_key_added"], [{"path": "source/sample.yml", "key": "KEY_B", "added_occurrences": 1}])
            self.assertEqual(report["target_key_missing"][0]["key"], "KEY_B")
            self.assertEqual(report["source_value_changed_lexical_only"][0]["key"], "KEY_A")
            TOOL.validate_report(report)
            invalid_report = dict(report)
            invalid_report["counts"] = dict(report["counts"], target_files=-1)
            with self.assertRaises(TOOL.InventoryError):
                TOOL.validate_report(invalid_report)
            TOOL.validate_report(report, old, new, target)

    def test_report_validator_rejects_inconsistent_counts_and_classifications(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            old_repo, old_sha = make_repo(base / "old", b'KEY_A:0 "old"\n')
            new_repo, new_sha = make_repo(base / "new", b'KEY_A:0 "new"\nKEY_B:0 "added"\n')
            target_repo, target_sha = make_repo(base / "target", b'KEY_A:0 "target"\n')
            old = TOOL.build_inventory(old_repo, "old", old_sha, "source")
            new = TOOL.build_inventory(new_repo, "new", new_sha, "source")
            target = TOOL.build_inventory(target_repo, "target", target_sha, "source")
            report = TOOL.compare_inventories(old, new, target, {"source/sample.yml": "source/sample.yml"})

            invalid_counts = dict(report)
            invalid_counts["counts"] = dict(report["counts"], new_source_occurrences=999)
            with self.assertRaises(TOOL.InventoryError):
                TOOL.validate_report(invalid_counts, old, new, target)

            invalid_classification = dict(report)
            invalid_classification["target_file_extra"] = ["source/unmapped.yml"]
            with self.assertRaises(TOOL.InventoryError):
                TOOL.validate_report(invalid_classification, old, new, target)

            invalid_row_shape = dict(report)
            invalid_row_shape["source_key_added"] = [{"path": "source/sample.yml", "key": "KEY_B"}]
            with self.assertRaises(TOOL.InventoryError):
                TOOL.validate_report(invalid_row_shape)

    def test_many_to_one_path_mapping_is_rejected(self):
        sample = {
            "schema": TOOL.INVENTORY_SCHEMA,
            "snapshot": {"commit_sha": "a" * 40, "tree_sha": "b" * 40},
            "files": [{"path": "a.yml", "records": []}, {"path": "b.yml", "records": []}],
            "record_count": 0,
        }
        with self.assertRaises(TOOL.InventoryError):
            TOOL.compare_inventories(sample, sample, sample, {"a.yml": "target.yml", "b.yml": "target.yml"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
