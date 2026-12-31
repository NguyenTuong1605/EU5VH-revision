# Repository Governance

- **Document ID:** EU5VH-GOV-001
- **Version:** 0.1
- **Status:** APPROVED
- **Owner:** Project Owner
- **Applies to:** `NguyenTuong1605/EU5VH-revision`
- **Last updated:** 2026-12-31

> Approved by the Project Owner on 2026-12-31. This document becomes the authoritative repository governance baseline upon merge into the default branch.

## 1. Purpose and governing principles

This document defines how project work is proposed, authorized, implemented, reviewed, recorded, and accepted in the EU5VH repository.

The repository is the durable record of project artifacts and decisions. Chat discussions may explain intent, but an approved decision must be reflected in a versioned repository artifact or an explicit decision record.

The project follows these principles:

1. **Architecture before implementation:** define boundaries, interfaces, and acceptance criteria before building tools or changing localization data.
2. **One change, one reviewable scope:** keep unrelated work in separate branches and pull requests.
3. **No implicit approval:** a draft, commit, passing test, or open pull request is not approval.
4. **Evidence before claims:** technical and linguistic assertions should cite source files, game version, corpus evidence, tests, or review records.
5. **Human authority for consequential changes:** agents may prepare and verify work within their commission; the Project Owner retains approval and commissioning authority.
6. **Reversible and traceable changes:** preserve source evidence, review history, and a clear path from requirement to accepted result.
7. **Read-only by default for analysis tools:** audits and validators report findings; they do not silently repair source localization files.

## 2. Roles and decision rights

### 2.1 Project Owner

The Project Owner is the final authority for project scope and acceptance. Responsibilities:

- approve or reject project documents and terminology decisions;
- commission implementation work and define its permitted scope;
- approve changes that affect localization content, technical rules, glossary policy, or release readiness;
- decide whether a pull request is ready to merge;
- resolve conflicts between agents, documents, and project priorities.

### 2.2 ChatGPT — architecture, analysis, and review

ChatGPT may:

- analyze requirements and repository structure;
- draft architecture, governance, glossary, data-model, and workflow documents;
- review agent output against approved requirements;
- identify risks, inconsistencies, missing evidence, and acceptance gaps;
- prepare implementation instructions and test plans.

ChatGPT must not present a proposal as approved, merge a pull request, or expand an implementation commission without the Project Owner's authorization.

### 2.3 Copilot Coding Agent — bounded repository implementation

Copilot may:

- inspect source and repository files within the assigned task;
- implement the exact scope stated in an issue or commission;
- add or update documentation, tests, and supporting artifacts permitted by that scope;
- create a dedicated branch and pull request;
- report files changed, commands/tests run, results, limitations, and unresolved questions.

Copilot must not:

- modify localization `.yml` files unless explicitly commissioned to do so;
- change approved specifications or corpus fixtures outside the task scope;
- merge its own pull request or treat a passing check as approval;
- perform automatic localization remediation;
- broaden scope because a related issue appears useful.

### 2.4 Separation of duties

The agent that implements a change should not be the sole authority accepting that change. The Project Owner approves consequential work; ChatGPT may perform an independent review and provide a recommendation.

## 3. Artifact lifecycle and status vocabulary

Every governance-controlled document or significant work item must carry a clear status. Status describes authorization, not merely progress.

| Status | Meaning | Permitted next step |
|---|---|---|
| Idea | An option or problem statement; not yet a committed proposal | Analyze or discard |
| Draft | A prepared proposal that is open to revision | Review |
| Pending | Submitted for review; decision not yet recorded | Review and request changes |
| Approved | Explicitly accepted by the Project Owner | May be commissioned or used as an authoritative requirement |
| Commissioned | An approved, bounded task has been authorized for execution | Implement within scope |
| Implemented | The authorized work has been completed and submitted | Validate and review |
| Validated | Acceptance criteria and required checks have passed and acceptance is recorded | Eligible for release/merge decision |

Rules:

