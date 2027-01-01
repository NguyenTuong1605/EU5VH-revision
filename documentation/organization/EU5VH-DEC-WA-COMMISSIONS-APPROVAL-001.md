# EU5VH-DEC-WA-COMMISSIONS-APPROVAL-001 — Project Owner Decision

- **Decision ID:** EU5VH-DEC-WA-COMMISSIONS-APPROVAL-001
- **Version:** 0.1
- **Status:** APPROVED
- **Decision date:** 2027-01-01
- **Decision authority:** Project Owner
- **Repository baseline:** `f63d01396509b0e0a678cbb28c4c616cefa80549`
- **Related PR:** #20 — merged
- **Related Workstream:** A — Technical Readiness

## 1. Decision

The Project Owner approves and commissions all three Workstream A follow-on Commissions:

1. **EU5VH-COMMISSION-WA-A1-001 v0.1** — TEC-02 File-level Inventory Execution.
2. **EU5VH-COMMISSION-WA-A2-001 v0.1** — TEC-02 Key-level Inventory and Drift Tooling.
3. **EU5VH-COMMISSION-WA-A3-001 v0.1** — TEC-04 CI, Parser/Runtime and UI Verification.

The approved Commission documents, including their scope, deliverables, acceptance criteria, exclusions and authorization controls, govern execution.

## 2. Execution gates

### A1 — File-level inventory

A1 is commissioned, but inventory execution is **BLOCKED / NOT YET AUTHORIZED** until the Project Owner explicitly approves or confirms in the execution record all required inputs:

- `OLD_SOURCE_REF`, `NEW_SOURCE_REF` and `TARGET_REF` as immutable full commit SHAs;
- source/target repository URLs and roots;
- path-mapping rule;
- execution mode;
- dedicated output directory and evidence-retention location.

The corresponding commit and tree identities must be resolved and recorded. No inventory command, fetch for A1, report generation or snapshot comparison may begin before these gates are satisfied.

### A2 — Key-level tooling

A2 design, implementation and isolated testing are **AUTHORIZED** within the approved Commission scope. Work must use a dedicated branch and scoped PR; no direct changes to `main`. Localization content, source baselines, production data, runtime/game integration and all listed exclusions remain outside authorization.

### A3 — Verification

A3 bounded feasibility assessment and verification work are **AUTHORIZED** within the approved Commission scope. Before any test command or parser/runtime/UI test, the executor must record the verification plan required by A3, identifying exact target SHA, commands, test layers, environment and expected evidence. Tests outside that plan are not authorized. Unavailable game assets, installation, credentials, permissions or hardware must be reported as blockers, not simulated.

## 3. Common limitations

These approvals do not:

- establish TEC-02 or TEC-04 as PASS;
- constitute final Workstream A acceptance or ORA readiness;
- accept any residual risk;
- authorize localization `.yml` edits, translation production, glossary approval/import or source-manifest/baseline changes;
- authorize release, publication or distribution;
- authorize changes outside the three Commission scopes.

Historical evidence must remain unchanged and tied to its original commit SHA. The Project Owner retains final criterion disposition and Workstream A acceptance authority.

## 4. Implementation record

The Commission status fields and Workstream A Execution Summary are synchronized to this decision through a dedicated documentation branch and pull request. The decision does not itself represent completed execution or successful verification.

---

**End of Decision Record**
