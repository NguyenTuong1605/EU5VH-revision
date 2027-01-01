# EU5VH Repository Operating Policy

- Document ID: EU5VH-ROP-001
- Version: 0.2
- Status: DRAFT — Pending Review
- Owner: Project Owner
- Applies to: NguyenTuong1605/EU5VH-revision
- Parent decision: EU5VH-DEC-GOV-002
- Development Commission: EU5VH-COMMISSION-GOV-002
- Review Correction Commission: EU5VH-COMMISSION-GOV-003
- Related organizational baseline: EU5VH-ORG-001 through EU5VH-ORG-005 v0.2
- Last updated: 2027-01-01

> This is a repository-level policy proposal. It is not authoritative until explicitly approved by the Project Owner and does not authorize work beyond an active Commission.

## 1. Purpose and boundary

This policy defines how work is organized, changed, reviewed, and recorded in the EU5VH Git repository.

It governs repository-level practices: repository structure, branches, commits, pull requests, change control, repository traceability, agent coordination within GitHub, access safeguards, and repository-specific completion evidence.

Organizational authority, roles, approval, commissioning, acceptance, and organizational status semantics remain governed by ORG-001 through ORG-005. This policy references those documents and does not redefine them.

Localization data semantics and lifecycle remain governed by the applicable approved data specifications, including DATA-002 where applicable. Technical token and syntax requirements remain governed by the applicable approved technical-integrity specifications. This policy replaces neither.

## 2. Repository operating principles

1. One reviewable scope: each branch and PR represents one coherent change.
2. No implicit authorization: a branch, commit, passing check, or open PR does not grant approval or expand a Commission.
3. Evidence-linked changes: significant changes identify their requirement, decision, Commission, source baseline, and validation evidence.
4. Preserved history: do not erase or rewrite historical records to make the repository appear cleaner.
5. Least privilege: repository access and agent permissions are limited to task needs.
6. Read-only by default: inspection, audit, and validation do not modify production assets unless the Commission explicitly permits changes.
7. Explicit exclusions: out-of-scope findings are reported and separately commissioned, not silently implemented.

## 3. Repository structure and artifact placement

- Keep project documentation under the established documentation hierarchy, grouped by stable subject domains.
- Keep source game localization and Vietnamese localization in their designated repository locations; a documentation task does not authorize moving or renaming them.
- Keep scripts, tests, fixtures, corpus data, and generated reports in their designated technical/domain locations.
- Place repository governance artifacts under documentation/repository-governance/.
- Governance-controlled documents should carry stable IDs, versions, status, owner, and dependency references.
- Do not create parallel documents that redefine organizational authority or localization-data semantics governed elsewhere.
- When a document is superseded, preserve its history and record the successor relationship.

The exact directory layout may evolve through a separately reviewed change. This section does not authorize repository-wide reorganization.

## 4. Branch strategy

### 4.1 Canonical branch
- main is the canonical integration branch.
- Independent work branches start from the latest verified main.
- Work is proposed through pull requests; do not use main as a working branch.
- A change is integrated only after its PR is merged by an authorized actor.
- These are policy requirements, not a claim that GitHub branch protection technically enforces them.
- Policy compliance and technical enforcement are distinct. A rule is technically enforced only when the relevant configuration and its operation are evidenced; a written policy alone does not establish enforcement.

### 4.2 Branch naming

Use lowercase, hyphen-separated names with a scope prefix:

| Prefix | Intended use |
|---|---|
| docs/topic-vversion | Documentation and architecture |
| feat/topic | Commissioned feature implementation |
| fix/topic | Commissioned bounded defect correction |
| test/topic | Tests and test infrastructure |
| chore/topic | Repository maintenance |

A branch has one coherent purpose. Do not combine unrelated governance, terminology, validator, and localization-content work.

### 4.3 Dependencies
- A dependent branch may use another work branch as its base only when the dependency is explicit in the PR description.
- A stacked PR identifies its dependency and intended base transition.
- Do not silently retarget or rewrite another contributor's branch.
- Before opening or updating a PR, compare base and head and inspect the changed-file list.

## 5. Commit convention

