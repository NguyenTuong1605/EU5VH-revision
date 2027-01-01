#!/usr/bin/env python3
"""EU5VH Full Repository Audit - Corrected Version (EU5VH-AUDIT-CORRECTION-001).

Audit-only comparison of source/ (English v1.4.10) with
"Europa Universalis V Viet hoa/" (legacy Vietnamese v1.2.4).

Corrections:
* R-01 corrected line-oriented localization parser.
* R-02 composite identity (relative file path + exact key), preserving every occurrence.
* R-03 full reconciliation and token-level technical review.
* R-04 heuristic rename/replacement candidate detection on corrected results.

This script never modifies localization inputs. It writes reports to
reports/full_key_audit/.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = REPO_ROOT / "source"
VI_ROOT = REPO_ROOT / "Europa Universalis V Viet hoa"
REPORT_DIR = REPO_ROOT / "reports" / "full_key_audit"

AUDIT_ID = "EU5VH-AUDIT-CORRECTION-001"
PARENT_AUDIT_BRANCH = "audit/full-repository-audit-v1.4.10"
PARENT_AUDIT_COMMIT = "f69fceed3a027a1ce13df3a7ca60b3e3963a27ba"
CORRECTION_BRANCH = "audit/full-repository-audit-correction-1"
EXPECTED_SOURCE_ENTRY_COUNT = 253404  # EU5_LOCALIZATION_GRAMMAR_EVIDENCE.md

# ---------------------------------------------------------------------------
# R-01: corrected parser
# ---------------------------------------------------------------------------

KEY_LINE_RE = re.compile(r"^(\s*)([A-Za-z0-9_.\-']+):(.*)$")
LANG_HEADER_RE = re.compile(r"^\s*l_[a-z_]+:\s*(?:#.*)?$")
VERSIONED_KEY_RE = re.compile(r"^\s*([A-Za-z0-9_.\-']+):(\d+)\s+\"")

# Token patterns used by the R-03 technical review. Values are kept as raw text.
DOLLAR_RE = re.compile(r"\$[^$\n]+\$")
ICON_RE = re.compile(r"@[A-Za-z0-9_.-]+!")
ESCAPED_QUOTE_RE = re.compile(r'\\"')
NEWLINE_ESCAPE_RE = re.compile(r"\\n")
FORMAT_TOKEN_RE = re.compile(
    r"#!|#indent_newline:\d+|#[A-Za-z][A-Za-z0-9_]*"
)


@dataclass
class ParseIssue:
    file_path: str
    line_number: int
    issue_type: str
    key_candidate: Optional[str]
    raw_line: str
    detail: str


@dataclass
class LocalizationEntry:
    file_path: str
    key: str
    value: str
    line_number: int
    occurrence_index: int
    raw_line: str


@dataclass
class ParsedFile:
    file_path: str
    entries: List[LocalizationEntry]
    issues: List[ParseIssue]
    sha256: str
    stats: Dict[str, Any] = field(default_factory=dict)

    @property
    def by_key(self) -> Dict[str, List[LocalizationEntry]]:
        grouped: Dict[str, List[LocalizationEntry]] = defaultdict(list)
        for entry in self.entries:
            grouped[entry.key].append(entry)
        return dict(grouped)

    @property
    def duplicate_groups(self) -> Dict[str, List[LocalizationEntry]]:
        return {k: v for k, v in self.by_key.items() if len(v) > 1}


class LocalizationParser:
    """Line-oriented localization parser implementing corrected R-01 rules.

    It distinguishes language headers, comments, blank lines, valid quoted
    entries, malformed declarations and unsupported constructs. It preserves
    raw key/value strings and every occurrence (including repeated keys).
    """

    def parse_file(self, filepath: Path, root: Path) -> ParsedFile:
        rel_path = filepath.relative_to(root).as_posix()
        raw_bytes = filepath.read_bytes()
        digest = hashlib.sha256(raw_bytes).hexdigest()
        had_bom = raw_bytes.startswith(b"\xef\xbb\xbf")
        try:
            if had_bom:
                content = raw_bytes[3:].decode("utf-8")
            else:
                content = raw_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            issue = ParseIssue(
                rel_path, 0, "decode_error", None, "",
                f"UTF-8 decode failed: {exc}",
            )
            return ParsedFile(rel_path, [], [issue], digest,
                              {"had_bom": had_bom, "decode_error": True,
                               "line_ending": _line_ending(raw_bytes)})

        entries: List[LocalizationEntry] = []
        issues: List[ParseIssue] = []
        key_counts: Counter[str] = Counter()
        stats: Counter[str] = Counter()

        for line_number, line in enumerate(content.splitlines(), 1):
            stripped = line.strip()
            if not stripped:
                stats["blank_lines"] += 1
                continue
            if stripped.startswith("#"):
                stats["comment_lines"] += 1
                continue
            if LANG_HEADER_RE.match(line):
                stats["language_headers"] += 1
                continue
            versioned = VERSIONED_KEY_RE.match(line)
            if versioned:
                stats["malformed_lines"] += 1
                issues.append(ParseIssue(
                    rel_path, line_number, "unsupported_versioned_key_syntax",
                    versioned.group(1), line,
                    "Versioned key syntax (key:<digits> \"value\") is not "
                    "implemented; declaration was not counted as an entry.",
                ))
                continue
            match = KEY_LINE_RE.match(line)
            if not match:
                stats["non_entry_lines"] += 1
                issues.append(ParseIssue(
                    rel_path, line_number, "non_entry_line", None, line,
                    "Line is neither blank/comment/header nor a recognizable "
                    "key declaration.",
                ))
                continue

            key = match.group(2)
            rest = match.group(3)
            rest_stripped = rest.strip()
            if not rest_stripped.startswith('"'):
                stats["malformed_lines"] += 1
                issues.append(ParseIssue(
                    rel_path, line_number, "malformed_unquoted_value", key, line,
                    "Key declaration value does not begin with a double quote; "
                    "line was not counted as a valid entry.",
                ))
                continue

            rest_start_offset = len(rest) - len(rest.lstrip())
            open_index = match.start(3) + rest_start_offset
            quote_positions: List[int] = []
            escaped = False
            for idx in range(open_index + 1, len(line)):
                ch = line[idx]
                if escaped:
                    escaped = False
                    continue
                if ch == "\\":
                    escaped = True
                    continue
                if ch == '"':
                    quote_positions.append(idx)
            close_index: Optional[int] = None
            for pos in quote_positions:
                suffix = line[pos + 1:].strip()
                if suffix == "" or suffix.startswith("#"):
                    close_index = pos
                    break
            if close_index is None:
                stats["malformed_lines"] += 1
                issues.append(ParseIssue(
                    rel_path, line_number, "unterminated_quoted_value", key, line,
                    "No unescaped closing quote followed by end-of-line or an "
                    "inline comment was found; line was not counted as an entry.",
                ))
                continue

            value = line[open_index + 1:close_index]
            occurrence_index = key_counts[key]
            key_counts[key] += 1
            entries.append(LocalizationEntry(
                file_path=rel_path,
                key=key,
                value=value,
                line_number=line_number,
                occurrence_index=occurrence_index,
                raw_line=line,
            ))
            stats["entries"] += 1
            if line[close_index + 1:].strip().startswith("#"):
                stats["entries_with_trailing_comment"] += 1
            if len(quote_positions) > 1 and not (
                line[quote_positions[0] + 1:].strip() in ("",) or
                line[quote_positions[0] + 1:].strip().startswith("#")
            ):
                stats["entries_with_unescaped_inner_quotes"] += 1

        stats["unique_keys"] = len(key_counts)
        stats["duplicate_key_groups"] = sum(1 for v in key_counts.values() if v > 1)
        stats["duplicate_extra_occurrences"] = sum(v - 1 for v in key_counts.values() if v > 1)
        stats["had_bom"] = had_bom
        stats["line_ending"] = _line_ending(raw_bytes)
        return ParsedFile(rel_path, entries, issues, digest, dict(stats))


def _line_ending(raw_bytes: bytes) -> str:
    if b"\r\n" in raw_bytes:
        return "CRLF"
    if b"\n" in raw_bytes:
        return "LF"
    return "NONE"


def discover_yml_files(root: Path) -> Dict[str, Path]:
    """Return relative POSIX path -> absolute path for all .yml files."""
    return {
        p.relative_to(root).as_posix(): p
        for p in sorted(root.rglob("*.yml"))
    }


def parse_tree(root: Path) -> Dict[str, ParsedFile]:
    parser = LocalizationParser()
    files = discover_yml_files(root)
    return {rel: parser.parse_file(path, root) for rel, path in files.items()}


def inventory_digest(parsed_files: Dict[str, ParsedFile]) -> str:
    payload = "".join(
        f"{rel}\0{parsed_files[rel].sha256}\n" for rel in sorted(parsed_files)
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


SOURCE_MANIFEST_PATH = (
    REPO_ROOT / "documentation" / "technical-integrity"
    / "EU5_V1.4.10_SOURCE_MANIFEST.json"
)


def verify_source_manifest(
    source_parsed: Dict[str, ParsedFile],
) -> Dict[str, Any]:
    """Check the parsed source inventory against the pinned source manifest.

    The manifest stores Git blob identities for LF-normalized content
    (``.gitattributes`` uses ``* text=auto``). On Windows checkouts the working
    tree may contain CRLF even though the Git blob contains LF, so CRLF is
    normalized to LF before computing the Git blob SHA-1. This is a read-only
    consistency check against the existing evidence file.
    """
    result: Dict[str, Any] = {
        "manifest_path": (
            "documentation/technical-integrity/"
            "EU5_V1.4.10_SOURCE_MANIFEST.json"
        ),
        "available": False,
        "manifest_id": "",
        "file_count_matches": False,
        "path_set_matches": False,
        "git_blob_matches": 0,
        "git_blob_mismatches": 0,
        "expected_total_lf_bytes": 0,
        "observed_total_lf_bytes": 0,
        "all_match": False,
        "line_ending_normalization": (
            "CRLF normalized to LF to match Git blob content"
        ),
    }
    if not SOURCE_MANIFEST_PATH.is_file():
        return result

    manifest_data = json.loads(SOURCE_MANIFEST_PATH.read_text(encoding="utf-8"))
    rows = manifest_data.get("files", [])
    manifest_by_rel = {
        str(row["path"]).removeprefix("source/"): row for row in rows
    }
    observed_paths = set(source_parsed)
    file_count_matches = (
        manifest_data.get("file_count") == len(rows) == len(source_parsed)
    )
    path_set_matches = set(manifest_by_rel) == observed_paths

    blob_matches = 0
    blob_mismatches = 0
    observed_total_lf_bytes = 0
    for rel, row in sorted(manifest_by_rel.items()):
        source_path = SOURCE_ROOT / rel
        if rel not in source_parsed or not source_path.is_file():
            blob_mismatches += 1
            continue
        normalized = source_path.read_bytes().replace(b"\r\n", b"\n")
        observed_total_lf_bytes += len(normalized)
        blob_sha1 = hashlib.sha1(
            b"blob "
            + str(len(normalized)).encode("ascii")
            + b"\0"
            + normalized
        ).hexdigest()
        if (
            blob_sha1 == row.get("git_blob_sha1")
            and len(normalized) == row.get("size_bytes")
        ):
            blob_matches += 1
        else:
            blob_mismatches += 1

    all_match = (
        file_count_matches
        and path_set_matches
        and blob_mismatches == 0
        and blob_matches == len(rows)
        and observed_total_lf_bytes == manifest_data.get("total_size_bytes")
    )
    result.update({
        "available": True,
        "manifest_id": manifest_data.get("manifest_id", ""),
        "file_count_matches": file_count_matches,
        "path_set_matches": path_set_matches,
        "git_blob_matches": blob_matches,
        "git_blob_mismatches": blob_mismatches,
        "expected_total_lf_bytes": manifest_data.get("total_size_bytes"),
        "observed_total_lf_bytes": observed_total_lf_bytes,
        "all_match": all_match,
    })
    return result


# ---------------------------------------------------------------------------
# R-02: composite identity, duplicates, reconciliation
# ---------------------------------------------------------------------------


def build_composites(
    parsed_files: Dict[str, ParsedFile],
) -> Dict[Tuple[str, str], List[LocalizationEntry]]:
    """Group all occurrences by composite identity (file_path, key), preserving order."""
    grouped: Dict[Tuple[str, str], List[LocalizationEntry]] = defaultdict(list)
    for rel in sorted(parsed_files):
        for entry in parsed_files[rel].entries:
            grouped[(entry.file_path, entry.key)].append(entry)
    return dict(grouped)


@dataclass
class ReconcileResult:
    matched_pairs: List[Tuple[LocalizationEntry, LocalizationEntry]]
    source_only_entries: List[LocalizationEntry]
    vi_only_entries: List[LocalizationEntry]
    source_excess_entries: List[LocalizationEntry]
    vi_excess_entries: List[LocalizationEntry]
    matched_composites: Set[Tuple[str, str]]
    source_only_composites: Set[Tuple[str, str]]
    vi_only_composites: Set[Tuple[str, str]]
    partial_count_mismatch_composites: Set[Tuple[str, str]]
    matched_unchanged_pairs: List[Tuple[LocalizationEntry, LocalizationEntry]]
    matched_changed_pairs: List[Tuple[LocalizationEntry, LocalizationEntry]]


def reconcile(
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
) -> ReconcileResult:
    src = build_composites(source_parsed)
    vi = build_composites(vi_parsed)
    matched_pairs: List[Tuple[LocalizationEntry, LocalizationEntry]] = []
    source_only: List[LocalizationEntry] = []
    vi_only: List[LocalizationEntry] = []
    source_excess: List[LocalizationEntry] = []
    vi_excess: List[LocalizationEntry] = []
    matched_comp: Set[Tuple[str, str]] = set()
    source_only_comp: Set[Tuple[str, str]] = set()
    vi_only_comp: Set[Tuple[str, str]] = set()
    partial_mismatch: Set[Tuple[str, str]] = set()

    for comp in sorted(set(src) | set(vi)):
        s_list = src.get(comp)
        v_list = vi.get(comp)
        if s_list and v_list:
            matched_comp.add(comp)
            pair_count = min(len(s_list), len(v_list))
            for idx in range(pair_count):
                matched_pairs.append((s_list[idx], v_list[idx]))
            if len(s_list) > pair_count:
                source_excess.extend(s_list[pair_count:])
                partial_mismatch.add(comp)
            if len(v_list) > pair_count:
                vi_excess.extend(v_list[pair_count:])
                partial_mismatch.add(comp)
        elif s_list:
            source_only_comp.add(comp)
            source_only.extend(s_list)
        else:
            vi_only_comp.add(comp)
            vi_only.extend(v_list or [])

    unchanged = [(s, v) for s, v in matched_pairs if s.value == v.value]
    changed = [(s, v) for s, v in matched_pairs if s.value != v.value]
    return ReconcileResult(
        matched_pairs=matched_pairs,
        source_only_entries=source_only,
        vi_only_entries=vi_only,
        source_excess_entries=source_excess,
        vi_excess_entries=vi_excess,
        matched_composites=matched_comp,
        source_only_composites=source_only_comp,
        vi_only_composites=vi_only_comp,
        partial_count_mismatch_composites=partial_mismatch,
        matched_unchanged_pairs=unchanged,
        matched_changed_pairs=changed,
    )


def analyze_duplicates(
    scope: str,
    parsed_files: Dict[str, ParsedFile],
) -> List[Dict[str, Any]]:
    """Report within-file duplicate occurrences and cross-file key reuse separately."""
    rows: List[Dict[str, Any]] = []
    key_to_files: Dict[str, List[Tuple[str, LocalizationEntry]]] = defaultdict(list)
    for rel in sorted(parsed_files):
        pf = parsed_files[rel]
        for key, occurrences in sorted(pf.by_key.items()):
            key_to_files[key].extend((rel, e) for e in occurrences)
            if len(occurrences) > 1:
                rows.append({
                    "scope": scope,
                    "duplicate_type": "WITHIN_FILE_DUPLICATE",
                    "key": key,
                    "files": rel,
                    "occurrence_count": len(occurrences),
                    "line_numbers": ";".join(str(e.line_number) for e in occurrences),
                    "occurrence_indexes": ";".join(str(e.occurrence_index) for e in occurrences),
                    "values_json": json.dumps([e.value for e in occurrences], ensure_ascii=False),
                    "evidence": (
                        f"Key occurs {len(occurrences)} times in the same file; "
                        "all occurrences preserved with occurrence_index."
                    ),
                    "manual_review_required": "YES",
                })
    for key, occurrences in sorted(key_to_files.items()):
        files = sorted({rel for rel, _ in occurrences})
        if len(files) > 1:
            rows.append({
                "scope": scope,
                "duplicate_type": "CROSS_FILE_KEY_REUSE",
                "key": key,
                "files": ";".join(files),
                "occurrence_count": len(occurrences),
                "line_numbers": ";".join(f"{rel}:{e.line_number}" for rel, e in occurrences),
                "occurrence_indexes": ";".join(f"{rel}:{e.occurrence_index}" for rel, e in occurrences),
                "values_json": json.dumps([e.value for rel, e in occurrences], ensure_ascii=False),
                "evidence": (
                    f"Exact key occurs in {len(files)} distinct files; this is "
                    "cross-file key reuse, not a within-file duplicate."
                ),
                "manual_review_required": "YES",
            })
    return rows


def find_cross_file_relationships(
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
    recon: ReconcileResult,
) -> List[Dict[str, Any]]:
    """Same exact key in different source/VI files (file-move candidates).

    Reported separately from key renames and duplicates. Same-key occurrences
    at the same relative path are matched composites and are not listed here.
    """
    src = build_composites(source_parsed)
    vi = build_composites(vi_parsed)
    rows: List[Dict[str, Any]] = []
    source_only_unmatched = set(recon.source_only_composites)
    vi_only_unmatched = set(recon.vi_only_composites)
    keys = sorted({k for _, k in source_only_unmatched} & {k for _, k in vi_only_unmatched})
    for key in keys:
        s_comps = sorted(c for c in source_only_unmatched if c[1] == key)
        v_comps = sorted(c for c in vi_only_unmatched if c[1] == key)
        for sc in s_comps:
            for vc in v_comps:
                if sc[0] == vc[0]:
                    continue
                for s_entry in src[sc]:
                    for v_entry in vi[vc]:
                        rows.append({
                            "relationship_type": "SAME_KEY_CROSS_FILE_MOVE_CANDIDATE",
                            "key": key,
                            "source_file": s_entry.file_path,
                            "source_line": s_entry.line_number,
                            "source_occurrence_index": s_entry.occurrence_index,
                            "source_value": s_entry.value,
                            "vi_file": v_entry.file_path,
                            "vi_line": v_entry.line_number,
                            "vi_occurrence_index": v_entry.occurrence_index,
                            "vi_value": v_entry.value,
                            "evidence": (
                                "Exact key is unmatched at its source location and "
                                "found at a different target file; possible file "
                                "relocation/reorganization, not a key rename. "
                                "Requires manual verification."
                            ),
                            "confidence": "HIGH",
                            "manual_verification_required": "YES",
                        })
    return rows


def _build_key_file_index(
    parsed_files: Dict[str, ParsedFile],
) -> Dict[str, List[Tuple[str, LocalizationEntry]]]:
    index: Dict[str, List[Tuple[str, LocalizationEntry]]] = defaultdict(list)
    for rel in sorted(parsed_files):
        for entry in parsed_files[rel].entries:
            index[entry.key].append((rel, entry))
    return index


def classify_missing_and_extra(
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
    recon: ReconcileResult,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    vi_key_index = _build_key_file_index(vi_parsed)
    src_key_index = _build_key_file_index(source_parsed)
    malformed_target: Dict[Tuple[str, str], List[ParseIssue]] = defaultdict(list)
    for rel, pf in vi_parsed.items():
        for issue in pf.issues:
            if issue.key_candidate and issue.issue_type in (
                "malformed_unquoted_value", "unterminated_quoted_value",
            ):
                malformed_target[(rel, issue.key_candidate)].append(issue)

    source_excess_ids = {
        (e.file_path, e.key, e.occurrence_index)
        for e in recon.source_excess_entries
    }
    vi_excess_ids = {
        (e.file_path, e.key, e.occurrence_index)
        for e in recon.vi_excess_entries
    }

    missing_rows: List[Dict[str, Any]] = []
    for entry in sorted(
        recon.source_only_entries + recon.source_excess_entries,
        key=lambda e: (e.file_path, e.key, e.occurrence_index, e.line_number),
    ):
        entry_id = (entry.file_path, entry.key, entry.occurrence_index)
        comp = (entry.file_path, entry.key)
        if comp in malformed_target:
            issues = malformed_target[comp]
            classification = "SOURCE_ONLY_TARGET_MALFORMED_DECLARATION"
            detail = "; ".join(
                f"{i.issue_type} at line {i.line_number}" for i in issues
            )
            evidence = (
                "Target file contains a malformed declaration for this key that "
                f"was excluded from valid entries ({detail})."
            )
            action = "Repair target declaration and re-run audit; do not treat as translated."
            confidence = "HIGH"
        elif entry_id in source_excess_ids:
            classification = "SOURCE_EXCESS_OCCURRENCE_IN_MATCHED_COMPOSITE"
            evidence = "Extra source occurrence beyond matched occurrence count for this composite identity."
            action = "Review duplicate occurrence semantics; do not overwrite silently."
            confidence = "HIGH"
        else:
            other_vi_files = sorted({rel for rel, _ in vi_key_index.get(entry.key, []) if rel != entry.file_path})
            if other_vi_files:
                classification = "SOURCE_ONLY_KEY_PRESENT_IN_OTHER_VI_FILE"
                evidence = (
                    "No valid entry at source composite path; same exact key occurs "
                    f"in other target file(s): {', '.join(other_vi_files)}. "
                    "See 09_CROSS_FILE_KEY_RELATIONSHIPS.csv."
                )
                action = "Verify whether this is a file relocation or a missing key; cross-file relationship reported separately."
            else:
                classification = "SOURCE_ONLY_COMPOSITE"
                evidence = "Composite identity (file_path, key) exists in source but not in target valid entries."
                action = "Translate/add to the target file (and verify against current source value)."
            confidence = "HIGH"
        missing_rows.append({
            "file_path": entry.file_path,
            "key": entry.key,
            "occurrence_index": entry.occurrence_index,
            "source_line": entry.line_number,
            "source_value": entry.value,
            "classification": classification,
            "evidence": evidence,
            "confidence": confidence,
            "recommended_action": action,
        })

    extra_rows: List[Dict[str, Any]] = []
    for entry in sorted(
        recon.vi_only_entries + recon.vi_excess_entries,
        key=lambda e: (e.file_path, e.key, e.occurrence_index, e.line_number),
    ):
        if (entry.file_path, entry.key, entry.occurrence_index) in vi_excess_ids:
            classification = "VI_EXCESS_OCCURRENCE_IN_MATCHED_COMPOSITE"
            evidence = "Extra target occurrence beyond matched occurrence count for this composite identity."
            action = "Review duplicate occurrence semantics; do not overwrite silently."
            confidence = "HIGH"
        else:
            other_src_files = sorted({rel for rel, _ in src_key_index.get(entry.key, []) if rel != entry.file_path})
            if other_src_files:
                classification = "VI_ONLY_KEY_PRESENT_IN_OTHER_SOURCE_FILE"
                evidence = (
                    "No source entry at target file path; same exact key occurs in "
                    f"other source file(s): {', '.join(other_src_files)}. "
                    "See 09_CROSS_FILE_KEY_RELATIONSHIPS.csv."
                )
                action = "Verify whether target entry belongs in another file or is obsolete/relocated."
            else:
                classification = "VI_ONLY_COMPOSITE"
                evidence = "Composite identity (file_path, key) exists in target valid entries but not in source."
                action = "Review provenance: may be obsolete, renamed, relocated, or from a different version."
            confidence = "HIGH"
        extra_rows.append({
            "file_path": entry.file_path,
            "key": entry.key,
            "occurrence_index": entry.occurrence_index,
            "vi_line": entry.line_number,
            "vi_value": entry.value,
            "classification": classification,
            "evidence": evidence,
            "confidence": confidence,
            "recommended_action": action,
        })
    return missing_rows, extra_rows

# ---------------------------------------------------------------------------
# R-03: token extraction and technical review
# ---------------------------------------------------------------------------


def extract_scope_tokens(text: str) -> Tuple[List[str], int, int]:
    """Return outermost balanced bracket expressions plus unmatched counts."""
    tokens: List[str] = []
    stack: List[int] = []
    unmatched_close = 0
    for idx, ch in enumerate(text):
        if ch == "[":
            stack.append(idx)
        elif ch == "]":
            if stack:
                start = stack.pop()
                if not stack:
                    tokens.append(text[start:idx + 1])
            else:
                unmatched_close += 1
    return tokens, len(stack), unmatched_close


def extract_format_tokens(text: str) -> Dict[str, List[str]]:
    result = {"FORMAT_TAG": [], "FORMAT_TAG_CLOSE": [], "FORMAT_DIRECTIVE": []}
    for match in FORMAT_TOKEN_RE.finditer(text):
        token = match.group(0)
        if token == "#!":
            result["FORMAT_TAG_CLOSE"].append(token)
        elif token.startswith("#indent_newline:"):
            result["FORMAT_DIRECTIVE"].append(token)
        else:
            result["FORMAT_TAG"].append(token)
    return result


def extract_tokens(text: str) -> Tuple[Dict[str, List[str]], Dict[str, int]]:
    scopes, open_unmatched, close_unmatched = extract_scope_tokens(text)
    formats = extract_format_tokens(text)
    tokens: Dict[str, List[str]] = {
        "SCOPE_VARIABLE": scopes,
        "DOLLAR_PLACEHOLDER": DOLLAR_RE.findall(text),
        "FORMAT_TAG": formats["FORMAT_TAG"],
        "FORMAT_TAG_CLOSE": formats["FORMAT_TAG_CLOSE"],
        "FORMAT_DIRECTIVE": formats["FORMAT_DIRECTIVE"],
        "ICON": ICON_RE.findall(text),
        "ESCAPED_QUOTE": ESCAPED_QUOTE_RE.findall(text),
        "NEWLINE": NEWLINE_ESCAPE_RE.findall(text),
    }
    structure = {
        "unmatched_open_brackets": open_unmatched,
        "unmatched_close_brackets": close_unmatched,
    }
    return tokens, structure


TOKEN_TYPES = [
    "SCOPE_VARIABLE",
    "DOLLAR_PLACEHOLDER",
    "FORMAT_TAG",
    "FORMAT_TAG_CLOSE",
    "FORMAT_DIRECTIVE",
    "ICON",
    "ESCAPED_QUOTE",
    "NEWLINE",
]

HIGH_SEVERITY_TOKEN_TYPES = {
    "SCOPE_VARIABLE", "DOLLAR_PLACEHOLDER", "FORMAT_TAG",
    "FORMAT_TAG_CLOSE", "FORMAT_DIRECTIVE", "ESCAPED_QUOTE",
}


def compare_tokens(
    source_value: str,
    target_value: str,
    file_path: str,
    key: str,
    occurrence_index: int,
    source_line: int,
    target_line: int,
) -> List[Dict[str, Any]]:
    """Compare exact tokens by type, multiset and sequence.

    Missing/extra multiset differences are review findings, not automatic
    translation defects. Order-only differences are informational because
    target-language word order can legitimately reorder tokens.
    """
    findings: List[Dict[str, Any]] = []
    src_tokens, src_struct = extract_tokens(source_value)
    tgt_tokens, tgt_struct = extract_tokens(target_value)

    for token_type in TOKEN_TYPES:
        s_list = src_tokens[token_type]
        t_list = tgt_tokens[token_type]
        if s_list == t_list:
            continue
        src_counter = Counter(s_list)
        tgt_counter = Counter(t_list)
        missing = list((src_counter - tgt_counter).elements())
        extra = list((tgt_counter - src_counter).elements())
        if missing or extra:
            if missing and extra:
                diff_type = "MISSING_AND_EXTRA_IN_TARGET"
            elif missing:
                diff_type = "MISSING_IN_TARGET"
            else:
                diff_type = "EXTRA_IN_TARGET"
            severity = "HIGH" if token_type in HIGH_SEVERITY_TOKEN_TYPES else "MEDIUM"
            classification = "TOKEN_DIFFERENCE_REQUIRES_REVIEW"
            description = (
                f"Exact token multiset difference in {token_type}: "
                f"{len(missing)} source token(s) missing in target, "
                f"{len(extra)} extra target token(s). Heuristic token check; "
                "may reflect source version drift, localization adaptation, or "
                "a genuine defect. Not a confirmed translation defect."
            )
        else:
            diff_type = "ORDER_DIFFERENCE"
            severity = "INFO"
            classification = "TOKEN_ORDER_DIFFERENCE_REVIEW_ONLY"
            description = (
                f"Token multiset matches in {token_type}, but sequence order differs. "
                "May be legitimate target-language ordering; informational review "
                "only, not classified as a defect."
            )
        findings.append({
            "file_path": file_path,
            "key": key,
            "occurrence_index": occurrence_index,
            "source_line": source_line,
            "target_line": target_line,
            "category": token_type,
            "severity": severity,
            "difference_type": diff_type,
            "classification": classification,
            "source_evidence": json.dumps(s_list, ensure_ascii=False),
            "target_evidence": json.dumps(t_list, ensure_ascii=False),
            "missing_tokens": json.dumps(missing, ensure_ascii=False),
            "extra_tokens": json.dumps(extra, ensure_ascii=False),
            "description": description,
            "source_value": source_value,
            "target_value": target_value,
        })

    if (src_struct["unmatched_open_brackets"], src_struct["unmatched_close_brackets"]) != (
        tgt_struct["unmatched_open_brackets"], tgt_struct["unmatched_close_brackets"]
    ):
        findings.append({
            "file_path": file_path,
            "key": key,
            "occurrence_index": occurrence_index,
            "source_line": source_line,
            "target_line": target_line,
            "category": "BRACKET_STRUCTURE",
            "severity": "HIGH",
            "difference_type": "STRUCTURE_DIFFERENCE",
            "classification": "TOKEN_DIFFERENCE_REQUIRES_REVIEW",
            "source_evidence": json.dumps(src_struct, ensure_ascii=False),
            "target_evidence": json.dumps(tgt_struct, ensure_ascii=False),
            "missing_tokens": "[]",
            "extra_tokens": "[]",
            "description": (
                "Unmatched square-bracket counts differ between source and target. "
                "Structural review required; not a confirmed translation defect."
            ),
            "source_value": source_value,
            "target_value": target_value,
        })
    return findings


def run_technical_review(recon: ReconcileResult) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    for source_entry, vi_entry in recon.matched_changed_pairs:
        findings.extend(compare_tokens(
            source_entry.value,
            vi_entry.value,
            source_entry.file_path,
            source_entry.key,
            source_entry.occurrence_index,
            source_entry.line_number,
            vi_entry.line_number,
        ))
    return findings


# ---------------------------------------------------------------------------
# R-04: heuristic rename/replacement candidates
# ---------------------------------------------------------------------------


def trigrams(text: str) -> Set[str]:
    lowered = text.lower()
    if not lowered:
        return set()
    if len(lowered) < 3:
        return {lowered}
    return {lowered[i:i + 3] for i in range(len(lowered) - 2)}


def trigram_similarity(
    a: str,
    b: str,
    trigram_a: Optional[Set[str]] = None,
    trigram_b: Optional[Set[str]] = None,
) -> float:
    set_a = trigram_a if trigram_a is not None else trigrams(a)
    set_b = trigram_b if trigram_b is not None else trigrams(b)
    if not set_a or not set_b:
        return 0.0
    intersection = len(set_a & set_b)
    union = len(set_a) + len(set_b) - intersection
    return intersection / union if union else 0.0


def _file_relation(source_file: str, candidate_file: str) -> Tuple[str, float]:
    if source_file == candidate_file:
        return "SAME_FILE", 1.0
    if Path(source_file).parent == Path(candidate_file).parent:
        return "SAME_DIRECTORY", 0.5
    return "DIFFERENT_DIRECTORY", 0.0


def confidence_from_score(score: float) -> str:
    if score >= 0.85:
        return "HIGH"
    if score >= 0.75:
        return "MEDIUM"
    return "LOW"


def find_rename_replacement_candidates(
    recon: ReconcileResult,
    score_threshold: float = 0.65,
) -> List[Dict[str, Any]]:
    """Heuristic candidates between unmatched source/target composite entries.

    Candidate generation domain:
    * same-file pairs with key-name trigram Jaccard >= 0.5 (via trigram index);
    * cross-file pairs with exact value equality; or
    * cross-file pairs whose lowercase key names are equal (case-only key change).

    Score = 0.70*name_similarity + 0.20*value_similarity + 0.10*file_score.
    One deterministically selected best candidate per source-only occurrence is
    reported; ties are disclosed. All candidates require manual verification.
    """
    src_entries = recon.source_only_entries
    vi_entries = recon.vi_only_entries
    if not src_entries or not vi_entries:
        return []

    vi_by_value: Dict[str, List[int]] = defaultdict(list)
    vi_by_lower: Dict[str, List[int]] = defaultdict(list)
    for j, entry in enumerate(vi_entries):
        vi_by_value[entry.value].append(j)
        vi_by_lower[entry.key.lower()].append(j)

    src_by_file: Dict[str, List[int]] = defaultdict(list)
    vi_by_file: Dict[str, List[int]] = defaultdict(list)
    for i, entry in enumerate(src_entries):
        src_by_file[entry.file_path].append(i)
    for j, entry in enumerate(vi_entries):
        vi_by_file[entry.file_path].append(j)

    key_tg_cache: Dict[str, Set[str]] = {}

    def cached_tg(text: str) -> Set[str]:
        result = key_tg_cache.get(text)
        if result is None:
            result = trigrams(text)
            key_tg_cache[text] = result
        return result

    rows: List[Dict[str, Any]] = []
    for source_file, source_indices in sorted(src_by_file.items()):
        same_file_vi = vi_by_file.get(source_file, [])
        trigram_inverted: Dict[str, List[int]] = defaultdict(list)
        for j in same_file_vi:
            for token in cached_tg(vi_entries[j].key):
                trigram_inverted[token].append(j)

        for i in source_indices:
            source_entry = src_entries[i]
            source_key_tg = cached_tg(source_entry.key)
            candidate_specs: Dict[int, str] = {}
            overlap_counts: Counter[int] = Counter()
            for token in source_key_tg:
                for j in trigram_inverted.get(token, ()):
                    overlap_counts[j] += 1
            for j, overlap in overlap_counts.items():
                candidate_key_tg = cached_tg(vi_entries[j].key)
                union = len(source_key_tg) + len(candidate_key_tg) - overlap
                if union and overlap / union >= 0.5:
                    candidate_specs[j] = "SAME_FILE_TRIGRAM"
            for j in vi_by_value.get(source_entry.value, ()):
                if vi_entries[j].file_path != source_file:
                    candidate_specs.setdefault(j, "CROSS_FILE_EXACT_VALUE")
            for j in vi_by_lower.get(source_entry.key.lower(), ()):
                if vi_entries[j].file_path != source_file:
                    candidate_specs.setdefault(j, "CROSS_FILE_CASEFOLD_KEY")

            scored: List[Dict[str, Any]] = []
            for j, generation_reason in candidate_specs.items():
                candidate_entry = vi_entries[j]
                if candidate_entry.key == source_entry.key:
                    continue  # same-key file moves are reported separately in 09.
                name_sim = trigram_similarity(
                    source_entry.key, candidate_entry.key,
                    source_key_tg, cached_tg(candidate_entry.key),
                )
                value_sim = trigram_similarity(source_entry.value, candidate_entry.value)
                relation, file_score = _file_relation(
                    source_entry.file_path, candidate_entry.file_path
                )
                score = 0.70 * name_sim + 0.20 * value_sim + 0.10 * file_score
                if score >= score_threshold:
                    scored.append({
                        "score": score,
                        "entry": candidate_entry,
                        "name_sim": name_sim,
                        "value_sim": value_sim,
                        "relation": relation,
                        "reason": generation_reason,
                        "exact_value_match": source_entry.value == candidate_entry.value,
                    })
            if not scored:
                continue
            scored.sort(key=lambda c: (
                -c["score"], c["entry"].file_path, c["entry"].key,
                c["entry"].occurrence_index, c["entry"].line_number,
            ))
            best_score = scored[0]["score"]
            tied = [c for c in scored if abs(c["score"] - best_score) < 1e-9]
            best = tied[0]
            candidate = best["entry"]
            selection_status = (
                "UNIQUE_BEST_CANDIDATE" if len(tied) == 1
                else "TIED_BEST_CANDIDATES_REQUIRE_MANUAL_SELECTION"
            )
            evidence = (
                f"name_similarity={best['name_sim']:.4f}; "
                f"value_similarity={best['value_sim']:.4f}; "
                f"exact_value_match={'yes' if best['exact_value_match'] else 'no'}; "
                f"file_relation={best['relation']}; "
                f"candidate_generation={best['reason']}; "
                f"heuristic_score={best['score']:.4f}; "
                f"selection={selection_status}; tied_best_count={len(tied)}; "
                "candidate only, NOT a confirmed rename; manual verification required."
            )
            rows.append({
                "source_file": source_entry.file_path,
                "source_key": source_entry.key,
                "source_value": source_entry.value,
                "source_line": source_entry.line_number,
                "source_occurrence_index": source_entry.occurrence_index,
                "candidate_file": candidate.file_path,
                "candidate_key": candidate.key,
                "candidate_value": candidate.value,
                "candidate_line": candidate.line_number,
                "candidate_occurrence_index": candidate.occurrence_index,
                "candidate_type": "KEY_RENAME_OR_REPLACEMENT_CANDIDATE",
                "confidence": confidence_from_score(best["score"]),
                "evidence": evidence,
                "manual_verification_required": "YES",
                "score": f"{best['score']:.6f}",
                "name_similarity": f"{best['name_sim']:.6f}",
                "value_similarity": f"{best['value_sim']:.6f}",
                "file_relation": best["relation"],
                "candidate_generation": best["reason"],
                "selection_status": selection_status,
                "tied_best_count": len(tied),
            })
    rows.sort(key=lambda r: (
        -float(r["score"]), r["source_file"], r["source_key"],
        r["source_occurrence_index"], r["candidate_file"], r["candidate_key"],
    ))
    return rows


# ---------------------------------------------------------------------------
# File classification and inventory summaries
# ---------------------------------------------------------------------------


def build_file_classification(
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for rel in sorted(set(source_parsed) | set(vi_parsed)):
        sf = source_parsed.get(rel)
        vf = vi_parsed.get(rel)
        if sf and vf:
            status = "BOTH"
        elif sf:
            status = "SOURCE_ONLY"
        else:
            status = "VIETNAMESE_ONLY"
        rows.append({
            "file_path": rel,
            "status": status,
            "source_exists": "YES" if sf else "NO",
            "vi_exists": "YES" if vf else "NO",
            "source_entries": len(sf.entries) if sf else 0,
            "vi_entries": len(vf.entries) if vf else 0,
            "source_unique_keys": len(sf.by_key) if sf else 0,
            "vi_unique_keys": len(vf.by_key) if vf else 0,
            "source_within_file_duplicate_groups": len(sf.duplicate_groups) if sf else 0,
            "vi_within_file_duplicate_groups": len(vf.duplicate_groups) if vf else 0,
            "source_within_file_duplicate_extra_occurrences": (
                len(sf.entries) - len(sf.by_key) if sf else 0
            ),
            "vi_within_file_duplicate_extra_occurrences": (
                len(vf.entries) - len(vf.by_key) if vf else 0
            ),
            "source_parse_issues": len(sf.issues) if sf else 0,
            "vi_parse_issues": len(vf.issues) if vf else 0,
            "source_sha256": sf.sha256 if sf else "",
            "vi_sha256": vf.sha256 if vf else "",
        })
    return rows

# ---------------------------------------------------------------------------
# Report writing helpers
# ---------------------------------------------------------------------------


def write_csv_report(
    path: Path,
    fieldnames: Sequence[str],
    rows: Iterable[Dict[str, Any]],
) -> int:
    count = 0
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(fieldnames), extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
            count += 1
    return count


def _parse_issue_rows(
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for scope, parsed in (("SOURCE", source_parsed), ("VI", vi_parsed)):
        for rel in sorted(parsed):
            for issue in parsed[rel].issues:
                rows.append({
                    "scope": scope,
                    "file_path": issue.file_path,
                    "line_number": issue.line_number,
                    "issue_type": issue.issue_type,
                    "key_candidate": issue.key_candidate or "",
                    "raw_line": issue.raw_line,
                    "detail": issue.detail,
                })
    return rows


def _build_manual_queue(
    parse_issue_rows: Sequence[Dict[str, Any]],
    technical_findings: Sequence[Dict[str, Any]],
    rename_candidates: Sequence[Dict[str, Any]],
    cross_file_rows: Sequence[Dict[str, Any]],
    duplicate_rows: Sequence[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    queue: List[Dict[str, Any]] = []

    def add(issue_type: str, severity: str, **data: Any) -> None:
        queue.append({
            "priority": len(queue) + 1,
            "issue_type": issue_type,
            "severity": severity,
            "file_path": data.get("file_path", ""),
            "key": data.get("key", ""),
            "occurrence_index": data.get("occurrence_index", ""),
            "description": data.get("description", ""),
            "source_value": data.get("source_value", ""),
            "target_value": data.get("target_value", ""),
            "recommended_action": data.get("recommended_action", ""),
            "evidence": data.get("evidence", ""),
            "manual_verification_required": "YES",
        })

    for row in parse_issue_rows:
        add(
            "PARSE_ISSUE:" + row["issue_type"], "HIGH",
            file_path=row["file_path"], key=row["key_candidate"],
            description=(
                f"Line {row['line_number']}: {row['detail']}"
            ),
            source_value="", target_value=row["raw_line"],
            recommended_action=(
                "Inspect malformed/unsupported declaration; repair only as a "
                "separate approved localization change and re-run audit."
            ),
            evidence=f"scope={row['scope']}; line={row['line_number']}; issue={row['issue_type']}",
        )

    ordered_findings = sorted(
        technical_findings,
        key=lambda f: (
            {"HIGH": 0, "MEDIUM": 1, "INFO": 2}.get(f["severity"], 3),
            f["file_path"], f["key"], f["category"], f["difference_type"],
            f["occurrence_index"],
        ),
    )
    for finding in ordered_findings:
        if finding["difference_type"] == "ORDER_DIFFERENCE":
            action = (
                "Confirm token order is intentional; review only, not a "
                "confirmed defect."
            )
        else:
            action = (
                "Review exact token difference against source version and game "
                "behavior; correct only if confirmed as a defect. Do not assume "
                "all token differences are translation defects."
            )
        add(
            finding["category"] + ":" + finding["difference_type"],
            finding["severity"],
            file_path=finding["file_path"], key=finding["key"],
            occurrence_index=finding["occurrence_index"],
            description=finding["description"],
            source_value=finding["source_value"], target_value=finding["target_value"],
            recommended_action=action, evidence=finding["classification"],
        )

    ordered_candidates = sorted(
        rename_candidates,
        key=lambda c: (
            {"HIGH": 0, "MEDIUM": 1, "LOW": 2}.get(c["confidence"], 3),
            -float(c["score"]), c["source_file"], c["source_key"],
        ),
    )
    for cand in ordered_candidates:
        add(
            "RENAME_REPLACEMENT_CANDIDATE", cand["confidence"],
            file_path=cand["source_file"], key=cand["source_key"],
            occurrence_index=cand["source_occurrence_index"],
            description=(
                f"Candidate only: {cand['source_key']} -> {cand['candidate_key']} "
                f"in {cand['candidate_file']} (score {cand['score']}; "
                f"{cand['selection_status']})."
            ),
            source_value=cand["source_value"], target_value=cand["candidate_value"],
            recommended_action=(
                "Manually verify whether this is a rename/replacement; do not "
                "auto-rename or auto-delete."
            ),
            evidence=cand["evidence"],
        )

    for move in cross_file_rows:
        add(
            move["relationship_type"], move["confidence"],
            file_path=move["source_file"], key=move["key"],
            occurrence_index=move["source_occurrence_index"],
            description=(
                f"Same key found in different files: {move['source_file']} -> "
                f"{move['vi_file']}."
            ),
            source_value=move["source_value"], target_value=move["vi_value"],
            recommended_action=(
                "Verify whether this is a file relocation/reorganization; "
                "reported separately from key rename candidates."
            ),
            evidence=move["evidence"],
        )

    for duplicate in duplicate_rows:
        add(
            duplicate["duplicate_type"], "MEDIUM",
            file_path=duplicate["files"], key=duplicate["key"],
            description=(
                f"{duplicate['scope']} duplicate/reuse: {duplicate['occurrence_count']} "
                f"occurrence(s): {duplicate['duplicate_type']}."
            ),
            source_value=duplicate["values_json"], target_value="",
            recommended_action=(
                "Review occurrence semantics and precedence; do not overwrite "
                "or silently deduplicate."
            ),
            evidence=duplicate["evidence"],
        )
    return queue


def _write_markdown_documents(
    report_dir: Path,
    manifest: Dict[str, Any],
    source_parsed: Dict[str, ParsedFile],
    vi_parsed: Dict[str, ParsedFile],
    missing_rows: Sequence[Dict[str, Any]],
    extra_rows: Sequence[Dict[str, Any]],
    technical_findings: Sequence[Dict[str, Any]],
    rename_candidates: Sequence[Dict[str, Any]],
    cross_file_rows: Sequence[Dict[str, Any]],
    duplicate_rows: Sequence[Dict[str, Any]],
    parse_issue_rows: Sequence[Dict[str, Any]],
) -> None:
    key_counts = manifest["identity_reconciliation"]
    tech = manifest["technical_token_review"]
    rename = manifest["rename_replacement_candidates"]
    file_counts = manifest["file_counts"]
    parsing = manifest["parsing"]
    source_issue_count = parsing["source"]["parse_issues"]
    target_issue_count = parsing["target"]["parse_issues"]
    malformed_missing = sum(
        1 for r in missing_rows
        if r["classification"] == "SOURCE_ONLY_TARGET_MALFORMED_DECLARATION"
    )
    malformed_unquoted_target = sum(
        1 for r in parse_issue_rows
        if r["scope"] == "VI" and r["issue_type"] == "malformed_unquoted_value"
    )
    consistency_checks = manifest["consistency_checks"]
    passed_checks = sum(1 for value in consistency_checks.values() if value)
    total_checks = len(consistency_checks)
    source_manifest = manifest["source_manifest_verification"]

    summary = f"""# EU5VH Full Key Audit - Executive Summary (Corrected)

