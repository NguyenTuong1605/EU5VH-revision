# EU5VH-COMMISSION-GOV-002 — Repository Operating Policy Development

- Version: 0.1
- Status: COMMISSIONED
- Authority: Project Owner
- Date: 2027-01-01
- Related decision: EU5VH-DEC-GOV-002
- Repository: NguyenTuong1605/EU5VH-revision
- Branch: docs/repository-operating-policy-v0.1
- Base commit: 654cbb779dfc84bcc2c5f155787244e84aa0b5cc

## Objective
Develop Repository Operating Policy v0.1 and narrowly update related documentation to separate organizational governance from repository/GitHub governance.

## Authorized deliverables
1. Draft Repository Operating Policy v0.1.
2. Provision-level migration record for former EU5VH-GOV-001 v0.1.
3. Correction of the obsolete Repository Governance reference in ORG-001.
4. Cross-document consistency review against ORG-001–ORG-005 v0.2.
5. One documentation-only PR for Project Owner review.

## Scope
Define repository structure, branch and commit conventions, PR lifecycle and review evidence, repository change controls, repository traceability, agent coordination/access safeguards, and repository-specific Definition of Done. Migrate valid repository-specific provisions from GOV-001. Reference rather than duplicate organizational roles, authority, approval, Commission, and lifecycle rules in ORG-001–ORG-005. Correct only the obsolete reference in ORG-001; do not alter its organizational substance.

## Explicit exclusions
- No localization .yml, source or translated localization, DATA-001, DATA-002, glossary, terminology data, or translation-memory changes.
- No source code, scripts, fixtures, corpus, validators, tooling, database, API, service, CI, or workflow changes.
- No branch-protection/ruleset changes.
- No restoration of GOV-001 at its former path.
- No merge, release, or unrelated approved-document amendments.
- No scope expansion without separate Project Owner authorization.

## Execution controls
- Work only on the dedicated branch from the verified main baseline.
- Preserve GOV-001 Git history.
- Keep the PR documentation-only.
- Mark new policy content DRAFT — Pending Review.
- Do not represent the policy or ORG-001 amendment as approved.
- Record checks and unavailable validation explicitly.
- Stop and report any out-of-scope dependency.

## Acceptance criteria
- AC-01: ROP-001 v0.1 exists and is DRAFT — Pending Review.
- AC-02: Every former GOV-001 provision has an explicit disposition and rationale.
- AC-03: Historical GOV-001 remains retrievable; it is not restored unchanged.
- AC-04: ORG-001 reference is corrected without changing organizational substance.
- AC-05: No duplication or contradiction with ORG-001–ORG-005.
- AC-06: Cross-document review and limitations are recorded.
- AC-07: Changes are documentation-only and within exclusions.
- AC-08: Separate PR is opened against main for Project Owner review.
- AC-09: Available checks and results are recorded; unavailable checks are not claimed as passed.
- AC-10: No merge or release is performed.

Project Owner retains approval, acceptance, scope-change, merge, and release authority. Implementation and PR creation do not imply approval, validation, acceptance, or merge authorization.