Use concise, imperative commit messages with a conventional type:

- docs: add repository operating policy draft
- test: add localization token regression cases
- feat: implement commissioned validator behavior
- fix: correct token comparison edge case
- chore: organize repository documentation

Guidelines:
- Prefer one logical change per commit.
- Do not claim approval, validation, acceptance, or release unless the corresponding record exists.
- Avoid mixing generated output, localization source changes, and unrelated documentation.
- Preserve meaningful history; do not force-push shared branches without explicit authorization.
- Commit messages supplement, but do not replace, PR descriptions and traceability records.

## 6. Pull request policy

Every non-trivial repository change should be submitted through a PR containing:

1. Purpose: requirement or problem addressed.
2. Authority: decision, approval, Commission, or issue authorizing the work.
3. Scope: included work and explicit exclusions.
4. Baseline: base branch and relevant source/document versions.
5. Change inventory: files changed and rationale.
6. Validation: commands, checks, evidence, results, and checks not run.
7. Risks and limitations: assumptions, unresolved questions, compatibility concerns.
8. Acceptance criteria: observable completion conditions.

Review controls:
- A Draft PR is for early inspection and is not ready for merge.
- A PR is ready for review only when its scope, description, and available checks are sufficiently prepared for human review.
- Review considers scope compliance, traceability, technical safety, semantic/terminology impact where relevant, and appropriate validation coverage.
- Requested changes are addressed or explicitly dispositioned before acceptance.
- A passing CI check is evidence about that check only; it is not approval or acceptance.
- Merge authority remains subject to ORG-004 and an explicit Project Owner decision. No agent may merge its own work unless the Project Owner grants specific authority for that PR.
- A PR opened under a Commission that excludes merge remains unmerged.

## 7. Repository change-control classes

### 7.1 Localization assets
Localization .yml files are production assets. Any edit, bulk rewrite, key rename, move, or deletion requires an explicit Commission naming permitted files and validation requirements.

A localization change identifies the source game version and retains reproducible validation evidence. Structural checks do not replace semantic, historical, and in-game review. Token-level requirements belong to the approved technical-integrity specification.

### 7.2 Governance and organizational documents
- Organizational authority and responsibilities are defined by ORG-001–ORG-005.
- Repository practices are defined by this policy once approved.
- A material change to an approved governance document requires Project Owner approval and a versioned amendment.
- A repository task may not silently amend approved organizational policy.
- Draft documents remain visibly marked Draft or Pending until an explicit decision is recorded.

### 7.3 Localization data, glossary, and terminology
- Data structures, data lifecycle, and data-level state semantics are governed by the applicable approved data specification.
- Glossary and terminology approval rules are governed by the applicable approved terminology policy.
- Repository PRs identify affected data/specification versions and do not treat Draft terminology or proposals as binding.
- Changes to approved terminology or data specifications require relevant approval and Commission before implementation.

### 7.4 Technical specifications, tests, and corpus
- Specifications define intended behavior; fixtures and corpus records encode test expectations; implementations remain traceable to both.
- Changes to approved specifications require explicit approval and versioned change records.
- Test/corpus changes identify the construct, expected result, provenance, and reason.
- Synthetic evidence is labeled synthetic; source-derived evidence retains provenance.
- Do not weaken an expectation solely to make an implementation pass.

### 7.5 Reports and generated artifacts
Reports identify source revision, generation date, scope, tool/version where relevant, and limitations. Generated outputs should be reproducible where practical. Manual edits to generated results are labeled, with original output retained where required.

## 8. Agent coordination in the repository

Agent roles, responsibility assignment, and decision rights are governed by ORG-002. The following rules apply specifically to repository execution:

- Each repository task must reference a valid written Commission or an explicit Project Owner authorization that grants execution authority for the defined scope.
- An issue may describe, track, and constrain work, but an issue alone does not create or replace Commission authority.
- The task record identifies permitted paths, prohibited paths, base branch, dependencies, evidence, deliverables, and acceptance criteria.
- Assign one owner per deliverable and avoid concurrent edits to the same file or branch.
- Agents inspect only repository resources available through granted access and within task scope.
- An agent discovering out-of-scope work reports it and requests separate authorization.
- Completion reports distinguish completed work, partial work, failed checks, checks not run, assumptions, and unresolved issues.
- No agent infers authority to approve, accept, merge, or release from its ability to write to GitHub.

