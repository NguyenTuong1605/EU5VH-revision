#!/usr/bin/env python3
"""Regression tests for the corrected full-key audit (EU5VH-AUDIT-CORRECTION-001).

Covers the R-01 parser correction (10 parser cases), R-02 composite identity
and duplicate preservation, R-03 reconciliation/token review, and R-04
rename/replacement candidate evidence requirements. The final test class checks
internal consistency of the generated audit reports without modifying inputs.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import sys
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AUDIT_SCRIPT = ROOT / "scripts" / "full_key_audit_corrected.py"
REPORT_DIR = ROOT / "reports" / "full_key_audit"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


audit = load_module("full_key_audit_corrected", AUDIT_SCRIPT)


def _utf8_bom_bytes(text: str) -> bytes:
    return b"\xef\xbb\xbf" + text.encode("utf-8")


def _write_tree(root: Path, files: dict[str, str]) -> None:
    for rel_path, content in files.items():
        path = root / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(_utf8_bom_bytes(content))


def parse_trees(source_files: dict[str, str], vi_files: dict[str, str]):
    with tempfile.TemporaryDirectory() as td:
        temp_root = Path(td)
        source_root = temp_root / "source"
        vi_root = temp_root / "vi"
        source_root.mkdir()
        vi_root.mkdir()
        _write_tree(source_root, source_files)
        _write_tree(vi_root, vi_files)
        source_parsed = audit.parse_tree(source_root)
        vi_parsed = audit.parse_tree(vi_root)
    recon = audit.reconcile(source_parsed, vi_parsed)
    return source_parsed, vi_parsed, recon


class R01ParserTests(unittest.TestCase):
    """R-01 parser correction: 10 observable parser cases."""

    def parse_bytes(self, data: bytes):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            path = root / "test_l_english.yml"
            path.write_bytes(data)
            return audit.LocalizationParser().parse_file(path, root)

    def test_r01_parser_01_indented_entry_is_valid(self):
        pf = self.parse_bytes(
            b'l_english:\n\n# comment\n  KEY_ONE: "Value"\n'
        )
        self.assertEqual(len(pf.entries), 1)
        entry = pf.entries[0]
        self.assertEqual(entry.key, "KEY_ONE")
        self.assertEqual(entry.value, "Value")
        self.assertEqual(entry.line_number, 4)
        self.assertEqual(entry.occurrence_index, 0)
        self.assertEqual(pf.issues, [])
        self.assertEqual(pf.stats["entries"], 1)

    def test_r01_parser_02_column_zero_entry_is_supported(self):
        pf = self.parse_bytes(b'TOP_LEVEL: "Value"\n')
        self.assertEqual(len(pf.entries), 1)
        self.assertEqual(pf.entries[0].key, "TOP_LEVEL")
        self.assertEqual(pf.entries[0].value, "Value")
        self.assertEqual(pf.issues, [])
        self.assertFalse(pf.stats["had_bom"])
        self.assertEqual(pf.stats["line_ending"], "LF")

    def test_r01_parser_03_leading_whitespace_variants(self):
        pf = self.parse_bytes(
            b'l_english:\n'
            b'\tTAB_INDENT: "tab"\n'
            b'   THREE_SPACES: "spaces"\n'
            b' SPACE: "one"\n'
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual(
            [(e.key, e.value, e.line_number) for e in pf.entries],
            [
                ("TAB_INDENT", "tab", 2),
                ("THREE_SPACES", "spaces", 3),
                ("SPACE", "one", 4),
            ],
        )

    def test_r01_parser_04_key_syntax_preserved_exactly(self):
        pf = self.parse_bytes(
            _utf8_bom_bytes(
                "l_english:\n"
                ' flavor_fra.14.title: "Event"\n'
                " CHARACTER_NAME_ORDER_PREFIX_NUMBER_LASTNAME_NAME_NICKNAME_SUFFIX: \"x\"\n"
                ' Abul\'l-Hassan: "Abul\'l-Hassan"\n'
                ' name_krasimir.west_slavic_language.alternative: "Name"\n'
                ' dashed-key_123: "dash"\n'
            )
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual(
            [e.key for e in pf.entries],
            [
                "flavor_fra.14.title",
                "CHARACTER_NAME_ORDER_PREFIX_NUMBER_LASTNAME_NAME_NICKNAME_SUFFIX",
                "Abul'l-Hassan",
                "name_krasimir.west_slavic_language.alternative",
                "dashed-key_123",
            ],
        )
        self.assertEqual(pf.entries[2].value, "Abul'l-Hassan")

    def test_r01_parser_05_quoted_and_escaped_quotes(self):
        pf = self.parse_bytes(
            b'l_english:\n'
            b' KEY_ESC: "She said \\"hello\\" and left" # note\n'
            b' KEY_ESC2: "Quote \\" inside \\n newline"\n'
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual(
            [e.value for e in pf.entries],
            [
                'She said \\"hello\\" and left',
                'Quote \\" inside \\n newline',
            ],
        )
        self.assertEqual(pf.stats["entries_with_trailing_comment"], 1)

    def test_r01_parser_06_observed_unescaped_internal_quotes(self):
        pf = self.parse_bytes(
            _utf8_bom_bytes(
                "l_english:\n"
                ' SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT: '
                '""What is the Third Estate? Everything.""\n'
                ' KEY_QUOTED_TERM: "The "best" option" # trailing\n'
            )
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual(
            pf.entries[0].value,
            '"What is the Third Estate? Everything."',
        )
        self.assertEqual(pf.entries[1].value, 'The "best" option')
        self.assertEqual(pf.stats["entries_with_unescaped_inner_quotes"], 2)

    def test_r01_parser_07_trailing_inline_comments_and_hashes(self):
        pf = self.parse_bytes(
            _utf8_bom_bytes(
                "l_english:\n"
                ' KEY_COMMENT: "Value" # trailing comment with key: "fake"\n'
                ' KEY_SPACE_HASH: "ValueTwo"    # spaced comment\n'
                ' KEY_HASH_INSIDE: "Keep #bold text#! and #literal inside"\n'
            )
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual(
            [(e.key, e.value) for e in pf.entries],
            [
                ("KEY_COMMENT", "Value"),
                ("KEY_SPACE_HASH", "ValueTwo"),
                (
                    "KEY_HASH_INSIDE",
                    "Keep #bold text#! and #literal inside",
                ),
            ],
        )
        self.assertEqual(pf.stats["entries_with_trailing_comment"], 2)

    def test_r01_parser_08_headers_comments_and_blanks_ignored(self):
        pf = self.parse_bytes(
            b'l_english:\n'
            b'# KEY_HIDDEN: "commented"\n'
            b'   # INDENTED_HIDDEN: "commented"\n'
            b' \n'
            b' KEY_VISIBLE: "visible"\n'
            b'l_english: # header with comment\n'
        )
        self.assertEqual(pf.issues, [])
        self.assertEqual([e.key for e in pf.entries], ["KEY_VISIBLE"])
        self.assertEqual(pf.stats["language_headers"], 2)
        self.assertEqual(pf.stats["comment_lines"], 2)
        self.assertEqual(pf.stats["blank_lines"], 1)

    def test_r01_parser_09_malformed_declarations_reported(self):
        pf = self.parse_bytes(
            b'l_english:\n'
            b' UNQUOTED: value without quotes # comment\n'
            b' UNTERMINATED: "value without closing quote\n'
            b' UNKNOWN_DIRECTIVE something\n'
            b' EMPTY_VALUE:\n'
        )
        self.assertEqual(pf.entries, [])
        self.assertEqual(
            [issue.issue_type for issue in pf.issues],
            [
                "malformed_unquoted_value",
                "unterminated_quoted_value",
                "non_entry_line",
                "malformed_unquoted_value",
            ],
        )
        self.assertEqual(
            [issue.line_number for issue in pf.issues], [2, 3, 4, 5]
        )
        self.assertEqual(
            [issue.key_candidate for issue in pf.issues[:2]],
            ["UNQUOTED", "UNTERMINATED"],
        )

    def test_r01_parser_10_bom_crlf_utf8_and_unsupported_version_key(self):
        pf = self.parse_bytes(
            _utf8_bom_bytes(
                "l_english:\r\n"
                ' KEY_UTF8: "Tiếng Việt — 日本語"\r\n'
                ' VERSIONED:3 "legacy"\r\n'
            )
        )
        self.assertEqual(len(pf.entries), 1)
        self.assertEqual(pf.entries[0].key, "KEY_UTF8")
        self.assertEqual(pf.entries[0].value, "Tiếng Việt — 日本語")
        self.assertEqual(len(pf.issues), 1)
        self.assertEqual(
            pf.issues[0].issue_type, "unsupported_versioned_key_syntax"
        )
        self.assertEqual(pf.issues[0].key_candidate, "VERSIONED")
        self.assertTrue(pf.stats["had_bom"])
        self.assertEqual(pf.stats["line_ending"], "CRLF")


class CompositeIdentityTests(unittest.TestCase):
    """R-02 composite identity, duplicate preservation, cross-file separation."""

    def test_within_file_duplicates_preserved_paired_and_excess_reported(self):
        source_files = {
            "a.yml": (
                'l_english:\n'
                ' DUP: "one"\n'
                ' DUP: "two"\n'
                ' SAME: "same"\n'
                ' ONLY_SRC: "s"\n'
            )
        }
        vi_files = {
            "a.yml": (
                'l_english:\n'
                ' DUP: "one"\n'
                ' DUP: "DIFFERENT"\n'
                ' DUP: "third"\n'
                ' SAME: "same"\n'
                ' ONLY_VI: "v"\n'
            )
        }
        source_parsed, vi_parsed, recon = parse_trees(source_files, vi_files)

        src_dup = source_parsed["a.yml"].by_key["DUP"]
        vi_dup = vi_parsed["a.yml"].by_key["DUP"]
        self.assertEqual(
            [(e.value, e.occurrence_index, e.line_number) for e in src_dup],
            [("one", 0, 2), ("two", 1, 3)],
        )
        self.assertEqual(
            [(e.value, e.occurrence_index, e.line_number) for e in vi_dup],
            [("one", 0, 2), ("DIFFERENT", 1, 3), ("third", 2, 4)],
        )

        self.assertEqual(len(recon.matched_pairs), 3)
        self.assertEqual(len(recon.matched_unchanged_pairs), 2)
        self.assertEqual(len(recon.matched_changed_pairs), 1)
        self.assertEqual(recon.matched_changed_pairs[0][0].value, "two")
        self.assertEqual(recon.matched_changed_pairs[0][1].value, "DIFFERENT")
        self.assertEqual(
            [e.key for e in recon.source_only_entries], ["ONLY_SRC"]
        )
        self.assertEqual([e.key for e in recon.vi_only_entries], ["ONLY_VI"])
        self.assertEqual(recon.source_excess_entries, [])
        self.assertEqual(len(recon.vi_excess_entries), 1)
        self.assertEqual(recon.vi_excess_entries[0].value, "third")
        self.assertEqual(recon.vi_excess_entries[0].occurrence_index, 2)
        self.assertIn(("a.yml", "DUP"), recon.partial_count_mismatch_composites)

        source_dupes = audit.analyze_duplicates("SOURCE", source_parsed)
        vi_dupes = audit.analyze_duplicates("VI", vi_parsed)
        self.assertEqual(len(source_dupes), 1)
        self.assertEqual(source_dupes[0]["duplicate_type"], "WITHIN_FILE_DUPLICATE")
        self.assertEqual(source_dupes[0]["occurrence_count"], 2)
        self.assertEqual(vi_dupes[0]["occurrence_count"], 3)
        self.assertEqual(vi_dupes[0]["manual_review_required"], "YES")

        missing_rows, extra_rows = audit.classify_missing_and_extra(
            source_parsed, vi_parsed, recon
        )
        self.assertEqual(len(missing_rows), 1)
        self.assertEqual(
            missing_rows[0]["classification"], "SOURCE_ONLY_COMPOSITE"
        )
        excess_rows = [
            row for row in extra_rows
            if row["classification"] == "VI_EXCESS_OCCURRENCE_IN_MATCHED_COMPOSITE"
        ]
        self.assertEqual(len(excess_rows), 1)
        self.assertEqual(excess_rows[0]["occurrence_index"], 2)
        self.assertEqual(excess_rows[0]["vi_value"], "third")
        self.assertEqual(excess_rows[0]["confidence"], "HIGH")
        self.assertIn("not overwrite", excess_rows[0]["recommended_action"])

    def test_same_key_across_files_is_cross_file_reuse_not_duplicate(self):
        source_parsed, _, _ = parse_trees(
            {
                "a.yml": 'l_english:\n DUP: "a"\n',
                "b.yml": 'l_english:\n DUP: "b"\n',
            },
            {"a.yml": 'l_english:\n DUP: "x"\n'},
        )
        rows = audit.analyze_duplicates("SOURCE", source_parsed)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["duplicate_type"], "CROSS_FILE_KEY_REUSE")
        self.assertEqual(rows[0]["files"], "a.yml;b.yml")
        self.assertEqual(rows[0]["occurrence_count"], 2)
        composites = audit.build_composites(source_parsed)
        self.assertEqual(len(composites[("a.yml", "DUP")]), 1)
        self.assertEqual(len(composites[("b.yml", "DUP")]), 1)
        self.assertNotIn(("a.yml", "DUP"), composites[("b.yml", "DUP")])

    def test_cross_file_move_and_rename_candidates_are_separate(self):
        source_files = {
            "a.yml": (
                'l_english:\n'
                ' MOVED_KEY: "same"\n'
                ' EVENT_TITLE_OLD: "Event title"\n'
                ' TIED_VALUE_OLD: "tied"\n'
            )
        }
        vi_files = {
            "a.yml": (
                'l_english:\n'
                ' EVENT_TITLE_NEW: "Event title"\n'
                ' TIED_VALUE_NEW: "tied"\n'
                ' TIED_VALUE_NEW: "tied"\n'
            ),
            "b.yml": 'l_english:\n MOVED_KEY: "same"\n',
        }
        source_parsed, vi_parsed, recon = parse_trees(source_files, vi_files)

        cross_rows = audit.find_cross_file_relationships(
            source_parsed, vi_parsed, recon
        )
        self.assertEqual(len(cross_rows), 1)
        move = cross_rows[0]
        self.assertEqual(
            move["relationship_type"], "SAME_KEY_CROSS_FILE_MOVE_CANDIDATE"
        )
        self.assertEqual(move["key"], "MOVED_KEY")
        self.assertEqual(move["source_file"], "a.yml")
        self.assertEqual(move["vi_file"], "b.yml")
        self.assertEqual(move["manual_verification_required"], "YES")
        self.assertEqual(move["confidence"], "HIGH")
        self.assertIn("Requires manual verification", move["evidence"])

        candidates = audit.find_rename_replacement_candidates(recon)
        self.assertEqual(len(candidates), 2)
        by_source_key = {row["source_key"]: row for row in candidates}
        self.assertNotIn("MOVED_KEY", by_source_key)
        self.assertEqual(
            set(by_source_key), {"EVENT_TITLE_OLD", "TIED_VALUE_OLD"}
        )
        self.assertEqual(
            by_source_key["EVENT_TITLE_OLD"]["candidate_key"],
            "EVENT_TITLE_NEW",
        )
        unique = by_source_key["EVENT_TITLE_OLD"]
        self.assertEqual(unique["candidate_type"], "KEY_RENAME_OR_REPLACEMENT_CANDIDATE")
        self.assertEqual(unique["manual_verification_required"], "YES")
        self.assertIn(unique["confidence"], {"LOW", "MEDIUM", "HIGH"})
        self.assertEqual(unique["selection_status"], "UNIQUE_BEST_CANDIDATE")
        self.assertEqual(unique["tied_best_count"], 1)
        self.assertIn("candidate only", unique["evidence"])
        self.assertIn("manual verification required", unique["evidence"])
        self.assertGreaterEqual(float(unique["score"]), 0.65)

        tied = by_source_key["TIED_VALUE_OLD"]
        self.assertEqual(tied["candidate_key"], "TIED_VALUE_NEW")
        self.assertEqual(
            tied["selection_status"],
            "TIED_BEST_CANDIDATES_REQUIRE_MANUAL_SELECTION",
        )
        self.assertEqual(tied["tied_best_count"], 2)
        self.assertEqual(tied["manual_verification_required"], "YES")


class TokenReviewAndClassificationTests(unittest.TestCase):
    """R-03 token comparison by type/exact identity and review-only labels."""

    def test_token_comparison_multiset_order_and_exact_identity(self):
        source_files = {
            "a.yml": (
                'l_english:\n'
                ' UNCHANGED: "Exact $VALUE$ [Scope.Name]"\n'
                ' PURE_TRANSLATION: "Hello [Scope.Name] $A$ #bold Bold#!"\n'
                ' ORDER_ONLY: "First [Scope.A] then [Scope.B]"\n'
                ' TOKEN_MISSING: "Keep $VAR$ and [Scope.X] #bold text#!"\n'
                ' CASE_SENSITIVE: "$Var$ [scope.x]"\n'
                ' BRACKET: "Open [Scope.X"\n'
            )
        }
        vi_files = {
            "a.yml": (
                'l_english:\n'
                ' UNCHANGED: "Exact $VALUE$ [Scope.Name]"\n'
                ' PURE_TRANSLATION: "Xin chào [Scope.Name] $A$ #bold Đậm#!"\n'
                ' ORDER_ONLY: "Đầu tiên [Scope.B] rồi [Scope.A]"\n'
                ' TOKEN_MISSING: "Giữ [Scope.X]"\n'
                ' CASE_SENSITIVE: "$var$ [scope.x]"\n'
                ' BRACKET: "Open [Scope.X]]"\n'
            )
        }
        _, _, recon = parse_trees(source_files, vi_files)
        self.assertEqual(len(recon.matched_unchanged_pairs), 1)
        self.assertEqual(len(recon.matched_changed_pairs), 5)

        findings = audit.run_technical_review(recon)
        by_key: dict[str, list[dict]] = defaultdict(list)
        for finding in findings:
            by_key[finding["key"]].append(finding)

        self.assertNotIn("UNCHANGED", by_key)
        self.assertNotIn("PURE_TRANSLATION", by_key)

        order = by_key["ORDER_ONLY"]
        self.assertEqual(len(order), 1)
        self.assertEqual(order[0]["category"], "SCOPE_VARIABLE")
        self.assertEqual(order[0]["difference_type"], "ORDER_DIFFERENCE")
        self.assertEqual(order[0]["severity"], "INFO")
        self.assertEqual(
            order[0]["classification"], "TOKEN_ORDER_DIFFERENCE_REVIEW_ONLY"
        )
        self.assertEqual(order[0]["missing_tokens"], "[]")
        self.assertEqual(order[0]["extra_tokens"], "[]")
        self.assertIn("not classified as a defect", order[0]["description"])

        missing = by_key["TOKEN_MISSING"]
        self.assertEqual(
            {(f["category"], f["difference_type"], f["severity"]) for f in missing},
            {
                ("DOLLAR_PLACEHOLDER", "MISSING_IN_TARGET", "HIGH"),
                ("FORMAT_TAG", "MISSING_IN_TARGET", "HIGH"),
                ("FORMAT_TAG_CLOSE", "MISSING_IN_TARGET", "HIGH"),
            },
        )
        dollar_missing = next(
            f for f in missing if f["category"] == "DOLLAR_PLACEHOLDER"
        )
        self.assertEqual(
            json.loads(dollar_missing["missing_tokens"]), ["$VAR$"]
        )
        self.assertEqual(json.loads(dollar_missing["extra_tokens"]), [])
        self.assertEqual(
            dollar_missing["classification"], "TOKEN_DIFFERENCE_REQUIRES_REVIEW"
        )
        self.assertIn("Not a confirmed translation defect", dollar_missing["description"])

        case_rows = by_key["CASE_SENSITIVE"]
        self.assertEqual(len(case_rows), 1)
        case = case_rows[0]
        self.assertEqual(case["category"], "DOLLAR_PLACEHOLDER")
        self.assertEqual(case["difference_type"], "MISSING_AND_EXTRA_IN_TARGET")
        self.assertEqual(json.loads(case["missing_tokens"]), ["$Var$"])
        self.assertEqual(json.loads(case["extra_tokens"]), ["$var$"])

        bracket_rows = by_key["BRACKET"]
        self.assertIn(
            ("BRACKET_STRUCTURE", "STRUCTURE_DIFFERENCE"),
            {(f["category"], f["difference_type"]) for f in bracket_rows},
        )
        for finding in findings:
            self.assertIn(
                finding["classification"],
                {
                    "TOKEN_DIFFERENCE_REQUIRES_REVIEW",
                    "TOKEN_ORDER_DIFFERENCE_REVIEW_ONLY",
                },
            )
            self.assertNotIn("DEFECT", finding["classification"])

    def test_malformed_target_declaration_is_flagged_as_missing(self):
        source_files = {
            "events/DHE/flavor_fra_l_english.yml": (
                "l_english:\n"
                ' flavor_fra.14.title: "[target_character.GetNameWithNoTooltip]\'s Network"\n'
            )
        }
        vi_files = {
            "events/DHE/flavor_fra_l_english.yml": (
                "l_english:\n"
                ' flavor_fra.14.title: Mạng lưới của "[target_character.GetNameWithNoTooltip]" # comment\n'
            )
        }
        source_parsed, vi_parsed, recon = parse_trees(source_files, vi_files)
        vi_file = vi_parsed["events/DHE/flavor_fra_l_english.yml"]
        self.assertEqual(vi_file.entries, [])
        self.assertEqual(len(vi_file.issues), 1)
        self.assertEqual(vi_file.issues[0].issue_type, "malformed_unquoted_value")
        self.assertEqual(vi_file.issues[0].key_candidate, "flavor_fra.14.title")
        self.assertEqual(len(recon.matched_pairs), 0)
        self.assertEqual(len(recon.source_only_entries), 1)
        self.assertEqual(len(recon.vi_only_entries), 0)

        missing_rows, extra_rows = audit.classify_missing_and_extra(
            source_parsed, vi_parsed, recon
        )
        self.assertEqual(extra_rows, [])
        self.assertEqual(len(missing_rows), 1)
        row = missing_rows[0]
        self.assertEqual(
            row["classification"], "SOURCE_ONLY_TARGET_MALFORMED_DECLARATION"
        )
        self.assertEqual(row["confidence"], "HIGH")
        self.assertIn("malformed_unquoted_value", row["evidence"])
        self.assertIn("Repair target declaration", row["recommended_action"])

    def test_real_snapshot_parser_edge_cases(self):
        source_root = ROOT / "source"
        vi_root = ROOT / "Europa Universalis V Viet hoa"
        parser = audit.LocalizationParser()

        source_gov = parser.parse_file(
            source_root / "government_l_english.yml", source_root
        )
        source_by_key = {
            key: entries[0] for key, entries in source_gov.by_key.items()
        }
        self.assertEqual(
            source_by_key["SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT"].value,
            '"What is the Third Estate? Everything."',
        )
        self.assertEqual(
            source_by_key["SUBTAB_GOVERNMENT_VALUES_TT_FLAVOR_TEXT"].value,
            '"O tempora, o mores!"',
        )

        vi_gov = parser.parse_file(
            vi_root / "government_l_english.yml", vi_root
        )
        vi_by_key = {key: entries[0] for key, entries in vi_gov.by_key.items()}
        self.assertEqual(
            vi_by_key["SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT"].value,
            '"Tầng lớp thứ ba là gì? Tất cả mọi thứ."',
        )
        self.assertNotEqual(
            source_by_key["SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT"].value,
            vi_by_key["SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT"].value,
        )

        vi_fra = parser.parse_file(
            vi_root / "events/DHE/flavor_fra_l_english.yml", vi_root
        )
        malformed = [
            issue for issue in vi_fra.issues
            if issue.issue_type == "malformed_unquoted_value"
        ]
        self.assertEqual(
            [
                (issue.key_candidate, issue.line_number)
                for issue in malformed
            ],
            [("flavor_fra.14.title", 106), ("flavor_fra.15.title", 113)],
        )


class CheckedInReportConsistencyTests(unittest.TestCase):
    """Checks generated reports agree with the manifest and each other."""

    def test_checked_in_manifest_and_csv_reports_are_consistent(self):
        manifest_path = REPORT_DIR / "audit_manifest.json"
        self.assertTrue(manifest_path.is_file())
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

        self.assertEqual(manifest["audit_id"], "EU5VH-AUDIT-CORRECTION-001")
        self.assertEqual(
            manifest["parent_audit_commit"],
            "f69fceed3a027a1ce13df3a7ca60b3e3963a27ba",
        )
        self.assertTrue(
            all(manifest["consistency_checks"].values()),
            manifest["consistency_checks"],
        )
        self.assertTrue(manifest["source_manifest_verification"]["all_match"])

        identity = manifest["identity_reconciliation"]
        self.assertEqual(identity["source_occurrences"], 253404)
        self.assertEqual(identity["target_occurrences"], 220968)
        self.assertEqual(identity["matched_unchanged_occurrences"], 105359)
        self.assertEqual(identity["matched_source_changed_occurrences"], 113100)
        self.assertEqual(identity["source_only_occurrences"], 34945)
        self.assertEqual(identity["target_only_occurrences"], 2509)
        self.assertEqual(
            identity["matched_occurrence_pairs"]
            + identity["source_only_occurrences"]
            + identity["source_excess_occurrences_in_matched_composites"],
            identity["source_occurrences"],
        )
        self.assertEqual(
            identity["matched_occurrence_pairs"]
            + identity["target_only_occurrences"]
            + identity["target_excess_occurrences_in_matched_composites"],
            identity["target_occurrences"],
        )

        row_counts = {}
        for filename, expected_rows in manifest["report_data_rows"].items():
            path = REPORT_DIR / filename
            self.assertTrue(path.is_file(), filename)
            with path.open(encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle)
                rows = list(reader)
            row_counts[filename] = len(rows)
            self.assertEqual(len(rows), expected_rows, filename)

        self.assertEqual(
            row_counts["02_MISSING_KEYS.csv"],
            identity["source_only_occurrences"]
            + identity["source_excess_occurrences_in_matched_composites"],
        )
        self.assertEqual(
            row_counts["03_EXTRA_KEYS.csv"],
            identity["target_only_occurrences"]
            + identity["target_excess_occurrences_in_matched_composites"],
        )
        self.assertEqual(
            row_counts["04_RENAMED_REPLACED_CANDIDATES.csv"],
            manifest["rename_replacement_candidates"]["candidate_rows"],
        )
        self.assertEqual(
            row_counts["05_TECHNICAL_MISMATCHES.csv"],
            manifest["technical_token_review"]["finding_rows_total"],
        )
        self.assertEqual(
            row_counts["09_CROSS_FILE_KEY_RELATIONSHIPS.csv"],
            manifest["cross_file_key_relationships"]["same_key_file_move_candidates"],
        )
        self.assertEqual(
            row_counts["11_PARSE_ISSUES.csv"],
            manifest["parse_issues"]["total_rows"],
        )
        self.assertEqual(row_counts["10_DUPLICATE_ANALYSIS.csv"], 0)

        with (REPORT_DIR / "04_RENAMED_REPLACED_CANDIDATES.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            candidates = list(csv.DictReader(handle))
        self.assertTrue(
            all(row["manual_verification_required"] == "YES" for row in candidates)
        )

        with (REPORT_DIR / "05_TECHNICAL_MISMATCHES.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            findings = list(csv.DictReader(handle))
        order_only = [
            row for row in findings if row["difference_type"] == "ORDER_DIFFERENCE"
        ]
        self.assertEqual(
            len(order_only),
            manifest["technical_token_review"]["order_only_rows"],
        )
        self.assertTrue(all(row["severity"] == "INFO" for row in order_only))
        self.assertTrue(
            all(
                row["classification"]
                in {
                    "TOKEN_DIFFERENCE_REQUIRES_REVIEW",
                    "TOKEN_ORDER_DIFFERENCE_REVIEW_ONLY",
                }
                for row in findings
            )
        )

        with (REPORT_DIR / "01_FILE_CLASSIFICATION.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            file_rows = list(csv.DictReader(handle))
        file_counts = manifest["file_counts"]
        self.assertEqual(len(file_rows), file_counts["source_files"] + file_counts["files_vi_only"])
        statuses = defaultdict(int)
        for row in file_rows:
            statuses[row["status"]] += 1
        self.assertEqual(statuses["BOTH"], file_counts["files_both"])
        self.assertEqual(statuses["SOURCE_ONLY"], file_counts["files_source_only"])
        self.assertEqual(statuses["VIETNAMESE_ONLY"], file_counts["files_vi_only"])

        with (REPORT_DIR / "11_PARSE_ISSUES.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            issues = list(csv.DictReader(handle))
        self.assertEqual(
            [(row["scope"], row["issue_type"]) for row in issues],
            [
                ("VI", "malformed_unquoted_value"),
                ("VI", "malformed_unquoted_value"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
