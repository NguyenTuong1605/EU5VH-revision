#!/usr/bin/env python3
"""Reproduce the lexical source statistics reported by EU5_LOCALIZATION_GRAMMAR_EVIDENCE.

This is a source-survey scanner, not a game-parser validator. It operates only on the
tracked source/ localization snapshot present in the working tree and emits deterministic
JSON to stdout.
"""

from __future__ import annotations

import json
import re
import argparse
import subprocess
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "source"

NORMAL_KEY_RE = re.compile(r"^([A-Za-z0-9_.\-']+):\s*\"")
VERSION_KEY_RE = re.compile(r"^([A-Za-z0-9_.\-']+):(\d+)\s+\"")
KEY_CANDIDATE_RE = re.compile(r"^([A-Za-z0-9_.\-']+)\s*:(.*)$")
ESCAPED_QUOTE_RE = re.compile(r'\\"')
NEWLINE_ESCAPE_RE = re.compile(r"\\n")
DOLLAR_RE = re.compile(r"\$[^$\n]+\$")
ICON_RE = re.compile(r"@[A-Za-z0-9_.-]+!")
DIRECTIVE_RE = re.compile(r"#indent_newline:\d+")
CLOSING_TAG_RE = re.compile(r"#!")
BRACKET_OPEN = "["
BRACKET_CLOSE = "]"


def extract_quoted_value(line: bytes) -> str | None:
    start = line.find(b'"')
    if start < 0:
        return None

    escaped = False
    end = None
    for index in range(start + 1, len(line)):
        byte = line[index]
        if byte == 0x5C and not escaped:
            escaped = True
            continue
        if byte == 0x22 and not escaped:
            end = index
            break
        escaped = False

    if end is None:
        return None
    return line[start + 1 : end].decode("utf-8")


def count_brackets(text: str) -> dict[str, int]:
    matched_pairs = 0
    fully_balanced_expressions = 0
    unmatched_open = 0
    unmatched_close = 0
    depth = 0
    expression_open = False
    expression_started_at = 0
    for char_index, char in enumerate(text):
        if char == BRACKET_OPEN:
            if not expression_open:
                expression_started_at = char_index
                expression_open = True
            depth += 1
        elif char == BRACKET_CLOSE:
            if depth > 0:
                depth -= 1
                matched_pairs += 1
                if depth == 0 and expression_open:
                    fully_balanced_expressions += 1
                    expression_open = False
            else:
                unmatched_close += 1
    unmatched_open = depth
    return {
        "matched_bracket_pairs": matched_pairs,
        "fully_balanced_expressions": fully_balanced_expressions,
        "unmatched_open_brackets": unmatched_open,
        "unmatched_close_brackets": unmatched_close,
        "unfinished_expressions": 1 if depth > 0 else 0,
    }


class ScannerVerificationError(Exception):
    pass


def git_output(*args: str) -> bytes:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise ScannerVerificationError(
            f"git {' '.join(args)} failed: {result.stderr.decode('utf-8', 'replace').strip()}"
        )
    return result.stdout