## 9. Traceability and repository records

For significant work, maintain this chain:

Requirement / Issue → Decision or Approved Specification → Commission → Branch → Commit → Pull Request → Validation Evidence → Project Owner Acceptance

Minimum traceability:
- Stable IDs for governance-controlled artifacts.
- Links among decisions, commissions, issues, branches, commits, and PRs.
- Exact source or document revision for evidence-based findings.
- Validation results tied to the commit actually checked.
- Explicit record of unavailable evidence or missing links.
- Acceptance and merge/release decisions recorded separately from implementation status.

A missing link is a gap; it must not be inferred from chronology or proximity.

## 10. Security and operational safeguards

- Never commit credentials, access tokens, private keys, personal secrets, or private account data.
- Use the least privilege needed for each agent and integration.
- Review scripts and workflow changes before execution; such changes require explicit scope authorization.
- Destructive operations, bulk deletion, overwriting production assets, and force-pushing shared branches require explicit authorization and a recovery plan.
- Keep project assets and repository content within authorized systems.
- Report suspected secret exposure or unauthorized access promptly; do not reproduce the secret in an issue or report.

## 11. Repository Definition of Done

A repository change is ready for Project Owner review only when all applicable conditions are evidenced:

- [ ] The change is within an approved requirement and explicit Commission.
- [ ] Included scope and exclusions are respected.
- [ ] The branch is based on the declared baseline and contains one coherent review scope.
- [ ] Documentation and traceability references are updated.
- [ ] The changed-file inventory has been checked against the Commission.
- [ ] Required checks have been run and results recorded; unavailable checks are disclosed.
- [ ] Known limitations, risks, and unresolved questions are stated.
- [ ] The PR description and acceptance criteria are complete.
- [ ] Independent review is complete where required, or its unavailability is explicitly dispositioned under ORG-005.

This checklist defines readiness for review, not automatic acceptance or permission to merge. Project Owner acceptance and merge decisions remain separate.

## 12. Deferred repository decisions

This policy does not decide or implement:

1. GitHub branch protection or ruleset configuration.
2. A universal minimum number of human reviewers for every PR.
3. Release tag/versioning conventions.
4. PR and issue templates.
5. A formal security-review threshold for scripts, Actions, or expanded external-agent permissions.
6. Repository-wide restructuring beyond paths explicitly authorized by a Commission.

These items require separate evidence and Project Owner decisions. No technical enforcement is implied by their mention.

## 13. Relationship to governing documents

| Subject | Governing document |
|---|---|
| Organizational model and boundaries | EU5VH-ORG-001 |
| Roles and responsibility assignment | EU5VH-ORG-002 |
| End-to-end organizational workflow | EU5VH-ORG-003 |
| Decision rights, approval, Commission, acceptance, release | EU5VH-ORG-004 |
| Operational readiness criteria | EU5VH-ORG-005 |
| Repository/GitHub operating practices | EU5VH-ROP-001 (this proposal; pending approval) |
| Localization data model and lifecycle | Applicable approved DATA specification |
| Technical syntax/token integrity | Applicable approved technical-integrity specification |
| Terminology governance | Applicable approved glossary/terminology policy |

In case of overlap, this policy does not override organizational authority or data/technical semantics. The document specifically governing a subject controls within its defined scope, subject to higher-level authority and explicit decision rights. A newer date or version number alone does not establish precedence. If scope, authority, or version applicability does not resolve a conflict, report it for Project Owner disposition; do not silently select, reconcile, or amend an approved baseline.

## 14. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2027-01-01 | DRAFT — Superseded Draft | Initial repository-level policy proposal under EU5VH-COMMISSION-GOV-002. |
| 0.2 | 2027-01-01 | DRAFT — Pending Review | Project Owner Review Correction Pass: clarified Commission authority, policy/enforcement distinction, and document conflict handling under EU5VH-COMMISSION-GOV-003. |
