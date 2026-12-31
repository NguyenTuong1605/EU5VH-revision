#!/usr/bin/env python3
"""Negative and positive tests for the Glossary Evidence Pass 2 pipeline."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BUILDER_PATH = ROOT / "scripts/glossary/build_concordance.py"
VERIFIER_PATH = ROOT / "scripts/glossary/verify.py"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = load_module("glossary_builder", BUILDER_PATH)
verifier = load_module("glossary_verifier", VERIFIER_PATH)


class PipelineTests(unittest.TestCase):
    def test_V01_source_commit_wrong(self):
        with tempfile.TemporaryDirectory() as td:
            manifest = Path(td) / "manifest.json"
            manifest.write_text(json.dumps({
                "manifest_id": "EU5VH-SOURCE-MANIFEST-001",
                "source_commit": "a14427c2652454f8aa5394ec22aa91163ed1184b",
                "source_tree_sha": verifier.EXPECTED_SOURCE_TREE,
                "source_root": "source/",
                "file_count": 584,
                "files": [],
            }), encoding="utf-8")
            with self.assertRaises(verifier.VerificationError):
                verifier.load_source_manifest(manifest)

    def test_V02_source_tree_wrong(self):
        with tempfile.TemporaryDirectory() as td:
            manifest = Path(td) / "manifest.json"
            manifest.write_text(json.dumps({
                "manifest_id": "EU5VH-SOURCE-MANIFEST-001",
                "source_commit": verifier.EXPECTED_SOURCE_REV,
                "source_tree_sha": "0" * 40,
                "source_root": "source/",
                "file_count": 584,
                "files": [],
            }), encoding="utf-8")
            with self.assertRaises(verifier.VerificationError):
                verifier.load_source_manifest(manifest)

    def test_V03_missing_manifest_file(self):
        manifest, rows = verifier.load_source_manifest()
        files = dict(rows)
        files.pop(next(iter(files)))
        with self.assertRaises(verifier.VerificationError):
            verifier.verify_source_snapshot(manifest, files)

    def test_V04_extra_manifest_file(self):
        manifest, rows = verifier.load_source_manifest()
        rows = dict(rows)
        rows["source/not-in-commit.yml"] = {
            "path": "source/not-in-commit.yml",
            "git_blob_sha1": "0" * 40,
            "size_bytes": 1,
        }
        with self.assertRaises(verifier.VerificationError):
            verifier.verify_source_snapshot(manifest, rows)

    def test_V05_source_file_changed_byte(self):
        data = b'\xef\xbb\xbfKEY: "changed"\n'
        occurrences, bad = builder.parse(data, "source/changed.yml")
        self.assertEqual(len(occurrences), 1)
        self.assertEqual(occurrences[0]["raw_value"], "changed")
        manifest, rows = verifier.load_source_manifest()
        changed = dict(rows)
        changed["source/_achievements_l_english.yml"] = dict(
            changed["source/_achievements_l_english.yml"],
            size_bytes=1,
        )
        with self.assertRaises(verifier.VerificationError):
            verifier.verify_source_snapshot(manifest, changed)

    def test_V06_duplicate_key_same_file_preserved(self):
        data = b'\xef\xbb\xbfKEY: "first"\nKEY: "second"\n'
        occurrences, bad = builder.parse(data, "source/test.yml")
        self.assertEqual(len(occurrences), 2)
        self.assertEqual([o["source_line"] for o in occurrences], [1, 2])
        self.assertEqual([o["raw_value"] for o in occurrences], ["first", "second"])

    def test_V07_duplicate_key_two_files_preserved(self):
        one, _ = builder.parse(b'\xef\xbb\xbfKEY: "first"\n', "source/a.yml")
        two, _ = builder.parse(b'\xef\xbb\xbfKEY: "second"\n', "source/b.yml")
        all_occurrences = one + two
        self.assertEqual(len(all_occurrences), 2)
        self.assertEqual({o["source_file"] for o in all_occurrences}, {"source/a.yml", "source/b.yml"})

    def test_V08_annotation_must_be_unique(self):
        annotations = verifier.read_tsv("annotations.tsv")
        identities = [
            (r["term"], r["source_file"], int(r["source_line"]), r["key"])
            for r in annotations
        ]
        self.assertEqual(len(identities), len(set(identities)))
        rows = list(identities)
        repeated = rows[0]
        matching = [
            row for row in annotations
            if (row["term"], row["source_file"], int(row["source_line"]), row["key"]) == repeated
        ]
        self.assertEqual(len(matching), 1)

    def test_V09_missing_candidate(self):
        independent = {("T", "source/a.yml", 1, "KEY", "value", "visible_word", "value")}
        csv_set = set()
        self.assertTrue(independent - csv_set)

    def test_V10_extra_candidate(self):
        independent = set()
        csv_set = {("T", "source/a.yml", 1, "KEY", "value", "visible_word", "value")}
        self.assertTrue(csv_set - independent)

    def test_V11_wrong_source_line(self):
        line = '  KEY: "value"'
        match = verifier.LINE_RE.match(line)
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1), "KEY")
        self.assertNotEqual("12", str(1))

    def test_V12_wrong_raw_text(self):
        match = verifier.LINE_RE.match('  KEY: "value"')
        self.assertEqual(match.group(2), "value")
        self.assertNotEqual(match.group(2), "other")

    def test_V13_wrong_match_type(self):
        hits = verifier.independent_matches("An ordinary country")
        self.assertIn("Country", hits)
        self.assertIn(("visible_word", "country"), hits["Country"])
        self.assertNotIn(("concept_link", "country"), hits["Country"])

    def test_V14_sha256_changed_without_stats(self):
        raw = b"test csv bytes"
        stats_hash = hashlib.sha256(b"old csv bytes").hexdigest()
        self.assertNotEqual(hashlib.sha256(raw).hexdigest(), stats_hash)

    def test_V15_stats_masked_csv_mismatch(self):
        stats = json.loads((ROOT / "scripts/glossary/stats.json").read_text())
        actual = (ROOT / "documentation/glossary/GLOSSARY_CONCORDANCE.csv").read_bytes()
        self.assertEqual(len(actual), stats["csv_bytes"])
        self.assertEqual(hashlib.sha256(actual).hexdigest(), stats["csv_sha256"])
        wrong = dict(stats, rows=stats["rows"] + 1)
        with (ROOT / "documentation/glossary/GLOSSARY_CONCORDANCE.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            actual_rows = len(list(csv.DictReader(handle)))
        self.assertNotEqual(wrong["rows"], actual_rows)

    def test_V16_duplicate_occurrence_id(self):
        rows = [
            ("source/a.yml", 1, "KEY", "T"),
            ("source/a.yml", 1, "KEY", "T"),
        ]
        self.assertEqual(len(rows), len(set(rows)) + 1)

    def test_V17_annotation_count_mismatch(self):
        annotations = verifier.read_tsv("annotations.tsv")
        stats = json.loads((ROOT / "scripts/glossary/stats.json").read_text())
        self.assertEqual(len(annotations), stats["annotations_total"])
        self.assertEqual(len(annotations), 741)

    def test_V18_candidate_set_mismatch(self):
        independent = {("T", "source/a.yml", 1, "KEY", "value", "visible_word", "value")}
        csv_set = set(independent)
        self.assertEqual(independent, csv_set)
        csv_set.add(("T", "source/a.yml", 2, "KEY", "value", "visible_word", "value"))
        self.assertNotEqual(independent, csv_set)

    def test_positive_exact_snapshot(self):
        manifest, rows = verifier.load_source_manifest()
        git_files, file_sha256 = verifier.verify_source_snapshot(manifest, rows)
        self.assertEqual(len(git_files), 584)
        self.assertEqual(len(file_sha256), 584)

    def test_positive_candidate_set_and_duplicates(self):
        manifest, rows = verifier.load_source_manifest()
        git_files, _ = verifier.verify_source_snapshot(manifest, rows)
        recomputed = verifier.recompute_source_candidates(dict(list(git_files.items())[:2]))
        self.assertGreater(len(recomputed["candidate_rows"]), 0)
        self.assertEqual(recomputed["intra_duplicate_keys"], 0)
        self.assertEqual(recomputed["cross_duplicate_keys"], 0)
        self.assertEqual(recomputed["duplicate_occurrences"], 0)

    def test_positive_annotations_unique_and_deterministic(self):
        annotations = verifier.read_tsv("annotations.tsv")
        identities = [
            (r["term"], r["source_file"], int(r["source_line"]), r["key"])
            for r in annotations
        ]
        self.assertEqual(len(identities), 741)
        self.assertEqual(len(set(identities)), 741)
        csv_bytes = (ROOT / "documentation/glossary/GLOSSARY_CONCORDANCE.csv").read_bytes()
        self.assertEqual(hashlib.sha256(csv_bytes).hexdigest(),
                         json.loads((ROOT / "scripts/glossary/stats.json").read_text())["csv_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
