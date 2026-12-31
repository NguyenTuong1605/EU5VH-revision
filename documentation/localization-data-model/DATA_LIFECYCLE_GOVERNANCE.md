# Data Lifecycle and Governance

- **Document ID:** EU5VH-LDM-003
- **Version:** 0.1
- **Status:** DRAFT
- **Owner:** Project Owner
- **Depends on:** EU5VH-LDM-001 v0.1 and EU5VH-LDM-002 v0.1 (DRAFT); EU5VH-GOV-001 v0.1 (APPROVED)
- **Last updated:** 2026-12-31

> This document defines proposed lifecycle semantics. It does not authorize workflow automation, database implementation, validation tooling, or release operations.

## 1. Purpose

Define independent lifecycle dimensions for translation, technical validation, evidence, and release eligibility. The model must prevent one status from being misinterpreted as proof of another.

## 2. Independent lifecycle dimensions

Each dimension answers a different question. They must not be collapsed into one universal status field.

### 2.1 Translation lifecycle

Question: what is the human-governed state of this translation revision?

| State | Meaning |
|---|---|
| Draft | Work in progress; not submitted for formal review |
| Pending Review | Submitted and awaiting a decision |
| Approved | Explicitly accepted for the exact translation revision and its exact source binding |
| Rejected | Reviewed and not accepted |
| Deprecated | Retained for history but no longer recommended for new use |

A translation revision's approval is a human decision, not a machine-derived property.

### 2.2 Technical validation lifecycle

Question: what is known about technical integrity for the exact revision under a specified validation profile?

| State | Meaning |
|---|---|
| Not Checked | No applicable technical validation has been recorded |
| Passed | All checks in the named applicable profile passed |
| Failed | One or more blocking checks failed |
| Review Required | Automated or evidence-based assessment cannot safely decide |
| Not Applicable | The check/profile does not apply, with rationale recorded |

A Passed result is scoped to the exact artifact revision, validator/rule version, and input context. It is not a permanent guarantee after source or translation changes.

### 2.3 Evidence status

Question: how strongly does the available evidence support a claim or observation?

| State | Meaning |
|---|---|
| Observed | Directly present in a cited artifact or reproducible observation |
| Supported | Evidence adequately supports the stated claim within its scope |
| Partially Supported | Evidence supports only part of the claim or has material limitations |
| Inferred | A conclusion drawn from observations, not directly established |
| Unverified | Evidence is insufficient to decide |
| Contradicted | Available evidence conflicts with the claim |

Evidence status belongs to a claim/observation relationship, not as a substitute for translation or validation state.

### 2.4 Release eligibility

Question: may this exact revision or export be included in a governed release?

| State | Meaning |
|---|---|
| Not Evaluated | No release-policy assessment has been performed |
| Blocked | One or more mandatory release gates are not satisfied |
| Eligible | All applicable policy gates are satisfied or explicitly excepted |
| Released | The Project Owner authorized the exact release artifact |
| Withdrawn | A previously released artifact is withdrawn from use |

Eligibility is evaluated against a versioned approved policy. It is not inferred from translation approval or technical validation alone.

## 3. Non-equivalence invariants

The following rules are mandatory:

1. Translation `Approved` does not imply technical validation `Passed`.
2. Technical validation `Passed` does not imply translation `Approved`.
3. Evidence `Supported` does not imply a translation is approved or releasable.
4. Release `Eligible` does not mean `Released`; release requires explicit authorization.
5. A new source lexical revision does not inherit translation approval or technical QA automatically.
6. A new translation revision does not inherit approval from its predecessor.
7. A changed validation profile/tool/rule set requires a new validation run; historical results remain intact.
8. Draft, Pending Review, and machine-generated suggestions are not binding decisions.

## 4. Source and translation change lifecycle

### 4.1 Source change

When the exact source `raw_lexeme` changes:
1. create a new `SourceStringRevision`;
2. preserve the previous revision and observations;
3. record parsed equivalence separately only when established under a named parser/decoding-policy version;
4. mark translations bound to the earlier revision for stale-source assessment;
5. require fresh technical assessment for the new exact source revision;
6. require a human decision before any translation is rebound or replaced.

