# EU5 v1.4.10 Localization Grammar Evidence

- Evidence ID: `EU5VH-GRAMMAR-EVIDENCE-001`
- Target: Europa Universalis V v1.4.10 English source
- Source scope: `584` `.yml` files under `source/`
- Status: **DRAFT**
- Relative to specification: `EU5VH-TECH-001 v0.1`
- Corpus relationship: proposed foundation for `TEST_CORPUS v0.2`

## 1. Method and confidence boundary

This report is grounded in source-file inspection. It does **not** claim independent game-runtime parser conformance.

- **Observed**: the exact token or structure occurs in v1.4.10 source.
- **Inferred**: a parse rule is suggested by repeated source structure.
- **Unverified**: only the actual EU5 parser or game runtime can decide whether the structure is legal, semantically active, or equivalent after translation.

The source scan found 253,404 localization entries across 584 files. It found no duplicate key names in the same file and no key name reused across files.

## 2. Key structure and version marker

### Observed

- The normal source declaration is `key: "value"`.
- Keys use ASCII letters, digits, underscores, dots and hyphens. Apostrophes also occur in real keys:

```text
nick_elbow_high: "\"Elbow-High\""
Abul'l-Hassan: "Abul'l-Hassan"
O'nias: "O'nias"
```

Evidence:

- `source/character_names_l_english.yml:2007`
- `source/character_names_l_english.yml:7482`
- `source/location_names/location_names_l_english.yml:19531`

- The source has 253,404 entries and a UTF-8 BOM in all 584 files.
- No numeric key/version marker such as `key:0` was found. `:0` in source strings belongs to formatting constructs such as `#indent_newline:0`, not to the key declaration.

Evidence:

- `source/_achievements_l_english.yml:9`
- `source/government_l_english.yml:1410`

### Duplicate-key behavior

No duplicate key name was found either in one file or across the source tree. This is source evidence only; it does not establish parser behavior if a future malformed file is introduced.

### Parsing implications

- A safe preliminary key parser should support a leading indent, dots, underscores, hyphens and apostrophes.
- A numeric suffix immediately after the key colon must not be assumed to exist because no v1.4.10 source example was observed.
- Duplicate keys should remain a validator invariant and `DUPLICATE_KEY` finding.

### Unverified

- Whether `:0` is accepted by an EU5 localization parser in target/localized files.
- Whether other version markers exist but are absent in this source snapshot.

## 3. Quoted strings and escaping

### Observed

All observed key values begin and end as quoted strings on one physical source line. No unterminated key-value quote or actual source value spanning multiple physical lines was found.

Escaped quotes occur in 542 occurrences across 18 files.

```text
ACHIEVEMENT_DESC_crossing_the_pillars: "Starting as Castile, ... the \"Battle of the Strait\" ..."
nick_elbow_high: "\"Elbow-High\""
```

Evidence:

- `source/_achievements_l_english.yml:290`
- `source/character_names_l_english.yml:2007`
- `source/casus_belli_l_english.yml:11`

Literal `\n` occurs in 11,452 occurrences across 354 files.

```text
debug.0001.desc: "[SCOPE.etCharacter('recipient').GetTitledFirstName] ...\n\nI am ..."
ONMAP_UNIT_TOOLTIP: "$NAME$ ($CONTROLLER$)\n($MORALE|Y$%)..."
```

Evidence:

- `source/_debug_l_english.yml:27`
- `source/map_markers_l_english.yml:18`
- `source/actions_l_english.yml:472`

No physical double-line quoted value was found. Ordinary apostrophes inside a value do not create quote escape sequences.

### Parsing implications

- Outer delimiters are physical double quotes.
- `\"` is an escaped quote inside the value, not a new outer boundary.
- Literal `\n` is a layout token encoded as two characters and must be compared exactly.
- A parser should scan escaped double quotes and distinguish them from closing quotes.

The source does not contain a physical multiline key value with an actual line-feed inside the quoted value. `\n` observations are two-character escape sequences in a single physical source line. `QUOTE-006` is therefore classified as an escaped-literal ambiguity, not a physical multiline fixture.

### Unverified

- Acceptance of unescaped internal double quotes.
- Backslash semantics for sequences other than `\"` and `\n`.
- Whether the parser expands `\n`, strips it, or forwards it to UI text rendering.

## 4. Bracket scopes, variables and function calls

