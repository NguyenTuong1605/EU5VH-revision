#!/usr/bin/env python3
"""Reproduce the lexical source statistics reported by EU5_LOCALIZATION_GRAMMAR_EVIDENCE.

This is a source-survey scanner, not a game-parser validator. It operates only on the
tracked source/ localization snapshot present in the working tree and emits deterministic
JSON to stdout.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "source"

KEY_RE = re.compile(rb"^\s*([A-Za-z0-9_.\-']+)\s*:\s*")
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


def count_balanced_brackets(text: str) -> int:
    """Count balanced bracket expressions without interpreting their inner grammar."""
    count = 0
    depth = 0
    for char in text:
        if char == BRACKET_OPEN:
            depth += 1
        elif char == BRACKET_CLOSE and depth:
            depth -= 1
            count += 1
    return count


def scan_file(path: Path) -> dict[str, int]:
    raw = path.read_bytes()
    if not raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"missing UTF-8 BOM: {path}")

    text = raw.decode("utf-8-sig")
    stats = Counter()
    keys: list[str] = []

    stats["files"] = 1
    stats["bytes"] = len(raw)
    stats["bom_files"] = 1
    stats["crlf_files"] = int(b"\r\n" in raw)
    stats["lf_files"] = int(b"\n" in raw and b"\r\n" not in raw)

    for raw_line in raw.splitlines(keepends=True):
        match = KEY_RE.match(raw_line)
        if not match:
            continue

        key = match.group(1).decode("ascii")
        keys.append(key)
        stats["entries"] += 1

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
        stats["bracket_expressions"] += count_balanced_brackets(value)

    stats["duplicate_keys"] = sum(
        count - 1 for count in Counter(keys).values() if count > 1
    )
    return dict(stats)


def main() -> int:
    if not SOURCE_ROOT.is_dir():
        print(f"ERROR: source directory not found: {SOURCE_ROOT}", file=sys.stderr)
        return 2

    files = sorted(SOURCE_ROOT.rglob("*.yml"))
    aggregate = Counter()
    per_file = []

    for path in files:
        result = scan_file(path)
        result["path"] = path.relative_to(ROOT).as_posix()
        per_file.append(result)
        aggregate.update({key: value for key, value in result.items() if key != "path"})

    result = {
        "scanner_id": "EU5VH-TECH-SOURCE-SCAN-001",
        "scanner_version": "0.1",
        "source_root": "source/",
        "file_count": len(files),
        "aggregate": dict(sorted(aggregate.items())),
        "files": per_file,
        "notes": [
            "Counts are lexical source-survey metrics, not parser/runtime conformance.",
            "Bracket expressions are counted by balanced bracket closure; inner grammar is not interpreted.",
            "Literal \\n means two source characters backslash+n; physical line feeds are tracked separately.",
            "Only UTF-8 BOM-prefixed .yml files are accepted by this scanner.",
        ],
    }
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
