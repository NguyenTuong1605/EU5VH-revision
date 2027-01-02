# Technical Token Representation

- **Document ID:** EU5VH-LDM-004
- **Version:** 0.1
- **Status:** APPROVED
- **Owner:** Project Owner
- **Depends on:** EU5VH-LDM-001 v0.1 and EU5VH-LDM-002 v0.1 (APPROVED); EU5VH-TECH-001 v0.1 (APPROVED)
- **Evidence input:** EU5VH-GRAMMAR-EVIDENCE-001 (DRAFT); Technical Integrity Corpus v0.2 (APPROVED with limitations)
- **Last updated:** 2026-12-31

> This document specifies a logical representation boundary for technical constructs. It does not define a complete EU5 parser grammar, authorize a tokenizer/parser implementation, or claim game-runtime conformance.

## 1. Purpose

Define how protected technical constructs in source and translated strings are represented so that comparison and validation can preserve exact syntax, multiplicity, order, nesting, and provenance without corrupting source data.

## 2. Authority and confidence boundary

The exact captured source lexeme is authoritative evidence. Token records and structural signatures are derived observations.

The available EU5 v1.4.10 grammar evidence describes inspected source constructs. It does not establish complete grammar, parser acceptance, loader behavior, or runtime rendering. Corpus v0.2 approval is limited to its documented fixture/evidence scope and does not upgrade runtime claims.

Accordingly:
- observed syntax may be classified and recorded;
- inferred structure must retain its evidence status;
- unsupported or ambiguous syntax must be preserved and marked Review Required/Unknown;
- no parser rule may be presented as runtime-confirmed without separate runtime evidence.

## 3. Raw preservation requirements

1. Preserve the exact original source value lexeme, including outer delimiters and escape characters, as captured from the source artifact.
2. Never reconstruct authoritative raw source from parsed text or token records.
3. Never normalize Unicode, whitespace, escapes, quote style, or line endings before recording the original evidence.
4. Derived token records must retain the exact raw substring when it can be identified reliably.
5. Unknown syntax must remain byte-for-byte recoverable from the original source.
6. A tokenization change caused by a new parser or grammar version creates a new derived observation/signature; it does not rewrite the source revision.
7. Every source lexeme change creates a new `SourceStringRevision`, even if the decoded parsed value remains equivalent.

## 4. Initial token categories

The following categories are a minimum classification vocabulary, not a complete grammar.

| Category | Description | Example |
|---|---|---|
| Scope / Variable | Bracketed scope, variable, function, or nested expression | `[ROOT.GetCountry.GetName]` |
| Dollar Placeholder | Dollar-delimited placeholder and modifier sequence | `$AMOUNT|Y$` |
| Formatting Tag | Formatting marker with visible content and closing marker | `#G text#!` |
| Formatting Directive | Control directive, not a paired visible-text tag | `#indent_newline:2` |
| Icon | Icon identifier with delimiters | `@gold!` |
| Escaped Newline | Literal backslash+n sequence in a source string | `\n` |
| Escaped Quote | Escaped internal double quote | `\"` |
| Quote Structure | Outer string delimiters and escaped-boundary observations | `"value"` |
| Unknown / Other Protected Syntax | Any construct that cannot safely be classified | Preserve exact raw text |

A construct must not be classified solely by a superficial character match if its context indicates a different role. For example, bracket-composed icon syntax may contain a variable-like expression but is not necessarily an ordinary scope expression.

## 5. Required token observation properties

Where supported by evidence and the selected parser, a token observation should retain:

- exact raw token text;
- token category and optional subtype;
- source or translation revision identifier;
- ordinal/sequence position;
- parent token reference and nesting depth where applicable;
- start/end offsets and explicit coordinate unit/origin;
- surrounding context or containing construct;
- parser/grammar version;
- classification confidence/evidence status;
- unsupported/ambiguous disposition.

A flat unordered set is insufficient. It loses multiplicity, order, and nested relationships.

### 5.1 Token ownership integrity

Every `TechnicalTokenOccurrence` must belong to exactly one eligible string revision:

1. the owner is explicitly declared as either `SourceStringRevision` or `TranslationRevision`;
2. the exact revision identity and owner type resolve to an existing record;
3. one record cannot reference both owner types or have a missing owner;
4. source and translation revisions remain exact, immutable identities rather than universal string keys;
5. parser/grammar versions affecting token classification are retained;
6. coordinate units and origins are explicit;
7. reprocessing with a different parser or grammar version creates a new derived occurrence and does not overwrite earlier observations.

If ownership is ambiguous or the referenced revision is unavailable, the token observation is invalid/incomplete and must not be used as a validated technical fact.

## 6. Nesting and structure

