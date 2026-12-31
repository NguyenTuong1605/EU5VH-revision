#!/usr/bin/env python3
"""Validate the v0.2 test corpus and compare its retained v0.1 baseline."""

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


ROOT = Path(__file__).resolve().parents[1]
CORPUS_PATH = ROOT / "documentation/technical-integrity/test_cases_v0.2.json"
BASELINE_PATH = ROOT / "tests/fixtures/test_cases_v0.1_baseline.json"
BASELINE_SHA256 = "3611385672faffadb50df25a96b5bc4f762baba53fb377477b058340a5c70153"

EXPECTED_FIXTURE_COUNT = 49
EXPECTED_V0_1_COUNT = 21
EXPECTED_NEW_COUNT = 28
EXPECTED_EXECUTABLE_COUNT = 41
EXPECTED_EVIDENCE_ONLY_COUNT = 8
EXPECTED_CATEGORIES = {
    "DOLLAR_PLACEHOLDER": 6,
    "DUPLICATE_KEY": 2,
    "ENCODING": 2,
    "ESCAPED_QUOTE": 3,
    "FORMAT_DIRECTIVE": 1,
    "FORMAT_TAG": 7,
    "ICON": 6,
    "KEY_STRUCTURE": 3,
    "NEWLINE": 5,
    "QUOTE_STRUCTURE": 6,
    "SCOPE_OR_VARIABLE": 8,
}
EXPECTED_OUTCOMES = {
    "DETECT": 2,
    "FAIL": 11,
    "PASS": 29,
    "REVIEW_REQUIRED": 7,
}
VALID_TEST_PURPOSES = {"CORPUS_VALIDATION", "TOOL_BEHAVIOR_TEST"}
VALID_TEST_LEVELS = {"TOKEN_LEVEL", "STRING_LEVEL"}
VALID_RESULT_CATEGORIES = {"CORPUS_VALIDATION", "TOOL_BEHAVIOR_TEST"}
VALID_SOURCE_REFERENCE_STATUSES = {
    "MISSING_REFERENCE",
    "INVALID_PATH",
    "INVALID_LINE_RANGE",
    "UNSUPPORTED_REFERENCE_KIND",
    "SOURCE_CONTENT_MISMATCH",
    "EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT",
    "EXISTING_REFERENCE_MANUALLY_REVIEWED",
}

REQUIRED_V2_FIELDS = {
    "id",
    "category",
    "scenario",
    "source",
    "expected",
    "assertion",
    "source_evidence_reference",
    "evidence_status",
    "fixture_classification",
}
EXECUTABLE_CATEGORY_EXCEPTIONS = {
    "DUPLICATE_KEY": "Corpus validation checks repeated-key sample shape only; detector behavior is covered by separate tool behavior tests and no loading precedence is inferred.",
}
TOKEN_PATTERNS = {
    "SCOPE_OR_VARIABLE": re.compile(r"\[[^\[\]\n]*\]"),
    "DOLLAR_PLACEHOLDER": re.compile(r"\$[^$\n]+\$"),
    "FORMAT_TAG": re.compile(r"#[A-Za-z][A-Za-z0-9_]*(?::[^\s#!]+)?|#!"),
    "FORMAT_DIRECTIVE": re.compile(r"#indent_newline:\d+"),
    "ICON": re.compile(r"@[A-Za-z0-9_.-]+!"),
    "ESCAPED_QUOTE": re.compile(r'\\"'),
    "NEWLINE": re.compile(r"\\n"),
}


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def read_json(path: Path) -> tuple[Any, bytes]:
    try:
        raw = path.read_bytes()
        return json.loads(raw.decode("utf-8")), raw
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        try:
            display_path = path.relative_to(ROOT)
        except ValueError:
            display_path = path
        raise ValidationError(f"Cannot read valid UTF-8 JSON at {display_path}: {exc}") from exc


def tokens_for(category: str, text: str) -> Counter[str]:
    pattern = TOKEN_PATTERNS.get(category)
    return Counter(pattern.findall(text)) if pattern else Counter()


def split_pair(pair: str) -> tuple[str, str] | None:
    for delimiter in (" -> ", " vs "):
        if delimiter in pair:
            left, right = pair.split(delimiter, 1)
            require(bool(left) and bool(right), f"input_pair has an empty side: {pair!r}")
            return left, right
    return None


def analyze_quote_structure(value: str) -> dict[str, int | list[int] | bool]:
    unescaped_positions: list[int] = []
    escaped_positions: list[int] = []
    for index, character in enumerate(value):
        if character != '"':
            continue
        slash_count = 0
        previous = index - 1
        while previous >= 0 and value[previous] == "\\":
            slash_count += 1
            previous -= 1
        if slash_count % 2 == 1:
            escaped_positions.append(index)
        else:
            unescaped_positions.append(index)

    quote_count = len(unescaped_positions)
    has_missing_close = quote_count == 1
    has_extra_quote = quote_count > 2
    extra_after_close = False
    valid_single_pair = False
    if quote_count == 2:
        opening, closing = unescaped_positions
        before_open = value[:opening].strip()
        after_close = value[closing + 1:].strip()
        extra_after_close = bool(after_close)
        valid_single_pair = not before_open and not after_close

    return {
        "unescaped_positions": unescaped_positions,
        "escaped_positions": escaped_positions,
        "unescaped_quote_count": quote_count,
        "valid_single_pair": valid_single_pair,
        "has_missing_close": has_missing_close,
        "has_extra_quote": has_extra_quote,
        "extra_after_close": extra_after_close,
    }


