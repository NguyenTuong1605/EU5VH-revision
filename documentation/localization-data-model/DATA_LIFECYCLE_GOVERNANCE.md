# Data Lifecycle and Governance

- **Document ID:** EU5VH-LDM-003
- **Version:** 0.1
- **Status:** APPROVED
- **Owner:** Project Owner
- **Depends on:** EU5VH-LDM-001 v0.1 and EU5VH-LDM-002 v0.1 (APPROVED); EU5VH-GOV-001 v0.1 (APPROVED)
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

### 2.2.1 QA subject scope

For each `QARun` and `QAResult`, the assessment subject and exact inputs must be explicit:

- source revision: the exact `SourceStringRevision`;
- translation revision: the exact `TranslationRevision`;
- source/translation pair: the exact source revision and exact translation revision;
- file or dataset: the exact `FileSnapshot` set or Dataset scope;
- export manifest: the exact `ExportManifest` and its exact inputs/output.

A `QARun` must identify the assessment scope, exact input artifact or revision identifiers, rule/profile version, validator/tool version, timestamps, and run outcome. A `QAResult` must identify the QARun, exact rule, subject/revision, severity, result, findings, evidence payload/reference, and disposition where applicable. A successful check in one scope does not imply success in another scope.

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

Eligibility is evaluated against a versioned approved policy. It is not inferred from translation approval or technical validation alone.
`Released` and `Withdrawn` are not `ReleaseEligibility` states. They belong only to `ExportManifest` lifecycle and describe an artifact authorization outcome.

### 2.5 ExportManifest lifecycle

An `ExportManifest` is a specific output artifact with a separate lifecycle. It answers what happened to that artifact, not whether the candidate is eligible for export under policy:

| State | Meaning |
|---|---|
| Generated | A specific output artifact was produced from recorded exact inputs and a selection/policy context |
| Validated | Named validation context checks were run against the exact manifest inputs/output and required evidence was recorded |
| Released | The Project Owner authorized the exact validated manifest for distribution or use |
| Rejected | The output artifact or manifest was dispositioned as not acceptable and was not authorized for release |
| Withdrawn | A previously released artifact has been withdrawn from use |

`Generated`, `Validated`, `Rejected`, and `Released` are manifest outcomes, not release-policy eligibility states.

`ExportManifest` lifecycle rules:

1. `Generated` does not imply `Validated`.
2. `Validated` does not imply `Released`.
3. `Validated` requires exact input/revision identifiers, policy and tool/profile versions, output hashes, and validation evidence.
4. `Rejected` requires a disposition or rationale and must retain historical identity.
5. `Withdrawn` requires exact prior manifest identity and a recorded decision scope; it does not erase release history.
6. Project Owner authorization is required to mark an exact manifest `Released`; no governance rule permits an agent or passing check to perform that authorization.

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
9. `ReleaseEligibility = Eligible` and manifest lifecycle `Released` are distinct: eligibility is a policy determination; release is an authorized Project Owner action.
10. Manifest lifecycle `Validated` requires exact input/revision, validation profile/tool, findings, evidence, and disposition context.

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

An evidence relationship must identify the exact `EvidenceRecord`, subject type, exact subject identity/revision, claim/finding/decision, scope, provenance/locator, and polarity (Supporting, Contradicting, or Qualifying) where applicable. A review or QA disposition without a traceable evidence link may still be a valid human action, but it must disclose missing evidence; it must not be presented as evidence-complete.

## 6. Review and approval governance

A canonical `ReviewDecision` is required for human disposition. It must identify:

- exact subject type and exact subject identity;
- exact reviewed revision or policy version;
- decision type;
- reviewer identity and authority;
- rationale;
- evidence references and traceable evidence links;
- timestamp;
- decision scope, limitations, exceptions, and affected locale/build/file/export context where relevant.

Decision types include Approve, Request Changes, Reject, and Defer. Subject-specific scopes include:

- translation content: exact `TranslationRevision` and its exact source binding;
- terminology: exact `Term` identity or exact `TermBinding` identity, with the reviewed locale, concept, usage scope, and decision context. This Foundation does not define a `TermRevision` entity or imply immutable term revisioning; if one is introduced by a later approved design, decisions must bind to that exact revision;
- export policy: exact `ExportPolicy` version and affected policy scope;
- release artifact: exact `ExportManifest` and the release authorization scope.

Approval of one subject type is not generic approval of another. A generic `Approved` value has no meaning beyond the exact subject and scope stated in the decision. Approval applies only to the exact immutable subject revision or policy version. A materially changed revision or later revision requires a new decision unless an explicit, approved inheritance rule exists and is documented.

Automated validation can inform a reviewer but cannot replace human semantic, terminology, policy, or release authority. Project Owner authority and agent boundaries follow EU5VH-GOV-001.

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

