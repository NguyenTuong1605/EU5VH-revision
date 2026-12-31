# Glossary Evidence Pass 2 scripts - DRAFT, NOT APPROVED

Python 3.9+, standard library only. Requires a git clone containing the pinned
source commit `f00d85d3c54c3f138d0034020319c7b53dc58815`. Run from the repository root:

```bash
python3 -I scripts/glossary/build_concordance.py   # CSV, source_manifest.csv, stats.json
python3 -I scripts/glossary/render_docs.py         # the four Markdown deliverables
python3 -I scripts/glossary/verify.py              # rows, cited keys and stats against the snapshot
```

Hand-written judgements live in `senses.tsv` and `annotations.tsv`; edit those, then rerun.
Recommendation texts live in `render_docs.py`. The build fails on an annotation whose key
does not exist in the snapshot.

## Pipeline outputs

- `documentation/glossary/GLOSSARY_CONCORDANCE.csv` — the full Tier-1 index (entry × term,
  ~36 MB, generated; regenerated deterministically by `build_concordance.py`).
- `documentation/glossary/GLOSSARY_CONCORDANCE.md` — index structure, per-term statistics,
  representative evidence, concept-pair distinctions, multi-sense summary, cluster status.
- `documentation/glossary/GLOSSARY_EVIDENCE_REPORT.md` — consolidated report: aggregate and
  per-term statistics, `EU5VH-DATA-001` compatibility, CSV size/hash and the four
  distribution options, changes/resolved/pending items, decisions for the Project Owner.
- `documentation/glossary/GLOSSARY_REVIEW_RECOMMENDATIONS.md` — per-term recommendations and
  the second-round independent review process for the seven term clusters.
- `documentation/glossary/GLOSSARY_SEMANTIC_MODEL.md` — the multi-sense model (Lexeme ≠
  Concept, one Lexeme → many Senses, per-sense Vietnamese Term, contextual TermBinding,
  approval scoped to a specific term/sense) and its concordance with `EU5VH-DATA-001` v0.4.

`stats.json` is the machine-readable statistics layer (per-term coverage, senses,
confidence/evidence breakdowns, independent-review counters, CSV size and SHA-256) and is
cross-checked against the CSV and the TSV judgements by `verify.py`.

## CSV distribution status (pending Project Owner decision)

`GLOSSARY_CONCORDANCE.csv` (~36 MB, LF, SHA-256 recorded in `stats.json`) is currently kept
in Git as-is for this PR. It must not be deleted or replaced before a reproducible/
retrievable alternative is approved. The four options (keep in Git; commit a reproducible
compressed CSV; store only scripts + TSVs and generate on demand; distribute the CSV as a
separate hashed artifact) are evaluated in `GLOSSARY_EVIDENCE_REPORT.md` §6; the long-term
proposal is C + D (scripts/TSVs/manifest as the source of truth, compressed CSV distributed
as a versioned artifact with SHA-256), but every switch is a separate decision by the
Project Owner and out of scope for this PR.
