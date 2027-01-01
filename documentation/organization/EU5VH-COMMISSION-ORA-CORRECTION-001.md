# EU5VH-COMMISSION-ORA-CORRECTION-001 — Operational Readiness Corrective Commission

- **Commission ID:** EU5VH-COMMISSION-ORA-CORRECTION-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED
- **Commission date:** 2027-01-01
- **Commission authority:** Project Owner
- **Parent assessment:** EU5VH-ORA-001 v0.2
- **Parent decision:** EU5VH-DEC-ORA-001
- **Assessment standard:** EU5VH-ORG-005 v0.2
- **Repository:** `NguyenTuong1605/EU5VH-revision`
- **Assessment baseline:** `main` at `19cdde301ef2e68132ff9968694708008bcb23f7`

## 1. Purpose

This Commission authorizes a bounded corrective work package addressing the 15 OPEN criteria recorded in ORA-001 v0.2. Its purpose is to produce the procedures, specifications and verifiable evidence needed for a subsequent readiness reassessment.

This Commission is not a Translation Production Commission.

## 2. Scope and criterion mapping

### Workstream A — Technical Readiness

**Criteria:** TEC-02, TEC-04

Required work:
- Define source migration and localization key-drift handling.
- Specify how missing, additional and changed localization entries are detected and recorded.
- Re-run relevant historical regression tests against the current assessment baseline.
- Distinguish executable tests, evidence-only fixtures and tests not run.
- Record reproducibility, limitations and unresolved technical findings.

Required outputs:
- Source Migration and Key Drift Procedure.
- Regression Verification Report.
- Updated Technical Issue Register.

### Workstream B — Terminology Readiness

**Criteria:** TERM-01, TERM-02, TERM-03

Required work:
- Define terminology proposal, review, approval and change-control procedures.
- Reconcile DATA-002 specification boundaries against available approved evidence.
- Prepare the Glossary Foundation for formal review.
- Define evidence and approval-state requirements.
- Ensure Draft and Pending terminology are not treated as binding.

Required outputs:
- Terminology Governance Procedure.
- DATA-002 Specification Reconciliation Report.
- Glossary Foundation Review Package.
- Terminology Approval Criteria.

No mass terminology import or automatic approval is authorized.

### Workstream C — Translation Production Readiness

**Criteria:** PROD-01, PROD-02, PROD-04

Required work:
- Define translation batch sizing and workload boundaries.
- Define context sufficiency requirements and escalation rules.
- Establish per-batch acceptance criteria for linguistic, semantic and technical quality.
- Define traceability between source files, batches, reviews and validation records.

Required outputs:
- Translation Batch Specification.
- Context Sufficiency and Escalation Procedure.
- Translation Batch Acceptance Standard.
- Proposed Translation Batch Record Template.

This workstream establishes readiness controls only. It does not authorize translation production or translation batches.

### Workstream D — Integration Readiness

**Criteria:** INT-01, INT-02, INT-03, INT-04

Required work:
- Define the localization integration procedure.
- Record target game build and compatibility requirements.
- Define game testing ownership, test protocol and evidence.
- Establish UI display criteria for wrapping, overflow, clipping, context and runtime errors.
- Define integration defect recording and resolution.

Required outputs:
- Localization Integration Procedure.
- Target Build Compatibility Record.
- Game Testing Protocol.
- UI Validation Criteria.
- Integration Defect Register.

No in-game compatibility claim may be made without actual test evidence.

### Workstream E — Release Readiness

**Criteria:** REL-01, REL-02, REL-04

Required work:
- Define rollback and recovery procedures.
- Establish localization release versioning and release-note requirements.
- Define release acceptance evidence and unresolved-issue reporting.
- Specify the minimum evidence package for a future release decision.

Required outputs:
- Release Rollback and Recovery Plan.
- Localization Release Versioning Standard.
- Release Notes Template.
- Release Acceptance Evidence Checklist.
- Release Readiness Report Template.

No release or publication is authorized.

## 3. Criterion coverage

| Workstream | Criteria | Count |
|---|---|---:|
| A — Technical | TEC-02, TEC-04 | 2 |
| B — Terminology | TERM-01, TERM-02, TERM-03 | 3 |
| C — Production Readiness | PROD-01, PROD-02, PROD-04 | 3 |
| D — Integration | INT-01, INT-02, INT-03, INT-04 | 4 |
| E — Release | REL-01, REL-02, REL-04 | 3 |
| **Total** | | **15** |

## 4. Governance and execution controls

1. Preserve the authority and responsibility structure in approved ORG documents.
2. Maintain traceability from each OPEN criterion to corrective action, output and evidence.
3. Distinguish Draft, Pending, Approved, Commissioned, Implemented and Validated.
4. A proposed procedure or standard is not Approved until the Project Owner approves it.
5. Record deviations, unresolved issues and residual risks.
6. Internal AI cross-checks must not be represented as Independent Review.
7. Repository changes must follow the established branch and pull-request process.
8. The executor must record the actual starting commit if `main` has advanced from the assessment baseline and identify relevant intervening changes.

### Independent Review

EU5VH-DEC-ORA-001 records the Project Owner's disposition of Independent Review as **Independent Review Unavailable** for ORA-001 v0.2.

This does not represent a completed Independent Review and does not accept residual risk. It does not waive any other criterion or review requirement that applies to future work.

## 5. Explicit exclusions

The following are outside this Commission:
- Bulk translation or modification of Vietnamese `.yml` files.
- Translation Production authorization.
- Mass terminology approval or import.
- DATA-002 implementation beyond the corrective documentation and reconciliation explicitly described above.
- Unapproved changes to source manifests or source baselines.
- Game release, publication or distribution.
- Residual risk acceptance on behalf of the Project Owner.
- Self-approval by the executor.
- Any claim of Independent Review without an independent reviewer.

Correction of the stale PR #3 instruction and synchronization of Corpus v0.2 status are also excluded; they require separate scope authorization.

## 6. Acceptance criteria

The corrective work package may be submitted for completion review only when:

1. All 15 criteria have been individually addressed.
2. Each corrective action has a documented output.
3. Each output has a traceable evidence reference.
4. Approval states and decision authorities are explicit.
5. Technical verification is reproducible or its limitations are documented.
6. All unresolved issues and residual risks are recorded.
7. No excluded activity has been performed.
8. A new ORA assessment has been prepared against a recorded repository baseline.

Completion of corrective actions does not automatically convert a criterion to PASS. Each disposition must be supported by evidence and reviewed against ORG-005 v0.2.

## 7. Completion and authority

The Commission is complete only after the workstreams submit their deliverables, evidence is reviewed, unresolved risks are recorded, a new readiness assessment is performed and the Project Owner issues an explicit completion decision.

The new assessment may remain NOT_READY.

**Commission status:** APPROVED — COMMISSIONED  
**Execution scope:** Five corrective workstreams only  
**Translation Production:** NOT AUTHORIZED  
**Release:** NOT AUTHORIZED

---

**End of Commission**
