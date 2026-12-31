# Source Evidence Register — Pass 1

**Status:** Draft evidence record  
**Repository baseline:** `source/` at main commit `a14427c2652454f8aa5394ec22aa91163ed1184b`  
**Localization version:** 1.4.10 (as recorded for the source baseline)  
**Scope:** Targeted inspection of the initial register, not an exhaustive concordance of all 584 source files.

## Confirmed concept definitions

| Term | Source key(s) | File | Evidence / interpretation | Status |
|---|---|---|---|---|
| Country | `game_concept_country`, `game_concept_country_desc` | `game_concepts_l_english.yml` | Political entity participating in diplomacy, with government, primary culture and religion; may control armies and navies. | Draft |
| Ruler | `game_concept_ruler`, `game_concept_ruler_desc` | same | Character who may rule a Country for life or a set term. Distinct from Monarch. | Draft |
| Monarch | `game_concept_monarch` | same | Explicit concept label “Monarch”; keep distinct from the broader Ruler concept. | Draft |
| Province | `game_concept_province`, `game_concept_province_desc` | same | Group of Locations owned by the same Country; shares/distributes food and is a levy-raising unit. | Draft |
| Location | `game_concept_location`, `game_concept_location_desc` | same | Smallest land unit, part of a Province; can be owned/controlled and contain Pops/buildings. | Draft |
| Area | `game_concept_area`, `game_concept_area_desc` | same | Group of Provinces, part of a Region. | Draft |
| Region | `game_concept_region`, `game_concept_region_desc` | same | Group of Areas, part of a Subcontinent. | Draft |
| Pop | `game_concept_pop`, `game_concept_pop_desc` | same | Group of people sharing Pop Type, Religion and Culture. “Nhóm dân cư” is a more precise proposal than bare “Dân cư”. | Draft |
| Population | `game_concept_population`, `game_concept_population_desc` | same | Total amount of Pops living in a Location. Distinct from an individual Pop/group. | Draft |
| Estate | `game_concept_estate`, `game_concept_estate_desc` | same | Special interest group with political power, satisfaction, privileges, tax, army and navy levy relationships. | Draft |
| Stability | `game_concept_stability`, `game_concept_stability_desc` | same | Measure of internal peace of a Country; positive means tranquility, negative turmoil. | Draft |
| Prestige | `game_concept_prestige`, `game_concept_prestige_desc` | same | How well regarded a Country is; affects cultural influence and diplomacy. | Draft |
| Legitimacy | `game_concept_legitimacy`, `game_concept_legitimacy_desc` | same | Measure of how accepted governance is by the population and estates. | Draft |
| Subject | `game_concept_subject`, `game_concept_subject_desc` | same | Any Country subordinate to an Overlord; broad umbrella category with subject-type-dependent rules. | Draft |
| Integration | `game_concept_integration`, `game_concept_integration_desc`, `game_concept_integration_status` | same | Administrative incorporation of a conquered Location into its owner's apparatus; separate from Annexation. | Draft |
| Annexation | `game_concept_annexation`, `game_concept_annexation_desc` | same | Overlord completely takes over a Subject; Subject ceases to exist as a Country and its owned Locations, Cores and Characters transfer. | Draft |
| Personal Union | `game_concept_personal_union` | same | Explicit concept label exists; detailed mechanic description not reviewed in this pass. | Pending Review |
| Levy | `game_concept_levy`, `game_concept_levy_desc`, `game_concept_army_levy`, `game_concept_army_levy_desc` | same | Military unit raised by a Pop when called; may be Army Levy or Navy Levy. Army Levy is a Regiment raised directly from Pops. | Draft |

## Evidence from domain localization

| English label | Source key | File | Finding |
|---|---|---|---|
| Nobility | `nobles_estate` | `estate_l_english.yml` | Display name of the Nobility Estate. |
| Clergy | `clergy_estate` | same | Display name of the Clergy Estate. |
| Burghers | `burghers_estate` | same | Display name of the Burghers Estate. |
| Commoners | `peasants_estate` | same | Actual displayed name of the Estate previously conflated with Peasants. |
| Peasants | `peasants` | `pops_l_english.yml` | Pop Type, not the displayed name of the Estate. |
| Clerics | `clergy` | same | Pop Type label; distinguish from the Estate label “Clergy”. |

## Terms requiring further evidence

| Term | Finding so far | Next evidence required |
|---|---|---|
| State | No standalone `game_concept_state` entry identified. Appears descriptively in the Integration explanation. | Exhaustive occurrence search and mechanic context. |
| Monarchy | Used as a government type in `ShowGovernmentTypeName('monarchy')`; no standalone `game_concept_monarchy` entry identified. | Government type definitions and displayed labels. |
| Vassal | Not established as a top-level concept by this pass. | Search all source occurrences; determine if historical prose or a specific subject type. |
| Tributary | Not established as a top-level concept by this pass. | Search all source occurrences and subject-type definitions. |
| Standing Army | Appears descriptively in the Manpower explanation; not established as a distinct game-concept entry. | Inspect all exact occurrences; distinguish regular regiments from levies. |
| Personal Union | Label exists, but definition/mechanics were not reviewed in this pass. | Inspect surrounding concept lines, government/succession and diplomatic mechanics. |
| Nobility / Clergy / Burghers | Estate display labels verified; Pop Type counterparts are separate labels (Nobles / Clerics / Burghers). | Maintain linked but distinct Estate and Pop Type records. |
| Commoners | Verified as displayed name for `peasants_estate`. | Select Vietnamese rendering; do not inherit “Nông dân” from Pop Type Peasants. |

## Geographic hierarchy verified

`Region → Area → Province → Location` is the source hierarchy from largest to smallest. Do not collapse these four terms into interchangeable geographic labels.

## Limitations

- This is a targeted first pass, not a complete search of every source occurrence.
- Source keys are direct localization evidence; they do not alone establish the best Vietnamese rendering.
- No term has been Approved.
- No game localization file was changed.