FORMAT_TOKEN_RE = re.compile(
    r"#!|#indent_newline:\d+|#[A-Za-z][A-Za-z0-9_]*(?::[^\s#!]+)?"
)


def analyze_format_structure(value: str) -> dict[str, Any]:
    """Check generic #...#! spans using only the established LIFO close marker."""
    stack: list[str] = []
    issues: list[str] = []
    opening_count = 0
    closing_count = 0

    for match in FORMAT_TOKEN_RE.finditer(value):
        token = match.group(0)
        if token.startswith("#indent_newline:"):
            continue
        if token == "#!":
            closing_count += 1
            if not stack:
                issues.append(
                    "EXCESS_CLOSING_MARKER"
                    if opening_count
                    else "CLOSING_MARKER_BEFORE_OPEN"
                )
            else:
                stack.pop()
            continue
        opening_count += 1
        stack.append(token)

    if stack:
        issues.append("MISSING_CLOSING_MARKER")
    return {
        "valid": not issues,
        "issues": issues,
        "opening_count": opening_count,
        "closing_count": closing_count,
        "unclosed_tags": stack,
    }


def require_valid_format_structure(value: str, label: str) -> dict[str, Any]:
    analysis = analyze_format_structure(value)
    if not analysis["valid"]:
        raise ValidationError(
            f"FORMAT_STRUCTURE_INVALID:{label}: {', '.join(analysis['issues'])}"
        )
    return analysis


