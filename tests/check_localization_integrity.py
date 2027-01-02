#!/usr/bin/env python3
"""Fail when the Vietnamese tree does not mirror the source tree.

Checks: extra/missing files, extra/missing keys, duplicate keys.
Translation quality and protected tokens are out of scope.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

SOURCE = "source"
TARGET = "Europa Universalis V Viet hoa"
KEY = re.compile(r'^\s*([^\s:#]+):\d*\s*"')


def load(tree: Path) -> tuple[set[str], dict[str, list[str]]]:
    files: set[str] = set()
    keys: dict[str, list[str]] = defaultdict(list)
    for path in sorted(tree.rglob("*.yml")):
        name = path.relative_to(tree).as_posix()
        files.add(name)
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            match = KEY.match(line)
            if match:
                keys[match[1]].append(name)
    return files, keys


def check(root: Path) -> list[str]:
    source_files, source_keys = load(root / SOURCE)
    target_files, target_keys = load(root / TARGET)
    if not source_files:
        return [f"no .yml files found under {root / SOURCE}"]
    problems = [f"extra file: {f}" for f in sorted(target_files - source_files)]
    problems += [f"missing file: {f}" for f in sorted(source_files - target_files)]
    problems += [
        f"extra key: {k} ({target_keys[k][0]})"
        for k in sorted(target_keys.keys() - source_keys.keys())
    ]
    problems += [
        f"missing key: {k} ({source_keys[k][0]})"
        for k in sorted(source_keys.keys() - target_keys.keys())
    ]
    # Only flag repetition the source does not have itself.
    problems += [
        f"duplicate key: {k} ({', '.join(files)})"
        for k, files in sorted(target_keys.items())
        if k in source_keys and len(files) > len(source_keys[k])
    ]
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    problems = check(parser.parse_args().root)
    for problem in problems:
        print(problem)
    print(f"localization integrity: {'FAIL' if problems else 'PASS'} ({len(problems)} problems)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