**Audit ID:** `{AUDIT_ID}`
**Objective:** Corrected full comparison of English `source/` (v1.4.10) with
legacy Vietnamese `Europa Universalis V Viet hoa/` (v1.2.4) under corrections
R-01 through R-04.
**Repository:** `NguyenTuong1605/EU5VH-revision`
**Base commit (working tree):** `{manifest['base_commit']}`
**Original audit baseline (immutable):** `{PARENT_AUDIT_BRANCH}` at
`{PARENT_AUDIT_COMMIT}`
**Correction branch:** `{CORRECTION_BRANCH}`
**Generated (UTC):** `{manifest['generated_at']}`

## Overall Result

**CORRECTED AUDIT COMPLETED WITH LIMITATIONS** - The earlier audit figures were
invalid because the original parser required keys at column 0 while real entries
are indented. This report replaces those figures with results verified against
the pinned source tree. No localization files were modified.

## Inventory and Parsing

- Source files: **{file_counts['source_files']}**; Vietnamese files: **{file_counts['vi_files']}**
- Files at matching relative path (both): **{file_counts['files_both']}**
- Source-only files: **{file_counts['files_source_only']}**; Vietnamese-only files: **{file_counts['files_vi_only']}**
- Parsed source valid entries/occurrences: **{key_counts['source_occurrences']:,}**
  across **{key_counts['source_composite_groups']:,}** composite identities
  (source parse issues: **{source_issue_count}**)