def verify_manifest(repository_root: Path, manifest_path: Path) -> dict:
    if not manifest_path.is_file():
        raise ScannerVerificationError(f"manifest not found: {manifest_path}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ScannerVerificationError(f"cannot read valid manifest JSON: {exc}") from exc

    source_commit = manifest.get("source_commit")
    source_tree_sha = manifest.get("source_tree_sha")
    if not isinstance(source_commit, str) or not isinstance(source_tree_sha, str):
        raise ScannerVerificationError("manifest lacks source_commit or source_tree_sha")

    commit_tree = git_output("rev-parse", f"{source_commit}^{{tree}}").decode("ascii").strip()
    if commit_tree != source_tree_sha:
        raise ScannerVerificationError(
            f"source tree mismatch: manifest={source_tree_sha}, commit={commit_tree}"
        )

    ls_tree = git_output("ls-tree", "-r", "-z", "--full-tree", source_commit, "--", "source")
    git_yml_paths = set()
    git_blob_ids = {}
    for record in ls_tree.split(b"\0"):
        if not record:
            continue
        metadata, path_bytes = record.split(b"\t", 1)
        mode, object_type, blob_sha = metadata.split(b" ", 2)
        path = path_bytes.decode("utf-8")
        if object_type == b"blob" and path.startswith("source/") and path.endswith(".yml"):
            git_yml_paths.add(path)
            git_blob_ids[path] = blob_sha.decode("ascii")

    rows = manifest.get("files")
    if not isinstance(rows, list):
        raise ScannerVerificationError("manifest files field is not a list")
    manifest_paths = []
    manifest_rows = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ScannerVerificationError("manifest contains a non-object file row")
        path = row.get("path")
        blob = row.get("git_blob_sha1")
        size = row.get("size_bytes")
        if not isinstance(path, str) or not isinstance(blob, str) or not isinstance(size, int):
            raise ScannerVerificationError(f"invalid manifest file row: {row}")
        if path in manifest_rows:
            raise ScannerVerificationError(f"duplicate manifest path: {path}")
        manifest_paths.append(path)
        manifest_rows[path] = row

    manifest_path_set = set(manifest_paths)
    missing = sorted(git_yml_paths - manifest_path_set)
    extra = sorted(manifest_path_set - git_yml_paths)
    if len(manifest_path_set) != manifest.get("file_count"):
        raise ScannerVerificationError(
            f"manifest file_count mismatch: declared={manifest.get('file_count')}, rows={len(manifest_path_set)}"
        )
    if missing or extra or len(manifest_paths) != len(manifest_path_set):
        raise ScannerVerificationError(
            f"manifest path mismatch: missing={missing}, extra={extra}, duplicate_rows={len(manifest_paths)-len(manifest_path_set)}"
        )

    physical_source = repository_root / "source"
    physical_paths = {
        path.relative_to(repository_root).as_posix()
        for path in physical_source.rglob("*.yml")
    } if physical_source.is_dir() else set()
    physical_missing = sorted(manifest_path_set - physical_paths)
    physical_extra = sorted(physical_paths - manifest_path_set)
    if physical_missing or physical_extra:
        raise ScannerVerificationError(
            f"physical source path mismatch: missing={physical_missing}, extra={physical_extra}"
        )

    verified_paths = 0
    verified_sizes = 0
    verified_blobs = 0
    total_size = 0
    for path in sorted(manifest_path_set):
        row = manifest_rows[path]
        actual_path = repository_root / path
        if not actual_path.is_file():
            raise ScannerVerificationError(f"manifest-listed file missing from working tree: {path}")
        raw = actual_path.read_bytes()
        size = len(raw)
        total_size += size
        if size != row["size_bytes"]:
            raise ScannerVerificationError(
                f"byte size mismatch: {path}: manifest={row['size_bytes']}, actual={size}"
            )
        verified_paths += 1
        verified_sizes += 1
        blob_from_commit = git_blob_ids[path]
        if blob_from_commit != row["git_blob_sha1"]:
            raise ScannerVerificationError(
                f"manifest blob SHA-1 mismatch with commit: {path}: manifest={row['git_blob_sha1']}, commit={blob_from_commit}"
            )
        blob_from_worktree = git_output("hash-object", "--no-filters", str(actual_path)).decode("ascii").strip()
        if blob_from_worktree != blob_from_commit:
            raise ScannerVerificationError(
                f"working tree blob SHA-1 mismatch: {path}: worktree={blob_from_worktree}, commit={blob_from_commit}"
            )
        verified_blobs += 1

    if total_size != manifest.get("total_size_bytes"):
        raise ScannerVerificationError(
            f"manifest total size mismatch: manifest={manifest.get('total_size_bytes')}, actual={total_size}"
        )
    return {
        "source_commit": source_commit,
        "source_tree_sha": source_tree_sha,
        "file_count": len(manifest_path_set),
        "verified_paths": verified_paths,
        "verified_sizes": verified_sizes,
        "verified_blob_sha1": verified_blobs,
        "total_size_bytes": total_size,
    }


def classify_key_line(raw_line: str) -> tuple[str, str, str, str | None] | None:
    text = raw_line.lstrip("\ufeff").strip()
    if not text or text.startswith("#"):
        return None
    version_match = VERSION_KEY_RE.match(text)
    if version_match:
        return "version_marker", version_match.group(1), text, version_match.group(2)
    candidate = KEY_CANDIDATE_RE.match(text)
    if candidate:
        remainder = candidate.group(2).lstrip()
        if re.match(r"^l_[A-Za-z]+$", candidate.group(1)):
            return None
        if remainder.startswith('"'):
            return "normal", candidate.group(1), text, None
        return "unclassified", candidate.group(1), text, None
    return None


def scan_file(path: Path, repository_root: Path = ROOT) -> dict:
    raw = path.read_bytes()
    if not raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"missing UTF-8 BOM: {path}")

    stats = Counter()
    keys: list[str] = []
    unclassified_lines: list[dict] = []

    stats["files"] = 1
    stats["bytes"] = len(raw)
    stats["bom_files"] = 1
    stats["crlf_files"] = int(b"\r\n" in raw)
    stats["lf_files"] = int(b"\n" in raw and b"\r\n" not in raw)

    for raw_line in raw.splitlines(keepends=True):
        try:
            line_text = raw_line.decode("utf-8-sig" if b"\n" not in raw_line else "utf-8-sig")
        except UnicodeDecodeError as exc:
            raise ValueError(f"invalid UTF-8 in {path}: {exc}") from exc
        line_text = line_text.rstrip("\r\n")
        classification = classify_key_line(line_text)
        if classification is None:
            continue
        kind, key, line, marker = classification
        if kind == "unclassified":
            unclassified_lines.append({"path": path.relative_to(repository_root).as_posix(), "line": line})
            continue
        keys.append(key)
        stats["entries"] += 1
        stats[f"{kind}_key_entries"] += 1
        if kind == "version_marker":
            stats["version_marker_keys"] += 1
            stats.setdefault(f"version_marker_{marker}", 0)
            stats[f"version_marker_{marker}"] += 1

        value = extract_quoted_value(raw_line)
        if value is None:
            stats["unterminated_quoted_values"] += 1
            continue

        stats["escaped_quotes"] += len(ESCAPED_QUOTE_RE.findall(value))
        stats["newline_escapes"] += len(NEWLINE_ESCAPE_RE.findall(value))
        stats["dollar_placeholders"] += len(DOLLAR_RE.findall(value))
        stats["format_closing_markers"] += len(CLOSING_TAG_RE.findall(value))
        stats["format_directives"] += len(DIRECTIVE_RE.findall(value))
        stats["icons"] += len(ICON_RE.findall(value))
        bracket_stats = count_brackets(value)
        for name, count in bracket_stats.items():
            stats[name] += count

    local_counts = Counter(keys)
    local_duplicates = sum(count - 1 for count in local_counts.values() if count > 1)
    return {
        "stats": dict(stats),
        "keys": keys,
        "intra_file_duplicate_keys": [
            {"key": key, "occurrences": count}
            for key, count in sorted(local_counts.items()) if count > 1
        ],
        "unclassified_key_lines": unclassified_lines,
    }


