# Empty-value triage and disposition

**Date:** 2027-01-02  
**Status:** The 16 translation-needed entries have been translated; four structural exceptions still await explicit reviewer approval.

## Inventory

The original triage found **1,362** target-empty values, rather than the 1,194 cited in the request. After translating the 16 entries that had nonempty source text, the current audit reports **1,346** target-empty values.

Source commit: `f00d85d3c54c3f138d0034020319c7b53dc58815`  
Source tree: `e773aec22190b5e53a95ce136fb4d01e1f630e1b`  
Target baseline: `6d3c89da57b0a1f718e7c0f3cd10a52b6685730c`

## Classification

| Classification | Count | Treatment |
|---|---:|---|
| Source also exactly empty | 1,342 | Keep target empty; no translation is indicated by the pinned source |
| Structural/locale exception requiring review | 4 | Leave unchanged; require explicit approval before treating the empty as allowed |
| Needs translation among current empty values | 0 | All 16 were translated; reviewer approval is still pending |
| **Current target-empty total** | **1,346** | |

The triage ledger retains the original 1,362 rows for history; the 16 translated rows are marked `translated_pending_review`.

The previous heuristic triage had marked 99 rows as `source_also_empty` and 1,246 as structural candidates. Exact source-value comparison shows that 1,243 of those structural candidates have an exactly empty source value; they are now classified as `source_also_empty`. The remaining three are whitespace-only source values.

## Explicit structural exceptions

All four remain `PENDING` for reviewer Tuong; none is approved:

- `character_names_l_english.yml:CHARACTER_NAME_DEFAULT_CONJOINER` — source is one space used as a name separator. An empty target may concatenate components.
- `core_l_english.yml:TAB` and `core_l_english.yml:SHORT_TAB` — source values are formatting spaces; an empty target removes indentation.
- `interfaces_l_english.yml:CHARACTER_POSS_SPECIAL` — source is an English possessive apostrophe; omitting it may be a valid Vietnamese adaptation, but needs explicit approval.

The 16 user-facing entries with nonempty source strings were translated in [BATCH_13_REPORT.md](./BATCH_13_REPORT.md). Empty source values, including keys whose names contain `MAP`, were not populated.

## Validation and release boundary

The triage CSV records the initial empty-value inventory and the current disposition of each row. The latest audit reports 584/584 files, 0 missing/extra files or keys, 1,346 empty values, and 3,424 protected-token mismatches. The QA gate is blocked on the full changed-file set; it does not approve the four exceptions or clear the remaining global findings.

Per-key classifications, previous heuristic labels, source values, approval requirements, reviewer, and pending status are recorded in [translation-empty-triage-6d3c89d.csv](./translation-empty-triage-6d3c89d.csv). Reviewer Tuong has not yet approved the 16 translations or the four structural exceptions.

## Post-translation validation (2027-01-02 11:30 UTC)

| Check | Result |
|---|---|
| Snapshot audit | PASS — 584 source/584 target files; 0 missing/extra files; 0 missing/extra keys |
| Current empty/token counts | 1,346 empty values; 3,424 protected-token mismatches |
| QA gate | BLOCKED for the full changed-file set — 16 other unreviewed empty values and 693 unreviewed protected-token findings; no missing keys |
| `validate_corpus_v0_2.py` | PASS — 49 fixtures (41 executable, 8 evidence-only) |
| `test_correction_pass.py` | PASS — 53/53 |
| `test_translation_qa_gate.py` | PASS — 3/3 |
| `test_missing_key_queue.py` | PASS — 2/2 |

These are static repository checks; no game-engine syntax load or in-game test was performed. The blocked gate includes other findings in files touched by this work and does not indicate a problem with the 16 translated values; those values passed targeted nonempty and token-preservation checks. No pending exception or translation review is approved by these automated checks.