- Parsed Vietnamese valid entries/occurrences: **{key_counts['target_occurrences']:,}**
  across **{key_counts['target_composite_groups']:,}** composite identities
  (target parse issues: **{target_issue_count}**)
- Source entry count matches grammar evidence expected `{EXPECTED_SOURCE_ENTRY_COUNT:,}`:
  **{manifest['consistency_checks']['source_entries_match_grammar_evidence']}**
- Source manifest verification (`{source_manifest['manifest_id']}`): **{source_manifest['all_match']}**
  ({source_manifest['git_blob_matches']}/{source_manifest['git_blob_matches'] + source_manifest['git_blob_mismatches']}
  Git blob identities match after CRLF-to-LF normalization for Git blob hashing;
  see `08_PARSER_AND_METHOD_LIMITATIONS.md`).
- Malformed target declarations excluded from valid entries: **{target_issue_count}**
  (these cause **{malformed_missing}** missing-key rows with classification
  `SOURCE_ONLY_TARGET_MALFORMED_DECLARATION`; see `11_PARSE_ISSUES.csv`).

## Reconciliation (Composite Identity: file_path + key)

- Matched composite pairs: **{key_counts['matched_occurrence_pairs']:,}**
- Matched unchanged (exact raw value equality): **{key_counts['matched_unchanged_occurrences']:,}**
- Matched source-changed (raw values differ): **{key_counts['matched_source_changed_occurrences']:,}**
- Source-only occurrences (missing from Vietnamese at same composite path):
  **{key_counts['source_only_occurrences']:,}**
