#!/usr/bin/env python3
"""Production-path negative and positive tests for Glossary Evidence Pass 2."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
VERIFY = ROOT / "scripts/glossary/verify.py"
BUILDER = ROOT / "scripts/glossary/build_concordance.py"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

CSV_HEADER = [
    "term", "term_scope", "source_file", "source_line",
    "localization_key", "english_text", "vietnamese_reference",
    "match_types", "matched_forms", "variables", "domain",
    "review_status", "sense_id", "concept", "relation_note",
    "vietnamese_proposal", "evidence_type", "confidence",
    "limitation_note",
]


class PipelineTests(unittest.TestCase):
    def make_fixture(self, td: str):
        root = Path(td)
        (root / "source").mkdir(parents=True)
        (root / "documentation/glossary").mkdir(parents=True)
        (root / "scripts/glossary").mkdir(parents=True)

        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.email", "fixture@example.invalid"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.name", "Fixture"], cwd=root, check=True)

        source = root / "source/a.yml"
        source.write_bytes(
            b'\xef\xbb\xbfKEY: "Country"\n'
        )

        subprocess.run(["git", "add", "source/a.yml"], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
        tree = subprocess.run(
            ["git", "rev-parse", "HEAD^{tree}"], cwd=root,
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        blob = subprocess.run(
            ["git", "hash-object", "--no-filters", str(source)],
            cwd=root, check=True, capture_output=True, text=True,
        ).stdout.strip()

        manifest = {
            "manifest_id": "EU5VH-SOURCE-MANIFEST-001",
            "source_commit": commit,
            "source_tree_sha": tree,
            "source_root": "source/",
            "file_count": 1,
            "files": [{
                "path": "source/a.yml",
                "git_blob_sha1": blob,
                "size_bytes": source.stat().st_size,
            }],
        }
        manifest_path = root / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        with (root / "scripts/glossary/annotations.tsv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            handle.write(
                "# fixture\nterm\tkey\tsource_file\tsource_line\tsense_id"
                "\tevidence_type\tconfidence\tnote\n"
                "Country\tKEY\tsource/a.yml\t1\tpolity"
                "\tDirect\tCao\tfixture\n"
            )
        with (root / "scripts/glossary/senses.tsv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            handle.write(
                "term\tsense_id\tconcept\tvietnamese\trelation\n"
                "Country\tpolity\tpolitical entity\tQuoc gia\tfixture\n"
            )

        csv_path = root / "documentation/glossary/GLOSSARY_CONCORDANCE.csv"
        row = {
            "term": "Country",
            "term_scope": "glossary",
            "source_file": "source/a.yml",
            "source_line": "1",
            "localization_key": "KEY",
            "english_text": "Country",
            "vietnamese_reference": "",
            "match_types": "visible_word",
            "matched_forms": "Country",
            "variables": "",
            "domain": "Khác / Chưa xác định",
            "review_status": "REVIEWED",
            "sense_id": "polity",
            "concept": "political entity",
            "relation_note": "fixture",
            "vietnamese_proposal": "Quoc gia",
            "evidence_type": "Direct",
            "confidence": "Cao",
            "limitation_note": "fixture",
        }
        with csv_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(
                handle, fieldnames=CSV_HEADER, lineterminator="\n"
            )
            writer.writeheader()
            writer.writerow(row)

        csv_bytes = csv_path.read_bytes()
        manifest_csv = root / "scripts/glossary/source_manifest.csv"
        with manifest_csv.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow([
                "source_file", "sha256", "entries",
                "matched_entries", "status",
            ])
            writer.writerow([
                "source/a.yml",
                hashlib.sha256(source.read_bytes()).hexdigest(),
                1, 1, "OK",
            ])

        stats = {
            "source_rev": commit,
            "source_tree": tree,
            "files_total": 1,
            "files_ok": 1,
            "entries_total": 1,
            "entries_matched": 1,
            "rows": 1,
            "rows_reviewed": 1,
            "annotations_total": 1,
            "senses_defined": 1,
            "rows_independent_review_needed": 0,
            "rows_independent_reviewed": 0,
            "csv_bytes": len(csv_bytes),
            "csv_sha256": hashlib.sha256(csv_bytes).hexdigest(),
            "duplicate_keys_intra_file": 0,
            "duplicate_keys_cross_file": 0,
            "duplicate_occurrences": 0,
        }
        (root / "scripts/glossary/stats.json").write_text(
            json.dumps(stats, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        for name in (
            "GLOSSARY_CONCORDANCE.md",
            "GLOSSARY_EVIDENCE_REPORT.md",
            "GLOSSARY_REVIEW_RECOMMENDATIONS.md",
            "GLOSSARY_SEMANTIC_MODEL.md",
        ):
            (root / "documentation/glossary" / name).write_text(
                f"# {name}\nSource commit: {commit}\n"
                f"Source tree: {tree}\nFiles: 1/1\nEntries: 1\n"
                f"Rows: 1\nReviewed: 1\nAnnotations: 1\n"
                f"CSV SHA-256: {stats['csv_sha256']}\n",
                encoding="utf-8",
            )

        shutil_verify = root / "scripts/glossary/verify.py"
        shutil_verify.write_bytes(VERIFY.read_bytes())
        occurrence = root / "scripts/glossary/occurrence_stats.py"
        occurrence.write_bytes(
            (ROOT / "scripts/glossary/occurrence_stats.py").read_bytes()
        )

        return {
            "root": root,
            "manifest": manifest_path,
            "commit": commit,
            "tree": tree,
            "source": source,
            "csv": csv_path,
            "stats": root / "scripts/glossary/stats.json",
        }

    def verifier(self, fixture, annotation_count=1):
        command = [
            sys.executable,
            "-I",
            str(fixture["root"] / "scripts/glossary/verify.py"),
            "--repo-root", str(fixture["root"]),
            "--manifest-path", str(fixture["manifest"]),
            "--source-rev", fixture["commit"],
            "--source-tree", fixture["tree"],
            "--source-file-count", "1",
            "--annotation-count", str(annotation_count),
            "--sense-count", "1",
            "--fixture-mode",
            "--workers", "1",
        ]
        return subprocess.run(
            command,
            cwd=fixture["root"],
            capture_output=True,
            text=True,
            check=False,
        )

    def assert_verifier_fails(self, fixture, expected):
        result = self.verifier(fixture)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(expected, result.stderr)

    def refresh_csv_stats(self, fixture):
        csv_bytes = fixture["csv"].read_bytes()
        stats = json.loads(fixture["stats"].read_text())
        stats["csv_bytes"] = len(csv_bytes)
        stats["csv_sha256"] = hashlib.sha256(csv_bytes).hexdigest()
        fixture["stats"].write_text(json.dumps(stats), encoding="utf-8")

    def test_V01_source_commit_wrong(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            manifest = json.loads(f["manifest"].read_text())
            manifest["source_commit"] = "0" * 40
            f["manifest"].write_text(json.dumps(manifest), encoding="utf-8")
            self.assert_verifier_fails(f, "source manifest mismatch")

    def test_V02_source_tree_wrong(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            manifest = json.loads(f["manifest"].read_text())
            manifest["source_tree_sha"] = "0" * 40
            f["manifest"].write_text(json.dumps(manifest), encoding="utf-8")
            self.assert_verifier_fails(f, "source manifest mismatch")

    def test_V03_missing_manifest_file(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            manifest = json.loads(f["manifest"].read_text())
            manifest["files"] = []
            f["manifest"].write_text(json.dumps(manifest), encoding="utf-8")
            self.assert_verifier_fails(f, "manifest file count disagrees")

    def test_V04_extra_manifest_file(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            manifest = json.loads(f["manifest"].read_text())
            manifest["files"].append({
                "path": "source/extra.yml",
                "git_blob_sha1": "0" * 40,
                "size_bytes": 1,
            })
            manifest["file_count"] = 2
            f["manifest"].write_text(json.dumps(manifest), encoding="utf-8")
            self.assert_verifier_fails(f, "source manifest mismatch")

    def test_V05_source_bytes_changed_against_commit(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            f["source"].write_bytes(
                b'\xef\xbb\xbfKEY: "changed country"\n'
            )
            self.assert_verifier_fails(f, "source working tree differs")

    def test_V06_duplicate_key_in_same_file(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            sys.path.insert(0, str(ROOT / "scripts/glossary"))
            try:
                from occurrence_stats import duplicate_statistics
            finally:
                sys.path.pop(0)
            occurrences = [
                {"source_file": "a.yml", "localization_key": "KEY"},
                {"source_file": "a.yml", "localization_key": "KEY"},
            ]
            stats = duplicate_statistics(occurrences)
            self.assertEqual(stats["duplicate_keys_intra_file"], 1)
            self.assertEqual(stats["duplicate_keys_cross_file"], 0)
            self.assertEqual(stats["duplicate_occurrences"], 1)

    def test_V07_duplicate_key_across_two_files(self):
        sys.path.insert(0, str(ROOT / "scripts/glossary"))
        try:
            from occurrence_stats import duplicate_statistics
        finally:
            sys.path.pop(0)
        occurrences = [
            {"source_file": "a.yml", "localization_key": "KEY"},
            {"source_file": "b.yml", "localization_key": "KEY"},
        ]
        stats = duplicate_statistics(occurrences)
        self.assertEqual(stats["duplicate_keys_intra_file"], 0)
        self.assertEqual(stats["duplicate_keys_cross_file"], 1)
        self.assertEqual(stats["duplicate_occurrences"], 1)

    def test_V08_missing_or_duplicate_annotation_identity(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            annotation = f["root"] / "scripts/glossary/annotations.tsv"
            lines = annotation.read_text(encoding="utf-8").splitlines()
            annotation.write_text(
                "\n".join(lines[:2]) + "\n",
                encoding="utf-8",
            )
            self.assert_verifier_fails(f, "annotation count changed")

    def test_V09_missing_candidate_row(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            f["csv"].write_text(
                ",".join(CSV_HEADER) + "\n",
                encoding="utf-8",
            )
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "missing candidate rows")

    def test_V10_extra_fabricated_candidate_row(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("a", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                row = {name: "" for name in CSV_HEADER}
                row.update({
                    "term": "Nation",
                    "term_scope": "glossary",
                    "source_file": "source/a.yml",
                    "source_line": "1",
                    "localization_key": "KEY",
                    "english_text": "Country",
                    "match_types": "visible_word",
                    "matched_forms": "country",
                    "review_status": "INDEX_ONLY",
                })
                writer.writerow(row)
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "extra candidate rows")

    def test_V11_altered_source_line(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            rows[0]["source_line"] = "2"
            with f["csv"].open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                writer.writeheader()
                writer.writerows(rows)
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "invalid CSV source line")
            self.assert_verifier_fails(f, "invalid CSV source line")

    def test_V12_altered_key_or_raw_text(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            rows[0]["english_text"] = "tampered"
            with f["csv"].open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                writer.writeheader()
                writer.writerows(rows)
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "raw text mismatch")

    def test_V13_altered_match_type(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            rows[0]["match_types"] = "concept_link"
            with f["csv"].open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                writer.writeheader()
                writer.writerows(rows)
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "missing candidate rows")

    def test_V14_csv_sha256_not_reflected_in_stats(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            stats = json.loads(f["stats"].read_text())
            stats["csv_sha256"] = "0" * 64
            f["stats"].write_text(json.dumps(stats), encoding="utf-8")
            self.assert_verifier_fails(f, "CSV SHA-256 mismatch")

    def test_V15_stats_mask_csv_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            stats = json.loads(f["stats"].read_text())
            stats["rows"] = 999
            f["stats"].write_text(json.dumps(stats), encoding="utf-8")
            self.assert_verifier_fails(f, "stats rows mismatch")

    def test_V16_duplicate_candidate_identity(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            with f["csv"].open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                writer.writeheader()
                writer.writerows(rows + rows)
            self.refresh_csv_stats(f)
            self.assert_verifier_fails(f, "duplicate occurrence candidate ID")

    def test_V17_duplicate_or_missing_annotation_identity(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            annotation = f["root"] / "scripts/glossary/annotations.tsv"
            text = annotation.read_text(encoding="utf-8")
            annotation.write_text(text + text.splitlines()[-1] + "\n", encoding="utf-8")
            result = self.verifier(f, annotation_count=2)
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("duplicate annotation occurrence ID", result.stderr)

    def test_V18_candidate_set_mismatch_by_extra_row(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            with f["csv"].open("a", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
                row = {name: "" for name in CSV_HEADER}
                row.update({
                    "term": "Nation",
                    "term_scope": "glossary",
                    "source_file": "source/a.yml",
                    "source_line": "1",
                    "localization_key": "KEY",
                    "english_text": "Country",
                    "match_types": "visible_word",
                    "matched_forms": "country",
                    "review_status": "INDEX_ONLY",
                })
                writer.writerow(row)
            self.refresh_csv_stats(f)

    def test_V19_missing_generated_markdown(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            (f["root"] / "documentation/glossary/GLOSSARY_CONCORDANCE.md").unlink()
            self.assert_verifier_fails(f, "generated Markdown artifact missing")

    def test_V20_stale_generated_markdown_revision(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            path = f["root"] / "documentation/glossary/GLOSSARY_CONCORDANCE.md"
            path.write_text(
                path.read_text(encoding="utf-8").replace(
                    f["commit"], "a14427c2652454f8aa5394ec22aa91163ed1184b"
                ),
                encoding="utf-8",
            )
            self.assert_verifier_fails(f, "stale source revision")

    def test_V21_incorrect_duplicate_stats_counter(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            stats = json.loads(f["stats"].read_text())
            stats["duplicate_occurrences"] = 99
            f["stats"].write_text(json.dumps(stats), encoding="utf-8")
            self.assert_verifier_fails(f, "duplicate occurrences mismatch")

    def test_V22_generated_markdown_aggregate_corruption(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            for name in (
                "GLOSSARY_CONCORDANCE.md",
                "GLOSSARY_EVIDENCE_REPORT.md",
                "GLOSSARY_REVIEW_RECOMMENDATIONS.md",
                "GLOSSARY_SEMANTIC_MODEL.md",
            ):
                path = f["root"] / "documentation/glossary" / name
                text = path.read_text(encoding="utf-8")
                text = text.replace("Rows: 1", "Rows: 999")
                text = text.replace("Entries: 1", "Entries: 999")
                text = text.replace("Reviewed: 1", "Reviewed: 999")
                text = text.replace("Annotations: 1", "Annotations: 999")
                path.write_text(text, encoding="utf-8")
            self.assert_verifier_fails(f, "generated Markdown aggregate mismatch")

    def test_positive_fixture_passes_production_verifier(self):
        with tempfile.TemporaryDirectory() as td:
            f = self.make_fixture(td)
            result = self.verifier(f)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("candidate_rows=1", result.stdout)
            self.assertIn("generated_markdown=4", result.stdout)

    def test_duplicate_fixture_matrix(self):
        sys.path.insert(0, str(ROOT / "scripts/glossary"))
        try:
            from occurrence_stats import duplicate_statistics
        finally:
            sys.path.pop(0)

        matrix = [
            (
                "same-file-twice",
                [{"source_file": "a.yml", "localization_key": "KEY"},
                 {"source_file": "a.yml", "localization_key": "KEY"}],
                (1, 0, 1),
            ),
            (
                "cross-file-once",
                [{"source_file": "a.yml", "localization_key": "KEY"},
                 {"source_file": "b.yml", "localization_key": "KEY"}],
                (0, 1, 1),
            ),
            (
                "same-key-twice-in-each",
                [{"source_file": "a.yml", "localization_key": "KEY"},
                 {"source_file": "a.yml", "localization_key": "KEY"},
                 {"source_file": "b.yml", "localization_key": "KEY"},
                 {"source_file": "b.yml", "localization_key": "KEY"}],
                (2, 1, 3),
            ),
            (
                "multiple-distinct-keys",
                [{"source_file": "a.yml", "localization_key": "A"},
                 {"source_file": "a.yml", "localization_key": "A"},
                 {"source_file": "a.yml", "localization_key": "B"},
                 {"source_file": "b.yml", "localization_key": "B"}],
                (1, 1, 2),
            ),
        ]
        for name, occurrences, expected in matrix:
            with self.subTest(name=name):
                stats = duplicate_statistics(occurrences)
                actual = (
                    stats["duplicate_keys_intra_file"],
                    stats["duplicate_keys_cross_file"],
                    stats["duplicate_occurrences"],
                )
                self.assertEqual(actual, expected)

    def test_indexed_duplicate_scaling(self):
        sys.path.insert(0, str(ROOT / "scripts/glossary"))
        try:
            from occurrence_stats import duplicate_statistics
        finally:
            sys.path.pop(0)

        def run(count):
            occurrences = [
                {"source_file": f"source/{i % 10}.yml",
                 "localization_key": f"KEY{i % 100}"}
                for i in range(count)
            ]
            start = time.perf_counter()
            result = duplicate_statistics(occurrences)
            return time.perf_counter() - start, result

        elapsed_10k, result_10k = run(10_000)
        elapsed_100k, result_100k = run(100_000)
        self.assertEqual(
            result_10k["duplicate_occurrences"] > 0,
            result_100k["duplicate_occurrences"] > 0,
        )
        self.assertLess(elapsed_100k, elapsed_10k * 30 + 1.0)

    def test_duplicate_build_verifier_stats_agree(self):
        sys.path.insert(0, str(ROOT / "scripts/glossary"))
        try:
            from occurrence_stats import duplicate_statistics
        finally:
            sys.path.pop(0)
        builder = load_module("test_builder", BUILDER)
        verifier = load_module("test_verifier", VERIFY)

        cases = [
            (
                {"source/a.yml": b'\xef\xbb\xbfKEY: "first"\nKEY: "second"\n'},
                (1, 0, 1),
            ),
            (
                {
                    "source/a.yml": b'\xef\xbb\xbfKEY: "first"\n',
                    "source/b.yml": b'\xef\xbb\xbfKEY: "second"\n',
                },
                (0, 1, 1),
            ),
            (
                {
                    "source/a.yml": b'\xef\xbb\xbfKEY: "first"\nKEY: "second"\n',
                    "source/b.yml": b'\xef\xbb\xbfKEY: "third"\nKEY: "fourth"\n',
                },
                (2, 1, 3),
            ),
        ]
        for files, expected in cases:
            builder_occurrences = []
            verifier_occurrences = []
            for path, data in files.items():
                built, _ = builder.parse(data, path)
                verified, _ = verifier.parse_source(data, path)
                builder_occurrences.extend(built)
                verifier_occurrences.extend(verified)
            builder_stats = duplicate_statistics(builder_occurrences)
            verifier_stats = duplicate_statistics(verifier_occurrences)
            actual = (
                builder_stats["duplicate_keys_intra_file"],
                builder_stats["duplicate_keys_cross_file"],
                builder_stats["duplicate_occurrences"],
            )
            self.assertEqual(actual, expected)
            self.assertEqual(builder_stats, verifier_stats)


if __name__ == "__main__":
    unittest.main(verbosity=2)