### Observed

Simple concept scopes:

```text
[ruler|e]
[casus_belli|e]
[COUNTRY.GetName]
```

Evidence:

- `source/actions_l_english.yml:35`
- `source/casus_belli_l_english.yml:157`
- `source/effects_l_english.yml:32`

Nested scope chains:

```text
[ROOT.GetCountry.GetGovernment.GetEstateName('peasants_estate')]
[SCOPE.sCharacter('recipient').GetName]
[TARGET_COUNTRY.GetCulture.GetName]
```

Evidence:

- `source/events/government/societal_values_l_english.yml:896`
- `source/character_interactions_l_english.yml:43`
- `source/diplomacy_l_english.yml:215`

Function calls with a single quoted argument:

```text
[ShowSituationName('war_of_religions')]
[GetCountry('MNG').GetName]
[SCOPE.sCharacter('recipient').GetName]
```

Evidence:

- `source/_achievements_l_english.yml:141`
- `source/_achievements_l_english.yml:157`
- `source/character_interactions_l_english.yml:43`

Function calls with multiple arguments and nested values:

```text
[GetDefine('NDiplomacy', 'TRUST_CHANGE_BREAK_TRUCE_IN_RANGE')|R]
[ShowModifierTypeNameWithBreakdown('reject_subjugation_reasons', TARGET_COUNTRY.GetCountry)]
[ROOT.GetCharacter.Custom2('relation_to_me', SCOPE.etC('recipient'))]
[ShowTriggerConditions('flavor_swi_999_trigger', PlayerScope.Self)]
[(int32)12]
```

Evidence:

- `source/declare_war_l_english.yml:34`
- `source/diplomacy_l_english.yml:928`
- `source/_debug_l_english.yml:27`
- `source/laws_and_policies_l_english.yml:2189`
- `source/parliament_l_english.yml:92`

Some functions use a parenthesized value as a single argument, for example `(bool)yes`, `(int32)12`, `(CFixedPoint)-1.0`.

Evidence:

- `source/trade_orders_l_english.yml:306`
- `source/parliament_l_english.yml:92`
- `source/interfaces_l_english.yml:294`

Bracketed values may include modifiers after `|`, for example `[EconomyView.GetAllExpense|2+=]`.

Evidence:

- `source/interfaces_l_english.yml:1251`

### Parsing implications

- Bracket contents must not be split on every dot or comma.
- Single quotes are arguments inside a bracketed expression, not outer string delimiters.
- Nested function calls and scope chains require a bracket-depth-aware parser.
- Exact token identity includes case, punctuation, argument order and modifiers.

### Unverified

- Complete function grammar and permitted argument types.
- Whether every syntactically plausible bracket expression is runtime-valid.
- Whether some nested expressions contain parser-specific operators absent from this source.

## 5. Dollar placeholders

### Observed

48,025 `ACTIVE_VALUE` dollar-placeholder occurrences appear across 381 files.
Raw text contains dollar placeholder-shaped text in 382 files; the additional
comment-only file is identified in Section 12.2.

Plain placeholders:

```text
$NAME$
$ACTOR$
$BREAKDOWN$
```

Placeholder modifiers:

```text
$AMOUNT|Y$
$VAL|<+=2$
$VALUE|0=+/%$
$VAL|+-2=$
$SCORE|2+=$
$AMOUNT|2Y$
```

Evidence:

- `source/effects_l_english.yml:46`
- `source/economy_l_english.yml:109`
- `source/opinions_l_english.yml:48`
- `source/effects_l_english.yml:1120`
- `source/effects_l_english.yml:2135`

Adjacent placeholders and placeholders followed by icons occur:

```text
$VAL|0Y$$ICON$
$BULLET$$PERC|2%$
$NAME$ $CONTROLLER$
```

Evidence:

- `source/government_l_english.yml:514`
- `source/interfaces_l_english.yml:93`
- `source/map_markers_l_english.yml:18`

A placeholder can be embedded in formatting and tooltip parameters:

```text
#TOOLTIP:$BREAKDOWN_TAG$ $VAL|2+=L$[gold_i]#!
```

Evidence:

- `source/economy_l_english.yml:113`

### Parsing implications

- Preserve the complete identifier and modifier text exactly.
- Do not split only on `|` without preserving the closing `$`.
- Adjacent `$...$$...$` sequences must remain separate tokens.