- Vietnamese-only occurrences (extra at same composite path):
  **{key_counts['target_only_occurrences']:,}**
- Source/target excess occurrences inside matched composites:
  **{key_counts['source_excess_occurrences_in_matched_composites']}** /
  **{key_counts['target_excess_occurrences_in_matched_composites']}**
- Same-key cross-file relationships (reported separately from renames):
  **{manifest['cross_file_key_relationships']['same_key_file_move_candidates']}**

## Duplicate Analysis

- Source within-file duplicate groups / extra occurrences: **{key_counts['source_within_file_duplicate_groups']}** / **{key_counts['source_within_file_duplicate_extra_occurrences']}**
- Vietnamese within-file duplicate groups / extra occurrences: **{key_counts['target_within_file_duplicate_groups']}** / **{key_counts['target_within_file_duplicate_extra_occurrences']}**
- Source cross-file key reuse / Vietnamese cross-file key reuse:
  **{key_counts['source_cross_file_key_reuse']}** / **{key_counts['target_cross_file_key_reuse']}**
- Every occurrence is preserved with an occurrence index. The parser and
  reconciliation logic were regression-tested with synthetic duplicate fixtures.

## Technical Token Review

- Technical token finding rows: **{tech['finding_rows_total']:,}**
- Entries with at least one finding: **{tech['entries_with_findings']:,}**
- Missing/extra multiset findings: **{tech['missing_extra_rows']:,}**
- Order-only informational findings: **{tech['order_only_rows']:,}**
- By category: {json.dumps(tech['by_category'], ensure_ascii=False, sort_keys=True)}
- By difference type: {json.dumps(tech['by_difference_type'], ensure_ascii=False, sort_keys=True)}