The representation must be capable of expressing parent/child relationships and nested constructs. Do not assume:
- all constructs are flat;
- all formatting tags are non-nested;
- all bracket expressions have one simple grammar;
- token order is irrelevant;
- every opening marker has an unambiguous matching close under an unverified grammar.

If the selected parser cannot safely establish nesting, preserve the raw source and mark the relevant structure Review Required rather than inventing a tree.

Formatting tags and formatting directives are separate categories. A directive such as `#indent_newline:2` must not be modeled as though it were a paired `#...#!` formatting span.

## 7. Coordinate systems and offsets

Offsets are meaningful only when their unit and origin are explicit.

The related v0.4 logical proposal defines file-level spans as half-open raw-byte offsets into the exact file byte sequence, starting at byte 0 and including any BOM. This is a proposal-level contract and must not be confused with string-level token coordinates.

For string-level token spans, the coordinate system remains unresolved in this Foundation. Candidate systems include:
- raw UTF-8 byte offsets relative to the exact value lexeme;
- decoded Unicode code-point offsets relative to the parsed payload;
- parser-native offsets, if their semantics are documented and reproducible.

Do not compare or combine offsets from different coordinate systems. Do not invent or silently convert an offset unit. A parser unable to provide a reliable span must leave it unavailable and record why.

## 8. Structural signatures

A structural signature is a derived, versioned representation used for comparison. It may summarize:
- ordered token sequence;
- token multiplicity;
- nesting/parent-child structure;
- formatting tag structure;
- directive sequence;
- newline pattern;
- quote/escape structure;
- parser and signature-schema version.

A signature is not a replacement for raw text or individual token observations. It must be reproducible from the exact revision and named parser/schema versions. A hash may identify a signature but cannot explain its semantics by itself.

Comparison rules must distinguish:
- exact token identity;
- token multiplicity;
- sequence/order;
- permitted movement under an approved rule;
- nesting and formatting balance;
- unsupported or ambiguous constructs.

A multiset-only comparison is insufficient where order or nesting matters.

### 8.1 Structural-signature integrity

Every `StructuralSignature` must satisfy the same exact-owner rules as token occurrences:

1. it belongs to exactly one `SourceStringRevision` or exactly one `TranslationRevision`;
2. the owner type and exact revision identity are explicit and resolvable;
3. it does not simultaneously reference both owner types;
4. parser/grammar and structural-signature schema versions are recorded;
5. the signature is reproducible from the exact owner revision and named versions;
6. reprocessing with a different parser or signature schema produces a new signature record rather than replacing the historical signature;
7. a missing owner, missing provenance, or ambiguous revision type prevents the signature from being treated as validated.

## 9. Unknown syntax and error handling

Unknown syntax is not permission to delete, normalize, or reinterpret content.

Required behavior at the model level:
1. retain the exact raw source;
2. record the unclassified substring or containing span when reliably available;
3. assign Unknown/Review Required classification;
4. preserve parser/grammar version and evidence;
5. prevent unsupported constructs from being silently treated as validated;
6. allow later reclassification as a new derived observation without altering historical evidence.

A lexical imbalance or scanner warning is not automatically proof that the game parser rejects the source. Report what was observed and keep runtime acceptance unverified unless tested.

## 10. Validation boundary

This representation supports future technical-integrity comparison but does not itself define:
- a complete lexical or syntactic grammar;
- a parser implementation or parsing algorithm;
- token movement allowances;
- all permitted formatting nesting rules;
- runtime behavior for malformed or unsupported constructs;
- UI rendering or localization-loader behavior.

Those require separate evidence, specification, and commission. The approved Technical Integrity specification and Corpus v0.2 must be applied within their documented limitations.

## 11. Acceptance criteria

- [ ] Exact raw source lexemes remain authoritative and recoverable.
- [ ] Token categories distinguish scopes/variables, dollar placeholders, formatting tags, directives, icons, escapes, quote structure, and unknown syntax.
- [ ] Token multiplicity, order, nesting, context, and provenance are representable.
- [ ] Formatting directives are not conflated with paired formatting tags.
- [ ] Every offset declares a coordinate unit and origin; unresolved string-level coordinates are not guessed.
- [ ] Unknown syntax is preserved and marked for review.
- [ ] Derived signatures are versioned and never replace raw source.
- [ ] No runtime-parser conformance claim is made.
- [ ] Every token occurrence and structural signature has exactly one explicit, resolvable source or translation owner revision.
- [ ] Parser/grammar/schema versions are retained and reprocessing is append-oriented.
- [ ] Ambiguous or missing revision ownership is not treated as a validated technical result.

## 12. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | APPROVED | Project Owner approved Foundation v0.1. |
| 0.1 | 2026-12-31 | DRAFT | Initial technical-token representation specification. |
| 0.1 | 2026-12-31 | DRAFT | Added exact source/translation owner invariants, parser/schema provenance, append-oriented reprocessing, and strengthened acceptance criteria. |