- A document may not advance to **Approved** merely because it was committed or placed in a pull request.
- **Approved** and **Commissioned** are distinct: approval accepts a design or requirement; commissioning authorizes execution.
- **Implemented** does not imply **Validated**.
- If review reveals a material change to an approved artifact, issue a new version or record a controlled amendment; retain the previous approved version in Git history.
- Each artifact should state its status, version, owner, and relevant dependencies.

## 4. Repository and branch strategy

### 4.1 Default branch

- `main` is the canonical integration branch.
- Work should be proposed through pull requests; do not use `main` as a working branch.
- A change is not considered integrated until the pull request is merged.
- Until branch protection is configured, this is a project policy proposal rather than a technical enforcement mechanism.

### 4.2 Branch naming

Use lowercase, hyphen-separated names with a scope prefix:

- `docs/<topic>-v<version>` — documentation and architecture;
- `feat/<topic>` — approved feature implementation;
- `fix/<topic>` — bounded defect correction;
- `test/<topic>` — tests and test infrastructure;
- `chore/<topic>` — repository maintenance.

Examples:

- `docs/repository-governance-v0.1`
- `docs/technical-integrity-corpus-v0.2`
- `feat/localization-validator-prototype`

A branch should represent one coherent review scope. Do not combine unrelated governance, glossary, validator, and localization-content changes.

### 4.3 Base branch and dependencies

- New independent work should branch from the latest `main`.
- A dependent change may target another work branch only when the dependency is explicit and documented.
- Pull requests stacked on another branch must identify that base and be retargeted to `main` after the dependency is integrated.
- Do not silently rebase or retarget another contributor's branch in a way that changes its review scope.

## 5. Commit convention

Use concise, imperative commit messages with a conventional type:

- `docs: add repository governance draft`
- `test: add localization token regression cases`
- `feat: implement read-only localization validator`
- `fix: correct token comparison edge case`
- `chore: organize project documentation`

Guidelines:

- One commit should represent one logical change where practical.
- Do not claim approval, validation, or release in a commit message unless the corresponding decision/check is recorded.
- Avoid mixing generated output, source localization changes, and unrelated documentation in one commit.
- Preserve meaningful history; do not rewrite shared branches without explicit coordination.

## 6. Pull request policy

Every non-trivial change should be submitted through a pull request containing:

1. **Purpose:** problem or requirement addressed.
2. **Scope:** included and explicitly excluded work.
3. **Status:** Draft or Ready for Review.
4. **Traceability:** issue, commission, approved specification, or decision record.
5. **Files changed:** concise inventory and rationale.
6. **Validation:** commands, tests, corpus checks, and results; state clearly when checks were not run.
7. **Risks and limitations:** unresolved questions, assumptions, and compatibility concerns.
8. **Acceptance criteria:** observable conditions for completion.

Review requirements:

- Draft PRs are for early inspection and must not be merged.
- A reviewer should verify scope, evidence, technical safety, terminology consistency, and test coverage appropriate to the change.
- Changes requested in review must be addressed or explicitly dispositioned.
- The Project Owner records the acceptance decision.
- No agent may merge its own work unless the Project Owner explicitly delegates that authority for a specific PR.
- A green CI status is evidence of checks passing, not a substitute for human approval.

## 7. Change-control classes

### 7.1 Localization source files (`.yml`)

These are high-risk production assets.

- No bulk edit, automated rewrite, key rename, file move, or deletion without an explicit commission.
- Preserve keys, syntax, variables/scopes, formatting tags, icons, escaped quotes, and newline semantics according to the approved technical-integrity specification.
- Every proposed change must identify the source game version and include a reproducible validation report.
- Separate mechanical corrections from translation/terminology changes where possible.
- Require human review of semantic and historical accuracy; automated structural checks alone are insufficient.

### 7.2 Glossary and terminology

- The glossary is governed data, not an informal word list.
- Each term decision should have a concept definition, domain, usage rule, alternatives/forbidden forms where relevant, evidence, and status.
- Draft and Pending entries must not be treated as binding translations.
- Changes to Approved terminology require a recorded rationale and impact assessment across affected keys/files.

### 7.3 Technical specifications, corpus, and architecture

