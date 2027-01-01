#!/usr/bin/env python3
"""Shared duplicate-occurrence definitions for the Glossary pipeline."""

from __future__ import annotations

import collections
from typing import Iterable, Mapping


def duplicate_statistics(
    occurrences: Iterable[Mapping[str, object]],
) -> dict[str, object]:
    """Count duplicate declarations using explicit, occurrence-based definitions.

    intra_duplicate_keys: distinct (source_file, localization_key) pairs whose
    file contains more than one declaration.
    cross_duplicate_keys: distinct localization_key values declared in more
    than one source file.
    duplicate_occurrences: total declarations beyond the first declaration of
    each localization_key, summed across all source files.
    """
    key_counts: collections.Counter[str] = collections.Counter()
    key_files: collections.defaultdict[str, set[str]] = (
        collections.defaultdict(set)
    )
    intra_keys: set[tuple[str, str]] = set()
    local_counts: collections.Counter[tuple[str, str]] = collections.Counter()

    for occurrence in occurrences:
        source_file = str(occurrence["source_file"])
        key = str(occurrence["localization_key"])
        key_counts[key] += 1
        key_files[key].add(source_file)
        local_counts[(source_file, key)] += 1

    intra_keys = {
        (source_file, key)
        for (source_file, key), count in local_counts.items()
        if count > 1
    }
    cross_keys = {
        key for key, files in key_files.items() if len(files) > 1
    }
    extra_occurrences = sum(
        count - 1 for count in key_counts.values() if count > 1
    )
    return {
        "duplicate_keys_intra_file": len(intra_keys),
        "duplicate_keys_cross_file": len(cross_keys),
        "duplicate_occurrences": extra_occurrences,
        "intra_duplicate_pairs": sorted(intra_keys),
        "cross_duplicate_key_names": sorted(cross_keys),
    }
