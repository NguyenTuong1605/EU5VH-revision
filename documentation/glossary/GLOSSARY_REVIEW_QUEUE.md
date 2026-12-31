# Glossary Review Queue

**Status:** Pending Review  
**Baseline:** EU5 localization 1.4.10  
**Purpose:** Record terms whose meaning or preferred Vietnamese rendering cannot yet be established safely from the initial register.

## Priority review items

| English term | Initial question | Evidence required |
|---|---|---|
| Subject | Confirmed as the umbrella category for any Country subordinate to an Overlord. Which Vietnamese rendering best preserves its broad scope? | game_concept_subject and its description; inspect all subject types and diplomacy UI. |
| Vassal / Tributary | Are these actual EU5 subject types or merely historical prose terms? Do not assume they are top-level concepts. | Search all source occurrences and inspect subject-type definitions and UI labels. |
| Commoners | The Peasants Estate is displayed as “Commoners”, while “Peasants” is a Pop Type. What Vietnamese distinction should be used? | estate_l_english.yml keys peasants_estate / peasants_estate_desc; pops_l_english.yml key peasants. |
| Monarchy | The government type is referenced as monarchy, but no standalone game_concept_monarchy entry was identified. | Government type definitions and UI labels. |
| State | Appears descriptively in the Integration explanation; no standalone State concept was identified in the inspected concept file. | Inspect all occurrences and determine whether it means polity, central authority, or state apparatus. |
| Opinion | Does this mean diplomatic opinion, personal opinion, or another score? | Keys, tooltip text, value modifiers, scope context. |
| Authority | Is this authority, sovereign power, administrative authority, or a named score? | UI labels, tooltips, mechanics and affected entities. |
| Control | Does this refer to territorial control, administrative reach, or another mechanic? | Keys, tooltip text, map/UI context. |
| Proximity | What distance or administrative-access mechanic does it represent? | Keys, calculation/tooltip context, affected actions. |
| Industry | Does this refer to an economic sector, production, or a specific game system? | Building, production and economy keys. |
| Regiment | What exact military unit level does it denote in EU5? | Unit definitions, army UI, military keys. |
| Faith | Is it an individual belief, religion, confession, or faith-group concept? | Religion data, UI keys, conversion and tolerance contexts. |
| Power | Is it political power, military strength, capacity, or another quantified resource? | Every distinct key/scope and associated UI. |
| Core | Does it denote a core territory, core status, or another mechanic? | Core-related keys, territorial mechanics, tooltips. |

## Review procedure

1. Locate all source occurrences for the exact English term and relevant variants.
2. Group occurrences by key, file, domain, and game scope.
3. Read surrounding descriptions and related keys; do not infer mechanics from the word alone.
4. Propose one canonical Vietnamese rendering per distinct sense.
5. Record permitted contextual alternatives and explicitly forbidden substitutions.
6. Keep status Pending Review until a reviewer accepts the evidence and wording.
7. Record the source version and exact source keys in the term register.

## Exit criteria

A queue item may be proposed for Approved only when:
- the meaning is supported by source context or authoritative game documentation;
- distinct senses have been separated;
- the Vietnamese rendering is consistent with the project style;
- usage and exception rules are documented;
- the reviewer decision is recorded.

No item in this queue is approved by this commit.