- Specifications define intended behavior; corpus fixtures encode expected behavior; implementation must conform to both.
- A change to an approved specification requires explicit approval and a versioned change record.
- Corpus changes must explain the construct being tested, expected result, and evidence source.
- Synthetic fixtures must be labeled as synthetic. Source-derived fixtures must retain source provenance.
- Do not weaken a test expectation merely to make an implementation pass without reviewing the underlying requirement.

### 7.4 Reports and generated artifacts

- Reports must identify source version, generation date, scope, tool/version where applicable, and limitations.
- Generated reports should be reproducible where practical.
- Do not hand-edit machine-generated results without labeling the modification and preserving the original output.

## 8. Agent coordination and task commissioning

Each agent task should be bounded by a written commission or issue containing:

- objective and context;
- permitted files/directories;
- prohibited changes;
- dependencies and required base branch;
- required evidence and validation;
- expected deliverables;
- acceptance criteria;
- reporting format.

Coordination rules:

- Assign one owner per deliverable.
- Avoid concurrent edits to the same file or branch.
- Parallelize independent work only when interfaces and ownership are clear.
- If an agent discovers out-of-scope work, it should report the finding and request a separate commission rather than implement it.
- The completion report must distinguish completed work, partial work, failed checks, assumptions, and unresolved issues.

Current project allocation (subject to the active commissions):

- Copilot: EU5 v1.4.10 localization grammar evidence and Technical Integrity Corpus v0.2 proposal.
- ChatGPT: repository governance, subsequent localization data-model design, and independent review.
- Project Owner: approval, commissioning, scope changes, and merge/acceptance decisions.

## 9. Traceability and evidence

For significant work, maintain this chain:

`Requirement / Issue → Approved Specification → Commission → Branch / Commit → Pull Request → Validation Evidence → Acceptance Decision`

Minimum traceability:

- Give significant specifications and governance documents stable IDs.
- Reference related issues and PRs in the document or PR description.
- Record source game version and evidence locations for technical findings.
- Record glossary concept/term identifiers and source keys for terminology decisions.
- Link test reports to the exact commit or revision they validate.
- Record who accepted the work and what criteria were satisfied.

A missing link should be stated as a gap, not inferred.

## 10. Security, access, and operational safety

- Do not commit credentials, access tokens, personal secrets, or private account data.
- Use the least privilege needed for each agent and integration.
- Review generated scripts and workflow changes before execution.
- Avoid destructive operations (bulk deletion, overwriting source files, force-pushing shared branches) unless explicitly authorized and backed by a recovery plan.
- Keep project source assets and private repository content within authorized project systems.

## 11. Definition of Done

A repository change is complete only when all applicable conditions are met:

- [ ] The change matches an approved requirement and explicit commission.
- [ ] Scope and exclusions are respected.
- [ ] Documentation and traceability are updated.
- [ ] Required tests/checks have been run and results recorded.
- [ ] Known limitations and unresolved issues are disclosed.
- [ ] Independent review is complete where required.
- [ ] The Project Owner's acceptance is recorded.
- [ ] The pull request is merged through the agreed process, if integration is part of the task.

If a condition is not applicable, state why. If a condition is incomplete, the work must not be reported as Validated.

## 12. Open decisions for review

The following are intentionally not assumed to be settled by this draft:

1. **Branch protection / rulesets:** Not required at this stage. Do not enable branch protection on `main` as part of this governance baseline. Revisit only when repository activity, contributor count, or operational risk justifies it.
2. **Mandatory review count:** A minimum of one human review is not required for every pull request at this stage. The Project Owner may request review according to risk and scope; consequential changes remain subject to explicit Project Owner acceptance.
3. **Release tags and versioning:** Deferred to a later governance decision.
4. **PR and issue templates:** Deferred; introduce in a separate implementation change if they become useful.
5. **Security review threshold:** Deferred; define before introducing higher-risk scripts, Actions workflows, or expanded external-agent permissions.

Items 3–5 remain open for future review. Items 1–2 are resolved according to the Project Owner's decision dated 2026-12-31.

## 13. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | APPROVED | Initial governance baseline; branch protection and universal mandatory PR review deferred by Project Owner decision. |