def build_duplicate_registry(paths: list[Path], repository_root: Path) -> dict:
    global_registry: dict[str, list[dict]] = {}
    intra: list[dict] = []
    unclassified: list[dict] = []
    for path in sorted(paths):
        result = scan_file(path, repository_root)
        relative_path = path.relative_to(repository_root).as_posix()
        for duplicate in result["intra_file_duplicate_keys"]:
            intra.append({
                "key": duplicate["key"],
                "path": relative_path,
                "occurrences": duplicate["occurrences"],
            })
        unclassified.extend(result["unclassified_key_lines"])
        for key, count in Counter(result["keys"]).items():
            global_registry.setdefault(key, []).append({
                "path": relative_path,
                "occurrences": count,
            })
    cross = []
    for key, entries in sorted(global_registry.items()):
        paths_for_key = sorted({entry["path"] for entry in entries})
        if len(paths_for_key) > 1:
            cross.append({
                "key": key,
                "paths": paths_for_key,
                "occurrences": sum(entry["occurrences"] for entry in entries),
            })
    return {
        "intra_file": intra,
        "cross_file": cross,
        "unclassified_key_lines": unclassified,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Reproduce EU5 source lexical survey metrics")
    parser.add_argument("--source-root", type=Path, default=SOURCE_ROOT)
    parser.add_argument("--manifest", type=Path, default=ROOT / "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json")
    args = parser.parse_args()

    source_root = args.source_root.resolve()
    manifest_path = args.manifest.resolve()
    if not source_root.is_dir():
        print(f"ERROR: source directory not found: {source_root}", file=sys.stderr)
        return 2

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"MANIFEST READ FAILED: {exc}", file=sys.stderr)
        return 2
    manifest_source_root = manifest.get("source_root")
    if not isinstance(manifest_source_root, str) or not manifest_source_root:
        print("MANIFEST VERIFICATION FAILED: source_root is missing or invalid", file=sys.stderr)
        return 2
    declared_source_root = (ROOT / manifest_source_root).resolve()
    if source_root != declared_source_root:
        print(
            "SOURCE ROOT MISMATCH: "
            f"manifest source_root={declared_source_root}, selected source_root={source_root}",
            file=sys.stderr,
        )
        return 2

    try:
        verification = verify_manifest(ROOT, manifest_path)
    except ScannerVerificationError as exc:
        print(f"MANIFEST VERIFICATION FAILED: {exc}", file=sys.stderr)
        return 2

    files = sorted(source_root.rglob("*.yml"))
    aggregate = Counter()
    per_file = []
    global_key_registry: dict[str, list[dict]] = {}
    intra_file_collisions = []
    cross_file_collisions = []
    unclassified_lines = []

    for path in files:
        try:
            result = scan_file(path, ROOT)
        except ValueError as exc:
            print(f"SCAN FAILED: {exc}", file=sys.stderr)
            return 2
        relative_path = path.relative_to(ROOT).as_posix()
        stats = result["stats"]
        stats["path"] = relative_path
        per_file.append(stats)
        aggregate.update({key: value for key, value in stats.items() if key != "path"})
        unclassified_lines.extend(result["unclassified_key_lines"])
        for duplicate in result["intra_file_duplicate_keys"]:
            intra_file_collisions.append({
                "key": duplicate["key"],
                "path": relative_path,
                "occurrences": duplicate["occurrences"],
            })
        local_key_counts = Counter(result["keys"])
        for key, count in sorted(local_key_counts.items()):
            global_key_registry.setdefault(key, []).append({
                "path": relative_path,
                "occurrences": count,
            })

    cross_file_collisions = []
    for key in sorted(global_key_registry):
        unique_paths = sorted({entry["path"] for entry in global_key_registry[key]})
        if len(unique_paths) > 1:
            cross_file_collisions.append({
                "key": key,
                "paths": unique_paths,
                "occurrences": sum(entry["occurrences"] for entry in global_key_registry[key]),
            })

    aggregate["intra_file_duplicate_collisions"] = len(intra_file_collisions)
    aggregate["cross_file_duplicate_collisions"] = len(cross_file_collisions)
    aggregate["unclassified_key_lines"] = len(unclassified_lines)

    result = {
        "scanner_id": "EU5VH-TECH-SOURCE-SCAN-001",
        "scanner_version": "0.1",
        "source_root": source_root.as_posix(),
        "manifest_source_root": manifest_source_root,
        "manifest_verification": verification,
        "file_count": len(files),
        "aggregate": dict(sorted(aggregate.items())),
        "files": per_file,
        "duplicate_registry": {
            "intra_file": intra_file_collisions,
            "cross_file": cross_file_collisions,
        },
        "unclassified_key_lines": unclassified_lines,
        "notes": [
            "Counts are lexical source-survey metrics, not parser/runtime conformance.",
            "Bracket metrics are per physical quoted value line; inner bracket grammar is not interpreted.",
            "Literal \\n means two source characters backslash+n; physical line feeds are tracked separately.",
            "Only UTF-8 BOM-prefixed .yml files are accepted by this scanner.",
        ],
    }
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
