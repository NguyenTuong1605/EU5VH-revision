# EU5VH-GOV-MIGRATION-001 — Controlled Migration Record

- Record ID: EU5VH-GOV-MIGRATION-001
- Version: 0.2
- Status: DRAFT — Pending Review
- Source artifact: EU5VH-GOV-001 — Repository Governance v0.1
- Source path: documentation/governance/REPOSITORY_GOVERNANCE.md
- Source revision: 6a69b2bb7fec1c98dbdd0109d9dba508afec30ad
- Deletion commit on main: 654cbb779dfc84bcc2c5f155787244e84aa0b5cc
- Successor proposal: EU5VH-ROP-001 v0.2
- Commission: EU5VH-COMMISSION-GOV-002
- Review Correction Commission: EU5VH-COMMISSION-GOV-003
- Decision: EU5VH-DEC-GOV-002

## 1. Purpose

This record documents the controlled disposition of the former EU5VH-GOV-001 v0.1. The source document is preserved in Git history and is not restored at its former path. This record does not approve the successor policy.

## 2. Migration principles

- Preserve historical provenance and original approved text.
- Separate organizational governance from repository-specific operating rules.
- Use ORG-001–ORG-005 v0.2 as the organizational authority baseline.
- Carry forward repository-specific rules only where applicable and non-conflicting.
- Mark the successor policy DRAFT until Project Owner review and approval.
- Keep deferred decisions deferred; do not convert them into technical controls.
- Preserve the provenance and stated scope of prior Project Owner decisions; do not recast a previously decided matter as though no decision had existed.
- Explicitly identify source provisions whose detailed requirements are deferred rather than implying they were fully migrated.

## 3. Provision-by-provision disposition

| Former GOV-001 provision | Disposition | Destination / rationale |
|---|---|---|
| §1 Purpose and governing principles | SPLIT / RETAIN | Repository principles move to ROP-001 §§1–2. Organizational authority is governed by ORG-001/004. |
| §2.1 Project Owner | REFERENCE | Decision authority is governed by ORG-001, ORG-002 and ORG-004; not duplicated. |
| §2.2 ChatGPT role | REFERENCE / PARTIAL RETAIN | Organizational responsibility is governed by ORG-002. Repository execution constraints move to ROP-001 §8. |
| §2.3 Copilot role | REFERENCE / PARTIAL RETAIN | Role assignment is governed by ORG-002. Repository-scoped execution safeguards move to ROP-001 §8. |
| §2.4 Separation of duties | REFERENCE / PARTIAL RETAIN | Organizational separation of duties and review independence are governed by ORG-002 and ORG-004. Organizational separation of duties and review independence are governed by ORG-002 and ORG-004. Repository-specific controls on agent merge authority and role-scoped execution are retained in ROP-001 §§6/8. |
| §3 Artifact lifecycle and status vocabulary | REFERENCE | Status semantics are governed by ORG-004; ROP-001 does not redefine lifecycle states. |
| §4 Repository and branch strategy | RETAIN / REVISE | Repository-specific branch and dependency rules move to ROP-001 §§3–4. Technical enforcement is not claimed. |
| §5 Commit convention | RETAIN / REVISE | Commit message and history practices move to ROP-001 §5. |
| §6 Pull request policy | RETAIN / REVISE | PR content and review preparation move to ROP-001 §6. Approval/merge authority refers to ORG-004. |
| §7.1 Localization source files | SPLIT / REFERENCE | Repository change-control gate remains in ROP-001 §7.1; token/syntax requirements remain in the technical-integrity specification. |
| §7.2 Glossary and terminology | REFERENCE / DEFER | The former concept-definition, domain, usage-rule, alternative/forbidden-form, evidence, and status fields are not reproduced in ROP-001. Their binding successor is deferred to an approved glossary/terminology governance specification. Until then, this migration does not claim that those detailed controls have been migrated or that Draft terminology is binding. Repository-level reference and change-control remain in ROP-001 §7.3. |
| §7.3 Technical specifications, corpus, architecture | RETAIN / REVISE | Repository change-control and provenance rules move to ROP-001 §7.4. Technical requirements remain in governing specifications. |
| §7.4 Reports and generated artifacts | RETAIN / REVISE | Report provenance and reproducibility guidance moves to ROP-001 §7.5. |
| §8 Agent coordination and task commissioning | SPLIT / REFERENCE / HISTORICAL ASSIGNMENT | Roles and Commission authority refer to ORG-002/004. Repository task records and scope controls move to ROP-001 §8. The dated allocation of work among Copilot, ChatGPT, and Project Owner is treated as a historical, commission-dependent assignment, not a standing role mandate; current assignments must be established by the active Commission. |
| §9 Traceability and evidence | RETAIN / REVISE | Repository artifact/branch/commit/PR/evidence chain moves to ROP-001 §9. Acceptance authority refers to ORG-004. |
| §10 Security, access, operational safety | RETAIN / REVISE | Repository-specific safeguards move to ROP-001 §10. |
| §11 Definition of Done | SPLIT / REVISE | Repository review-readiness checklist moves to ROP-001 §11. Organizational acceptance/release remain governed by ORG-003/004/005. |
| §12.1 Branch protection / rulesets | HISTORICAL DECISION / REVISIT DEFERRED | The former GOV-001 records the Project Owner's 2026-12-31 decision not to require branch protection at that stage. ROP-001 §12 does not authorize configuration changes. The historical decision remains provenance; any reconsideration requires a new Project Owner decision. |
| §12.2 Mandatory review count | HISTORICAL DECISION / REVISIT DEFERRED | The former GOV-001 records the Project Owner's 2026-12-31 decision not to require a universal minimum of one human reviewer for every PR at that stage. This did not waive risk-based review or explicit Project Owner acceptance for consequential work. Any reconsideration requires a new Project Owner decision. |
| §12.3 Release tags and versioning | DEFER | Future decision; no convention introduced. |
| §12.4 PR and issue templates | DEFER | Future decision; no templates created. |
| §12.5 Security review threshold | DEFER | Future decision; no threshold or workflow introduced. |
| §13 Change history | PRESERVE AS HISTORICAL | Original version and approval remain in Git history; this record links the successor proposal without rewriting history. |

## 4. Migration boundary

This migration does not reproduce former role definitions, organizational lifecycle, decision rights, or release authority. Those subjects are already defined by ORG-001–ORG-005 v0.2. The successor proposal provides repository-level procedures and references those organizational controls.

The former GOV-001 text remains historical evidence of the v0.1 approval. EU5VH-ROP-001 v0.2 remains a proposal until separately approved.

## 5. Verification

- Source file fetched from commit 6a69b2bb7fec1c98dbdd0109d9dba508afec30ad.
- Deletion verified in commit 654cbb779dfc84bcc2c5f155787244e84aa0b5cc.
- No restoration of the former path is included.
- Successor proposal and mapping are documentation-only artifacts.
- The provision mapping was checked against the preserved GOV-001 v0.1 source text at the source revision recorded above.
- The former §12.1 and §12.2 decisions are represented as historical decisions with future reconsideration deferred; no GitHub settings were changed.
- Detailed glossary-field governance from former §7.2 is explicitly deferred pending an approved terminology-governance specification.

## 6. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2027-01-01 | DRAFT — Superseded Draft | Initial provision-level migration record under EU5VH-COMMISSION-GOV-002. |
| 0.2 | 2027-01-01 | DRAFT — Pending Review | Project Owner Review Correction Pass: clarified historical decisions, separation-of-duties mapping, commission-dependent role allocation, and deferred glossary controls under EU5VH-COMMISSION-GOV-003. |