These are exact token differences requiring review. They are **not** all
translation defects: possible causes include source version changes,
localization-specific token order, target-language grammar, and genuine errors.
Order-only differences are flagged as informational review items, not defects.

## Rename / Replacement Candidates (R-04)

- Candidate rows (one best candidate per unmatched source occurrence):
  **{rename['candidate_rows']}**
- Unique best rows: **{rename['unique_best_rows']}**; tied-best rows:
  **{rename['tied_best_rows']}**
- Confidence: {json.dumps(rename['confidence_counts'], ensure_ascii=False, sort_keys=True)}
- Score formula: `0.70*name_similarity + 0.20*value_similarity + 0.10*file_score`
  with threshold `{rename['score_threshold']}`; candidate generation domain:
  same-file trigram candidates plus cross-file exact-value/casefold-key matches.
- All rows are hypotheses with `manual_verification_required=YES`; no rename or
  deletion is approved.

## Major Findings

1. Corrected parsing recovers **{key_counts['source_occurrences']:,}** source entries and
   **{key_counts['target_occurrences']:,}** target entries (plus **{target_issue_count}** malformed
   target declarations).
2. Composite reconciliation yields **{key_counts['source_only_occurrences']:,}** source-only
   occurrences and **{key_counts['target_only_occurrences']:,}** target-only occurrences;
   **{key_counts['matched_source_changed_occurrences']:,}** matched keys have differing raw values
   across the v1.2.4 -> v1.4.10 gap.
3. **{manifest['cross_file_key_relationships']['same_key_file_move_candidates']}** exact-key cross-file
   relationships are reported separately as possible file moves.
4. **{tech['finding_rows_total']:,}** technical token review findings are reported by
   token type and exact identity; they are review candidates, not confirmed defects.
5. **{rename['candidate_rows']}** heuristic rename/replacement candidates require manual
   verification; confidence distribution is disclosed.

## Consistency Checks

- Internal consistency checks passed at generation time: **{passed_checks}/{total_checks}**
  (details in `audit_manifest.json` -> `consistency_checks`).
- Source manifest Git blob verification: **{source_manifest['git_blob_matches']}** matched,
  **{source_manifest['git_blob_mismatches']}** mismatched.
- Deterministic input inventory digests (SHA-256):
  source `{manifest['inputs']['source_inventory_digest_sha256']}`,
  target `{manifest['inputs']['target_inventory_digest_sha256']}`.

## Risks and Limitations

- Parser and token checks are lexical/structural only; no EU5 runtime parser
  validation was performed. See `08_PARSER_AND_METHOD_LIMITATIONS.md`.
- Version gap v1.2.4 vs v1.4.10 can explain many source-changed keys and token
  differences; hypotheses are not converted into facts.
- Unescaped internal quotes are observed in real files and handled by a
  line-ending-quote heuristic (`{parsing['source']['entries_with_unescaped_inner_quotes']}` source,
  `{parsing['target']['entries_with_unescaped_inner_quotes']}` target entries); runtime acceptance is
  unverified.
- Rename detection is heuristic and bounded to the documented candidate domain.

## Report Files

- `00_EXECUTIVE_SUMMARY.md`
- `01_FILE_CLASSIFICATION.csv`
- `02_MISSING_KEYS.csv`
- `03_EXTRA_KEYS.csv`
- `04_RENAMED_REPLACED_CANDIDATES.csv`
- `05_TECHNICAL_MISMATCHES.csv`
- `06_MANUAL_REVIEW_QUEUE.csv`
- `07_SYNC_RECOMMENDATIONS.md`
- `08_PARSER_AND_METHOD_LIMITATIONS.md`
- `09_CROSS_FILE_KEY_RELATIONSHIPS.csv`
- `10_DUPLICATE_ANALYSIS.csv`
- `11_PARSE_ISSUES.csv`
- `audit_manifest.json`
"""
    (report_dir / "00_EXECUTIVE_SUMMARY.md").write_text(summary, encoding="utf-8")

    sync = f"""# EU5VH Synchronization Recommendations (Corrected Audit)

**Generated (UTC):** {manifest['generated_at']}
**Source baseline:** `source/` English v1.4.10
**Target:** `Europa Universalis V Viet hoa/` legacy Vietnamese v1.2.4
**Correction scope:** R-01 parser, R-02 composite identity, R-03 full re-audit,
R-04 rename/replacement candidates
**Base commit:** `{manifest['base_commit']}`

## Corrected Summary

- Source files: {file_counts['source_files']} | Vietnamese files: {file_counts['vi_files']}
- Source valid entries: {key_counts['source_occurrences']:,}
- Vietnamese valid entries: {key_counts['target_occurrences']:,}
- Matched composite pairs: {key_counts['matched_occurrence_pairs']:,}
- Matched unchanged: {key_counts['matched_unchanged_occurrences']:,}
- Matched source changed: {key_counts['matched_source_changed_occurrences']:,}
- Missing from Vietnamese (source-only occurrences): {key_counts['source_only_occurrences']:,}
- Extra in Vietnamese (target-only occurrences): {key_counts['target_only_occurrences']:,}
- Technical token review findings: {tech['finding_rows_total']:,}
- Rename/replacement candidates: {rename['candidate_rows']}
- Same-key cross-file move candidates: {manifest['cross_file_key_relationships']['same_key_file_move_candidates']}
- Malformed target declarations: {target_issue_count}
- Duplicates: source within-file {key_counts['source_within_file_duplicate_groups']},
  target within-file {key_counts['target_within_file_duplicate_groups']},
  source cross-file reuse {key_counts['source_cross_file_key_reuse']},
  target cross-file reuse {key_counts['target_cross_file_key_reuse']}

