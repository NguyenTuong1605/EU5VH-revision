#!/usr/bin/env python3
"""Audit localization files against the pinned source Git snapshot."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TARGET_ROOT = ROOT / "Europa Universalis V Viet hoa"
KEY_RE = re.compile(r"^\s*([A-Za-z0-9_.'-]+):(?:\d+\s+)?\s*\"")
PATTERNS = {
    "scope": re.compile(r"\[[^\]\n]*\]"),
    "placeholder": re.compile(r"\$[^$\n]+\$"),
    "format": re.compile(r"#!|#indent_newline:\d+|#[A-Za-z][A-Za-z0-9_]*(?::[^\s#!]+)?"),
    "icon": re.compile(r"@[A-Za-z0-9_.-]+!"),
    "newline": re.compile(r"\\n"),
}


def git(*args: str) -> bytes:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8", "replace").strip())
    return result.stdout


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def git_blob_sha1(raw: bytes) -> str:
    header = f"blob {len(raw)}\0".encode("utf-8")
    return hashlib.sha1(header + raw).hexdigest()


def parse_entries(raw: bytes) -> dict[str, tuple[int, str]]:
    text = raw.decode("utf-8-sig")
    entries: dict[str, tuple[int, str]] = {}
    for line_number, line in enumerate(text.splitlines(), 1):
        match = KEY_RE.match(line)
        if not match:
            continue
        quote = line.find('"', match.end() - 1)
        escaped = False
        for index in range(quote + 1, len(line)):
            char = line[index]
            if char == "\\" and not escaped:
                escaped = True
                continue
            if char == '"' and not escaped:
                entries[match.group(1)] = (line_number, line[quote + 1:index])
                break
            escaped = False
    return entries


def get_git_file(commit: str, path: str) -> bytes:
    return git("show", f"{commit}:{path}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest",
        default="documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json",
    )
    parser.add_argument("--json", default="git-snapshot-audit.json")
    parser.add_argument("--csv", default="git-snapshot-audit.csv")
    args = parser.parse_args()

    manifest_path = (ROOT / args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    source_commit = manifest["source_commit"]
    manifest_tree = manifest["source_tree_sha"]
    commit_tree = git("rev-parse", f"{source_commit}^{{tree}}").decode("ascii").strip()
    if commit_tree != manifest_tree:
        raise RuntimeError(
            f"manifest source tree mismatch: manifest={manifest_tree}, commit={commit_tree}"
        )

    report_commit = git("rev-parse", "HEAD").decode("ascii").strip()
    target_commit = report_commit
    dirty_status = git("status", "--porcelain=v1").decode("utf-8", "replace").strip()

    manifest_files = {row["path"]: row for row in manifest["files"]}
    target_files = {
        path.relative_to(TARGET_ROOT).as_posix()
        for path in TARGET_ROOT.rglob("*.yml")
    } if TARGET_ROOT.is_dir() else set()

    file_missing = sorted(
        rel[len("source/"):] for rel in manifest_files
        if rel[len("source/"):] not in target_files
    )
    file_extra = sorted(target_files - {
        rel[len("source/"):] for rel in manifest_files
    })

    rows: list[list[object]] = []
    empty_target = []
    missing_keys = []
    extra_keys = []
    protected_mismatches = []

    for source_rel, manifest_row in sorted(manifest_files.items()):
        rel = source_rel[len("source/"):]
        source_raw = get_git_file(source_commit, source_rel)
        if git_blob_sha1(source_raw) != manifest_row["git_blob_sha1"]:
            rows.append(["source_blob_mismatch", rel, "", "", "manifest_git_blob_sha1_mismatch"])
        target_path = TARGET_ROOT / rel
        if not target_path.is_file():
            rows.append(["file_missing", rel, "", "", "target_file_missing"])
            continue
        target_raw = target_path.read_bytes()
        source_entries = parse_entries(source_raw)
        target_entries = parse_entries(target_raw)

        for key in sorted(source_entries.keys() - target_entries.keys()):
            line, value = source_entries[key]
            missing_keys.append([rel, key, line, value])
            rows.append(["key_missing", rel, key, line, "missing_in_target"])
        for key in sorted(target_entries.keys() - source_entries.keys()):
            line, value = target_entries[key]
            extra_keys.append([rel, key, line, value])
            rows.append(["key_extra", rel, key, line, "extra_in_target"])

        for key in sorted(source_entries.keys() & target_entries.keys()):
            source_line, source_value = source_entries[key]
            target_line, target_value = target_entries[key]
            if target_value == "":
                empty_target.append([rel, key, target_line, source_value])
                rows.append(["empty_target", rel, key, target_line, "target_value_empty"])

            mismatches = []
            for category, pattern in PATTERNS.items():
                source_tokens = Counter(pattern.findall(source_value))
                target_tokens = Counter(pattern.findall(target_value))
                if source_tokens != target_tokens:
                    mismatches.append(category)
            if mismatches:
                protected_mismatches.append([
                    rel,
                    key,
                    source_line,
                    target_line,
                    ";".join(mismatches),
                ])
                rows.append([
                    "protected_token_mismatch",
                    rel,
                    key,
                    target_line,
                    ";".join(mismatches),
                ])

    report = {
        "report_schema": "EU5VH-GIT-SNAPSHOT-AUDIT-001",
        "report_commit_sha": report_commit,
        "target_commit_sha": target_commit,
        "target_worktree_dirty": bool(dirty_status),
        "target_worktree_status": dirty_status.splitlines(),
        "manifest_path": str(manifest_path.relative_to(ROOT)),
        "manifest_sha256": sha256(manifest_path.read_bytes()),
        "source_commit_sha": source_commit,
        "source_tree_sha": manifest_tree,
        "source_commit_tree_matches_manifest": commit_tree == manifest_tree,
        "counts": {
            "source_files": len(manifest_files),
            "target_files": len(target_files),
            "file_missing": len(file_missing),
            "file_extra": len(file_extra),
            "key_missing": len(missing_keys),
            "key_extra": len(extra_keys),
            "target_empty_values": len(empty_target),
            "protected_token_mismatches": len(protected_mismatches),
        },
        "file_missing": file_missing,
        "file_extra": file_extra,
        "key_missing": [
            {"file": r[0], "key": r[1], "source_line": r[2], "source_value": r[3]}
            for r in missing_keys
        ],
        "key_extra": [
            {"file": r[0], "key": r[1], "target_line": r[2], "target_value": r[3]}
            for r in extra_keys
        ],
        "target_empty_values": [
            {"file": r[0], "key": r[1], "target_line": r[2], "source_value": r[3]}
            for r in empty_target
        ],
        "protected_token_mismatches": [
            {
                "file": r[0],
                "key": r[1],
                "source_line": r[2],
                "target_line": r[3],
                "categories": r[4].split(";"),
            }
            for r in protected_mismatches
        ],
    }

    json_path = (ROOT / args.json).resolve()
    csv_path = (ROOT / args.csv).resolve()
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["section", "file", "key", "line", "status"])
        writer.writerows(rows)

    print(json.dumps(report["counts"], ensure_ascii=False))
    print(f"JSON: {json_path.relative_to(ROOT)}")
    print(f"CSV: {csv_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