Even if the parsed value is unchanged, the new lexical revision is distinct. This is the Project Owner-accepted revision-identity policy recorded in PR #5.

### 4.2 Translation change

When translated content changes:
1. create a new `TranslationRevision`;
2. retain the previous revision and its review history;
3. set the new revision to Draft or Pending Review as appropriate;
4. run technical checks against the exact source/translation pair;
5. record a new human decision for the exact new revision.

### 4.3 Terminology change

A term decision must identify the concept, locale, preferred form, alternatives/forbidden forms where relevant, usage rule, evidence, and status. Draft or Pending terminology is not binding. Changes to an Approved term require impact assessment and a controlled decision.

## 5. Evidence and AI provenance

Every material claim about source syntax, game mechanics, historical meaning, context, or runtime behavior must carry:
- evidence reference and locator;
- source/build/version where applicable;
- observation or collection date;
- collector/agent or responsible reviewer;
- evidence status and confidence/limitations;
- the exact claim or decision the evidence supports.

AI-generated interpretations are not direct observations. They must be marked Inferred or Unverified unless independently supported by suitable evidence. AI output must not be used as sole proof of parser acceptance, loader behavior, in-game rendering, historical fact, or game mechanics.

Evidence may support multiple claims or decisions. Each relationship must be explicit; evidence must not become a generic approval token.

## 6. Review and approval governance

1. Reviews target immutable, identifiable revisions.
2. A review decision records reviewer, decision, rationale, timestamp, and evidence references.
3. Decisions include Approve, Request Changes, Reject, and Defer.
4. Approval applies only to the exact reviewed artifact revision and stated scope.
5. A materially changed revision requires a new decision unless an explicit, approved inheritance rule exists.
6. Automated validation can inform a reviewer but cannot replace a human semantic/terminology decision.
7. Project Owner authority and agent boundaries follow EU5VH-GOV-001.

## 7. Validation governance

Every validation run should identify:
- exact source and target inputs/manifests;
- exact revision identifiers assessed;
- validator/tool version;
- rule/profile version;
- start/completion time and run outcome;
- findings, severity, evidence payload, and disposition.

A finding classified Review Required remains unresolved until a reviewer records a disposition. A tool's successful exit code is not equivalent to an approved translation or an eligible release.

## 8. Release gate

A release assessment must use an explicitly Approved, versioned `ExportPolicy`. At minimum, policy design should consider:

1. exact source-build and source-revision binding;
2. translation approval for every included translation revision;
3. required terminology status and exceptions;
4. technical-integrity results under a named rule/profile version;
5. unresolved blocking findings and their approved dispositions;
6. output encoding, file structure, and reparse/round-trip evidence;
7. reproducible manifest of exact inputs, tools, policy, output hashes, and exceptions;
8. explicit Project Owner authorization of the exact release artifact.

The states Generated, Validated, and Released are distinct. This Foundation defines no actual export policy and does not authorize an export workflow.

## 9. Historical retention and audit

Reviews, approvals, evidence records, validation runs, findings, and release manifests are append-oriented historical records. Corrections should supersede or disposition earlier records rather than erase them.

A record may be marked Deprecated, Withdrawn, or Superseded according to its lifecycle, but historical identity and references remain queryable.

## 10. Acceptance criteria

- [ ] Translation, technical validation, evidence, and release eligibility are separate dimensions.
- [ ] Every state has a clear meaning and scope.
- [ ] No status is implicitly inferred from another dimension.
- [ ] Source lexical changes trigger a new source revision and reassessment.
- [ ] Translation edits create new immutable revisions and require their own decisions.
- [ ] AI inferences and unverified claims carry provenance and limitations.
- [ ] Validation runs are reproducible and revision-bound.
- [ ] Release requires an approved policy and explicit authorization.
- [ ] Historical records are retained.

## 11. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | DRAFT | Initial lifecycle and governance specification. |
