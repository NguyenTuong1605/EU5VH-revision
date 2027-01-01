#!/usr/bin/env python3
"""Negative and positive tests for the EU5 technical correction pass."""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import re
import shlex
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


def build_invocation_metadata(
    argv: list[str],
    executable: str,
    working_directory: Path,
    json_out: Path | None,
) -> dict:
    resolved_cwd = working_directory.resolve()
    resolved_output = json_out.resolve() if json_out is not None else None
    return {
        "command": shlex.join([executable, *argv]),
        "working_directory": str(resolved_cwd),
        "json_output_path": str(json_out) if json_out is not None else None,
        "json_output_path_resolved": (
            str(resolved_output) if resolved_output is not None else None
        ),
    }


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
    def test_invocation_metadata_records_actual_command_and_output_path(self):
        with tempfile.TemporaryDirectory() as td:
            working_directory = Path(td)
            output_path = Path("evidence output/report.json")
            argv = [
                "tests/test_correction_pass.py",
                "--json-out",
                str(output_path),
            ]
            metadata = build_invocation_metadata(
                argv, "/usr/bin/python3", working_directory, output_path
            )
            self.assertEqual(
                shlex.split(metadata["command"]),
                ["/usr/bin/python3", *argv],
            )
            self.assertEqual(
                metadata["working_directory"], str(working_directory.resolve())
            )
            self.assertEqual(metadata["json_output_path"], str(output_path))
            self.assertEqual(
                metadata["json_output_path_resolved"],
                str((working_directory / output_path).resolve()),
            )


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
            result = subprocess.run(
                [sys.executable, str(VALIDATOR_PATH), "--corpus", str(corpus_path)],
                cwd=ROOT,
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
        self.assertIn(
            "executable assertion must be a non-empty string", result.stderr
        )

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
        self.assertIn("quote structure", result.stderr.lower())

    def test_neg_019_extra_quote_after_close(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một giá trị hợp lệ." extra"'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("quote structure", result.stderr.lower())

    def test_neg_020_multiple_quoted_values(self):
        def mutate(corpus):
            for case in corpus["cases"]:
                if case["id"] == "QUOTE-004":
                    case["input_pair"] = '"A valid value." -> "Một" "hợp lệ"'
                    case["protected_tokens"] = ['\\"']
        result = self.assert_validator_rejects(mutate)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("quote structure", result.stderr.lower())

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

    def test_format_valid_nested_tags_accepted(self):
        result = validator.analyze_format_structure(
            "#G outer #italic inner#! outer#!"
        )
        self.assertTrue(result["valid"])
        self.assertEqual(result["opening_count"], 2)
        self.assertEqual(result["closing_count"], 2)
        self.assertEqual(result["unclosed_tags"], [])

    def test_format_incorrect_closing_order_rejected(self):
        result = validator.analyze_format_structure("#!#G value")
        self.assertFalse(result["valid"])
        self.assertIn("CLOSING_MARKER_BEFORE_OPEN", result["issues"])
        with self.assertRaisesRegex(
            validator.ValidationError, "CLOSING_MARKER_BEFORE_OPEN"
        ):
            validator.require_valid_format_structure("#!#G value", "order-case")

    def test_format_missing_closing_marker_rejected(self):
        result = validator.analyze_format_structure("#G value")
        self.assertFalse(result["valid"])
        self.assertIn("MISSING_CLOSING_MARKER", result["issues"])
        with self.assertRaisesRegex(
            validator.ValidationError, "MISSING_CLOSING_MARKER"
        ):
            validator.require_valid_format_structure("#G value", "missing-case")

    def test_format_excess_closing_marker_rejected(self):
        result = validator.analyze_format_structure("#G value#!#!")
        self.assertFalse(result["valid"])
        self.assertIn("EXCESS_CLOSING_MARKER", result["issues"])
        with self.assertRaisesRegex(
            validator.ValidationError, "EXCESS_CLOSING_MARKER"
        ):
            validator.require_valid_format_structure("#G value#!#!", "excess-case")

    def test_format_same_token_counts_invalid_order_rejected(self):
        sample = "#!#G value#!#Y"
        openings = len(re.findall(r"#(?:[A-Za-z][A-Za-z0-9_]*)(?::[^\s#!]+)?", sample))
        closings = sample.count("#!")
        result = validator.analyze_format_structure(sample)
        self.assertEqual(openings, closings)
        self.assertFalse(result["valid"])
        self.assertIn("CLOSING_MARKER_BEFORE_OPEN", result["issues"])
        self.assertIn("MISSING_CLOSING_MARKER", result["issues"])

    def test_format_fixture_rejects_equal_counts_wrong_order(self):
        case = {
            "id": "FORMAT-REGRESSION-ORDER",
            "category": "FORMAT_TAG",
            "expected": "PASS",
            "input_pair": "#G text#! -> #!#G text",
            "protected_tokens": ["#G", "#!"],
            "expected_token_differences": [],
        }
        with self.assertRaisesRegex(
            validator.ValidationError, "target formatting structure is invalid"
        ):
            validator.validate_executable_tokens(case, is_v0_1=False)

    def duplicate_registry(self, file_contents):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "source"
            source.mkdir()
            paths = []
            for name, text in file_contents.items():
                path = source / name
                path.write_bytes(b"\xef\xbb\xbf" + text.encode("utf-8"))
                paths.append(path)
            registry = scanner.build_duplicate_registry(paths, root)
            snapshots = {path.name: path.read_text(encoding="utf-8-sig") for path in paths}
            return registry, snapshots

    def test_duplicate_detector_reports_within_file_duplicate(self):
        registry, _ = self.duplicate_registry({
            "one.yml": 'KEY: "first"\nKEY: "second"\n',
        })
        self.assertEqual(len(registry["intra_file"]), 1)
        self.assertEqual(registry["intra_file"][0]["key"], "KEY")
        self.assertEqual(registry["intra_file"][0]["occurrences"], 2)

    def test_duplicate_detector_reports_cross_file_duplicate(self):
        registry, _ = self.duplicate_registry({
            "one.yml": 'KEY: "first"\n',
            "two.yml": 'KEY: "second"\n',
        })
        self.assertEqual(len(registry["cross_file"]), 1)
        self.assertEqual(registry["cross_file"][0]["key"], "KEY")
        self.assertEqual(len(registry["cross_file"][0]["paths"]), 2)

    def test_duplicate_detector_different_values_are_not_merged(self):
        registry, snapshots = self.duplicate_registry({
            "one.yml": 'KEY: "first"\nKEY: "second"\n',
        })
        self.assertEqual(registry["intra_file"][0]["occurrences"], 2)
        self.assertIn('KEY: "first"', snapshots["one.yml"])
        self.assertIn('KEY: "second"', snapshots["one.yml"])
        self.assertNotIn("winner", registry["intra_file"][0])
        self.assertNotIn("value", registry["intra_file"][0])

    def test_duplicate_detector_normalizes_whitespace_and_version_marker(self):
        registry, _ = self.duplicate_registry({
            "one.yml": '  KEY  : "first"\nKEY:0 "second"\n',
        })
        self.assertEqual(len(registry["intra_file"]), 1)
        self.assertEqual(registry["intra_file"][0]["key"], "KEY")
        self.assertEqual(registry["intra_file"][0]["occurrences"], 2)

    def test_duplicate_detector_ignores_comment_key_lookalikes(self):
        registry, _ = self.duplicate_registry({
            "one.yml": '# KEY: "comment"\n  #KEY: "also comment"\nKEY: "active"\n',
        })
        self.assertEqual(registry["intra_file"], [])
        self.assertEqual(registry["cross_file"], [])

    def test_duplicate_detector_reports_collisions_without_precedence(self):
        registry, snapshots = self.duplicate_registry({
            "one.yml": 'KEY: "first"\nKEY: "second"\n',
        })
        finding = registry["intra_file"][0]
        self.assertEqual(finding, {
            "key": "KEY",
            "path": "source/one.yml",
            "occurrences": 2,
        })
        self.assertEqual(snapshots["one.yml"].count("KEY:"), 2)
        self.assertNotIn("first_value", finding)
        self.assertNotIn("last_value", finding)

    def test_report_separates_corpus_validation_from_tool_behavior(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            report = validator.validate()
        categories = report["result_categories"]
        self.assertEqual(categories["CORPUS_VALIDATION"]["test_result"], "PASS")
        self.assertEqual(categories["TOOL_BEHAVIOR_TEST"]["test_result"], "NOT_RUN")
        self.assertTrue(
            all(
                fixture["test_result"] == "NOT_RUN"
                for fixture in report["fixture_assessments"]
            )
        )
        self.assertIn("evidence_status", report["fixture_assessments"][0])
        self.assertIn("CORPUS_VALIDATION: PASS", output.getvalue())
        self.assertIn("TOOL_BEHAVIOR_TEST: NOT_RUN", output.getvalue())

    def test_evidence_only_fixtures_are_excluded_from_executable_counts(self):
        with contextlib.redirect_stdout(io.StringIO()):
            report = validator.validate()
        coverage = report["fixture_coverage"]
        self.assertEqual(
            coverage["evidence_only_excluded_from_executable_pass_rates"], 8
        )
        self.assertEqual(
            sum(
                counts["evidence_only_count"]
                for counts in coverage["by_test_level"].values()
            ),
            8,
        )
        evidence_only_rows = [
            item
            for item in report["fixture_assessments"]
            if item["fixture_classification"] == "EVIDENCE_ONLY"
        ]
        self.assertEqual(len(evidence_only_rows), 8)
        self.assertTrue(
            all(item["test_result"] == "NOT_RUN" for item in evidence_only_rows)
        )
        self.assertTrue(all("evidence_status" in item for item in evidence_only_rows))
        self.assertEqual(
            sum(coverage["by_test_purpose_and_level"]["TOOL_BEHAVIOR_TEST"].values()),
            41,
        )

    def test_token_and_string_level_coverage_remain_separate(self):
        corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
        metadata = corpus["fixture_metadata"]
        self.assertEqual(metadata["DOLLAR-004"]["test_level"], "TOKEN_LEVEL")
        self.assertEqual(metadata["DOLLAR-001"]["test_level"], "STRING_LEVEL")
        self.assertEqual(metadata["SCOPE-006"]["test_level"], "STRING_LEVEL")
        self.assertEqual(metadata["ICON-004"]["test_level"], "TOKEN_LEVEL")
        with contextlib.redirect_stdout(io.StringIO()):
            report = validator.validate()
        levels = report["fixture_coverage"]["by_test_level"]
        self.assertEqual(levels["TOKEN_LEVEL"]["fixture_count"], 15)
        self.assertEqual(levels["STRING_LEVEL"]["fixture_count"], 34)
        self.assertEqual(sum(item["fixture_count"] for item in levels.values()), 49)

    def source_manifest_rows(self):
        manifest, _ = validator.read_json(MANIFEST_PATH)
        return {row["path"]: row for row in manifest["files"]}

    def valid_source_reference(self):
        return {
            "reference_kind": "FILE_LINE",
            "path": "source/_achievements_l_english.yml",
            "line_start": 290,
            "line_end": 290,
            "review_status": "NOT_REVIEWED",
        }

    def test_source_reference_missing_is_classified(self):
        result = validator.validate_source_reference(None, self.source_manifest_rows())
        self.assertEqual(result["status"], "MISSING_REFERENCE")

    def test_source_reference_invalid_path_is_classified(self):
        reference = self.valid_source_reference()
        reference["path"] = "source/not_in_manifest.yml"
        result = validator.validate_source_reference(
            reference, self.source_manifest_rows()
        )
        self.assertEqual(result["status"], "INVALID_PATH")

    def test_source_reference_unsupported_kind_is_classified(self):
        reference = self.valid_source_reference()
        reference["reference_kind"] = "RUNTIME_ASSERTION"
        result = validator.validate_source_reference(
            reference, self.source_manifest_rows()
        )
        self.assertEqual(result["status"], "UNSUPPORTED_REFERENCE_KIND")

    def test_source_reference_content_mismatch_is_classified(self):
        reference = self.valid_source_reference()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            path = root / reference["path"]
            path.parent.mkdir(parents=True)
            path.write_bytes(b"\xef\xbb\xbfchanged: \"content\"\n")
            result = validator.validate_source_reference(
                reference, self.source_manifest_rows(), root
            )
        self.assertEqual(result["status"], "SOURCE_CONTENT_MISMATCH")

    def test_source_reference_invalid_line_range_is_classified(self):
        reference = self.valid_source_reference()
        reference["line_end"] = 100000
        result = validator.validate_source_reference(
            reference, self.source_manifest_rows()
        )
        self.assertEqual(result["status"], "INVALID_LINE_RANGE")

    def test_source_reference_retrieves_content_but_requires_semantic_review(self):
        result = validator.validate_source_reference(
            self.valid_source_reference(), self.source_manifest_rows()
        )
        self.assertEqual(
            result["status"],
            "EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT",
        )
        self.assertEqual(result["retrieved_line_count"], 1)
        self.assertIn("ACHIEVEMENT_DESC", result["retrieved_content"])
        self.assertEqual(len(result["retrieved_content_sha256"]), 64)

    def test_source_reference_can_be_explicitly_manually_reviewed(self):
        reference = self.valid_source_reference()
        reference["review_status"] = "MANUAL_CONFIRMED"
        reference["reviewer"] = "test reviewer"
        reference["review_note"] = "Reviewed the source line against the fixture claim."
        result = validator.validate_source_reference(
            reference, self.source_manifest_rows()
        )
        self.assertEqual(
            result["status"], "EXISTING_REFERENCE_MANUALLY_REVIEWED"
        )

    def test_source_reference_manual_flag_without_review_evidence_is_insufficient(self):
        reference = self.valid_source_reference()
        reference["review_status"] = "MANUAL_CONFIRMED"
        result = validator.validate_source_reference(
            reference, self.source_manifest_rows()
        )
        self.assertEqual(
            result["status"],
            "EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT",
        )

    def test_source_reference_missing_from_corpus_is_specific_failure(self):
        def mutate(corpus):
            corpus["source_reference_records"] = [
                row
                for row in corpus["source_reference_records"]
                if row["fixture_id"] != "QUOTE-004"
            ]

        result = self.assert_validator_rejects(mutate)
        self.assertIn("SOURCE_REFERENCE_MISSING_REFERENCE", result.stderr)

    def test_source_reference_bad_path_is_specific_failure(self):
        def mutate(corpus):
            for row in corpus["source_reference_records"]:
                if row["fixture_id"] == "QUOTE-004":
                    row["path"] = "source/not_in_manifest.yml"

        result = self.assert_validator_rejects(mutate)
        self.assertIn("SOURCE_REFERENCE_INVALID_PATH", result.stderr)

    def test_source_reference_bad_range_is_specific_failure(self):
        def mutate(corpus):
            for row in corpus["source_reference_records"]:
                if row["fixture_id"] == "QUOTE-004":
                    row["line_end"] = 100000

        result = self.assert_validator_rejects(mutate)
        self.assertIn("SOURCE_REFERENCE_INVALID_LINE_RANGE", result.stderr)

    def test_source_manifest_identity_mismatch_is_specific_failure(self):
        def mutate(corpus):
            corpus["source_provenance"]["manifest_id"] = "wrong-manifest"

        result = self.assert_validator_rejects(mutate)
        self.assertIn("SOURCE_PROVENANCE_MISMATCH:manifest_id", result.stderr)

    def test_source_commit_identity_mismatch_is_specific_failure(self):
        def mutate(corpus):
            corpus["source_provenance"]["source_commit"] = "0" * 40

        result = self.assert_validator_rejects(mutate)
        self.assertIn("SOURCE_PROVENANCE_MISMATCH:source_commit", result.stderr)

    def test_raw_text_and_active_value_scope_are_reported_separately(self):
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        scanner.verify_manifest(ROOT, MANIFEST_PATH)
        raw_dollar_files = set()
        active_dollar_files = set()
        raw_bracket_files = set()
        active_bracket_files = set()
        raw_dollar_occurrences = 0
        active_dollar_occurrences = 0
        raw_bracket_pairs = 0
        active_bracket_pairs = 0
        for row in manifest["files"]:
            path = ROOT / row["path"]
            raw = path.read_bytes().decode("utf-8-sig")
            if "$" in raw:
                raw_dollar_files.add(row["path"])
                raw_dollar_occurrences += len(scanner.DOLLAR_RE.findall(raw))
            if "[" in raw or "]" in raw:
                raw_bracket_files.add(row["path"])
            for line in raw.splitlines():
                raw_bracket_pairs += scanner.count_brackets(line)["matched_bracket_pairs"]

            stats = scanner.scan_file(path, ROOT)["stats"]
            if stats.get("dollar_placeholders", 0):
                active_dollar_files.add(row["path"])
                active_dollar_occurrences += stats["dollar_placeholders"]
            if stats.get("matched_bracket_pairs", 0):
                active_bracket_files.add(row["path"])
                active_bracket_pairs += stats["matched_bracket_pairs"]

        self.assertEqual((raw_dollar_occurrences, active_dollar_occurrences), (48128, 48025))
        self.assertEqual((len(raw_dollar_files), len(active_dollar_files)), (382, 381))
        self.assertEqual(
            raw_dollar_files - active_dollar_files,
            {"source/customizable_localization_l_english.yml"},
        )
        self.assertEqual((raw_bracket_pairs, active_bracket_pairs), (124184, 123742))
        self.assertEqual((len(raw_bracket_files), len(active_bracket_files)), (475, 473))
        self.assertEqual(
            raw_bracket_files - active_bracket_files,
            {
                "source/character_names_dynamic_l_english.yml",
                "source/localization_commands_l_english.yml",
            },
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CorrectionPassTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    with tempfile.TemporaryDirectory() as td:
        validation_report_path = Path(td) / "corpus-validation.json"
        corpus_process = subprocess.run(
            [
                sys.executable,
                str(VALIDATOR_PATH),
                "--json-out",
                str(validation_report_path),
            ],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        corpus_report = (
            json.loads(validation_report_path.read_text(encoding="utf-8"))
            if validation_report_path.is_file()
            else None
        )

    failures = {
        test.id().rsplit(".", 1)[-1]
        for test, _ in result.failures + result.errors
    }
    negative_names = {
        test.id().rsplit(".", 1)[-1]
        for test in unittest.defaultTestLoader.loadTestsFromTestCase(
            CorrectionPassTests
        )
        if test.id().rsplit(".", 1)[-1].startswith("test_neg_")
        or any(
            marker in test.id().rsplit(".", 1)[-1]
            for marker in (
                "rejected",
                "rejects",
                "invalid_",
                "bad_",
                "missing_",
                "mismatch",
                "unsupported",
            )
        )
        or test.id().rsplit(".", 1)[-1]
        in {
            "test_duplicate_detector_different_values_are_not_merged",
            "test_duplicate_detector_normalizes_whitespace_and_version_marker",
            "test_duplicate_detector_reports_collisions_without_precedence",
            "test_duplicate_detector_reports_cross_file_duplicate",
            "test_duplicate_detector_reports_within_file_duplicate",
        }
    }
    tests = []
    for test in unittest.defaultTestLoader.loadTestsFromTestCase(CorrectionPassTests):
        name = test.id().rsplit(".", 1)[-1]
        is_negative = name in negative_names
        tests.append(
            {
                "id": (
                    f"NEG-{int(name.removeprefix('test_neg_').split('_', 1)[0]):03d}"
                    if name.startswith("test_neg_")
                    else name.removeprefix("test_").upper()
                ),
                "test": name,
                "test_purpose": "TOOL_BEHAVIOR_TEST",
                "test_polarity": "NEGATIVE_INPUT" if is_negative else "POSITIVE_OR_CONTROL",
                "test_result": "FAIL" if name in failures else "PASS",
            }
        )
    positive_count = sum(
        row["test_polarity"] == "POSITIVE_OR_CONTROL" for row in tests
    )
    negative_count = len(tests) - positive_count
    tool_result = "PASS" if result.wasSuccessful() else "FAIL"
    corpus_result = (
        "PASS" if corpus_process.returncode == 0 else "FAIL"
    )
    report = {
        **build_invocation_metadata(
            sys.argv, sys.executable, Path.cwd(), args.json_out
        ),
        "result_categories": {
            "CORPUS_VALIDATION": {
                "test_result": corpus_result,
                "exit_code": corpus_process.returncode,
                "report": corpus_report,
                "stdout": corpus_process.stdout if corpus_result != "PASS" else None,
                "stderr": corpus_process.stderr if corpus_result != "PASS" else None,
            },
            "TOOL_BEHAVIOR_TEST": {
                "test_result": tool_result,
                "tests_run": result.testsRun,
                "passed": result.testsRun - len(result.failures) - len(result.errors),
                "failed": len(result.failures),
                "errors": len(result.errors),
                "positive_test_count": positive_count,
                "negative_test_count": negative_count,
            },
        },
        "test_results": tests,
        "evidence_status": (
            corpus_report["fixture_coverage"]["evidence_status_counts"]
            if corpus_report
            else {}
        ),
        "evidence_only_fixtures_excluded_from_tool_behavior_pass_rate": (
            corpus_report["fixture_coverage"][
                "evidence_only_excluded_from_executable_pass_rates"
            ]
            if corpus_report
            else None
        ),
    }
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(
        0
        if result.wasSuccessful() and corpus_process.returncode == 0
        else 1
    )