def verify_source_provenance(
    provenance: Any,
    manifest_path: Path,
    source_root: Path,
) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    require(isinstance(provenance, dict), "source_provenance must be an object")
    manifest, _ = read_json(manifest_path)
    require(isinstance(manifest, dict), "source manifest root must be an object")
    for key in ("manifest_id", "source_commit", "source_tree_sha"):
        require(
            provenance.get(key) == manifest.get(key),
            f"SOURCE_PROVENANCE_MISMATCH:{key}",
        )
    require(manifest.get("source_root") == "source/", "source manifest root is unexpected")

    commit_result = subprocess.run(
        ["git", "rev-parse", f"{manifest['source_commit']}^{{commit}}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    require(
        commit_result.returncode == 0
        and commit_result.stdout.strip() == manifest["source_commit"],
        "SOURCE_PROVENANCE_MISMATCH:source_commit is not the exact pinned commit",
    )
    tree_result = subprocess.run(
        ["git", "rev-parse", f"{manifest['source_commit']}^{{tree}}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    require(
        tree_result.returncode == 0
        and tree_result.stdout.strip() == manifest["source_tree_sha"],
        "SOURCE_PROVENANCE_MISMATCH:source_commit tree does not match manifest",
    )
    expected_root = (ROOT / manifest["source_root"]).resolve()
    require(
        source_root.resolve() == expected_root,
        "SOURCE_PROVENANCE_MISMATCH:source root does not match manifest",
    )

    rows = manifest.get("files")
    require(isinstance(rows, list), "source manifest files must be an array")
    manifest_rows: dict[str, dict[str, Any]] = {}
    for row in rows:
        require(isinstance(row, dict), "source manifest contains an invalid file row")
        path = row.get("path")
        require(isinstance(path, str) and path not in manifest_rows, "source manifest has an invalid or duplicate path")
        manifest_rows[path] = row
    require(
        len(manifest_rows) == manifest.get("file_count"),
        "source manifest file_count does not match its path inventory",
    )
    return manifest, manifest_rows


def validate_source_reference(
    reference: Any,
    manifest_rows: dict[str, dict[str, Any]],
    repository_root: Path = ROOT,
) -> dict[str, Any]:
    if not isinstance(reference, dict):
        return {"status": "MISSING_REFERENCE", "detail": "reference record is absent"}

    review_status = reference.get("review_status", "NOT_REVIEWED")
    reference_kind = reference.get("reference_kind")
    if reference_kind == "SOURCE_SCAN":
        return {
            "status": "EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT",
            "detail": "aggregate scan claim has no individual source line; semantic support is unverified",
        }
    if reference_kind != "FILE_LINE":
        return {
            "status": "UNSUPPORTED_REFERENCE_KIND",
            "detail": "reference_kind is not FILE_LINE or SOURCE_SCAN",
        }

    path = reference.get("path")
    if (
        not isinstance(path, str)
        or not path.startswith("source/")
        or ".." in Path(path).parts
        or path not in manifest_rows
    ):
        return {"status": "INVALID_PATH", "detail": f"not a manifest-listed source path: {path!r}"}

    source_path = repository_root / path
    try:
        resolved_path = source_path.resolve(strict=True)
        resolved_root = (repository_root / "source").resolve(strict=True)
        resolved_path.relative_to(resolved_root)
    except (OSError, ValueError):
        return {"status": "INVALID_PATH", "detail": f"source file is missing or outside source/: {path}"}
    if not resolved_path.is_file():
        return {"status": "INVALID_PATH", "detail": f"source path is not a file: {path}"}

    raw = resolved_path.read_bytes()
    row = manifest_rows[path]
    expected_blob = row.get("git_blob_sha1")
    actual_blob = hashlib.sha1(
        b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    ).hexdigest()
    if len(raw) != row.get("size_bytes") or actual_blob != expected_blob:
        return {
            "status": "SOURCE_CONTENT_MISMATCH",
            "detail": f"source file does not match manifest content: {path}",
        }

    line_start = reference.get("line_start")
    line_end = reference.get("line_end")
    try:
        lines = raw.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError:
        return {
            "status": "SOURCE_CONTENT_MISMATCH",
            "detail": f"source file is not valid UTF-8: {path}",
        }
    if (
        not isinstance(line_start, int)
        or isinstance(line_start, bool)
        or not isinstance(line_end, int)
        or isinstance(line_end, bool)
        or line_start < 1
        or line_end < line_start
        or line_end > len(lines)
    ):
        return {
            "status": "INVALID_LINE_RANGE",
            "detail": f"line range {line_start!r}-{line_end!r} is outside {path} ({len(lines)} lines)",
        }

    retrieved = "\n".join(lines[line_start - 1:line_end])
    retrieved_hash = hashlib.sha256(retrieved.encode("utf-8")).hexdigest()
    manually_reviewed = (
        review_status == "MANUAL_CONFIRMED"
        and isinstance(reference.get("reviewer"), str)
        and bool(reference["reviewer"].strip())
        and isinstance(reference.get("review_note"), str)
        and bool(reference["review_note"].strip())
    )
    status = (
        "EXISTING_REFERENCE_MANUALLY_REVIEWED"
        if manually_reviewed
        else "EXISTING_REFERENCE_WITH_INSUFFICIENT_SEMANTIC_SUPPORT"
    )
    return {
        "status": status,
        "path": path,
        "line_start": line_start,
        "line_end": line_end,
        "retrieved_line_count": line_end - line_start + 1,
        "retrieved_content": retrieved,
        "retrieved_content_sha256": retrieved_hash,
        "detail": (
            "content retrieved; semantic support manually confirmed"
            if status == "EXISTING_REFERENCE_MANUALLY_REVIEWED"
            else "content retrieved; semantic support requires manual review"
        ),
    }


def fixture_coverage(
    cases: list[dict[str, Any]],
    metadata: dict[str, Any],
    baseline_ids: set[str],
) -> dict[str, Any]:
    level_counts = {
        level: {
            "fixture_count": 0,
            "executable_count": 0,
            "evidence_only_count": 0,
        }
        for level in sorted(VALID_TEST_LEVELS)
    }
    purpose_level: dict[str, dict[str, int]] = {
        purpose: {level: 0 for level in sorted(VALID_TEST_LEVELS)}
        for purpose in sorted(VALID_TEST_PURPOSES)
    }
    evidence_status_counts: Counter[str] = Counter()
    for case in cases:
        item = metadata[case["id"]]
        level = item["test_level"]
        level_counts[level]["fixture_count"] += 1
        classification = "EXECUTABLE" if case["id"] in baseline_ids else case["fixture_classification"]
        level_counts[level][
            "executable_count" if classification == "EXECUTABLE" else "evidence_only_count"
        ] += 1
        purpose_level[item["test_purpose"]][level] += 1
        evidence_status_counts[
            "INHERITED_V0_1" if case["id"] in baseline_ids else case["evidence_status"]
        ] += 1
    return {
        "by_test_level": level_counts,
        "by_test_purpose_and_level": purpose_level,
        "evidence_status_counts": dict(sorted(evidence_status_counts.items())),
        "evidence_only_excluded_from_executable_pass_rates": sum(
            info["evidence_only_count"] for info in level_counts.values()
        ),
    }


def unescaped_quote_count(value: str) -> int:
    analysis = analyze_quote_structure(value)
    return int(analysis["unescaped_quote_count"])


def validate_baseline(corpus_cases: list[dict[str, Any]], baseline: dict[str, Any], baseline_raw: bytes) -> None:
    require(hashlib.sha256(baseline_raw).hexdigest() == BASELINE_SHA256, "v0.1 baseline snapshot SHA-256 does not match recorded provenance")
    baseline_cases = baseline.get("cases")
    require(isinstance(baseline_cases, list), "v0.1 baseline has no cases array")
    require(len(baseline_cases) == EXPECTED_V0_1_COUNT, f"expected 21 v0.1 baseline cases, got {len(baseline_cases)}")

    baseline_by_id: dict[str, dict[str, Any]] = {}
    for case in baseline_cases:
        require(isinstance(case, dict) and isinstance(case.get("id"), str), "v0.1 baseline contains a case without an ID")
        require(case["id"] not in baseline_by_id, f"duplicate ID in v0.1 baseline: {case['id']}")
        baseline_by_id[case["id"]] = case

    corpus_by_id = {case["id"]: case for case in corpus_cases}
    differences: list[str] = []
    for case_id, baseline_case in baseline_by_id.items():
        candidate = corpus_by_id.get(case_id)
        if candidate is None:
            differences.append(f"{case_id}: missing")
        elif candidate != baseline_case:
            changed_fields = sorted(
                key
                for key in set(candidate) | set(baseline_case)
                if candidate.get(key) != baseline_case.get(key)
            )
            differences.append(f"{case_id}: changed fields {', '.join(changed_fields)}")

    if differences:
        raise ValidationError("v0.1 baseline preservation failed:\n  " + "\n  ".join(differences))

    print("Baseline comparison: PASS 21/21 fixture objects unchanged")
    for case_id in baseline_by_id:
        print(f"  PASS {case_id}")


def validate_executable_tokens(case: dict[str, Any], is_v0_1: bool) -> None:
    case_id = case["id"]
    category = case["category"]

    if not is_v0_1:
        explicit_tokens = case.get("protected_tokens")
        if category in EXECUTABLE_CATEGORY_EXCEPTIONS:
            require(
                isinstance(case.get("assertion"), str) and bool(case["assertion"].strip()),
                f"{case_id}: category-specific executable assertion is missing",
            )
            require(
                isinstance(case.get("input_sample"), str) and bool(case["input_sample"].strip()),
                f"{case_id}: DUPLICATE_KEY category-specific assertion needs input_sample",
            )
        else:
            require(
                isinstance(explicit_tokens, list) and bool(explicit_tokens),
                f"{case_id}: EXECUTABLE v0.2 fixture is missing or has empty protected_tokens",
            )
            require(
                all(isinstance(token, str) and bool(token) for token in explicit_tokens),
                f"{case_id}: protected_tokens contains an empty or non-string token",
            )

    if category == "DUPLICATE_KEY":
        sample = case.get("input_sample", case.get("target"))
        require(isinstance(sample, str) and bool(sample), f"{case_id}: duplicate-key sample is missing")
        key_lines = []
        for line in sample.splitlines():
            match = re.match(r"^\s*([A-Za-z0-9_.'-]+):", line)
            if match:
                key_lines.append(match.group(1))
        duplicate_names = [name for name, count in Counter(key_lines).items() if count > 1]
        require(case["expected"] == "FAIL" and bool(duplicate_names), f"{case_id}: executable duplicate sample does not contain a repeated key")
        print(
            f"  PASS {case_id}: corpus sample contains repeated key(s) "
            f"{', '.join(duplicate_names)}; detector behavior is tested separately"
        )
        return

    pair: tuple[str, str] | None = None
    if is_v0_1:
        pair = (case["source"], case["target"])
    elif "input_pair" in case:
        require(isinstance(case["input_pair"], str) and case["input_pair"], f"{case_id}: input_pair must be a non-empty string")
        pair = split_pair(case["input_pair"])
    if pair is None:
        source_sample = case.get("source_sample")
        target_sample = case.get("target")
        if isinstance(source_sample, str) and source_sample:
            require(isinstance(target_sample, str) and target_sample, f"{case_id}: target sample is missing")
            pair = (source_sample, target_sample)
        elif isinstance(case.get("input_pair"), str):
            sample = case["input_pair"]
            target_sample = case.get("target")
            require(isinstance(target_sample, str) and target_sample, f"{case_id}: target sample is missing")
            pair = (sample, target_sample)

    require(pair is not None, f"{case_id}: executable fixture needs a concrete pair or source sample")
    source_text, target_text = pair
    require("..." not in source_text and "..." not in target_text, f"{case_id}: executable pair contains an ellipsis")

    if category == "FORMAT_TAG":
        source_format = analyze_format_structure(source_text)
        target_format = analyze_format_structure(target_text)
        require(
            source_format["valid"] is True,
            f"{case_id}: source formatting structure is invalid: {source_format['issues']}",
        )
        if case["expected"] == "FAIL":
            require(
                target_format["valid"] is False,
                f"{case_id}: target formatting structure lacks the declared failure",
            )
        else:
            require(
                target_format["valid"] is True,
                f"{case_id}: target formatting structure is invalid: {target_format['issues']}",
            )

    explicit_tokens = case.get("protected_tokens")
    if explicit_tokens is not None:
        require(isinstance(explicit_tokens, list) and all(isinstance(token, str) and token for token in explicit_tokens), f"{case_id}: protected_tokens must be non-empty strings")
        protected = explicit_tokens
    elif is_v0_1:
        protected = list(tokens_for(category, source_text))
    else:
        protected = []

    expected_differences = case.get("expected_token_differences", [])
    require(isinstance(expected_differences, list), f"{case_id}: expected_token_differences must be an array")
    require(set(expected_differences) <= set(protected), f"{case_id}: expected token differences must be declared protected tokens")

    if category == "QUOTE_STRUCTURE":
        if is_v0_1:
            if case["expected"] == "FAIL":
                require(
                    unescaped_quote_count(source_text) != unescaped_quote_count(target_text),
                    f"{case_id}: expected quote-boundary failure was not present",
                )
            else:
                require(
                    unescaped_quote_count(source_text) % 2 == 0,
                    f"{case_id}: source sample has unbalanced quote boundaries",
                )
                require(
                    unescaped_quote_count(target_text) % 2 == 0,
                    f"{case_id}: target sample has unbalanced quote boundaries",
                )
        elif case["expected"] == "FAIL":
            source_analysis = analyze_quote_structure(source_text)
            target_analysis = analyze_quote_structure(target_text)
            require(
                source_analysis["valid_single_pair"] is True,
                f"{case_id}: source quote structure is not exactly one unescaped string pair",
            )
            require(
                target_analysis["valid_single_pair"] is not True,
                f"{case_id}: target quote structure does not contain the expected boundary failure",
            )
        else:
            source_analysis = analyze_quote_structure(source_text)
            target_analysis = analyze_quote_structure(target_text)
            require(
                source_analysis["valid_single_pair"] is True,
                f"{case_id}: source quote structure is not exactly one unescaped string pair",
            )
            require(
                target_analysis["valid_single_pair"] is True,
                f"{case_id}: target quote structure is not exactly one unescaped string pair",
            )

    if explicit_tokens:
        differing: set[str] = set()
        for token in protected:
            source_count = source_text.count(token)
            target_count = target_text.count(token)
            if source_count != target_count:
                differing.add(token)
            if token in expected_differences:
                require(source_count != target_count, f"{case_id}: expected difference for {token!r} was not observed")
            else:
                require(source_count == target_count, f"{case_id}: protected token {token!r} count differs ({source_count} vs {target_count})")
            if case["expected"] == "PASS":
                require(source_count > 0 and target_count > 0, f"{case_id}: PASS token {token!r} must occur on both sides")
        if case["expected"] == "FAIL":
            require(bool(differing), f"{case_id}: FAIL outcome has no asserted protected-token difference")
    elif is_v0_1 and category in TOKEN_PATTERNS:
        source_tokens = tokens_for(category, source_text)
        target_tokens = tokens_for(category, target_text)
        if case["expected"] in {"PASS", "REVIEW_REQUIRED"} and category != "NEWLINE":
            require(source_tokens == target_tokens, f"{case_id}: expected PASS but protected token signatures differ")
        elif case["expected"] == "FAIL":
            require(source_tokens != target_tokens, f"{case_id}: expected FAIL but protected token signatures match")
        elif case["expected"] == "DETECT":
            require(source_tokens != target_tokens, f"{case_id}: expected DETECT but protected token signatures match")

    if "input_sample" in case:
        require(isinstance(case["input_sample"], str), f"{case_id}: input_sample must be a string")
    if "parsed_assertion" in case:
        require(isinstance(case["parsed_assertion"], dict), f"{case_id}: parsed_assertion must be an object")

    print(f"  PASS {case_id}: executable sample and protected-token assertions")


def validate_quote_006(case: dict[str, Any]) -> None:
    require(case.get("fixture_classification") == "EVIDENCE_ONLY", "QUOTE-006 must remain EVIDENCE_ONLY")
    sample = case.get("input_sample")
    require(isinstance(sample, str), "QUOTE-006 input_sample must be a string")
    contains_line_feed = "\n" in sample
    contains_backslash_n = "\\n" in sample
    expected = case.get("parsed_assertion")
    require(expected == {
        "contains_real_line_feed": False,
        "contains_backslash_n": True,
    }, "QUOTE-006 parsed_assertion declaration is incorrect")
    require(contains_line_feed is expected["contains_real_line_feed"], "QUOTE-006 parsed input has unexpected physical U+000A")
    require(contains_backslash_n is expected["contains_backslash_n"], "QUOTE-006 parsed input does not contain literal backslash+n")
    print("QUOTE-006 parsed input: PASS (no U+000A; contains literal backslash+n)")


def validate_format_directive(cases: list[dict[str, Any]]) -> None:
    case = next((item for item in cases if item["id"] == "FORMAT-005"), None)
    require(case is not None, "FORMAT-005 is missing")
    require(case["category"] == "FORMAT_DIRECTIVE", "FORMAT-005 must use FORMAT_DIRECTIVE")
    require(case.get("protected_tokens") == ["#indent_newline:2", "\\n", "$EFFECT_LIST_BULLET$"], "FORMAT-005 protected directive tokens changed")
    require(case["category"] != "FORMAT_TAG", "FORMAT_DIRECTIVE must remain distinct from FORMAT_TAG")
    require("#indent_newline:2" in case["source_sample"] and "#indent_newline:2" in case["target"], "FORMAT-005 directive is missing from one side")
    print("FORMAT-005 directive classification: PASS (distinct from FORMAT_TAG)")


def validate_fixture_metadata(
    cases: list[dict[str, Any]],
    corpus: dict[str, Any],
    baseline_ids: set[str],
) -> tuple[dict[str, Any], dict[str, Any]]:
    metadata = corpus.get("fixture_metadata")
    require(isinstance(metadata, dict), "fixture_metadata must be an object keyed by fixture ID")
    ids = {case["id"] for case in cases}
    require(
        set(metadata) == ids,
        "fixture_metadata IDs must exactly match corpus fixture IDs",
    )
    for case in cases:
        case_id = case["id"]
        item = metadata[case_id]
        require(isinstance(item, dict), f"{case_id}: fixture metadata must be an object")
        require(
            item.get("test_purpose") in VALID_TEST_PURPOSES,
            f"{case_id}: invalid or missing test_purpose",
        )
        require(
            item.get("test_level") in VALID_TEST_LEVELS,
            f"{case_id}: invalid or missing test_level",
        )
        classification = "EXECUTABLE" if case_id in baseline_ids else case.get(
            "fixture_classification"
        )
        require(
            classification in {"EXECUTABLE", "EVIDENCE_ONLY"},
            f"{case_id}: invalid fixture_classification for metadata",
        )
        expected_purpose = (
            "TOOL_BEHAVIOR_TEST"
            if classification == "EXECUTABLE"
            else "CORPUS_VALIDATION"
        )
        require(
            item["test_purpose"] == expected_purpose,
            f"{case_id}: {classification} fixture purpose must be {expected_purpose}",
        )
        if case["category"] == "FORMAT_TAG":
            require(
                item.get("format_structure_policy") == "GENERIC_CLOSE_LIFO",
                f"{case_id}: unsupported formatting structure policy",
            )
        else:
            require(
                "format_structure_policy" not in item,
                f"{case_id}: format_structure_policy is only valid for FORMAT_TAG",
            )
        allowed_metadata_fields = {"test_purpose", "test_level", "format_structure_policy"}
        require(
            set(item) <= allowed_metadata_fields,
            f"{case_id}: unexpected fixture metadata fields",
        )

    coverage = fixture_coverage(cases, metadata, baseline_ids)
    return metadata, coverage


def validate_source_evidence(
    cases: list[dict[str, Any]],
    corpus: dict[str, Any],
    baseline_ids: set[str],
    manifest_path: Path,
    source_root: Path,
) -> dict[str, Any]:
    manifest, manifest_rows = verify_source_provenance(
        corpus.get("source_provenance"), manifest_path, source_root
    )
    records = corpus.get("source_reference_records")
    require(isinstance(records, list), "source_reference_records must be an array")
    v0_2_ids = {case["id"] for case in cases if case["id"] not in baseline_ids}
    record_by_id: dict[str, dict[str, Any]] = {}
    for record in records:
        require(isinstance(record, dict), "source reference record must be an object")
        fixture_id = record.get("fixture_id")
        require(
            isinstance(fixture_id, str) and fixture_id not in record_by_id,
            "source reference record has a missing or duplicate fixture_id",
        )
        record_by_id[fixture_id] = record
    unexpected_records = set(record_by_id) - v0_2_ids
    require(
        not unexpected_records,
        f"source reference records reference unknown fixtures: {sorted(unexpected_records)}",
    )

    results = []
    counts: Counter[str] = Counter()
    for case in cases:
        if case["id"] in baseline_ids:
            continue
        record = record_by_id.get(case["id"])
        if record is None:
            result = {"status": "MISSING_REFERENCE", "detail": "reference record is absent"}
        else:
            require(
                record.get("review_status") in {"NOT_REVIEWED", "MANUAL_CONFIRMED"},
                f"{case['id']}: invalid source reference review_status",
            )
            if record.get("reference_kind") == "FILE_LINE":
                require(
                    all(
                        key in record
                        for key in ("path", "line_start", "line_end")
                    ),
                    f"{case['id']}: file-line reference is incomplete",
                )
            elif record.get("reference_kind") == "SOURCE_SCAN":
                require(
                    isinstance(record.get("claim"), str)
                    and bool(record["claim"].strip()),
                    f"{case['id']}: source-scan reference needs a claim",
                )
            require(
                record.get("display_reference") == case.get("source_evidence_reference"),
                f"{case['id']}: source reference display does not match the fixture",
            )
            result = validate_source_reference(record, manifest_rows, ROOT)
        status = result["status"]
        counts[status] += 1
        require(
            status in VALID_SOURCE_REFERENCE_STATUSES,
            f"{case['id']}: invalid source reference status {status!r}",
        )
        require(
            status
            not in {
                "MISSING_REFERENCE",
                "INVALID_PATH",
                "INVALID_LINE_RANGE",
                "UNSUPPORTED_REFERENCE_KIND",
                "SOURCE_CONTENT_MISMATCH",
            },
            f"{case['id']}: SOURCE_REFERENCE_{status}: {result['detail']}",
        )
        results.append({"fixture_id": case["id"], **result})

    return {
        "manifest_id": manifest["manifest_id"],
        "source_commit": manifest["source_commit"],
        "source_tree_sha": manifest["source_tree_sha"],
        "manifest_file_count": len(manifest_rows),
        "reference_status_counts": dict(sorted(counts.items())),
        "references": results,
    }


def validate(
    corpus_path: Path = CORPUS_PATH,
    baseline_path: Path = BASELINE_PATH,
    manifest_path: Path = ROOT / "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json",
    source_root: Path = ROOT / "source",
) -> dict[str, Any]:
    corpus, _ = read_json(corpus_path)
    baseline, baseline_raw = read_json(baseline_path)

    require(isinstance(corpus, dict), "corpus root must be an object")
    cases = corpus.get("cases")
    require(isinstance(cases, list), "corpus cases must be an array")
    require(len(cases) == EXPECTED_FIXTURE_COUNT, f"expected {EXPECTED_FIXTURE_COUNT} fixtures, got {len(cases)}")
    require(all(isinstance(case, dict) for case in cases), "every fixture must be an object")

    for field in (
        "expected_results",
        "categories",
        "fixture_classifications",
        "executable_category_exceptions",
        "required_fields_v0_1",
        "required_fields_v0_2",
        "optional_fields_v0_2",
        "coverage",
        "baseline_reference",
        "evidence_statuses",
        "source_provenance",
        "source_reference_records",
        "fixture_metadata",
        "test_purposes",
        "test_levels",
        "result_categories",
    ):
        require(field in corpus, f"missing top-level schema field: {field}")
    for enum_field in ("test_purposes", "test_levels", "result_categories"):
        require(
            isinstance(corpus[enum_field], list),
            f"{enum_field} must be an array",
        )
    require(set(corpus["test_purposes"]) == VALID_TEST_PURPOSES, "test_purposes enum is invalid")
    require(set(corpus["test_levels"]) == VALID_TEST_LEVELS, "test_levels enum is invalid")
    require(
        set(corpus["result_categories"]) == VALID_RESULT_CATEGORIES,
        "result_categories enum is invalid",
    )
    require(len(corpus["categories"]) == len(set(corpus["categories"])), "category enum contains duplicates")
    require(set(corpus["categories"]) == set(EXPECTED_CATEGORIES), "category enum does not match the v0.2 categories")
    require(len(corpus["expected_results"]) == len(set(corpus["expected_results"])), "expected_results enum contains duplicates")
    require(set(corpus["expected_results"]) == set(EXPECTED_OUTCOMES), "expected_results enum does not match expected outcomes")
    require(set(corpus["fixture_classifications"]) == {"EXECUTABLE", "EVIDENCE_ONLY"}, "fixture_classifications enum is invalid")
    require(
        corpus["executable_category_exceptions"] == EXECUTABLE_CATEGORY_EXCEPTIONS,
        "executable_category_exceptions does not match the documented validator exceptions",
    )
    require(corpus["required_fields_v0_1"] == ["id", "category", "scenario", "source", "target", "expected", "assertion"], "v0.1 required-field schema changed")
    require(set(corpus["required_fields_v0_2"]) == REQUIRED_V2_FIELDS, "v0.2 required-field schema is incomplete or unexpected")
    require(len(corpus["optional_fields_v0_2"]) == len(set(corpus["optional_fields_v0_2"])), "optional_fields_v0_2 contains duplicates")

    ids = [case.get("id") for case in cases]
    require(all(isinstance(case_id, str) and case_id for case_id in ids), "every fixture requires a non-empty ID")
    duplicates = sorted(case_id for case_id, count in Counter(ids).items() if count > 1)
    require(not duplicates, f"duplicate fixture IDs: {', '.join(duplicates)}")

    baseline_reference = corpus["baseline_reference"]
    require(baseline_reference.get("source_branch") == "docs/technical-integrity-foundation-v0.1", "unexpected v0.1 baseline branch")
    require(baseline_reference.get("source_commit") == "854677557989bbe42865efc091fbc685dd2b0b61", "unexpected v0.1 baseline source commit")
    require(baseline_reference.get("source_path") == "documentation/technical-integrity/test_cases.json", "unexpected v0.1 baseline source path")
    require(baseline_reference.get("snapshot_path") == "tests/fixtures/test_cases_v0.1_baseline.json", "unexpected v0.1 baseline snapshot path")
    require(baseline_reference.get("snapshot_sha256") == BASELINE_SHA256, "corpus baseline provenance hash mismatch")
    require(hashlib.sha256(baseline_raw).hexdigest() == BASELINE_SHA256, "baseline snapshot bytes do not match provenance")

    validate_baseline(cases, baseline, baseline_raw)
    v0_1_ids = {case["id"] for case in baseline["cases"]}
    fixture_metadata, metadata_coverage = validate_fixture_metadata(
        cases, corpus, v0_1_ids
    )
    source_evidence_report = validate_source_evidence(
        cases, corpus, v0_1_ids, manifest_path, source_root
    )
    v0_2_cases = [case for case in cases if case["id"] not in v0_1_ids]
    require(len(v0_2_cases) == EXPECTED_NEW_COUNT, f"expected {EXPECTED_NEW_COUNT} new fixtures, got {len(v0_2_cases)}")

    allowed_categories = set(corpus["categories"])
    allowed_outcomes = set(corpus["expected_results"])
    allowed_classifications = set(corpus["fixture_classifications"])
    allowed_evidence_statuses = set(corpus["evidence_statuses"])
    executable_count = 0
    evidence_only_count = 0

    for case in cases:
        require(case.get("category") in allowed_categories, f"{case.get('id')}: unknown category {case.get('category')!r}")
        require(case.get("expected") in allowed_outcomes, f"{case.get('id')}: unknown expected outcome {case.get('expected')!r}")
        if case["id"] in v0_1_ids:
            classification = "EXECUTABLE"
            required_fields = corpus["required_fields_v0_1"]
            allowed_fields = set(required_fields)
        else:
            classification = case.get("fixture_classification")
            required_fields = corpus["required_fields_v0_2"]
            allowed_fields = set(required_fields) | set(corpus["optional_fields_v0_2"])
            require(classification in allowed_classifications, f"{case['id']}: invalid fixture_classification")
            require(case.get("evidence_status") in allowed_evidence_statuses, f"{case['id']}: invalid evidence_status")
            require(isinstance(case.get("source_evidence_reference"), str) and case["source_evidence_reference"].strip(), f"{case['id']}: source_evidence_reference must be non-empty")
        missing_fields = [field for field in required_fields if field not in case]
        require(not missing_fields, f"{case['id']}: missing required fields {', '.join(missing_fields)}")
        unexpected_fields = sorted(set(case) - allowed_fields)
        require(not unexpected_fields, f"{case['id']}: fields not allowed by schema: {', '.join(unexpected_fields)}")

        if classification == "EXECUTABLE":
            executable_count += 1
            for field in ("source", "target", "assertion"):
                require(isinstance(case.get(field), str) and case[field].strip(), f"{case['id']}: executable {field} must be a non-empty string")
            validate_executable_tokens(case, case["id"] in v0_1_ids)
        else:
            evidence_only_count += 1
            require(isinstance(case.get("reason_not_executable"), str) and case["reason_not_executable"].strip(), f"{case['id']}: evidence-only record requires reason_not_executable")

        if "input_pair" in case:
            require(isinstance(case["input_pair"], str) and case["input_pair"], f"{case['id']}: input_pair must be a non-empty string")
        if "input_sample" in case:
            require(isinstance(case["input_sample"], str), f"{case['id']}: input_sample must be a string")
        if "parsed_assertion" in case:
            require(isinstance(case["parsed_assertion"], dict), f"{case['id']}: parsed_assertion must be an object")

    quote_006 = next(case for case in cases if case["id"] == "QUOTE-006")
    validate_quote_006(quote_006)
    validate_format_directive(cases)

    actual_categories = dict(sorted(Counter(case["category"] for case in cases).items()))
    actual_outcomes = dict(sorted(Counter(case["expected"] for case in cases).items()))
    actual_executable_categories = dict(sorted(Counter(
        case["category"] for case in cases
        if case["id"] in v0_1_ids or case["fixture_classification"] == "EXECUTABLE"
    ).items()))
    actual_evidence_categories = dict(sorted(Counter(
        case["category"] for case in cases
        if case["id"] not in v0_1_ids and case["fixture_classification"] == "EVIDENCE_ONLY"
    ).items()))
    coverage = corpus["coverage"]

    require(executable_count == EXPECTED_EXECUTABLE_COUNT, f"expected {EXPECTED_EXECUTABLE_COUNT} executable fixtures, got {executable_count}")
    require(evidence_only_count == EXPECTED_EVIDENCE_ONLY_COUNT, f"expected {EXPECTED_EVIDENCE_ONLY_COUNT} evidence-only fixtures, got {evidence_only_count}")
    require(actual_categories == EXPECTED_CATEGORIES, f"category counts differ: {actual_categories}")
    require(actual_outcomes == EXPECTED_OUTCOMES, f"outcome counts differ: {actual_outcomes}")
    require(coverage.get("fixture_count") == len(cases), "declared fixture_count does not match data")
    require(coverage.get("v0_1_fixture_count") == EXPECTED_V0_1_COUNT, "declared v0_1_fixture_count does not match data")
    require(coverage.get("new_v0_2_fixture_count") == len(v0_2_cases), "declared new_v0_2_fixture_count does not match data")
    require(coverage.get("executable_fixture_count") == executable_count, "declared executable_fixture_count does not match data")
    require(coverage.get("evidence_only_fixture_count") == evidence_only_count, "declared evidence_only_fixture_count does not match data")
    require(coverage.get("category_counts") == actual_categories, "declared category_counts do not match data")
    require(coverage.get("expected_counts") == actual_outcomes, "declared expected_counts do not match data")
    require(coverage.get("executable_category_counts") == actual_executable_categories, "declared executable_category_counts do not match data")
    require(coverage.get("evidence_only_category_counts") == actual_evidence_categories, "declared evidence_only_category_counts do not match data")
    require(
        coverage.get("test_level_counts") == metadata_coverage["by_test_level"],
        "declared test_level_counts do not match fixture metadata",
    )
    require(
        coverage.get("test_purpose_level_counts")
        == metadata_coverage["by_test_purpose_and_level"],
        "declared test_purpose_level_counts do not match fixture metadata",
    )
    require(
        coverage.get("evidence_status_counts")
        == metadata_coverage["evidence_status_counts"],
        "declared evidence_status_counts do not match fixture metadata",
    )
    require(
        coverage.get("evidence_only_excluded_from_executable_pass_rates")
        == evidence_only_count,
        "evidence-only fixtures must be excluded from executable pass rates",
    )

    print(
        f"CORPUS_VALIDATION: PASS ({len(cases)} fixtures; "
        f"{executable_count} executable; {evidence_only_count} evidence-only)"
    )
    print("TOOL_BEHAVIOR_TEST: NOT_RUN by corpus validator")
    print(f"Category counts: PASS {actual_categories}")
    print(f"Expected-outcome counts: PASS {actual_outcomes}")
    print("Fixture IDs: PASS unique")
    print(f"Test-level coverage: {metadata_coverage['by_test_level']}")
    print(f"Purpose/level coverage: {metadata_coverage['by_test_purpose_and_level']}")
    print(
        "Source reference status: "
        f"{source_evidence_report['reference_status_counts']}"
    )
    print("v0.1 baseline SHA-256: PASS " + BASELINE_SHA256)
    fixture_assessments = []
    for case in cases:
        case_id = case["id"]
        fixture_assessments.append(
            {
                "fixture_id": case_id,
                "test_purpose": fixture_metadata[case_id]["test_purpose"],
                "test_level": fixture_metadata[case_id]["test_level"],
                "fixture_classification": (
                    "EXECUTABLE"
                    if case_id in v0_1_ids
                    else case["fixture_classification"]
                ),
                "test_result": "NOT_RUN",
                "evidence_status": (
                    "INHERITED_V0_1"
                    if case_id in v0_1_ids
                    else case["evidence_status"]
                ),
            }
        )
    return {
        "result_categories": {
            "CORPUS_VALIDATION": {
                "test_result": "PASS",
                "fixture_count": len(cases),
                "executable_fixture_count": executable_count,
                "evidence_only_fixture_count": evidence_only_count,
            },
            "TOOL_BEHAVIOR_TEST": {
                "test_result": "NOT_RUN",
                "reason": "Corpus schema and fixture checks do not execute a game/parser tool.",
            },
        },
        "fixture_coverage": metadata_coverage,
        "fixture_assessments": fixture_assessments,
        "source_reference_validation": source_evidence_report,
        "baseline": {
            "object_count": EXPECTED_V0_1_COUNT,
            "sha256": BASELINE_SHA256,
            "result": "PASS",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the EU5 localization test corpus")
    parser.add_argument("--corpus", type=Path, default=CORPUS_PATH)
    parser.add_argument("--baseline", type=Path, default=BASELINE_PATH)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "documentation/technical-integrity/EU5_V1.4.10_SOURCE_MANIFEST.json",
    )
    parser.add_argument("--source-root", type=Path, default=ROOT / "source")
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    try:
        report = validate(args.corpus, args.baseline, args.manifest, args.source_root)
    except ValidationError as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        return 1
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
