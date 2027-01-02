#!/usr/bin/env python3
"""Read-only, commit-pinned EU5 localization key inventory and drift comparator.

This is a bounded lexical extractor, not a Paradox parser or translation validator.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

TOOL_VERSION = "0.1.0"
INVENTORY_SCHEMA = "urn:eu5vh:schemas:key-inventory:0.1"
REPORT_SCHEMA = "urn:eu5vh:schemas:key-drift-report:0.1"
KEY_RE = re.compile(r"^([A-Za-z0-9_.\-']+):([0-9]+)?[ \t]*$")
HEADER_RE = re.compile(r"^l_[A-Za-z0-9_]+:$")
KEY_LIKE_RE = re.compile(r"^([A-Za-z0-9_.\-']+)[ \t]*:")
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")


class InventoryError(Exception):
    pass


def git(repo: Path, *args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", "replace").strip()
        raise InventoryError(f"git {' '.join(args)} failed ({result.returncode}): {message}")
    return result.stdout


def resolve_snapshot(repo: Path, commit: str) -> tuple[str, str]:
    if not HEX40_RE.fullmatch(commit):
        raise InventoryError("commit must be a full 40-character lowercase SHA-1")
    top_level = Path(git(repo, "rev-parse", "--show-toplevel").decode("utf-8", "strict").strip()).resolve()
    if top_level != repo.resolve():
        raise InventoryError(f"repo path must be the Git worktree root: {top_level}")
    resolved = git(repo, "rev-parse", "--verify", f"{commit}^{{commit}}").decode("ascii").strip()
    tree = git(repo, "rev-parse", "--verify", f"{resolved}^{{tree}}").decode("ascii").strip()
    if resolved != commit:
        raise InventoryError("resolved commit does not equal the supplied immutable SHA")
    return resolved, tree


def tree_entries(repo: Path, commit: str, root: str) -> list[dict[str, Any]]:
    if not root or root.startswith("/") or ".." in Path(root).parts:
        raise InventoryError("root must be a non-empty repository-relative path without '..'")
    raw = git(repo, "ls-tree", "-r", "-z", "--full-tree", commit, "--", root)
    entries: list[dict[str, Any]] = []
    for record in raw.split(b"\0"):
        if not record:
            continue
        try:
            metadata, path_bytes = record.split(b"\t", 1)
            mode, object_type, oid = metadata.split(b" ", 2)
            path = path_bytes.decode("utf-8", "strict")
            oid_text = oid.decode("ascii", "strict")
            mode_text = mode.decode("ascii", "strict")
            type_text = object_type.decode("ascii", "strict")
        except (ValueError, UnicodeDecodeError) as exc:
            raise InventoryError(f"malformed or unsupported Git tree record: {exc}") from exc
        if type_text != "blob":
            continue
        if not path.lower().endswith(".yml"):
            continue
        if mode_text not in {"100644", "100755"}:
            raise InventoryError(f"unsupported Git file mode {mode_text}: {path}")
        content = git(repo, "cat-file", "blob", oid_text)
        entries.append({
            "path": path,
            "mode": mode_text,
            "blob_sha": oid_text,
            "size_bytes": len(content),
            "content": content,
        })
    entries.sort(key=lambda item: item["path"].encode("utf-8"))
    if not entries:
        raise InventoryError(f"no tracked .yml blobs found under root: {root}")
    return entries


def is_escaped(text: str, index: int) -> bool:
    slashes = 0
    cursor = index - 1
    while cursor >= 0 and text[cursor] == "\\":
        slashes += 1
        cursor -= 1
    return slashes % 2 == 1


def parse_localization(data: bytes, path: str) -> tuple[list[dict[str, Any]], dict[str, int]]:
    try:
        text = data.decode("utf-8-sig", "strict")
    except UnicodeDecodeError as exc:
        raise InventoryError(f"{path}: invalid UTF-8: {exc}") from exc

    lines = text.splitlines(keepends=True)
    records: list[dict[str, Any]] = []
    stats = {"physical_lines": len(lines), "comments": 0, "blank_lines": 0}
    occurrence_counts: Counter[str] = Counter()
    index = 0
    while index < len(lines):
        start_index = index
        first = lines[index].rstrip("\r\n")
        if not first.strip():
            stats["blank_lines"] += 1
            index += 1
            continue
        if first.lstrip().startswith("#"):
            stats["comments"] += 1
            index += 1
            continue
        if HEADER_RE.fullmatch(first.strip()):
            index += 1
            continue

        match = re.match(r'^([A-Za-z0-9_.\-\']+):([0-9]+)?[ \t]*"(.*)$', first)
        if not match:
            candidate = KEY_LIKE_RE.match(first.strip())
            if candidate:
                raise InventoryError(f"{path}:{start_index + 1}: malformed or unsupported key record")
            raise InventoryError(f"{path}:{start_index + 1}: unrecognized non-comment line")

        key = match.group(1)
        marker = match.group(2)
        combined = match.group(3)
        close_at = next((i for i, char in enumerate(combined) if char == '"' and not is_escaped(combined, i)), None)

        while close_at is None and index + 1 < len(lines):
            if index == start_index:
                combined += lines[index][len(first):]
            index += 1
            combined += lines[index]
            close_at = next((i for i, char in enumerate(combined) if char == '"' and not is_escaped(combined, i)), None)

        if close_at is None:
            raise InventoryError(f"{path}:{start_index + 1}: unterminated quoted value")

        trailing = combined[close_at + 1:]
        if trailing.strip():
            raise InventoryError(f"{path}:{start_index + 1}: unsupported trailing syntax after closing quote")

        raw_value = combined[:close_at]
        occurrence_counts[key] += 1
        ordinal = occurrence_counts[key]
        value_digest = hashlib.sha256(raw_value.encode("utf-8")).hexdigest()
        identity_source = "\0".join([path, str(start_index + 1), str(index + 1), key, marker or "", str(ordinal), value_digest])
        occurrence_id = hashlib.sha256(identity_source.encode("utf-8")).hexdigest()
        records.append({
            "occurrence_id": occurrence_id,
            "key": key,
            "version_marker": marker,
            "occurrence": ordinal,
            "start_line": start_index + 1,
            "end_line": index + 1,
            "raw_value": raw_value,
            "value_sha256": value_digest,
        })
        index += 1

    return records, stats


def build_inventory(repo: Path, repo_url: str, commit: str, root: str) -> dict[str, Any]:
    commit_sha, tree_sha = resolve_snapshot(repo, commit)
    entries = tree_entries(repo, commit_sha, root)
    files = []
    for entry in entries:
        records, stats = parse_localization(entry["content"], entry["path"])
        for record in records:
            identity_source = "\0".join([commit_sha, tree_sha, entry["blob_sha"], entry["path"], str(record["start_line"]), str(record["end_line"]), record["key"], record["version_marker"] or "", str(record["occurrence"]), record["value_sha256"]])
            record["occurrence_id"] = hashlib.sha256(identity_source.encode("utf-8")).hexdigest()
        files.append({
            "path": entry["path"],
            "mode": entry["mode"],
            "blob_sha": entry["blob_sha"],
            "size_bytes": entry["size_bytes"],
            "stats": stats,
            "parse_status": "PASS",
            "parse_errors": [],
            "unresolved_records": [],
            "records": records,
        })
    result = {
        "schema": INVENTORY_SCHEMA,
        "tool_version": TOOL_VERSION,
        "repository_url": repo_url,
        "repository_root": str(repo.resolve()),
        "snapshot": {"commit_sha": commit_sha, "tree_sha": tree_sha},
        "requested_root": root,
        "file_count": len(files),
        "record_count": sum(len(item["records"]) for item in files),
        "files": files,
    }
    validate_inventory(result)
    return result


def validate_inventory(data: dict[str, Any]) -> None:
    """Validate the complete inventory-v0.1 schema contract and semantic invariants.

    This intentionally mirrors the checked-in Draft 2020-12 schema so that
    CLI-loaded inventories receive the same required-field/type gate without
    depending on an optional third-party JSON Schema package.
    """
    def require_fields(value: dict[str, Any], required: set[str], context: str) -> None:
        missing = sorted(required - value.keys())
        if missing:
            raise InventoryError(f"{context} missing required fields: {', '.join(missing)}")

    def reject_extra_fields(value: dict[str, Any], allowed: set[str], context: str) -> None:
        extra = sorted(value.keys() - allowed)
        if extra:
            raise InventoryError(f"{context} contains unsupported fields: {', '.join(extra)}")

    def require_string(value: Any, context: str, *, nonempty: bool = False) -> None:
        if not isinstance(value, str) or (nonempty and not value):
            raise InventoryError(f"{context} must be {'a non-empty ' if nonempty else 'a '}string")

    def require_integer(value: Any, context: str, *, minimum: int = 0) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
            raise InventoryError(f"{context} must be an integer >= {minimum}")

    top_required = {
        "schema", "tool_version", "repository_url", "repository_root",
        "snapshot", "requested_root", "file_count", "record_count", "files",
    }
    top_allowed = top_required
    if not isinstance(data, dict):
        raise InventoryError("inventory must be an object")
    require_fields(data, top_required, "inventory")
    reject_extra_fields(data, top_allowed, "inventory")
    if data["schema"] != INVENTORY_SCHEMA:
        raise InventoryError("unsupported inventory schema")
    require_string(data["tool_version"], "inventory tool_version")
    require_string(data["repository_url"], "inventory repository_url", nonempty=True)
    require_string(data["repository_root"], "inventory repository_root", nonempty=True)
    require_string(data["requested_root"], "inventory requested_root", nonempty=True)

    snapshot = data["snapshot"]
    if not isinstance(snapshot, dict):
        raise InventoryError("inventory snapshot must be an object")
    require_fields(snapshot, {"commit_sha", "tree_sha"}, "inventory snapshot")
    reject_extra_fields(snapshot, {"commit_sha", "tree_sha"}, "inventory snapshot")
    for identity in ("commit_sha", "tree_sha"):
        if not isinstance(snapshot[identity], str) or not HEX40_RE.fullmatch(snapshot[identity]):
            raise InventoryError(f"invalid inventory snapshot {identity}")

    require_integer(data["file_count"], "inventory file_count", minimum=1)
    require_integer(data["record_count"], "inventory record_count")
    files = data["files"]
    if not isinstance(files, list) or not files:
        raise InventoryError("inventory files must be a non-empty array")
    if data["file_count"] != len(files):
        raise InventoryError("inventory file_count/files mismatch")

    file_required = {
        "path", "mode", "blob_sha", "size_bytes", "stats", "parse_status",
        "parse_errors", "unresolved_records", "records",
    }
    seen_paths: set[str] = set()
    seen_occurrences: set[str] = set()
    record_total = 0
    for file_index, file_item in enumerate(files):
        context = f"inventory files[{file_index}]"
        if not isinstance(file_item, dict):
            raise InventoryError(f"{context} must be an object")
        require_fields(file_item, file_required, context)
        reject_extra_fields(file_item, file_required, context)
        require_string(file_item["path"], f"{context}.path", nonempty=True)
        path_value = file_item["path"]
        if path_value in seen_paths:
            raise InventoryError(f"duplicate inventory path: {path_value}")
        seen_paths.add(path_value)
        require_string(file_item["mode"], f"{context}.mode")
        if not isinstance(file_item["blob_sha"], str) or not HEX40_RE.fullmatch(file_item["blob_sha"]):
            raise InventoryError(f"invalid blob SHA for {path_value}")
        require_integer(file_item["size_bytes"], f"{context}.size_bytes")
        if not isinstance(file_item["stats"], dict):
            raise InventoryError(f"{context}.stats must be an object")
        if file_item["parse_status"] != "PASS":
            raise InventoryError(f"parse_status must be PASS for {path_value}")
        if not isinstance(file_item["parse_errors"], list) or file_item["parse_errors"]:
            raise InventoryError(f"PASS inventory requires an empty parse_errors array for {path_value}")
        if not isinstance(file_item["unresolved_records"], list) or file_item["unresolved_records"]:
            raise InventoryError(f"PASS inventory requires an empty unresolved_records array for {path_value}")

        records = file_item["records"]
        if not isinstance(records, list):
            raise InventoryError(f"invalid records list for {path_value}")
        per_key: Counter[str] = Counter()
        record_required = {
            "occurrence_id", "key", "version_marker", "occurrence",
            "start_line", "end_line", "raw_value", "value_sha256",
        }
        for record_index, record in enumerate(records):
            record_context = f"{context}.records[{record_index}]"
            if not isinstance(record, dict):
                raise InventoryError(f"{record_context} must be an object")
            require_fields(record, record_required, record_context)
            reject_extra_fields(record, record_required, record_context)
            require_string(record["key"], f"{record_context}.key", nonempty=True)
            occurrence_id = record["occurrence_id"]
            if not isinstance(occurrence_id, str) or not re.fullmatch(r"[0-9a-f]{64}", occurrence_id) or occurrence_id in seen_occurrences:
                raise InventoryError(f"invalid or duplicate occurrence_id in {path_value}")
            seen_occurrences.add(occurrence_id)
            per_key[record["key"]] += 1
            require_integer(record["occurrence"], f"{record_context}.occurrence", minimum=1)
            if record["occurrence"] != per_key[record["key"]]:
                raise InventoryError(f"non-sequential occurrence ordinal for {record['key']} in {path_value}")
            require_integer(record["start_line"], f"{record_context}.start_line", minimum=1)
            require_integer(record["end_line"], f"{record_context}.end_line", minimum=1)
            if record["end_line"] < record["start_line"]:
                raise InventoryError(f"invalid line range for {record['key']} in {path_value}")
            marker = record["version_marker"]
            if marker is not None and not isinstance(marker, str):
                raise InventoryError(f"invalid version marker for {record['key']} in {path_value}")
            raw_value = record["raw_value"]
            require_string(raw_value, f"{record_context}.raw_value")
            digest = hashlib.sha256(raw_value.encode("utf-8")).hexdigest()
            if not isinstance(record["value_sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", record["value_sha256"]) or record["value_sha256"] != digest:
                raise InventoryError(f"value digest mismatch for {record['key']} in {path_value}")
        record_total += len(records)
    if data["record_count"] != record_total:
        raise InventoryError("inventory record_count mismatch")


def load_inventory(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InventoryError(f"cannot read inventory {path}: {exc}") from exc
    validate_inventory(data)
    return data


def records_by_key(files: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = {}
    for file_item in files:
        for record in file_item["records"]:
            result.setdefault(record["key"], []).append({
                **record,
                "path": file_item["path"],
            })
    for rows in result.values():
        rows.sort(key=lambda row: (row["path"].encode("utf-8"), row["start_line"], row["occurrence"]))
    return result


def compare_inventories(old: dict[str, Any], new: dict[str, Any], target: dict[str, Any], path_map: dict[str, str]) -> dict[str, Any]:
    if not isinstance(path_map, dict) or any(not isinstance(k, str) or not isinstance(v, str) or not v for k, v in path_map.items()):
        raise InventoryError("path map must be a JSON object of source path to target path strings")
    new_paths = {item["path"] for item in new["files"]}
    target_paths = {item["path"] for item in target["files"]}
    missing_map = sorted(new_paths - set(path_map))
    extra_map = sorted(set(path_map) - new_paths)
    if extra_map:
        raise InventoryError(f"path map contains unknown new-source paths: {extra_map}")
    if missing_map:
        raise InventoryError(f"path map is missing new-source paths: {missing_map}")
    mapped_values = list(path_map.values())
    if len(mapped_values) != len(set(mapped_values)):
        raise InventoryError("path map is many-to-one; target paths must be unique")
    mapped_targets = set(mapped_values)

    old_files = {item["path"]: item for item in old["files"]}
    new_files = {item["path"]: item for item in new["files"]}
    old_paths, new_path_set = set(old_files), set(new_files)
    source_file_added = sorted(new_path_set - old_paths)
    source_file_removed = sorted(old_paths - new_path_set)
    source_file_changed = sorted(path for path in old_paths & new_path_set if old_files[path]["blob_sha"] != new_files[path]["blob_sha"])

    old_records: dict[tuple[str, str], list[dict[str, Any]]] = {}
    new_records: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for file_item in old["files"]:
        for record in file_item["records"]:
            old_records.setdefault((file_item["path"], record["key"]), []).append(record)
    for file_item in new["files"]:
        for record in file_item["records"]:
            new_records.setdefault((file_item["path"], record["key"]), []).append(record)

    source_added, source_removed, source_value_changed, source_marker_changed = [], [], [], []
    for path_key in sorted(set(old_records) | set(new_records)):
        source_path, key = path_key
        old_rows = sorted(old_records.get(path_key, []), key=lambda row: row["occurrence"])
        new_rows = sorted(new_records.get(path_key, []), key=lambda row: row["occurrence"])
        old_count, new_count = len(old_rows), len(new_rows)
        if new_count > old_count:
            source_added.append({"path": source_path, "key": key, "added_occurrences": new_count - old_count})
        elif old_count > new_count:
            source_removed.append({"path": source_path, "key": key, "removed_occurrences": old_count - new_count})
        for ordinal in range(min(old_count, new_count)):
            before, after = old_rows[ordinal], new_rows[ordinal]
            if before["version_marker"] != after["version_marker"]:
                source_marker_changed.append({"path": source_path, "key": key, "occurrence": ordinal + 1, "old": before["version_marker"], "new": after["version_marker"]})
            if before["value_sha256"] != after["value_sha256"]:
                source_value_changed.append({"path": source_path, "key": key, "occurrence": ordinal + 1, "old_value_sha256": before["value_sha256"], "new_value_sha256": after["value_sha256"]})

    target_file_missing, target_file_extra = [], sorted(target_paths - mapped_targets)
    target_missing, target_extra, target_marker_mismatch = [], [], []
    for source_path, target_path in sorted(path_map.items()):
        source_file = new_files.get(source_path)
        target_file = next((item for item in target["files"] if item["path"] == target_path), None)
        if target_file is None:
            target_file_missing.append({"source_path": source_path, "target_path": target_path})
            continue
        source_keys = Counter(row["key"] for row in source_file["records"])
        target_keys = Counter(row["key"] for row in target_file["records"])
        for key in sorted(set(source_keys) | set(target_keys)):
            if target_keys[key] < source_keys[key]:
                target_missing.append({"source_path": source_path, "target_path": target_path, "key": key, "missing_occurrences": source_keys[key] - target_keys[key]})
            elif target_keys[key] > source_keys[key]:
                target_extra.append({"source_path": source_path, "target_path": target_path, "key": key, "extra_occurrences": target_keys[key] - source_keys[key]})
            source_markers = Counter(row["version_marker"] for row in source_file["records"] if row["key"] == key)
            target_markers = Counter(row["version_marker"] for row in target_file["records"] if row["key"] == key)
            if source_markers != target_markers:
                target_marker_mismatch.append({"source_path": source_path, "target_path": target_path, "key": key, "source_markers": dict(source_markers), "target_markers": dict(target_markers)})

    def report_snapshot(inventory: dict[str, Any]) -> dict[str, Any]:
        return {
            "commit_sha": inventory["snapshot"]["commit_sha"],
            "tree_sha": inventory["snapshot"]["tree_sha"],
            "file_count": inventory["file_count"],
            "record_count": inventory["record_count"],
            "file_paths": sorted(item["path"] for item in inventory["files"]),
        }

    return {
        "schema": REPORT_SCHEMA,
        "tool_version": TOOL_VERSION,
        "snapshots": {
            "old_source": report_snapshot(old),
            "new_source": report_snapshot(new),
            "target": report_snapshot(target),
        },
        "path_map": dict(sorted(path_map.items())),
        "path_map_provenance": {
            "source": "operator_supplied",
            "requirement": "explicit_one_to_one",
            "entry_count": len(path_map),
        },
        "source_file_added": source_file_added,
        "source_file_removed": source_file_removed,
        "source_file_changed": source_file_changed,
        "source_key_added": source_added,
        "source_key_removed": source_removed,
        "source_version_marker_changed": source_marker_changed,
        "source_value_changed_lexical_only": source_value_changed,
        "target_file_missing": target_file_missing,
        "target_file_extra": target_file_extra,
        "target_key_missing": target_missing,
        "target_key_extra": target_extra,
        "target_version_marker_mismatch": target_marker_mismatch,
        "counts": {
            "old_source_files": len(old_files),
            "new_source_files": len(new_files),
            "target_files": len(target_paths),
            "old_source_occurrences": old["record_count"],
            "new_source_occurrences": new["record_count"],
            "target_occurrences": target["record_count"],
        },
        "limitations": [
            "Lexical key coverage only; no translation semantic-equivalence or quality claim.",
            "The extractor implements a bounded grammar profile, not the complete EU localization parser.",
            "Source-to-target value differences are not classified as errors.",
            "JSON structure validation is not proof of factual extraction correctness.",
        ],
    }


def build_expected_report(
    old: dict[str, Any],
    new: dict[str, Any],
    target: dict[str, Any],
    path_map: dict[str, str],
) -> dict[str, Any]:
    return compare_inventories(old, new, target, path_map)


def validate_report(
    report: dict[str, Any],
    old: dict[str, Any] | None = None,
    new: dict[str, Any] | None = None,
    target: dict[str, Any] | None = None,
) -> None:
    required_lists = [
        "source_file_added", "source_file_removed", "source_file_changed",
        "source_key_added", "source_key_removed", "source_version_marker_changed",
        "source_value_changed_lexical_only", "target_file_missing", "target_file_extra",
        "target_key_missing", "target_key_extra", "target_version_marker_mismatch",
    ]
    if not isinstance(report, dict) or report.get("schema") != REPORT_SCHEMA:
        raise InventoryError("unsupported report schema")
    if not isinstance(report.get("tool_version"), str):
        raise InventoryError("report tool_version is required")
    for field in required_lists:
        if not isinstance(report.get(field), list):
            raise InventoryError(f"report field {field} must be an array")
    if not isinstance(report.get("limitations"), list):
        raise InventoryError("report limitations must be an array")
    snapshots = report.get("snapshots")
    if not isinstance(snapshots, dict) or set(snapshots) != {"old_source", "new_source", "target"}:
        raise InventoryError("report snapshots must contain old_source, new_source and target")
    for name, snapshot in snapshots.items():
        if not isinstance(snapshot, dict):
            raise InventoryError(f"invalid {name} snapshot")
        if not HEX40_RE.fullmatch(str(snapshot.get("commit_sha", ""))) or not HEX40_RE.fullmatch(str(snapshot.get("tree_sha", ""))):
            raise InventoryError(f"invalid {name} snapshot identity")
        for count_field in ("file_count", "record_count"):
            if not isinstance(snapshot.get(count_field), int) or isinstance(snapshot.get(count_field), bool) or snapshot[count_field] < 0:
                raise InventoryError(f"invalid {name} snapshot {count_field}")
        file_paths = snapshot.get("file_paths")
        if not isinstance(file_paths, list) or any(not isinstance(path, str) or not path for path in file_paths):
            raise InventoryError(f"invalid {name} snapshot file_paths")
        if len(file_paths) != snapshot["file_count"] or len(file_paths) != len(set(file_paths)):
            raise InventoryError(f"{name} snapshot file_paths/count mismatch")
    path_map = report.get("path_map")
    if not isinstance(path_map, dict) or any(not isinstance(key, str) or not isinstance(value, str) or not value for key, value in path_map.items()) or len(path_map.values()) != len(set(path_map.values())):
        raise InventoryError("report path_map is invalid or many-to-one")
    provenance = report.get("path_map_provenance")
    if (
        not isinstance(provenance, dict)
        or provenance.get("source") != "operator_supplied"
        or provenance.get("requirement") != "explicit_one_to_one"
        or provenance.get("entry_count") != len(path_map)
    ):
        raise InventoryError("report path_map_provenance is inconsistent")
    counts = report.get("counts")
    if not isinstance(counts, dict) or any(not isinstance(value, int) or isinstance(value, bool) or value < 0 for value in counts.values()):
        raise InventoryError("report counts must be non-negative integers")
    expected_counts = {
        "old_source_files", "new_source_files", "target_files",
        "old_source_occurrences", "new_source_occurrences", "target_occurrences",
    }
    if set(counts) != expected_counts:
        raise InventoryError("report count fields do not match schema 0.1")
    if counts["old_source_files"] != snapshots["old_source"]["file_count"]:
        raise InventoryError("old_source_files count does not match snapshot")
    if counts["new_source_files"] != snapshots["new_source"]["file_count"]:
        raise InventoryError("new_source_files count does not match snapshot")
    if counts["target_files"] != snapshots["target"]["file_count"]:
        raise InventoryError("target_files count does not match snapshot")
    if counts["old_source_occurrences"] != snapshots["old_source"]["record_count"]:
        raise InventoryError("old_source_occurrences count does not match snapshot")
    if counts["new_source_occurrences"] != snapshots["new_source"]["record_count"]:
        raise InventoryError("new_source_occurrences count does not match snapshot")
    if counts["target_occurrences"] != snapshots["target"]["record_count"]:
        raise InventoryError("target_occurrences count does not match snapshot")

    if old is not None:
        if old["snapshot"] != {
            "commit_sha": snapshots["old_source"]["commit_sha"],
            "tree_sha": snapshots["old_source"]["tree_sha"],
        }:
            raise InventoryError("old_source snapshot provenance mismatch")
        if old["file_count"] != snapshots["old_source"]["file_count"] or old["record_count"] != snapshots["old_source"]["record_count"]:
            raise InventoryError("old_source snapshot counts mismatch")
        if sorted(item["path"] for item in old["files"]) != snapshots["old_source"]["file_paths"]:
            raise InventoryError("old_source snapshot file_paths mismatch")
    if new is not None:
        if new["snapshot"] != {
            "commit_sha": snapshots["new_source"]["commit_sha"],
            "tree_sha": snapshots["new_source"]["tree_sha"],
        }:
            raise InventoryError("new_source snapshot provenance mismatch")
        if new["file_count"] != snapshots["new_source"]["file_count"] or new["record_count"] != snapshots["new_source"]["record_count"]:
            raise InventoryError("new_source snapshot counts mismatch")
        if sorted(item["path"] for item in new["files"]) != snapshots["new_source"]["file_paths"]:
            raise InventoryError("new_source snapshot file_paths mismatch")
    if target is not None:
        if target["snapshot"] != {
            "commit_sha": snapshots["target"]["commit_sha"],
            "tree_sha": snapshots["target"]["tree_sha"],
        }:
            raise InventoryError("target snapshot provenance mismatch")
        if target["file_count"] != snapshots["target"]["file_count"] or target["record_count"] != snapshots["target"]["record_count"]:
            raise InventoryError("target snapshot counts mismatch")
        if sorted(item["path"] for item in target["files"]) != snapshots["target"]["file_paths"]:
            raise InventoryError("target snapshot file_paths mismatch")

    string_fields = (
        "source_file_added", "source_file_removed", "source_file_changed",
        "target_file_extra",
    )
    for field in string_fields:
        if any(not isinstance(value, str) or not value for value in report[field]):
            raise InventoryError(f"report field {field} contains invalid values")

    exact_row_specs = {
        "source_key_added": ("path", "key", "added_occurrences"),
        "source_key_removed": ("path", "key", "removed_occurrences"),
        "source_version_marker_changed": ("path", "key", "occurrence", "old", "new"),
        "source_value_changed_lexical_only": ("path", "key", "occurrence", "old_value_sha256", "new_value_sha256"),
        "target_file_missing": ("source_path", "target_path"),
        "target_key_missing": ("source_path", "target_path", "key", "missing_occurrences"),
        "target_key_extra": ("source_path", "target_path", "key", "extra_occurrences"),
        "target_version_marker_mismatch": ("source_path", "target_path", "key", "source_markers", "target_markers"),
    }
    for field, required_keys in exact_row_specs.items():
        for row in report[field]:
            if not isinstance(row, dict) or set(row) != set(required_keys):
                raise InventoryError(f"report field {field} has an invalid row shape")
            for key in required_keys:
                if key in {"source_markers", "target_markers"}:
                    if not isinstance(row[key], dict):
                        raise InventoryError(f"report field {field} contains invalid {key}")
                    continue
                if key in {"old", "new"}:
                    if row[key] is not None and not isinstance(row[key], str):
                        raise InventoryError(f"report field {field} contains invalid {key}")
                    continue
                if isinstance(row[key], str) and not row[key]:
                    raise InventoryError(f"report field {field} contains empty {key}")
                if key in {"occurrence", "added_occurrences", "removed_occurrences", "missing_occurrences", "extra_occurrences"}:
                    if not isinstance(row[key], int) or isinstance(row[key], bool) or row[key] < 1:
                        raise InventoryError(f"report field {field} contains invalid {key}")
                if isinstance(row[key], (dict, list)):
                    raise InventoryError(f"report field {field} contains null {key}")
    if old is not None and new is not None and target is not None:
        expected = build_expected_report(old, new, target, path_map)
        for field in required_lists:
            if report[field] != expected[field]:
                raise InventoryError(f"report classification truth mismatch: {field}")


def write_new_json(path: Path, value: dict[str, Any]) -> None:
    if path.exists():
        raise InventoryError(f"refusing to overwrite existing output: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Commit-pinned EU5 localization key inventory")
    sub = parser.add_subparsers(dest="command", required=True)
    inventory = sub.add_parser("inventory")
    inventory.add_argument("--repo", type=Path, required=True)
    inventory.add_argument("--repo-url", required=True)
    inventory.add_argument("--commit", required=True)
    inventory.add_argument("--root", required=True)
    inventory.add_argument("--output", type=Path, required=True)
    compare = sub.add_parser("compare")
    compare.add_argument("--old", type=Path, required=True)
    compare.add_argument("--new", type=Path, required=True)
    compare.add_argument("--target", type=Path, required=True)
    compare.add_argument("--path-map", type=Path, required=True)
    compare.add_argument("--output", type=Path, required=True)
    validate = sub.add_parser("validate-report")
    validate.add_argument("--report", type=Path, required=True)
    validate.add_argument("--old", type=Path)
    validate.add_argument("--new", type=Path)
    validate.add_argument("--target", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "inventory":
            result = build_inventory(args.repo, args.repo_url, args.commit, args.root)
        elif args.command == "compare":
            old = load_inventory(args.old)
            new = load_inventory(args.new)
            target = load_inventory(args.target)
            path_map = json.loads(args.path_map.read_text(encoding="utf-8"))
            result = compare_inventories(old, new, target, path_map)
            validate_report(result)
        else:
            result = json.loads(args.report.read_text(encoding="utf-8"))
            old = load_inventory(args.old) if args.old else None
            new = load_inventory(args.new) if args.new else None
            target = load_inventory(args.target) if args.target else None
            if (old is None) != (new is None) or (new is None) != (target is None):
                raise InventoryError("validate-report requires --old, --new and --target together")
            validate_report(result, old, new, target)
            return 0
        write_new_json(args.output, result)
    except (InventoryError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