### Unverified

- Runtime semantics of every modifier combination.
- Whether modifiers may contain every observed character in arbitrary combinations.

## 6. Control directives and formatting tags

### 6.1 Control directive: `#indent_newline`

### Observed

`#indent_newline:2` is used as a directive inside a localization value, not as an ordinary paired `#...#!` formatting tag:

```text
ACHIEVEMENTS_EXPLANATION: "#indent_newline:2 Achievements are only unlockable if:\n$EFFECT_LIST_BULLET$No achievement-blocking game rules are enabled\n$EFFECT_LIST_BULLET$You play Single Player"
```

Evidence:

- `source/_achievements_l_english.yml:27`
- `source/_achievements_l_english.yml:27`, key `ACHIEVEMENTS_EXPLANATION`

Other source values use `#indent_newline:0`, `#indent_newline:1` and `#indent_newline:3`:

- `source/_achievements_l_english.yml:9`
- `source/government_l_english.yml:1410`
- `source/interfaces_l_english.yml:140`

### Exact preservation requirement

- Preserve `#indent_newline:` and its numeric parameter exactly.
- Preserve its position and relationship to the following localization text.
- Do not infer that `#indent_newline:2` has paired `#!` closing syntax.
- Do not infer runtime indentation width or parser behavior beyond source observation.

### Unverified

- Complete directive registry and parameter grammar.
- Runtime rendering semantics of indentation values.

### 6.2 Formatting tags

### Observed

The source uses 8,388 closing `#!` markers across 273 files.

Simple and named tags:

```text
#G 5#!
#Y Regional Culture#!
#italic Saṃgha#!
#T [great_power_points|E]#!
#L one or more blockers#!
```

Evidence:

- `source/actions_l_english.yml:9`
- `source/actions_l_english.yml:935`
- `source/estate_l_english.yml:414`
- `source/diplomacy_l_english.yml:102`
- `source/government_l_english.yml:456`

Parameterized tags:

```text
#TOOLTIP:$BREAKDOWN_TAG$ $VAL|2+=L$[gold_i]#!
#TOOLTIP:SPYNETWORK_FOG,[GetDefine(...)],X $VALUE$#!
```

Evidence:

- `source/interfaces_l_english.yml:140`
- `source/economy_l_english.yml:113`
- `source/diplomacy_l_english.yml:3287`

Nested tags occur:

```text
#TOOLTIP:$BREAKDOWN_TAG$ #L $VAL|+=0$#! #!
#V $NAME$: #TOOLTIP:$BREAKDOWN_TAG$ #L Subject Opinion Modifiers#!#!
#G #italic Low Risk[SelectLocalization(...)]#!#!
```

Evidence:

- `source/diplomacy_l_english.yml:93`
- `source/opinions_l_english.yml:96`
- `source/economy_l_english.yml:479`

### Parsing implications

- `#!` is an observed closing marker.
- A tag may be named, parameterized or nested.
- Visible text inside a tag may be translated without changing the tag identifier.

### Unverified

- Complete allowed tag registry and nesting semantics.
- Runtime rendering of malformed or unbalanced tags.

## 7. Icons

### Observed

4,030 icon occurrences appear across 59 files. The normal form is `@identifier!`.

```text
$GOLD|0$@gold!
@trigger_no!
[TRADE.GetGoods.GetIcon]
[$ICON$_i]
```

Evidence:

- `source/actions_l_english.yml:92`
- `source/actions_l_english.yml:146`
- `source/economy_l_english.yml:115`
- `source/economy_l_english.yml:156`

### Parsing implications

- Preserve the identifier and both `@` and `!` exactly.
- Icon variables may combine with a placeholder inside bracketed icon syntax such as `[$ICON$_i]`.

### Unverified

- Whether additional icon delimiters or dynamic icon forms exist in loaded scripts outside localization.

## 8. Encoding and file-level structure

### Observed

- All 584 source files have UTF-8 BOM.
- No CRLF-only files were found; source files use LF.
- No physical multiline key value was found.
- No source key names were duplicated.

### Parsing implications

- UTF-8 BOM handling is required for each source file.
- The parser should support LF and should not normalize evidence before hashing.
- Duplicate-key checks need to account for comments and header declarations, not merely raw colon matches.

### Unverified

- Translations may use a different encoding or line-ending convention.
- The actual EU5 loader behavior for BOM, CRLF and BOM removal.

