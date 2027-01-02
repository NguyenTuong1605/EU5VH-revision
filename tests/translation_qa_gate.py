#!/usr/bin/env python3
"""Enforce the merge/release translation QA gate."""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TARGET_PREFIX = "Europa Universalis V Viet hoa/"
BLOCKED_STATUS = "BLOCKED — TRANSLATION QA"
PASS_STATUS = "PASS — TRANSLATION QA"


def git_changed_paths() -> list[str]:
    output = subprocess.run(
        ["git", "diff", "--name-only", "HEAD", "--"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    paths = output.stdout.decode("utf-8", "replace").splitlines()
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "--"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    paths.extend(untracked.stdout.decode("utf-8", "replace").splitlines())
    result = []
    for path in sorted(set(paths)):
        if path.startswith(TARGET_PREFIX) and path.endswith(".yml"):
            result.append(path[len(TARGET_PREFIX):])
    return result


def normalize_review(path: Path | None) -> set[tuple[str, str, str]]:
    if path is None:
        return set()
    full_path = (ROOT / path).resolve()
    reviewed: set[tuple[str, str, str]] = set()
    if full_path.suffix == ".json":
        data = json.loads(full_path.read_text(encoding="utf-8-sig"))
        rows = data if isinstance(data, list) else data.get("reviews", [])
        for row in rows:
            if str(row.get("status", "")).upper() == "APPROVED":
                reviewed.add((
                    str(row.get("file", "")),
                    str(row.get("key", "")),
                    str(row.get("category", "*")),
                ))
    else:
        with full_path.open("r", encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                if str(row.get("status", "")).upper() == "APPROVED":
                    reviewed.add((
                        str(row.get("file", "")).strip(),
                        str(row.get("key", "")).strip(),
                        str(row.get("category", "*")).strip() or "*",
                    ))
    return reviewed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", default="git-snapshot-audit.json")
    parser.add_argument("--review", help="CSV or JSON review record")
    parser.add_argument("--changed-files", help="Comma-separated target-relative paths")
    parser.add_argument("--json", default="translation-qa-status.json")
    parser.add_argument("--csv", default="translation-qa-status.csv")
    args = parser.parse_args()

    audit = json.loads((ROOT / args.audit).read_text(encoding="utf-8"))
    if args.changed_files:
        changed = sorted({
            item.strip().removeprefix(TARGET_PREFIX)
            for item in args.changed_files.split(",")
            if item.strip()
        })
    else:
        changed = git_changed_paths()
    changed_set = set(changed)
    reviewed = normalize_review(Path(args.review)) if args.review else set()

    missing_keys = [
        row for row in audit.get("key_missing", [])
        if row["file"] in changed_set
    ]
    empty_values = [
        row for row in audit.get("target_empty_values", [])
        if row["file"] in changed_set
    ]
    protected = [
        row for row in audit.get("protected_token_mismatches", [])
        if row["file"] in changed_set
    ]

    unreviewed_empty = [
        row for row in empty_values
        if (row["file"], row["key"], "*") not in reviewed
    ]
    unreviewed_protected = [
        row for row in protected
        if not any(
            (row["file"], row["key"], category) in reviewed
            or (row["file"], row["key"], "*") in reviewed
            for category in row["categories"]
        )
    ]

    file_findings = [
        {"section": "file_missing", "file": file, "key": "", "status": "BLOCKED"}
        for file in audit.get("file_missing", [])
    ] + [
        {"section": "file_extra", "file": file, "key": "", "status": "BLOCKED"}
        for file in audit.get("file_extra", [])
    ]
    key_findings = [
        {"section": "key_missing", "file": row["file"], "key": row["key"], "status": "BLOCKED"}
        for row in missing_keys
    ]
    empty_findings = [
        {"section": "target_empty_unreviewed", "file": row["file"], "key": row["key"], "status": "BLOCKED"}
        for row in unreviewed_empty
    ]
    protected_findings = [
        {"section": "protected_token_unreviewed", "file": row["file"], "key": row["key"], "status": "BLOCKED"}
        for row in unreviewed_protected
    ]
    findings = file_findings + key_findings + empty_findings + protected_findings

    status = BLOCKED_STATUS if findings else PASS_STATUS
    report = {
        "status": status,
        "audit": args.audit,
        "report_commit_sha": audit.get("report_commit_sha"),
        "source_commit_sha": audit.get("source_commit_sha"),
        "source_tree_sha": audit.get("source_tree_sha"),
        "changed_files": sorted(changed),
        "counts": {
            "changed_file_missing": len(file_findings),
            "key_missing_in_changed_files": len(missing_keys),
            "target_empty_unreviewed": len(unreviewed_empty),
            "protected_token_unreviewed": len(unreviewed_protected),
            "blocked_findings": len(findings),
        },
        "findings": findings,
    }

    json_path = (ROOT / args.json).resolve()
    csv_path = (ROOT / args.csv).resolve()
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["section", "file", "key", "status"])
        writer.writeheader()
        writer.writerows(findings)

    print(status)
    print(json.dumps(report["counts"], ensure_ascii=False))
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")
    return 1 if status == BLOCKED_STATUS else 0


if __name__ == "__main__":
    raise SystemExit(main())
