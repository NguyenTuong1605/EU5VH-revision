#!/usr/bin/env python3

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tests" / "build_missing_key_queue.py"
SPEC = importlib.util.spec_from_file_location("build_missing_key_queue", SCRIPT)
QUEUE_MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(QUEUE_MODULE)


class MissingKeyQueueTests(unittest.TestCase):
    def test_classifies_by_file_family_with_explicit_priorities(self):
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key(
                "interfaces_l_english.yml",
                "Click to continue",
            )[:2],
            ("ui", "P1"),
        )
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key(
                "events/DHE/flavor_eng_l_english.yml",
                "A narrative string",
            )[:2],
            ("event", "P2"),
        )
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key(
                "location_names/location_names_l_english.yml",
                "Lutetia",
            )[:2],
            ("names_places_dynamic", "P3"),
        )
        for path in (
            "province_names_l_english.yml",
            "region_names_l_english.yml",
            "ship_names_l_english.yml",
            "dynasty_names_l_english.yml",
            "scripted_geography_names_l_english.yml",
        ):
            with self.subTest(path=path):
                self.assertEqual(
                    QUEUE_MODULE.classify_missing_key(path, "A name")[:2],
                    ("names_places_dynamic", "P3"),
                )
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key(
                "localization_commands_l_english.yml",
                "A command description",
            )[:2],
            ("technical_structural", "P3"),
        )
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key(
                "effects_l_english.yml",
                "$VALUE$",
            )[:2],
            ("technical_structural", "P3"),
        )
        self.assertEqual(
            QUEUE_MODULE.classify_missing_key("unclassified.yml", "Some text")[:2],
            ("needs_triage", "P2"),
        )

    def test_queue_preserves_all_missing_keys_and_batches_within_limit(self):
        audit = {
            "source_commit_sha": "source",
            "source_tree_sha": "tree",
            "report_commit_sha": "head",
            "key_missing": [
                {
                    "file": "interfaces_l_english.yml",
                    "key": f"KEY_{index:03d}",
                    "source_line": index,
                    "source_value": f"Source {index}",
                }
                for index in range(103)
            ],
            "file_extra": ["events/diplomacy/extra.yml"],
        }
        manifest = {
            "files": [
                {"path": "source/interfaces_l_english.yml"},
                {"path": "source/actions_l_english.yml"},
            ]
        }
        queue, batches, files, scope = QUEUE_MODULE.build_queue(audit, manifest)
        self.assertEqual(len(queue), 103)
        self.assertEqual(sum(int(batch["key_count"]) for batch in batches), 103)
        self.assertTrue(all(int(batch["key_count"]) <= QUEUE_MODULE.BATCH_SIZE for batch in batches))
        self.assertEqual(len(files), 1)
        self.assertEqual(len(scope["files"]), 3)
        self.assertEqual(
            scope["files"][-1]["scope"],
            "OUT_OF_SCOPE_PENDING_DISPOSITION",
        )
        self.assertTrue(all(row["status"] == "TODO" for row in queue))
        self.assertTrue(all(row["review_status"] == "PENDING" for row in queue))


if __name__ == "__main__":
    unittest.main()