## Recommendations by Category

### 1. Matched Unchanged
Exact raw values are equal for {key_counts['matched_unchanged_occurrences']:,} occurrence pairs.
This is a reconciliation fact only; it does not approve release or semantic
quality.

### 2. Matched Source Changed
{key_counts['matched_source_changed_occurrences']:,} matched composite keys have differing raw
source/target values. Review against v1.4.10 change semantics; do not overwrite
translations automatically.

### 3. Technical Token Review
{tech['finding_rows_total']:,} token review findings across {tech['entries_with_findings']:,} entries.
{tech['missing_extra_rows']:,} are missing/extra multiset differences;
{tech['order_only_rows']:,} are order-only informational differences. These are
not all translation defects; inspect `05_TECHNICAL_MISMATCHES.csv` and
`06_MANUAL_REVIEW_QUEUE.csv`.

### 4. Source-Only (Needs Translation or File-Move Verification)
{key_counts['source_only_occurrences']:,} source-only occurrences. Two target-side
malformed declarations are flagged separately; {manifest['cross_file_key_relationships']['same_key_file_move_candidates']} keys
also appear in different target files and may be file-move candidates rather
than missing translations.

### 5. Target-Only (Possible Obsolete / Relocated Entries)
{key_counts['target_only_occurrences']:,} target-only occurrences; investigate
provenance and cross-file relationships before removal.

### 6. Rename / Replacement Candidates
{rename['candidate_rows']} heuristic candidates; all require manual verification
and none are approved renames. Tied-best rows: {rename['tied_best_rows']}.

### 7. Entries That Must Not Be Automatically Modified
- Any key with technical findings, malformed declarations, rename candidates,
  non-matching path relationships, duplicates, or ambiguous evidence.
- Do not auto-synchronize, auto-rename, auto-delete, or overwrite duplicate
  occurrences.
"""
    (report_dir / "07_SYNC_RECOMMENDATIONS.md").write_text(sync, encoding="utf-8")

    limitations = f"""# Parser, Identity, and Method Limitations (Audit Correction)

**Audit ID:** `{AUDIT_ID}`
**Generated (UTC):** {manifest['generated_at']}

## 1. Parsed Inputs

- Source: `source/**/*.yml` - {file_counts['source_files']} files,
  {key_counts['source_occurrences']:,} valid entries; parse issues {source_issue_count}.
- Target: `Europa Universalis V Viet hoa/**/*.yml` - {file_counts['vi_files']} files,
  {key_counts['target_occurrences']:,} valid entries; parse issues {target_issue_count}.
- In this audit working tree, all observed files were UTF-8 with BOM and CRLF
  ({parsing['source']['files_with_utf8_bom']}/{file_counts['source_files']} source and
  {parsing['target']['files_with_utf8_bom']}/{file_counts['vi_files']} target files with BOM;
  source line endings {json.dumps(parsing['source']['line_ending_counts'], sort_keys=True)},
  target line endings {json.dumps(parsing['target']['line_ending_counts'], sort_keys=True)}).
  The parser strips a leading UTF-8 BOM, supports UTF-8 decoding, and reads
  physical lines.

## 2. Corrected Parser Rules (R-01)

Supported:
- Optional leading whitespace before a key; key characters
  `[A-Za-z0-9_.-']`, exact case and punctuation preserved.
- Single-line quoted values with `\\"` escaped quotes and other backslash
  sequences preserved verbatim (no unescaping/normalization).
- Observed unescaped internal double quotes: the parser chooses the first
  unescaped quote whose suffix is empty or begins with `#` (inline comment).
  This preserves real source values such as `""What is the Third Estate? Everything.""`.
- Trailing inline comments after the closing quote are excluded from the value.
- Blank lines, `#` comment lines (even if they contain key-like text), and
  `l_<language>:` headers are classified separately and never parsed as entries.
- Malformed declarations are reported in `11_PARSE_ISSUES.csv` and excluded
  from valid-entry reconciliation.

Unsupported / unverified constructs (documented, not silently assumed valid):
- Versioned key syntax `key:<digits> "value"` - not observed in this snapshot;
  detected as `unsupported_versioned_key_syntax` and excluded if encountered.
- Physical multiline quoted values / continuation lines - not observed; parser
  operates on physical lines and reports non-entry lines.
- Unquoted values (`key: value`) - 2 observed target lines
  (`events/DHE/flavor_fra_l_english.yml` lines 106 and 113) are reported as
  `malformed_unquoted_value`, excluded from valid entries, and their source keys
  appear as `SOURCE_ONLY_TARGET_MALFORMED_DECLARATION` (sensitivity: treating
  them as raw entries would move 2 rows from missing to matched changed).
- Escape semantics beyond preserving raw text are not interpreted; runtime
  expansion of `\\n`, `\\"`, or other sequences was not tested in game.
- Non-UTF-8 encodings, keys outside the documented character set, multiline
  YAML constructs, and unknown top-level directives are not supported and are
  reported as parse issues if observed.
- Formatting tag parameter grammars beyond identifiers and the observed
  `#indent_newline:<digits>` directive are not parsed; values remain opaque
  text. Runtime parser/UI conformance is unverified.

### Observed edge cases and sensitivity

- {parsing['source']['entries_with_unescaped_inner_quotes']:,} source entries and
  {parsing['target']['entries_with_unescaped_inner_quotes']:,} target entries contain observed unescaped
  internal double quotes under the corrected closing-quote rule. For example,
  `government_l_english.yml` keys
  `SUBTAB_GOVERNMENT_PARLIAMENT_TT_FLAVOR_TEXT` and
  `SUBTAB_GOVERNMENT_VALUES_TT_FLAVOR_TEXT` retain their complete raw values on
  both sides. A strict parser stopping at the first unescaped quote would
  truncate these values to empty strings and could falsely report them as
  unchanged; the corrected parser reports their differing raw values.
- {malformed_unquoted_target} observed malformed target declarations (unquoted values) are
  excluded from valid entries. Sensitivity: counting them as raw entries would
  move {malformed_unquoted_target} rows from missing to matched changed
  (`source_only` {key_counts['source_only_occurrences']:,} -> {key_counts['source_only_occurrences'] - malformed_unquoted_target:,};
  `matched_source_changed` {key_counts['matched_source_changed_occurrences']:,} -> {key_counts['matched_source_changed_occurrences'] + malformed_unquoted_target:,}),
  which is not applied in these reports.
- Trailing inline comments were excluded from values for
  {parsing['source']['entries_with_trailing_comment']:,} source entries and
  {parsing['target']['entries_with_trailing_comment']:,} target entries.

## 3. Composite Identity and Duplicates (R-02)

- Identity is `(relative POSIX file_path, exact localization_key)`, plus
  `occurrence_index` for repeated occurrences in the same file.
- Every occurrence is retained in ordered lists; matching pairs occurrences by
  index and reports excess/missing occurrences separately.
- Within-file duplicates and cross-file same-key reuse are reported separately
  in `10_DUPLICATE_ANALYSIS.csv`; same-key cross-file source/target
  relationships are in `09_CROSS_FILE_KEY_RELATIONSHIPS.csv`.
- No global key uniqueness assumption is made. Actual source and target files
  contain no within-file duplicate keys and no within-tree cross-file duplicate
  keys under this parser; regression tests verify preservation on synthetic
  duplicates.

## 4. Reconciliation and Technical Token Review (R-03)

- Values are compared as exact raw strings inside quotes (no trimming, case
  folding, or translation normalization). `matched unchanged` therefore means
  byte-equivalent raw values, not semantic approval.
- Token types compared by exact identity: `SCOPE_VARIABLE` (outermost balanced
  `[...]` expressions), `DOLLAR_PLACEHOLDER` (`$...$`), `FORMAT_TAG` (`#Name`),
  `FORMAT_TAG_CLOSE` (`#!`), `FORMAT_DIRECTIVE` (`#indent_newline:<digits>`),
  `ICON` (`@...!`), `ESCAPED_QUOTE` (`\\"`), `NEWLINE` (`\\n`), plus unmatched
  bracket structure counts.
- Multiset differences are classified as missing/extra token review findings;
  same-multiset order differences are informational `ORDER_DIFFERENCE` rows.
  Neither category confirms a translation defect: source version drift,
  language word order, or intentional adaptation can produce differences.
- Token extraction is lexical; nested/unknown formatting semantics, parameter
  text inside tags, and game runtime behavior are not validated. Overlapping
  token types can be extracted independently from the same raw substring.
- Malformed target declarations are excluded from matched entries; their
  source keys are reported as missing with an explicit malformed-declaration
  link rather than treated as translated.

## 5. Rename / Replacement Candidates (R-04)

- Candidate universe: unmatched source-only occurrences vs unmatched
  target-only occurrences with different key names (same-key moves are in 09).
- Candidate generation: same-file key-trigram pairs (Jaccard >= 0.5), plus
  cross-file pairs with exact raw value equality or lowercase key equality.
- Score = `0.70*name_similarity + 0.20*value_similarity + 0.10*file_score`
  (same file=1.0, same directory=0.5, otherwise 0.0), threshold 0.65; one best
  candidate per source occurrence, ties disclosed. Similarity uses lowercase
  character-trigram Jaccard.
- Confidence is heuristic (`HIGH >= 0.85`, `MEDIUM >= 0.75`, `LOW >= 0.65`);
  every row requires manual verification and no candidate is a confirmed rename
  or replacement. Candidates outside the documented generation domain may be
  missed; same-name moved keys are intentionally reported separately.

## 6. Source Manifest and Reproducibility Evidence

- Verified `{source_manifest['manifest_path']}` (`{source_manifest['manifest_id']}`):
  file count match **{source_manifest['file_count_matches']}**, path set match
  **{source_manifest['path_set_matches']}**, Git blob SHA-1 matches
  **{source_manifest['git_blob_matches']}** with
  **{source_manifest['git_blob_mismatches']}** mismatches, LF-normalized byte total
  **{source_manifest['observed_total_lf_bytes']:,}** (expected
  **{source_manifest['expected_total_lf_bytes']:,}**).
- Git blob identities use LF-normalized content (`.gitattributes` `* text=auto`);
  working-tree files in this audit checkout used CRLF, so CRLF is normalized to
  LF for the Git blob comparison (the check is portable to LF checkouts). The
  parser reads working-tree physical lines with BOM stripped; report inputs are
  pinned by the SHA-256 inventory digests in `audit_manifest.json`
  (`inputs.source_inventory_digest_sha256`,
  `inputs.target_inventory_digest_sha256`).
- `generated_at` timestamps vary per run; counts and inventory digests are
  deterministic for unchanged inputs. Internal consistency checks passed:
  **{passed_checks}/{total_checks}** (see `audit_manifest.json` ->
  `consistency_checks`).

## 7. Audit Boundaries

