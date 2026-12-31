# Glossary Evidence Pass 2 scripts — DRAFT, NOT APPROVED

Python 3.9+, standard library only. Requires a git clone containing the pinned
source commit `a14427c2652454f8aa5394ec22aa91163ed1184b`. Run from the repository root:

```bash
python3 -I scripts/glossary/build_concordance.py   # CSV, source_manifest.csv, stats.json
python3 -I scripts/glossary/render_docs.py         # the three Markdown reports
python3 -I scripts/glossary/verify.py              # rows and cited keys against the snapshot
```

Hand-written judgements live in `senses.tsv` and `annotations.tsv`; edit those, then rerun.
Recommendation texts live in `render_docs.py`. The build fails on an annotation whose key
does not exist in the snapshot.
