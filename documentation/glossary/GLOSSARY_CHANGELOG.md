# Glossary Changelog

All entries are chronological. Do not rewrite history to conceal earlier terminology decisions.

## 2026-12-31 — Draft 0.3

- Established the Concept / Term / Translation information model.
- Added an initial 26-term register as provisional translations.
- Added the initial glossary schema and controlled lifecycle statuses.
- Added a review queue for context-sensitive terminology.
- Added baseline translation policies.
- Recorded that no term is Approved.
- No game localization files were modified.
- Source-key evidence remains to be collected against EU5 localization 1.4.10.


## 2026-12-31 — Source evidence pass 1

- Inspected `source/game_concepts_l_english.yml` and domain files for estates, pops, government, diplomacy, and economy.
- Added evidence keys for Country, Ruler, Monarch, Province, Location, Area, Region, Pop, Population, Estate, Stability, Prestige, Legitimacy, Subject, Integration, Annexation, Personal Union, and Levy.
- Verified the hierarchy: Province groups Locations; Area groups Provinces; Region groups Areas; Location is the smallest land unit.
- Verified that Pop is a group sharing pop type, religion, and culture, while Population is the total amount of Pops in a Location.
- Identified a material distinction: the Peasants Estate is displayed as “Commoners”, while “Peasants” is a Pop Type. Commoners is now Pending Review; Peasants remains a separate Pop Type proposal.
- Reclassified State, Vassal, Tributary, and Standing Army for further review. No entries were promoted to Approved.
- No game localization files were modified.

- Corrected the register layout and aligned Personal Union to Pending Review because its concept label was found but its detailed mechanics were not validated.

## 2026-12-31 — Project Owner decision: Nation / historical_homeland

- Approved the Vietnamese rendering **“Đất nước”** for the `Nation` sense referring to a political community understood through shared history, territory, and homeland.
- Scope is sense-specific and context-conditioned; this is not a global approval of the English lexeme `Nation`.
- `Country` remains **“Quốc gia”** for the political/diplomatic game entity. `Nation` in game-mechanic contexts may still require “Quốc gia”; ethnic/cultural community remains a separate Draft candidate “Dân tộc”.
- Recorded the approved `historical_homeland` sense in the separate Project Owner decision register and glossary entry. The Pass 2 `senses.tsv` and `annotations.tsv` remain unchanged so the evidence dataset and its published statistics stay internally consistent.
- The existing eight Nation annotations remain broad `polity_prose` judgments; none has been individually reclassified or bound to `historical_homeland`. No occurrence-level TermBinding is claimed.
- No `.yml`, source data, schema, PR #5, PR #3, or Foundation schema was changed. PR #6 remains Draft and unmerged.
- Full decision record: `TERM_DECISION_REGISTER.md`.