## 9. Source coverage summary

| Construct | Repeated source evidence | Unverified parser behavior |
|---|---:|---|
| Localization key | 253,404 entries | numeric key marker and duplicate-key runtime handling |
| BOM | 584 files | loader normalization behavior |
| `\n` | 11,452 occurrences / 354 files | exact UI expansion behavior |
| Escaped quote `\"` | 542 occurrences / 18 files | parser acceptance of malformed quote boundaries |
| Bracketed scopes/functions | 123,742 `ACTIVE_VALUE` matched pairs / 473 files; 475 `RAW_TEXT` files contain bracket characters | complete function grammar |
| Dollar placeholders | 48,025 `ACTIVE_VALUE` occurrences / 381 files; 382 `RAW_TEXT` files | complete modifier semantics |
| Formatting closing markers `#!` | 8,388 occurrences / 273 files | complete tag registry and nesting |
| `#indent_newline:<N>` directives | Repeated in `_achievements`, `government` and `interfaces` source | complete directive registry and runtime indentation semantics |
| Icons | 4,030 occurrences / 59 files | dynamic icon edge cases |

The occurrence totals for dollar placeholders and bracket pairs below are
`ACTIVE_VALUE` counts: the scanner extracts quoted values from non-comment key
declarations. File coverage is reported separately for both scopes. `RAW_TEXT`
includes comments and all other file text, so raw file presence is not evidence
that an active localization value contains the construct.

## 10. Recommended grammar evidence use

- Preserve v0.1 fixtures unchanged.
- Add real-source positive cases for key, BOM, escapes, literal newline, nested scopes, modifier tokens, nested tags and icons.
- Add negative fixtures only for clear local invariants such as missing quotes, missing closing markers or changed exact tokens.
- Use `REVIEW_REQUIRED` for numeric key markers, cross-line values, parser-specific duplicate behavior and any nesting rule not independently parsed.


## 11. Source snapshot provenance and reproducibility boundary

The source inventory used for this evidence report is now pinned by
`EU5_V1.4.10_SOURCE_MANIFEST.json`.

- Repository: `NguyenTuong1605/EU5VH-revision`
- Source commit: `f00d85d3c54c3f138d0034020319c7b53dc58815`
- Git tree: `e773aec22190b5e53a95ce136fb4d01e1f630e1b`
- Inventory rule: every tracked `.yml` blob under `source/` in that commit
- Inventory: 584 files; 22,075,727 bytes
- Each manifest row records its repository-relative path, Git blob SHA-1, and byte size.

The manifest pins which source files were surveyed and allows a reviewer to
verify each exact Git blob. A Git blob SHA-1 is Git object identity, not a
standalone SHA-256 digest.

The manifest now records the exact source inventory, and
`tests/scan_grammar_evidence_v0_1.py` verifies the manifest before scanning:
path set, 584-file count, committed tree SHA-1, per-file byte size, per-file Git
blob SHA-1, and the worktree copy. Aggregate lexical counts are reproducible
through the scanner, but they remain lexical source-survey results and do not
claim parser/runtime conformance.

## 12. Reproducible source scanner

The lexical survey can now be reproduced from the pinned source snapshot with the
repository-local standard-library scanner:

```sh
python3 tests/scan_grammar_evidence_v0_1.py > grammar_scan.json
```

The scanner recursively discovers `source/**/*.yml`, requires a UTF-8 BOM, parses
one physical quoted value per declaration, and emits deterministic JSON containing
file count, byte totals, entry count, duplicate-key count, BOM/line-ending counts,
literal `\\n`, escaped quotes, dollar placeholders, balanced bracket expressions,
formatting closing markers, `#indent_newline:<N>` directives, and icons.

Before scanning, the scanner reads `EU5_V1.4.10_SOURCE_MANIFEST.json`, verifies the
declared source commit/tree and exact 584-file path/blob/size set, and requires
`--source-root` (when supplied) to resolve to the manifest's `source_root`. Any
source-root mismatch or integrity failure is returned as a non-zero error with no
success JSON.

The scanner deliberately does **not** claim parser or runtime conformance. Its
bracket metric is a lexical balanced-bracket count and does not interpret the full
EU5 function grammar. The report's historical aggregate figures should be compared
against scanner output before being treated as reproducibly reproduced; any
difference must be investigated rather than silently normalized.

