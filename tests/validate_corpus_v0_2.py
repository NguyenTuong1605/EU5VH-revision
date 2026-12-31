#!/usr/bin/env python3
"""Validate the v0.2 test corpus and compare its retained v0.1 baseline."""

from __future__ import annotations

import hashlib
import json
import re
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
    "DUPLICATE_KEY": "Duplicate-key fixtures execute a dedicated repeated-key parser assertion against input_sample; protected_tokens is not applicable.",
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
        raise ValidationError(f"Cannot read valid UTF-8 JSON at {path.relative_to(ROOT)}: {exc}") from exc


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
        valid_single_pair = not before_open.startswith('"') and not after_close

    return {
        "unescaped_positions": unescaped_positions,
        "escaped_positions": escaped_positions,
        "unescaped_quote_count": quote_count,
        "valid_single_pair": valid_single_pair,
        "has_missing_close": has_missing_close,
        "has_extra_quote": has_extra_quote,
        "extra_after_close": extra_after_close,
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
        print(f"  PASS {case_id}: repeated key(s) {', '.join(duplicate_names)} detected in parsed sample")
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


def validate() -> None:
    corpus, _ = read_json(CORPUS_PATH)
    baseline, baseline_raw = read_json(BASELINE_PATH)

    require(isinstance(corpus, dict), "corpus root must be an object")
    cases = corpus.get("cases")
    require(isinstance(cases, list), "corpus cases must be an array")
    require(len(cases) == EXPECTED_FIXTURE_COUNT, f"expected {EXPECTED_FIXTURE_COUNT} fixtures, got {len(cases)}")
    require(all(isinstance(case, dict) for case in cases), "every fixture must be an object")

    for field in ("expected_results", "categories", "fixture_classifications", "executable_category_exceptions", "required_fields_v0_1", "required_fields_v0_2", "optional_fields_v0_2", "coverage", "baseline_reference", "evidence_statuses"):
        require(field in corpus, f"missing top-level schema field: {field}")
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

    print(f"Corpus JSON/schema: PASS ({len(cases)} fixtures; {executable_count} executable; {evidence_only_count} evidence-only)")
    print(f"Category counts: PASS {actual_categories}")
    print(f"Expected-outcome counts: PASS {actual_outcomes}")
    print("Fixture IDs: PASS unique")
    print("v0.1 baseline SHA-256: PASS " + BASELINE_SHA256)


def main() -> int:
    try:
        validate()
    except ValidationError as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        return 1
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
