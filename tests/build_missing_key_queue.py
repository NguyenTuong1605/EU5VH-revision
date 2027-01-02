#!/usr/bin/env python3
"""Build a review queue for source keys missing from the translation."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAMES_PATH_PARTS = (
    "character_names",
    "country_names",
    "location_names",
    "government_names",
    "province_names",
    "region_names",
    "wasteland_names",
    "ship_names",
    "dynasty_names",
    "name_structs",
    "scripted_country_names",
    "scripted_geography_names",
)
TECHNICAL_PATH_PARTS = (
    "customizable_localization",
    "localization_commands",
    "generic_custom_loc_strings",
    "scripted_effects",
    "scripted_lists",
    "scripted_relations",
    "scripted_triggers",
    "tooltip_structs",
    "qa_debug/",
    "ui_library",
    "triggers_l_english",
    "effects_l_english",
)
UI_FILES = {
    "_achievements_l_english.yml",
    "_debug_l_english.yml",
    "alerts_l_english.yml",
    "game_concepts_l_english.yml",
    "hints_l_english.yml",
    "interfaces_l_english.yml",
    "messages_l_english.yml",
    "tutorial_l_english.yml",
}
GAMEPLAY_FILES = {
    "actions_l_english.yml",
    "diplomacy_l_english.yml",
    "effects_l_english.yml",
    "laws_and_policies_l_english.yml",
    "triggers_l_english.yml",
    "units_l_english.yml",
}
BATCH_SIZE = 50
PROTECTED_TOKEN_RE = re.compile(
    r"\[[^\]\n]*\]|\$[^$\n]+\$|@[A-Za-z0-9_.-]+!|"
    r"#!|#indent_newline:\d+|#[A-Za-z][A-Za-z0-9_]*(?::[^\s#!]+)?|\\n"
)
WORD_RE = re.compile(r"[A-Za-zÀ-ỹ]+")


def classify_missing_key(file: str, value: str) -> tuple[str, str, str, str]:
    normalized = file.lower()
    basename = Path(file).name.lower()
    if any(part in normalized for part in NAMES_PATH_PARTS):
        return (
            "names_places_dynamic",
            "P3",
            "REVIEW_ENTITY_NAME_NOT_AS_PROSE",
            "path:name_or_place_data",
        )
    if any(part in normalized for part in TECHNICAL_PATH_PARTS):
        return (
            "technical_structural",
            "P3",
            "REVIEW_STRUCTURE_PRESERVE_TOKENS",
            "path:technical_or_scripted_localization",
        )
    prose = PROTECTED_TOKEN_RE.sub(" ", value)
    if not WORD_RE.search(prose) and PROTECTED_TOKEN_RE.search(value):
        return (
            "technical_structural",
            "P3",
            "REVIEW_STRUCTURE_PRESERVE_TOKENS",
            "content:protected_tokens_only",
        )
    if basename in UI_FILES:
        return "ui", "P1", "TRANSLATE_PROSE_PRESERVE_TOKENS", "path:user_interface"
    if normalized.startswith("events/"):
        return "event", "P2", "TRANSLATE_NARRATIVE_PRESERVE_TOKENS", "path:event_content"
    if basename in GAMEPLAY_FILES:
        return "gameplay", "P2", "TRANSLATE_GAMEPLAY_PRESERVE_TOKENS", "path:gameplay_content"
    if "decisions/" in normalized or "missions/" in normalized:
        return "gameplay", "P2", "TRANSLATE_GAMEPLAY_PRESERVE_TOKENS", "path:decision_or_mission"
    return "needs_triage", "P2", "CLASSIFY_BEFORE_TRANSLATION", "fallback:no_specific_rule"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_queue(audit: dict, manifest: dict) -> tuple[list[dict], list[dict], list[dict], dict]:
    missing = audit.get("key_missing", [])
    ordered = sorted(
        missing,
        key=lambda row: (
            classify_missing_key(row["file"], row["source_value"])[1],
            row["file"],
            row["source_line"],
            row["key"],
        ),
    )
    rows: list[dict[str, object]] = []
    batch_positions: Counter[tuple[str, str, str]] = Counter()
    for item in ordered:
        file = item["file"]
        category, priority, policy, basis = classify_missing_key(
            file,
            item["source_value"],
        )
        grouping = (priority, category, file)
        position = batch_positions[grouping]
        batch_number = position // BATCH_SIZE + 1
        batch_id = f"{priority}-{category}-{file.replace('/', '__')}-{batch_number:03d}"
        rows.append({
            "priority": priority,
            "category": category,
            "classification_basis": basis,
            "translation_policy": policy,
            "file": file,
            "batch_id": batch_id,
            "source_line": item["source_line"],
            "key": item["key"],
            "source_value": item["source_value"],
            "status": "TODO",
            "review_status": "PENDING",
            "reviewer": "",
            "notes": "",
        })
        batch_positions[grouping] += 1

    batch_rows_by_id: dict[str, dict[str, object]] = {}
    file_rows: dict[tuple[str, str, str], dict[str, object]] = {}
    for row in rows:
        batch_id = str(row["batch_id"])
        batch = batch_rows_by_id.setdefault(batch_id, {
            "priority": row["priority"],
            "category": row["category"],
            "translation_policy": row["translation_policy"],
            "file": row["file"],
            "batch_id": batch_id,
            "key_count": 0,
            "status": "TODO",
        })
        batch["key_count"] = int(batch["key_count"]) + 1
        key = (str(row["priority"]), str(row["category"]), str(row["file"]))
        summary = file_rows.setdefault(key, {
            "priority": row["priority"],
            "category": row["category"],
            "translation_policy": row["translation_policy"],
            "file": row["file"],
            "missing_key_count": 0,
            "batch_count": 0,
            "status": "TODO",
        })
        summary["missing_key_count"] = int(summary["missing_key_count"]) + 1

    for key, summary in file_rows.items():
        summary["batch_count"] = len({
            row["batch_id"] for row in rows
            if (row["priority"], row["category"], row["file"]) == key
        })

    file_scope = []
    missing_by_file = Counter(row["file"] for row in missing)
    target_extra_set = set(audit.get("file_extra", []))
    source_rows = manifest.get("files", [])
    source_files = {
        row["path"][len("source/"):]
        for row in source_rows
        if row.get("path", "").startswith("source/")
    }
    for file in sorted(source_files):
        file_scope.append({
            "file": file,
            "scope": "IN_SCOPE",
            "missing_key_count": missing_by_file[file],
            "decision": "SOURCE_MANIFEST_FILE",
        })
    for file in sorted(target_extra_set):
        file_scope.append({
            "file": file,
            "scope": "OUT_OF_SCOPE_PENDING_DISPOSITION",
            "missing_key_count": 0,
            "decision": "REVIEW_KEEP_OR_REMOVE",
        })

    category_counts = Counter(row["category"] for row in rows)
    priority_counts = Counter(row["priority"] for row in rows)
    metadata = {
        "report_schema": "EU5VH-MISSING-KEY-QUEUE-001",
        "source_commit_sha": audit.get("source_commit_sha"),
        "source_tree_sha": audit.get("source_tree_sha"),
        "audit_report_commit_sha": audit.get("report_commit_sha"),
        "scope_assumption": "All manifest source files are in delivery scope; any target-only file is excluded until explicitly dispositioned.",
        "classification_note": "Categories are heuristic review aids; dynamic names/places are not prose, technical/scripted files and token-only values need structural review, and uncertain entries need triage before translation.",
        "batch_size": BATCH_SIZE,
        "counts": {
            "in_scope_source_files": len(source_files),
            "target_only_files_pending_disposition": len(target_extra_set),
            "missing_keys": len(rows),
            "batches": len(batch_rows_by_id),
            "files_with_missing_keys": len({row["file"] for row in rows}),
            "file_category_groups": len(file_rows),
            "by_priority": dict(sorted(priority_counts.items())),
            "by_category": dict(sorted(category_counts.items())),
        },
    }
    return (
        rows,
        sorted(batch_rows_by_id.values(), key=lambda row: (row["priority"], row["file"], row["batch_id"])),
        sorted(file_rows.values(), key=lambda row: (row["priority"], row["file"], row["category"])),
        {"metadata": metadata, "files": file_scope},
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", default="git-snapshot-audit.json")
    parser.add_argument(
        "--manifest",
        default="documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json",
    )
    parser.add_argument("--queue", default="missing-key-queue.csv")
    parser.add_argument("--files", default="missing-key-file-summary.csv")
    parser.add_argument("--batches", default="missing-key-batches.csv")
    parser.add_argument("--scope", default="translation-delivery-scope.csv")
    parser.add_argument("--summary", default="missing-key-queue-summary.json")
    args = parser.parse_args()

    audit = json.loads((ROOT / args.audit).read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / args.manifest).read_text(encoding="utf-8"))
    queue, batches, files, scope = build_queue(audit, manifest)
    write_csv(ROOT / args.queue, [
        "priority", "category", "file", "batch_id", "source_line", "key",
        "source_value", "classification_basis", "translation_policy",
        "status", "review_status", "reviewer", "notes",
    ], queue)
    write_csv(ROOT / args.files, [
        "priority", "category", "translation_policy", "file",
        "missing_key_count", "batch_count", "status",
    ], files)
    write_csv(ROOT / args.batches, [
        "priority", "category", "translation_policy", "file", "batch_id",
        "key_count", "status",
    ], batches)
    write_csv(ROOT / args.scope, [
        "file", "scope", "missing_key_count", "decision",
    ], scope["files"])
    (ROOT / args.summary).write_text(
        json.dumps(scope["metadata"], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(scope["metadata"]["counts"], ensure_ascii=False))
    print(f"Queue: {args.queue}")
    print(f"File summary: {args.files}")
    print(f"Batch summary: {args.batches}")
    print(f"Delivery scope: {args.scope}")
    print(f"Metadata: {args.summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
