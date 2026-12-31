# Project Owner Term Decision Register

## Decision: Nation / historical_homeland → “Đất nước”

- **Decision ID:** EU5VH-TERM-DEC-001
- **Decision date:** 2026-12-31
- **Authority:** Project Owner
- **Status:** Approved
- **Lexeme:** `Nation`
- **Sense ID:** `historical_homeland`
- **Approved Vietnamese term:** **Đất nước**

### Approved meaning and usage scope

Use **“Đất nước”** when `Nation` denotes a political community understood through its shared history, territory, and homeland. The term is appropriate for historical or political prose in which the referent is the country/community as a historical-territorial whole, rather than the formal game entity in a diplomatic or administrative mechanic.

### Explicit boundaries

1. This approval is attached to the `Nation / historical_homeland` sense only. It is not a global lexical replacement rule for every occurrence of `Nation`.
2. `Country` remains **“Quốc gia”** for the game’s political entity participating in diplomacy and government.
3. Where `Nation` functions as a game-mechanic political entity (for example, an entity that can declare war or enter a diplomatic relation), **“Quốc gia”** remains a context-dependent candidate; this decision does not approve that sense.
4. Where `Nation` denotes an ethnic or cultural people, **“Dân tộc”** remains a Draft candidate and is not approved by this decision.
5. Do not infer a binding from the English word alone. The sentence, key, scope, and game context must support the approved sense.

### Evidence and implementation limits

- The decision follows the Project Owner's acceptance of the proposed historical/political/territorial sense after the Cluster 2 discussion.
- Pass 2 currently records eight initial Nation annotations under the broad `polity_prose` sense, all with contextual evidence and medium confidence. Those annotations have **not** been individually reassigned to this approved sense.
- No occurrence-level TermBinding, source-key whitelist, or claim that all Nation occurrences mean “Đất nước” is created here.
- The current localization source does not provide a standalone Nation mechanics description in the inspected game-concept file; the decision therefore governs Vietnamese usage for the narrowly described prose sense, not a claim that Nation is a separate game-mechanic entity.

### Change control

Any extension of this approval to a new sense, mechanic context, source revision, or broader set of localization keys requires a separate evidence-backed decision. The approval must not be inherited by other senses of `Nation` or by the lexeme as a whole.
