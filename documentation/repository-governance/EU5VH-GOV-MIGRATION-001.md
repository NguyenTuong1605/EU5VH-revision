# EU5VH-GOV-001 — Controlled Migration Record

- Record ID: EU5VH-GOV-MIGRATION-001
- Version: 0.1
- Status: DRAFT — Pending Review
- Source artifact: EU5VH-GOV-001 — Repository Governance v0.1
- Source path: documentation/governance/REPOSITORY_GOVERNANCE.md
- Source revision: 6a69b2bb7fec1c98dbdd0109d9dba508afec30ad
- Deletion commit on main: 654cbb779dfc84bcc2c5f155787244e84aa0b5cc
- Successor proposal: EU5VH-ROP-001 v0.1
- Commission: EU5VH-COMMISSION-GOV-002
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

## 3. Provision-by-provision disposition

| Former GOV-001 provision | Disposition | Destination / rationale |
|---|---|---|
| §1 Purpose and governing principles | SPLIT / RETAIN | Repository principles move to ROP-001 §§1–2. Organizational authority is governed by ORG-001/004. |
| §2.1 Project Owner | REFERENCE | Decision authority is governed by ORG-001, ORG-002 and ORG-004; not duplicated. |
| §2.2 ChatGPT role | REFERENCE / PARTIAL RETAIN | Organizational responsibility is governed by ORG-002. Repository execution constraints move to ROP-001 §8. |
| §2.3 Copilot role | REFERENCE / PARTIAL RETAIN | Role assignment is governed by ORG-002. Repository-scoped execution safeguards move to ROP-001 §8. |
| §2.4 Separation of duties | REFERENCE | Governed by ORG-002 and ORG-004; repository implications remain in ROP-001 §§6/8. |
| §3 Artifact lifecycle and status vocabulary | REFERENCE | Status semantics are governed by ORG-004; ROP-001 does not redefine lifecycle states. |
| §4 Repository and branch strategy | RETAIN / REVISE | Repository-specific branch and dependency rules move to ROP-001 §§3–4. Technical enforcement is not claimed. |
| §5 Commit convention | RETAIN / REVISE | Commit message and history practices move to ROP-001 §5. |
| §6 Pull request policy | RETAIN / REVISE | PR content and review preparation move to ROP-001 §6. Approval/merge authority refers to ORG-004. |
| §7.1 Localization source files | SPLIT / REFERENCE | Repository change-control gate remains in ROP-001 §7.1; token/syntax requirements remain in the technical-integrity specification. |
| §7.2 Glossary and terminology | REFERENCE / PARTIAL RETAIN | Terminology semantics and approval are governed by the applicable glossary policy; repository traceability remains in ROP-001 §7.3. |
| §7.3 Technical specifications, corpus, architecture | RETAIN / REVISE | Repository change-control and provenance rules move to ROP-001 §7.4. Technical requirements remain in governing specifications. |
| §7.4 Reports and generated artifacts | RETAIN / REVISE | Report provenance and reproducibility guidance moves to ROP-001 §7.5. |
| §8 Agent coordination and task commissioning | SPLIT / REFERENCE | Roles and Commission authority refer to ORG-002/004. Repository task records and scope controls move to ROP-001 §8. |
| §9 Traceability and evidence | RETAIN / REVISE | Repository artifact/branch/commit/PR/evidence chain moves to ROP-001 §9. Acceptance authority refers to ORG-004. |
| §10 Security, access, operational safety | RETAIN / REVISE | Repository-specific safeguards move to ROP-001 §10. |
| §11 Definition of Done | SPLIT / REVISE | Repository review-readiness checklist moves to ROP-001 §11. Organizational acceptance/release remain governed by ORG-003/004/005. |
| §12.1 Branch protection / rulesets | DEFER | ROP-001 §12 records that no branch-protection change is authorized or implied. |
| §12.2 Mandatory review count | DEFER | ROP-001 §12 imposes no universal reviewer count. ORG-005 review requirements remain applicable. |
| §12.3 Release tags and versioning | DEFER | Future decision; no convention introduced. |
| §12.4 PR and issue templates | DEFER | Future decision; no templates created. |
| §12.5 Security review threshold | DEFER | Future decision; no threshold or workflow introduced. |
| §13 Change history | PRESERVE AS HISTORICAL | Original version and approval remain in Git history; this record links the successor proposal without rewriting history. |

## 4. Migration boundary

This migration does not reproduce former role definitions, organizational lifecycle, decision rights, or release authority. Those subjects are already defined by ORG-001–ORG-005 v0.2. The successor proposal provides repository-level procedures and references those organizational controls.

The former GOV-001 text remains historical evidence of the v0.1 approval. EU5VH-ROP-001 v0.1 remains a proposal until separately approved.

## 5. Verification

- Source file fetched from commit 6a69b2bb7fec1c98dbdd0109d9dba508afec30ad.
- Deletion verified in commit 654cbb779dfc84bcc2c5f155787244e84aa0b5cc.
- No restoration of the former path is included.
- Successor proposal and mapping are documentation-only artifacts.

## 6. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2027-01-01 | DRAFT — Pending Review | Initial provision-level migration record under EU5VH-COMMISSION-GOV-002. |
