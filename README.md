# EU5VH-revision
Bản địa hóa tiếng Việt cho game EU5

## Translation QA merge/release gate

Generate the pinned Git snapshot audit:

```bash
python3 tests/audit_git_snapshot.py
python3 tests/translation_qa_gate.py
```

The gate writes `translation-qa-status.json` and `translation-qa-status.csv`.
It uses `BLOCKED — TRANSLATION QA` until all of these pass:

- No target file missing or extra relative to the pinned source manifest.
- No missing source keys in target files being changed.
- Every target-empty value in changed files is approved by a review record.
- Every protected-token mismatch in changed files is approved by a review record.

A review record is CSV or JSON. CSV columns: `file,key,category,status`.
Use `status=APPROVED` only after semantic and token review. Category may be `*`.

Run the gate test suite with:

```bash
python3 tests/test_translation_qa_gate.py
```

Create the translation delivery scope and prioritized missing-key work queue:

```bash
python3 tests/audit_git_snapshot.py
python3 tests/build_missing_key_queue.py
python3 tests/test_missing_key_queue.py
```

The queue defaults to all 584 manifest source files in scope. Target-only files
are listed as `OUT_OF_SCOPE_PENDING_DISPOSITION`; category and priority labels
are heuristic review aids, not semantic approvals. Token-only entries are
routed to `technical_structural`, while name/place data is routed to
`names_places_dynamic` with a do-not-translate-as-prose policy. Each key starts
as `TODO` with `review_status=PENDING`.
Entries without a safe heuristic classification go to `needs_triage` and must
be categorized before translation.
