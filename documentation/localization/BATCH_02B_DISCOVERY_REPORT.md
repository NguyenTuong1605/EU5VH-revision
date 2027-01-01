# EU5VH — Batch 2b Repository Discovery Report v0.1

- **Status:** DRAFT — automated discovery; candidate findings require contextual review
- **Repository snapshot:** `docs/batch-02b-manifest`
- **Snapshot commit:** `c96ae808d8711bd4d0dda43d3566bc157484ae93`
- **Scope scanned:** `source/` against `Europa Universalis V Viet hoa/`
- **Date:** 2027-01-01

## 1. Corpus coverage

| Check | Result |
|---|---:|
| Source localization files | 584 |
| Target localization files | 584 |
| Matched relative file paths | 584 / 584 |
| Source-only / target-only files | 0 / 0 |
| Parsed source keys | 242,683 |
| Parsed target keys | 242,683 |
| Source keys missing in target | 0 |
| Target-only keys | 0 |
| Duplicate parsed keys | 0 |
| Exact source/target value matches | 130,102 |

The parser counted one-line localization entries matching the observed `KEY: "Value"` form. This is a structural inventory, not a complete Paradox parser or a semantic validation.

## 2. Approved-term discovery

The scanner searched source values for the 32 English glossary terms in `APPROVED_TERMS.md`, using case-insensitive whole-word matching and simple plural suffix handling. It then searched the corresponding target values after removing bracketed game scopes/placeholders, dollar-delimited variables, and icon tokens.

| Metric | Count |
|---|---:|
| Keys with at least one approved English term in source prose | 10,442 |
| Keys with at least one matching English term still present in target prose | 1,348 |

Term-level target residual hit counts (not unique keys; a key can match multiple terms):

| Term | Residual hits |
|---|---:|
| Country | 291 |
| Ruler | 244 |
| Subject | 134 |
| Region | 120 |
| Location | 96 |
| Control | 94 |
| Province | 65 |
| Union | 44 |
| March | 43 |
| Area | 38 |
| Continent | 38 |
| Alliance | 42 |
| Diplomacy | 36 |
| Overlord | 30 |
| Appanage | 30 |
| Pops | 48 |
| Guarantee | 16 |
| Great Power | 14 |
| Vassal | 13 |
| Dominion | 13 |
| Tributary | 10 |
| Annexation | 10 |
| Integration | 9 |
| Overseas | 8 |
| Annex | 7 |
| Regional Power | 7 |
| Subcontinent | 3 |
| Personal Union | 3 |
| Liberty Desire | 2 |
| Fiefdom | 1 |
| Subject Loyalty | 0 |
| Integrate | 14 |

## 3. Interpretation and limitations

- The 1,348 rows are **candidate occurrences**, not 1,348 confirmed translation defects.
- Several English terms are ordinary words in historical prose (for example, *country*, *region*, *march*, *union*, *area*, and *alliance*). They require sense-level review before any correction.
- The scan deliberately removed bracketed scopes/tokens, variables, and icon tokens before searching target prose. It did not rewrite or validate those tokens.
- The simple inflection matcher does not cover every grammatical form, compound, or paraphrase. Conversely, it may flag proper names or ordinary lexical uses.
- Exact source/target equality (130,102 keys) is a separate signal and does not prove untranslated content: names, identifiers, token-only strings, and deliberately retained English may be valid.
- This scan does not yet perform a full key-linked context analysis for `owned`, `controlled`, or `core`; those remain explicit review tracks.

## 4. Candidate data

A machine-generated CSV containing the 1,348 target-prose candidate rows was produced during this scan. Each row records relative file path, source line, key, source value, target value, matched English terms, and `PENDING_CONTEXT_REVIEW` status. It is a working artifact, not an Approved correction list.

## 5. Decision

Repository-wide file/key coverage is now established for the supplied snapshot. The discovery phase is **complete at the lexical-screening level**. Contextual adjudication, linked-key review, translation, and technical validation remain Pending. No localization values were modified; `source/` and `main` remain untouched; no PR was opened or merged.