### 12.1 Corrected metric reconciliation

All following values are deterministic results from one verified scan of manifest
commit `f00d85d3c54c3f138d0034020319c7b53dc58815`, tree
`e773aec22190b5e53a95ce136fb4d01e1f630e1b`, 584 `.yml` files.

| Metric | Historical — unverified | Reproduced scanner | Resolution |
|---|---:|---:|---|
| Localization entries | 253,404 | 253,404 | Reproduced |
| Dollar-placeholder occurrences | 48,027 | 48,025 | `HISTORICAL — UNVERIFIED`; historical source-line attribution is unavailable |
| Formatting closing markers `#!` | 8,389 | 8,388 | `HISTORICAL — UNVERIFIED`; historical source-line attribution is unavailable |
| Literal `\n` escapes | 11,454 | 11,452 | `HISTORICAL — UNVERIFIED`; historical source-line attribution is unavailable |
| Escaped quotes `\"` | 542 | 542 | Reproduced |
| Icons | 4,030 | 4,030 | Reproduced |
| Bracket expressions | 123,958 | 123,742 | `HISTORICAL — UNVERIFIED`; historical definition/provenance is not recoverable and is not conflated with the scanner's pair count |

The scanner separately reports `matched_bracket_pairs`, `fully_balanced_expressions`,
`unmatched_open_brackets`, `unmatched_close_brackets`, and
`unfinished_expressions`. `[outer [inner]` is not fully balanced. It is not
correct to name a matched-closing-bracket count a “balanced expression” count.

### 12.2 Scope-specific measurements and unmatched bracket observation

The following counts were independently reproduced from the manifest-pinned
source. `RAW_TEXT` scans all file text, including comments; dollar occurrences
use the scanner's dollar-token regex, and bracket pairs use its line-wise
bracket counter. `ACTIVE_VALUE` scans only extracted quoted values from active
key declarations, as emitted by the committed scanner.

| Construct | Scope | Occurrences | Files with construct |
|---|---|---:|---:|
| Dollar placeholders | `RAW_TEXT` | 48,128 | 382 |
| Dollar placeholders | `ACTIVE_VALUE` | 48,025 | 381 |
| Matched bracket pairs | `RAW_TEXT` | 124,184 | 475 |
| Matched bracket pairs | `ACTIVE_VALUE` | 123,742 | 473 |

The extra raw-text dollar file is
`source/customizable_localization_l_english.yml`; its placeholder examples at
lines 112–123 are comments. The two extra raw-text bracket files are
`source/character_names_dynamic_l_english.yml` (comment examples at lines 4–14)
and `source/localization_commands_l_english.yml` (comment examples at lines 7
and 60). These files contain the characters in comments but no corresponding
active-value occurrence under the scanner's extraction rules.

The active-value scan records two unmatched closing `]` characters on line 324
of `source/general_tooltips_l_english.yml`, key
`COUNTRY_TOOLTIP_RULER_AND_HEIR`. This is a lexical imbalance finding only.
Neither the source YAML nor the scanner is changed to suppress it, and no claim
is made about whether the EU5 parser accepts or rejects that line.

### 12.3 Independent reproduction artifact

The complete JSON output from the independent scan is preserved at
[`evidence/eu5_localization_source_scan_f00d85d.json`](./evidence/eu5_localization_source_scan_f00d85d.json).

- Size: 346,300 bytes
- SHA-256: `49edda64870a83b2616decb853b2eadd9eb21d66cbc421913f012d073ff09e82`
- Source commit/tree: `f00d85d3c54c3f138d0034020319c7b53dc58815` /
  `e773aec22190b5e53a95ce136fb4d01e1f630e1b`
- Scanner-changing commit: `fab5e6410c3115bdf7cc13a9317cdf96ad65f85e`
- Scanner blob: `e210a6e3e4017759342e151feacbb4cafa5542be`
- Environment: Python 3.14.2; Git 2.56.0; Linux 6.8.0-1073-azure x86_64
- Reproduction command:

```sh
python3 tests/scan_grammar_evidence_v0_1.py > documentation/technical-integrity/evidence/eu5_localization_source_scan_f00d85d.json
```

The scanner verified the manifest source commit/tree and all 584 paths, byte
sizes, and blob identities before producing this JSON. JSON output is lexical
source evidence only; it does not establish parser or game-runtime conformance.