The result of this release gate may establish `ReleaseEligibility` as `Eligible`, `Blocked`, or `Not Evaluated` for an exact candidate. It does not itself advance an `ExportManifest` through its lifecycle. An export artifact is `Generated` when produced and may become `Validated` only after exact-input validation context is recorded. It becomes `Released` only after a separate Project Owner authorization decision. `Eligible` therefore does not imply `Released`; `Validated` also does not imply `Released`.

## 9. Historical retention and audit

Reviews, approvals, evidence records, validation runs, findings, and release manifests are append-oriented historical records. Corrections should supersede or disposition earlier records rather than erase them.

A record may be marked Deprecated, Withdrawn, or Superseded according to its lifecycle, but historical identity and references remain queryable.

## 10. Negative-test governance audit

The following invalid conditions are prohibited by the rules in this document and the core entity specification:

| ID | Preventing rule |
|---|---|
| N01 | `SourceObservation` must link a source revision and occurrence whose `LocalizationEntry` identities agree (CORE §5; CORE §5.1). |
| N02 | A `TranslationRevision` must bind to an exact source revision with the same entry identity (CORE §3.4 and §5). |
| N03 | Token/signature ownership must be exactly one resolvable owner revision (CORE §5.2). |
| N04 | Token/signature ownership cannot reference both source and translation revisions (CORE §5.2). |
| N05 | Structural signatures require exact owner, parser/grammar, and signature schema provenance (CORE §5.2; TECH §8). |
| N06 | Decision/finding evidence must use an explicit EvidenceLink with subject and scope (CORE §4.1 and §5.1; LIFE §5). |
| N07 | Technical Passed and translation Approved are independent dimensions (LIFE §2.1–§2.3 and §3). |
| N08 | Eligibility is separate from manifest lifecycle; Eligible never implies Released (LIFE §2.4–§2.5). |
| N09 | Raw lexical changes create new source revisions; approval and QA are not inherited (LIFE §4.1). |
| N10 | Unknown syntax remains preserved and cannot be silently normalized or validated (ARCH §8; TECH §9). |
| N11 | Reprocessing creates append-oriented derived records with new parser/schema context (CORE §5.2; TECH §3 and §8). |
| N12 | A `ReviewDecision` applies only to the exact revision/policy named in its scope (LIFE §6). |
| N13 | QA scope identifies exact subject/revision and cannot prove another scope passed (LIFE §2.2.1). |
| N14 | Approval scope is subject-specific; generic Approved is not universal (LIFE §6). |
| N15 | Manifest `Validated` requires exact inputs, policy/tool/profile, findings/evidence, and disposition (LIFE §2.5 and §7). |

## 11. Shared terminology

- **source revision:** exact `SourceStringRevision` identified by raw lexical identity;
- **string revision:** exact source or translation revision where the owner type is explicit;
- **technical validation:** assessment under a named validation profile/rule and tool context;
- **QA:** a complete scoped assessment process and finding set;
- **evidence status:** status of evidence for a claim/observation, independent of approval;
- **release eligibility:** a policy result for an exact candidate;
- **manifest lifecycle:** processing/outcome state of an exact `ExportManifest`;
- **Unknown:** classification or parse status cannot be safely established;
- **Review Required:** no safe decision is established and disposition is required.

These terms are not synonyms. A successful lexical test is not technical-validation approval of every scope, and a release-policy decision is not an export-manifest action.

## 12. Acceptance criteria

- [ ] Translation, technical validation, evidence, and release eligibility are separate dimensions.
- [ ] Every state has a clear meaning and scope.
- [ ] No status is implicitly inferred from another dimension.
- [ ] Source lexical changes trigger a new source revision and reassessment.
- [ ] Translation edits create new immutable revisions and require their own decisions.
- [ ] AI inferences and unverified claims carry provenance and limitations.
- [ ] Validation runs are reproducible and revision-bound.
- [ ] Release requires an approved policy and explicit authorization.
- [ ] Historical records are retained.
- [ ] Export eligibility and ExportManifest lifecycle are separate.
- [ ] ReviewDecision scope and authority are explicit.
- [ ] QA scope identifies exact source/translation pair, file/dataset, or manifest subject.
- [ ] N01–N15 are explicitly preventable by the documented rules.
- [ ] An ExportManifest lifecycle and release eligibility remain distinct.
- [ ] Shared terminology is consistent with the other Foundation documents.

## 13. Change history

| Version | Date | Status | Change |
|---|---|---|---|
| 0.1 | 2026-12-31 | APPROVED | Project Owner approved Foundation v0.1. |
| 0.1 | 2026-12-31 | DRAFT | Initial lifecycle and governance specification. |
| 0.1 | 2026-12-31 | DRAFT | Added separate manifest lifecycle, scoped ReviewDecision and QARun/QAResult subjects, EvidenceLink traceability, N01–N15 rules, and shared terminology. |
| 0.1 | 2026-12-31 | DRAFT | Final semantic correction: removed the undefined TermRevision reference and specified the current Term/TermBinding decision boundary. |