This audit only reads `source/` and `Europa Universalis V Viet hoa/` and writes
new reports/audit scripts/tests on the correction branch. It does not modify
localization files, baseline corpora, DATA-001/002, architecture/glossary
baselines, or the immutable original audit commit.
"""
    (report_dir / "08_PARSER_AND_METHOD_LIMITATIONS.md").write_text(limitations, encoding="utf-8")

# ---------------------------------------------------------------------------
# Main audit run
# ---------------------------------------------------------------------------


def _git_value(args: List[str]) -> str:
    try:
        result = subprocess.run(
            ["git", *args], cwd=REPO_ROOT, capture_output=True, text=True,
            check=False,
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except Exception:
        return ""


def main() -> int:
    print("=" * 72)
    print("EU5VH Full Repository Audit - CORRECTED (R-01 through R-04)")
    print("=" * 72)
    print(f"Source root: {SOURCE_ROOT}")
    print(f"Target root: {VI_ROOT}")
    print(f"Report dir:  {REPORT_DIR}")

    if not SOURCE_ROOT.is_dir() or not VI_ROOT.is_dir():
        print("ERROR: localization input directories are missing.", file=sys.stderr)
        return 2

    base_commit = _git_value(["rev-parse", "HEAD"]) or "unknown"
    current_branch = _git_value(["branch", "--show-current"]) or CORRECTION_BRANCH
    print(f"Commit: {base_commit} | Branch: {current_branch}")

    print("Parsing source files...")
    source_parsed = parse_tree(SOURCE_ROOT)
    print(f"  source files: {len(source_parsed)}")
    print("Parsing Vietnamese files...")
    vi_parsed = parse_tree(VI_ROOT)
    print(f"  Vietnamese files: {len(vi_parsed)}")

    recon = reconcile(source_parsed, vi_parsed)
    print("Reconciling composite identities and building reports...")
    duplicate_rows = (
        analyze_duplicates("SOURCE", source_parsed)
        + analyze_duplicates("VI", vi_parsed)
    )
    cross_file_rows = find_cross_file_relationships(
        source_parsed, vi_parsed, recon
    )
    missing_rows, extra_rows = classify_missing_and_extra(
        source_parsed, vi_parsed, recon
    )
    technical_findings = run_technical_review(recon)
    rename_candidates = find_rename_replacement_candidates(recon)
    file_classification_rows = build_file_classification(source_parsed, vi_parsed)
    parse_issue_rows = _parse_issue_rows(source_parsed, vi_parsed)
    manual_queue = _build_manual_queue(
        parse_issue_rows, technical_findings, rename_candidates,
        cross_file_rows, duplicate_rows,
    )

    source_total = sum(len(pf.entries) for pf in source_parsed.values())
    vi_total = sum(len(pf.entries) for pf in vi_parsed.values())
    source_groups = sum(len(pf.by_key) for pf in source_parsed.values())
    vi_groups = sum(len(pf.by_key) for pf in vi_parsed.values())
    source_within_groups = sum(len(pf.duplicate_groups) for pf in source_parsed.values())
    vi_within_groups = sum(len(pf.duplicate_groups) for pf in vi_parsed.values())
    source_within_extra = source_total - source_groups
    vi_within_extra = vi_total - vi_groups
    source_cross_reuse = sum(
        1 for row in duplicate_rows
        if row["scope"] == "SOURCE" and row["duplicate_type"] == "CROSS_FILE_KEY_REUSE"
    )
    vi_cross_reuse = sum(
        1 for row in duplicate_rows
        if row["scope"] == "VI" and row["duplicate_type"] == "CROSS_FILE_KEY_REUSE"
    )

    files_both = sum(1 for r in file_classification_rows if r["status"] == "BOTH")
    files_source_only = sum(1 for r in file_classification_rows if r["status"] == "SOURCE_ONLY")
    files_vi_only = sum(1 for r in file_classification_rows if r["status"] == "VIETNAMESE_ONLY")

    def _parse_summary(parsed: Dict[str, ParsedFile]) -> Dict[str, Any]:
        issue_types: Counter[str] = Counter()
        for pf in parsed.values():
            for issue in pf.issues:
                issue_types[issue.issue_type] += 1
        return {
            "files": len(parsed),
            "valid_entries": sum(len(pf.entries) for pf in parsed.values()),
            "parse_issues": sum(len(pf.issues) for pf in parsed.values()),
            "files_with_parse_issues": sum(1 for pf in parsed.values() if pf.issues),
            "issue_types": dict(sorted(issue_types.items())),
            "entries_with_unescaped_inner_quotes": sum(
                int(pf.stats.get("entries_with_unescaped_inner_quotes", 0))
                for pf in parsed.values()
            ),
            "entries_with_trailing_comment": sum(
                int(pf.stats.get("entries_with_trailing_comment", 0))
                for pf in parsed.values()
            ),
            "files_with_utf8_bom": sum(
                1 for pf in parsed.values() if pf.stats.get("had_bom")
            ),
            "line_ending_counts": dict(Counter(
                pf.stats.get("line_ending", "UNKNOWN") for pf in parsed.values()
            )),
        }

    source_parse_summary = _parse_summary(source_parsed)
    vi_parse_summary = _parse_summary(vi_parsed)
    source_manifest_verification = verify_source_manifest(source_parsed)

    technical_by_category = Counter(f["category"] for f in technical_findings)
    technical_by_diff = Counter(f["difference_type"] for f in technical_findings)
    technical_by_severity = Counter(f["severity"] for f in technical_findings)
    technical_entries_with_findings = len({
        (f["file_path"], f["key"], f["occurrence_index"])
        for f in technical_findings
    })
    technical_order_only = sum(
        1 for f in technical_findings if f["difference_type"] == "ORDER_DIFFERENCE"
    )
    technical_missing_extra = len(technical_findings) - technical_order_only

    confidence_counts = Counter(c["confidence"] for c in rename_candidates)
    unique_best = sum(
        1 for c in rename_candidates
        if c["selection_status"] == "UNIQUE_BEST_CANDIDATE"
    )
    tied_best = len(rename_candidates) - unique_best

    expected_entries = EXPECTED_SOURCE_ENTRY_COUNT
    checks: Dict[str, bool] = {
        "source_entries_match_grammar_evidence": source_total == expected_entries,
        "source_file_arithmetic": (
            files_both + files_source_only == len(source_parsed)
            and files_both + files_vi_only == len(vi_parsed)
            and len(file_classification_rows) == len(source_parsed) + len(vi_parsed) - files_both
        ),
        "source_occurrence_reconciliation": (
            len(recon.matched_pairs) + len(recon.source_only_entries)
            + len(recon.source_excess_entries) == source_total
        ),
        "target_occurrence_reconciliation": (
            len(recon.matched_pairs) + len(recon.vi_only_entries)
            + len(recon.vi_excess_entries) == vi_total
        ),
        "matched_pair_split": (
            len(recon.matched_unchanged_pairs) + len(recon.matched_changed_pairs)
            == len(recon.matched_pairs)
        ),
        "missing_rows_match_reconciliation": (
            len(missing_rows)
            == len(recon.source_only_entries) + len(recon.source_excess_entries)
        ),
        "extra_rows_match_reconciliation": (
            len(extra_rows)
            == len(recon.vi_only_entries) + len(recon.vi_excess_entries)
        ),
        "source_within_file_duplicates_zero_as_grammar_evidence": (
            source_within_groups == 0 and source_within_extra == 0
        ),
        "source_cross_file_key_reuse_zero_as_grammar_evidence": source_cross_reuse == 0,
        "rename_candidates_manual_verification_flagged": all(
            c["manual_verification_required"] == "YES" for c in rename_candidates
        ),
        "rename_candidates_from_unmatched_sets": all(
            (c["source_file"], c["source_key"]) in recon.source_only_composites
            and (c["candidate_file"], c["candidate_key"]) in recon.vi_only_composites
            for c in rename_candidates
        ),
        "cross_file_rows_are_different_paths": all(
            r["source_file"] != r["vi_file"] for r in cross_file_rows
        ),
        "parse_issue_rows_match_parser_issues": (
            len(parse_issue_rows)
            == source_parse_summary["parse_issues"] + vi_parse_summary["parse_issues"]
        ),
        "technical_category_counts_sum_to_total": (
            sum(technical_by_category.values()) == len(technical_findings)
        ),
        "technical_rows_exclude_unchanged_pairs": all(
            f["source_value"] != f["target_value"] for f in technical_findings
        ),
        "source_manifest_all_match": source_manifest_verification["all_match"],
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise AssertionError(f"Consistency checks failed: {failed}")

    report_dir = REPORT_DIR
    report_dir.mkdir(parents=True, exist_ok=True)

    file_fields = [
        "file_path", "status", "source_exists", "vi_exists",
        "source_entries", "vi_entries", "source_unique_keys", "vi_unique_keys",
        "source_within_file_duplicate_groups", "vi_within_file_duplicate_groups",
        "source_within_file_duplicate_extra_occurrences",
        "vi_within_file_duplicate_extra_occurrences",
        "source_parse_issues", "vi_parse_issues", "source_sha256", "vi_sha256",
    ]
    missing_fields = [
        "file_path", "key", "occurrence_index", "source_line", "source_value",
        "classification", "evidence", "confidence", "recommended_action",
    ]
    extra_fields = [
        "file_path", "key", "occurrence_index", "vi_line", "vi_value",
        "classification", "evidence", "confidence", "recommended_action",
    ]
    rename_fields = [
        "source_file", "source_key", "source_value", "source_line",
        "source_occurrence_index", "candidate_file", "candidate_key",
        "candidate_value", "candidate_line", "candidate_occurrence_index",
        "candidate_type", "confidence", "evidence", "manual_verification_required",
        "score", "name_similarity", "value_similarity", "file_relation",
        "candidate_generation", "selection_status", "tied_best_count",
    ]
    technical_fields = [
        "file_path", "key", "occurrence_index", "source_line", "target_line",
        "category", "severity", "difference_type", "classification",
        "source_evidence", "target_evidence", "missing_tokens", "extra_tokens",
        "description", "source_value", "target_value",
    ]
    queue_fields = [
        "priority", "issue_type", "severity", "file_path", "key",
        "occurrence_index", "description", "source_value", "target_value",
        "recommended_action", "evidence", "manual_verification_required",
    ]
    cross_fields = [
        "relationship_type", "key", "source_file", "source_line",
        "source_occurrence_index", "source_value", "vi_file", "vi_line",
        "vi_occurrence_index", "vi_value", "evidence", "confidence",
        "manual_verification_required",
    ]
    duplicate_fields = [
        "scope", "duplicate_type", "key", "files", "occurrence_count",
        "line_numbers", "occurrence_indexes", "values_json", "evidence",
        "manual_review_required",
    ]
    parse_issue_fields = [
        "scope", "file_path", "line_number", "issue_type", "key_candidate",
        "raw_line", "detail",
    ]

    report_row_counts: Dict[str, int] = {}
    report_row_counts["01_FILE_CLASSIFICATION.csv"] = write_csv_report(
        report_dir / "01_FILE_CLASSIFICATION.csv", file_fields, file_classification_rows
    )
    report_row_counts["02_MISSING_KEYS.csv"] = write_csv_report(
        report_dir / "02_MISSING_KEYS.csv", missing_fields, missing_rows
    )
    report_row_counts["03_EXTRA_KEYS.csv"] = write_csv_report(
        report_dir / "03_EXTRA_KEYS.csv", extra_fields, extra_rows
    )
    report_row_counts["04_RENAMED_REPLACED_CANDIDATES.csv"] = write_csv_report(
        report_dir / "04_RENAMED_REPLACED_CANDIDATES.csv", rename_fields, rename_candidates
    )
    report_row_counts["05_TECHNICAL_MISMATCHES.csv"] = write_csv_report(
        report_dir / "05_TECHNICAL_MISMATCHES.csv", technical_fields, technical_findings
    )
    report_row_counts["06_MANUAL_REVIEW_QUEUE.csv"] = write_csv_report(
        report_dir / "06_MANUAL_REVIEW_QUEUE.csv", queue_fields, manual_queue
    )
    report_row_counts["09_CROSS_FILE_KEY_RELATIONSHIPS.csv"] = write_csv_report(
        report_dir / "09_CROSS_FILE_KEY_RELATIONSHIPS.csv", cross_fields, cross_file_rows
    )
    report_row_counts["10_DUPLICATE_ANALYSIS.csv"] = write_csv_report(
        report_dir / "10_DUPLICATE_ANALYSIS.csv", duplicate_fields, duplicate_rows
    )
    report_row_counts["11_PARSE_ISSUES.csv"] = write_csv_report(
        report_dir / "11_PARSE_ISSUES.csv", parse_issue_fields, parse_issue_rows
    )

    manifest: Dict[str, Any] = {
        "audit_id": AUDIT_ID,
        "repository": "NguyenTuong1605/EU5VH-revision",
        "base_commit": base_commit,
        "branch": current_branch,
        "parent_audit_branch": PARENT_AUDIT_BRANCH,
        "parent_audit_commit": PARENT_AUDIT_COMMIT,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "tool_version": "2.0-corrected",
        "parser": "LocalizationParser (R-01 corrected line-oriented parser)",
        "identity_model": "composite(relative_posix_file_path, exact_key) + occurrence_index (R-02)",
        "corrections_applied": ["R-01", "R-02", "R-03", "R-04"],
        "inputs": {
            "source_root": "source",
            "target_root": "Europa Universalis V Viet hoa",
            "source_inventory_digest_sha256": inventory_digest(source_parsed),
            "target_inventory_digest_sha256": inventory_digest(vi_parsed),
            "source_files": len(source_parsed),
            "target_files": len(vi_parsed),
        },
        "configuration": {
            "source_grammar_evidence_expected_entries": EXPECTED_SOURCE_ENTRY_COUNT,
            "rename_score_threshold": 0.65,
            "rename_score_formula": "0.70*name_similarity + 0.20*value_similarity + 0.10*file_score",
            "rename_similarity": "lowercase character-trigram Jaccard",
            "rename_candidate_domain": [
                "same-file key trigram Jaccard >= 0.5",
                "cross-file exact raw value equality",
                "cross-file lowercase key equality",
            ],
            "technical_token_types": TOKEN_TYPES + ["BRACKET_STRUCTURE"],
        },
        "file_counts": {
            "source_files": len(source_parsed),
            "vi_files": len(vi_parsed),
            "files_both": files_both,
            "files_source_only": files_source_only,
            "files_vi_only": files_vi_only,
        },
        "source_manifest_verification": source_manifest_verification,
        "parsing": {
            "source": source_parse_summary,
            "target": vi_parse_summary,
            "excluded_malformed_target_declarations": vi_parse_summary["parse_issues"],
            "sensitivity_note": (
                "Malformed unquoted target declarations are excluded from valid "
                "entries; treating the 2 observed lines as raw entries would move "
                "2 rows from missing to matched changed, which is not applied."
            ),
        },
        "identity_reconciliation": {
            "source_occurrences": source_total,
            "target_occurrences": vi_total,
            "source_composite_groups": source_groups,
            "target_composite_groups": vi_groups,
            "matched_composite_groups": len(recon.matched_composites),
            "matched_occurrence_pairs": len(recon.matched_pairs),
            "matched_unchanged_occurrences": len(recon.matched_unchanged_pairs),
            "matched_source_changed_occurrences": len(recon.matched_changed_pairs),
            "matched_unchanged_composite_groups": len({
                (s.file_path, s.key) for s, _ in recon.matched_unchanged_pairs
            }),
            "matched_source_changed_composite_groups": len({
                (s.file_path, s.key) for s, _ in recon.matched_changed_pairs
            }),
            "source_only_composite_groups": len(recon.source_only_composites),
            "target_only_composite_groups": len(recon.vi_only_composites),
            "source_only_occurrences": len(recon.source_only_entries),
            "target_only_occurrences": len(recon.vi_only_entries),
            "source_excess_occurrences_in_matched_composites": len(recon.source_excess_entries),
            "target_excess_occurrences_in_matched_composites": len(recon.vi_excess_entries),
            "partial_count_mismatch_composites": len(recon.partial_count_mismatch_composites),
            "source_within_file_duplicate_groups": source_within_groups,
            "source_within_file_duplicate_extra_occurrences": source_within_extra,
            "target_within_file_duplicate_groups": vi_within_groups,
            "target_within_file_duplicate_extra_occurrences": vi_within_extra,
            "source_cross_file_key_reuse": source_cross_reuse,
            "target_cross_file_key_reuse": vi_cross_reuse,
            "cross_file_same_key_file_move_candidates": len(cross_file_rows),
        },
        "classification_totals": {
            "matched_unchanged_occurrences": len(recon.matched_unchanged_pairs),
            "matched_source_changed_occurrences": len(recon.matched_changed_pairs),
            "source_only_composite_occurrences": len(recon.source_only_entries),
            "vi_only_composite_occurrences": len(recon.vi_only_entries),
            "missing_rows_total": len(missing_rows),
            "extra_rows_total": len(extra_rows),
            "potential_renames": len(rename_candidates),
            "same_key_cross_file_relationships": len(cross_file_rows),
            "parse_issues": len(parse_issue_rows),
            "duplicate_analysis_rows": len(duplicate_rows),
        },
        "technical_token_review": {
            "finding_rows_total": len(technical_findings),
            "entries_with_findings": technical_entries_with_findings,
            "missing_extra_rows": technical_missing_extra,
            "order_only_rows": technical_order_only,
            "by_category": dict(sorted(technical_by_category.items())),
            "by_difference_type": dict(sorted(technical_by_diff.items())),
            "by_severity": dict(sorted(technical_by_severity.items())),
            "note": (
                "Exact token multiset/order differences are review findings, not "
                "automatic translation defects; source drift and language order "
                "may explain differences."
            ),
        },
        "rename_replacement_candidates": {
            "candidate_rows": len(rename_candidates),
            "unique_best_rows": unique_best,
            "tied_best_rows": tied_best,
            "confidence_counts": dict(sorted(confidence_counts.items())),
            "score_threshold": 0.65,
            "manual_verification_required": "YES for all rows",
        },
        "cross_file_key_relationships": {
            "same_key_file_move_candidates": len(cross_file_rows),
        },
        "parse_issues": {
            "source_rows": source_parse_summary["parse_issues"],
            "target_rows": vi_parse_summary["parse_issues"],
            "total_rows": len(parse_issue_rows),
        },
        "report_data_rows": report_row_counts,
        "output_files": [
            "00_EXECUTIVE_SUMMARY.md",
            "01_FILE_CLASSIFICATION.csv",
            "02_MISSING_KEYS.csv",
            "03_EXTRA_KEYS.csv",
            "04_RENAMED_REPLACED_CANDIDATES.csv",
            "05_TECHNICAL_MISMATCHES.csv",
            "06_MANUAL_REVIEW_QUEUE.csv",
            "07_SYNC_RECOMMENDATIONS.md",
            "08_PARSER_AND_METHOD_LIMITATIONS.md",
            "09_CROSS_FILE_KEY_RELATIONSHIPS.csv",
            "10_DUPLICATE_ANALYSIS.csv",
            "11_PARSE_ISSUES.csv",
            "audit_manifest.json",
        ],
        "consistency_checks": checks,
        "known_limitations": [
            "Lexical/structural audit only; no EU5 runtime parser or in-game validation.",
            "Malformed target declarations are reported and excluded from valid entries; sensitivity noted.",
            "Unescaped internal quotes handled by line-ending-quote heuristic; runtime acceptance unverified.",
            "Version gap v1.2.4 vs v1.4.10 affects value and token comparisons.",
            "Token comparison is exact-identity lexical; not all differences are translation defects.",
            "Rename detection is heuristic and limited to documented candidate domain; all candidates require manual verification.",
            "Cross-file same-key relationships are candidates, not confirmed file moves.",
            "Duplicates are preserved; no global key uniqueness assumption.",
        ],
        "audit_status": "CORRECTED_AUDIT_COMPLETED_WITH_LIMITATIONS",
        "corrections_summary": {
            "R-01": "Corrected parser handles indented entries, key syntax, quoted strings/escaped and observed unescaped internal quotes, comments, headers; malformed/unsupported reported separately.",
            "R-02": "Composite identity (file_path + key) with occurrence_index; every occurrence preserved; within-file duplicates and cross-file reuse/file moves reported separately.",
            "R-03": "Full reconciliation recalculated; token differences compared by type, exact identity, multiset and order with review-only classification for differences.",
            "R-04": "Rename/replacement candidates rerun on corrected unmatched sets with evidence, confidence and manual verification flag.",
        },
    }

    _write_markdown_documents(
        report_dir, manifest, source_parsed, vi_parsed, missing_rows, extra_rows,
        technical_findings, rename_candidates, cross_file_rows, duplicate_rows,
        parse_issue_rows,
    )

    with (report_dir / "audit_manifest.json").open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    # Post-write verification
    for filename in manifest["output_files"]:
        if not (report_dir / filename).is_file():
            raise AssertionError(f"Missing output report: {filename}")
    with (report_dir / "audit_manifest.json").open(encoding="utf-8") as handle:
        reloaded = json.load(handle)
    assert reloaded["identity_reconciliation"]["source_occurrences"] == source_total
    assert reloaded["identity_reconciliation"]["target_occurrences"] == vi_total
    assert reloaded["report_data_rows"]["02_MISSING_KEYS.csv"] == len(missing_rows)
    assert reloaded["report_data_rows"]["03_EXTRA_KEYS.csv"] == len(extra_rows)
    assert reloaded["report_data_rows"]["05_TECHNICAL_MISMATCHES.csv"] == len(technical_findings)

    print("Audit completed.")
    print(f"  Source files/entries: {len(source_parsed)} / {source_total:,}")
    print(f"  Target files/entries: {len(vi_parsed)} / {vi_total:,}")
    print(f"  Parse issues: source={source_parse_summary['parse_issues']} target={vi_parse_summary['parse_issues']}")
    print(f"  Matched pairs: {len(recon.matched_pairs):,} (unchanged {len(recon.matched_unchanged_pairs):,}, changed {len(recon.matched_changed_pairs):,})")
    print(f"  Missing/extra occurrences: {len(missing_rows):,} / {len(extra_rows):,}")
    print(f"  Technical token review findings: {len(technical_findings):,} (entries {technical_entries_with_findings:,}; order-only {technical_order_only:,})")
    print(f"  Rename candidates: {len(rename_candidates)} (unique {unique_best}, tied {tied_best})")
    print(f"  Same-key cross-file move candidates: {len(cross_file_rows)}")
    print(f"  Duplicate/reuse rows: {len(duplicate_rows)}")
    print(
        "  Source manifest verification: "
        f"all_match={source_manifest_verification['all_match']} "
        f"blobs={source_manifest_verification['git_blob_matches']}/"
        f"{source_manifest_verification['git_blob_matches'] + source_manifest_verification['git_blob_mismatches']}"
    )
    print(f"  Reports written: {len(manifest['output_files'])} -> {report_dir}")
    print("Consistency checks: ALL PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
