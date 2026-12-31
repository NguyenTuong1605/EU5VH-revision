#!/usr/bin/env python3
"""Negative and positive tests for the EU5 technical correction pass."""

from __future__ import annotations

import copy
import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCANNER_PATH = ROOT / "tests/scan_grammar_evidence_v0_1.py"
VALIDATOR_PATH = ROOT / "tests/validate_corpus_v0_2.py"
CORPUS_PATH = ROOT / "documentation/technical-integrity/test_cases_v0.2.json"
MANIFEST_PATH = ROOT / "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json"
BASELINE_PATH = ROOT / "tests/fixtures/test_cases_v0.1_baseline.json"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


scanner = load_module("eu5_scanner", SCANNER_PATH)
validator = load_module("eu5_validator", VALIDATOR_PATH)


def run_json_command(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )


def manifest_temp_copy(temp: Path) -> tuple[Path, Path]:
    temp_root = temp
    (temp_root / "source").mkdir(parents=True)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    for row in manifest["files"]:
        destination = temp_root / row["path"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((ROOT / row["path"]).read_bytes())
    temp_manifest = temp_root / "manifest.json"
    temp_manifest.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
    return temp_root, temp_manifest


class CorrectionPassTests(unittest.TestCase):
    def test_neg_001_version_marker(self):
        kind, key, line, marker = scanner.classify_key_line('COUNTRY_NAME:0 "England"')
        self.assertEqual((kind, key, marker), ("version_marker", "COUNTRY_NAME", "0"))
        kind, key, line, marker = scanner.classify_key_line('COUNTRY_NAME: "England"')
        self.assertEqual((kind, key, marker), ("normal", "COUNTRY_NAME", None))

    def test_neg_002_extra_manifest_file(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root, temp_manifest = manifest_temp_copy(Path(td))
            extra = temp_root / "source/extra.yml"
            extra.write_bytes(b"\xef\xbb\xbfextra: \"value\"\n")
            with self.assertRaises(scanner.ScannerVerificationError):
                scanner.verify_manifest(temp_root, temp_manifest)

    def test_neg_003_deleted_manifest_file(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root, temp_manifest = manifest_temp_copy(Path(td))
            first = json.loads(temp_manifest.read_text(encoding="utf-8"))["files"][0]["path"]
            (temp_root / first).unlink()
            with self.assertRaises(scanner.ScannerVerificationError):
                scanner.verify_manifest(temp_root, temp_manifest)

    def test_neg_004_sha1_change_same_size(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root, temp_manifest = manifest_temp_copy(Path(td))
            manifest = json.loads(temp_manifest.read_text(encoding="utf-8"))
            row = manifest["files"][0]
            path = temp_root / row["path"]
            raw = path.read_bytes()
            index = next(i for i, byte in enumerate(raw) if 32 <= byte <= 126)
            changed = bytearray(raw)
            changed[index] = ord("A") if raw[index] != ord("A") else ord("B")
            path.write_bytes(changed)
            with self.assertRaises(scanner.ScannerVerificationError):
                scanner.verify_manifest(temp_root, temp_manifest)

    def test_neg_005_byte_size_change(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root, temp_manifest = manifest_temp_copy(Path(td))
            manifest = json.loads(temp_manifest.read_text(encoding="utf-8"))
            row = manifest["files"][0]
            path = temp_root / row["path"]
            path.write_bytes(path.read_bytes() + b"\n")
            with self.assertRaises(scanner.ScannerVerificationError):
                scanner.verify_manifest(temp_root, temp_manifest)

    def test_neg_006_cross_file_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root = Path(td)
            source = temp_root / "source"
            source.mkdir()
            for name in ("a.yml", "b.yml"):
                (source / name).write_bytes(b"\xef\xbb\xbfKEY: \"value\"\n")
            registry = scanner.build_duplicate_registry(sorted(source.glob("*.yml")), temp_root)
            collisions = registry["cross_file"]
            self.assertEqual([item["key"] for item in collisions], ["KEY"])
            self.assertEqual(len(collisions[0]["paths"]), 2)

    def test_neg_007_intra_file_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            temp_root = Path(td)
            source = temp_root / "source"
            source.mkdir()
            path = source / "a.yml"
            path.write_bytes(b"\xef\xbb\xbfKEY: \"first\"\nKEY: \"second\"\n")
            registry = scanner.build_duplicate_registry([path], temp_root)
            self.assertEqual(registry["intra_file"][0]["key"], "KEY")
            self.assertEqual(registry["intra_file"][0]["occurrences"], 2)

    def test_neg_008_nested_unbalanced(self):
        result = scanner.count_brackets("[outer [inner]")
        self.assertEqual(result["matched_bracket_pairs"], 1)
        self.assertEqual(result["fully_balanced_expressions"], 0)
        self.assertEqual(result["unmatched_open_brackets"], 1)

    def test_neg_009_unmatched_close(self):
        result = scanner.count_brackets("outer]")
        self.assertEqual(result["unmatched_close_brackets"], 1)
        self.assertEqual(result["fully_balanced_expressions"], 0)

    def test_neg_010_unmatched_open(self):
        result = scanner.count_brackets("[outer")
        self.assertEqual(result["unmatched_open_brackets"], 1)
        self.assertEqual(result["unfinished_expressions"], 1)

    def assert_validator_rejects(self, mutate):
        with tempfile.TemporaryDirectory() as td:
            temp = Path(td)
            corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
            mutate(corpus)
            corpus_path = temp / "test_cases.json"
            corpus_path.write_text(json.dumps(corpus, ensure_ascii=False), encoding="utf-8")
            script = VALIDATOR_PATH.read_text(encoding="utf-8")
            temp_tests = temp / "tests"
            temp_tests.mkdir(parents=True)
            script_path = temp_tests / "validate.py"
            script_path.write_text(script, encoding="utf-8")
            temp_fixtures = temp / "tests/fixtures"
            temp_fixtures.mkdir(parents=True)
            shutil.copy(BASELINE_PATH, temp_fixtures / "test_cases_v0.1_baseline.json")
            (temp / "documentation/technical-integrity").mkdir(parents=True)
            shutil.copy(corpus_path, temp / "documentation/technical-integrity/test_cases_v0.2.json")
            result = subprocess.run(
                [sys.executable, str(script_path)],
                cwd=temp,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            return result

    def test_neg_011_missing_protected_tokens(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "SCOPE-004":
                    case.pop("protected_tokens", None)
        result = self.assert_validator_rejects(mutate)
        self.assertIn("missing or has empty protected_tokens", result.stderr)

    def test_neg_012_empty_protected_tokens(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "SCOPE-004":
                    case["protected_tokens"] = []
        result = self.assert_validator_rejects(mutate)
        self.assertIn("missing or has empty protected_tokens", result.stderr)

    def test_neg_013_mutated_protected_token(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "SCOPE-007":
                    case["input_pair"] = "[GetDefine('NDiplomacy', 'TRUST_EQUILIBRIUM')] -> [GetDefine('NDiplomacy', 'TRUST_CHANGED')]"
                    case["expected_token_differences"] = []
        result = self.assert_validator_rejects(mutate)
        self.assertIn("protected", result.stderr.lower())

    def test_neg_014_removed_protected_token(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "SCOPE-006":
                    case["input_pair"] = '"[import_tariff_with_icon] are currently set by the [market_owner|e]." -> "[import_tariff_with_icon] hiện được đặt bởi [market_owner|e]."'
        result = self.assert_validator_rejects(mutate)
        self.assertTrue("protected" in result.stderr.lower() or "pass token" in result.stderr.lower())

    def test_neg_015_executable_no_assertion(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "SCOPE-004":
                    case["assertion"] = ""
        result = self.assert_validator_rejects(mutate)
        self.assertTrue(result.returncode != 0)

    def test_neg_016_source_root_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            alternate = Path(td) / "alternate"
            alternate.mkdir()
            (alternate / "sample.yml").write_text('\ufeffsample: "value"\n', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCANNER_PATH), "--source-root", str(alternate)],
                cwd=ROOT,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SOURCE ROOT MISMATCH", result.stderr)
            self.assertEqual(result.stdout.strip(), "")

    def test_neg_017_extra_unescaped_pair_in_middle(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một" giá trị "hợp lệ."'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue("quote structure" in result.stderr.lower())

    def test_neg_018_missing_closing_quote(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một giá trị hợp lệ.'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)

    def test_neg_019_extra_quote_after_close(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một giá trị hợp lệ." extra"'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)

    def test_neg_020_multiple_quoted_values(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một" "hợp lệ"'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)

    def test_neg_021_prefix_before_opening_quote(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = r'"He said \"yes\"." -> prefix "He said \"yes\"."'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertIn("quote structure", result.stderr.lower())

    def test_positive_exact_outer_quoted_value(self):
        result = validator.analyze_quote_structure('"valid value."')
        self.assertTrue(result["valid_single_pair"])
        self.assertEqual(result["unescaped_quote_count"], 2)

    def test_positive_escaped_inner_quotes(self):
        result = validator.analyze_quote_structure(r'"He said \"yes\"."')
        self.assertTrue(result["valid_single_pair"])
        self.assertEqual(result["unescaped_quote_count"], 2)
        self.assertEqual(len(result["escaped_positions"]), 2)

    def test_quote_backslash_parity(self):
        odd = validator.analyze_quote_structure(r'"He said \"yes\"."')
        even = validator.analyze_quote_structure(r'"He said \\"yes\\"."')
        self.assertEqual(len(odd["escaped_positions"]), 2)
        self.assertEqual(odd["unescaped_quote_count"], 2)
        self.assertEqual(even["unescaped_quote_count"], 4)
        self.assertTrue(even["has_extra_quote"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CorrectionPassTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if args.json_out:
        negative_ids = [f"NEG-{index:03d}" for index in range(1, 22)]
        test_names = [
            "test_neg_001_version_marker",
            "test_neg_002_extra_manifest_file",
            "test_neg_003_deleted_manifest_file",
            "test_neg_004_sha1_change_same_size",
            "test_neg_005_byte_size_change",
            "test_neg_006_cross_file_duplicate",
            "test_neg_007_intra_file_duplicate",
            "test_neg_008_nested_unbalanced",
            "test_neg_009_unmatched_close",
            "test_neg_010_unmatched_open",
            "test_neg_011_missing_protected_tokens",
            "test_neg_012_empty_protected_tokens",
            "test_neg_013_mutated_protected_token",
            "test_neg_014_removed_protected_token",
            "test_neg_015_executable_no_assertion",
            "test_neg_016_source_root_mismatch",
            "test_neg_017_extra_unescaped_pair_in_middle",
            "test_neg_018_missing_closing_quote",
            "test_neg_019_extra_quote_after_close",
            "test_neg_020_multiple_quoted_values",
            "test_neg_021_prefix_before_opening_quote",
            "test_positive_exact_outer_quoted_value",
            "test_positive_escaped_inner_quotes",
            "test_quote_backslash_parity",
        ]
        failed_test_names = {
            test.id().rsplit(".", 1)[-1]
            for test, _ in result.failures + result.errors
        }
        report = {
            "command": "python3 tests/test_correction_pass.py --json-out tests/correction_pass_negative_results.json",
            "exit_code": 0 if result.wasSuccessful() else 1,
            "status": "PASS" if result.wasSuccessful() else "FAIL",
            "tests": [
                {
                    "id": negative_ids[index],
                    "test": test_name,
                    "exit_code": 1 if test_name in failed_test_names else 0,
                    "status": "FAIL" if test_name in failed_test_names else "PASS",
                }
                for index, test_name in enumerate(test_names[:21])
            ],
            "positive_tests": [
                {
                    "test": test_name,
                    "exit_code": 1 if test_name in failed_test_names else 0,
                    "status": "FAIL" if test_name in failed_test_names else "PASS",
                }
                for test_name in test_names[21:]
            ],
        }
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
