# Terminology Evidence Reconciliation — Project Owner Review

**Status:** Approved by Project Owner  
**Approval date:** 2027-01-02  
**Scope:** 34 approved glossary terms recorded in `documentation/localization/APPROVED_TERMS.md`.  
**Purpose:** Record the approved evidence classification. This classification evaluates the traceability and consistency of supporting records; it does not replace or alter each term's lifecycle status.

## Approved classification

| Evidence class | Count | Meaning |
|---|---:|---|
| `REGISTER_ONLY` | 31 | Present in the approved register; no separate term-level decision record was located in the reviewed repository evidence. |
| `TRACEABLE` | 1 | Supporting term documentation and implementation history provide a traceable record. |
| `CONFLICTING_RECORD` | 2 | The approved register conflicts with another repository document on the terms' approval status. |
| `EVIDENCE_INCOMPLETE` | 0 | No terms assigned to this class in this review. |
| **Total** | **34** | |

## Term-level classification

### REGISTER_ONLY — 31 terms

| English | Approved Vietnamese | Register group |
|---|---|---|
| Country | Quốc gia | 1 |
| Location | Địa điểm | 1 |
| Province | Tỉnh | 1 |
| Area | Khu vực | 1 |
| Region | Vùng | 1 |
| Subcontinent | Tiểu lục địa | 1 |
| Continent | Lục địa | 1 |
| Subject | Thuộc quốc | 2 |
| Overlord | Tông chủ | 2 |
| Vassal | Chư hầu | 2 |
| Tributary | Nước triều cống | 2 |
| March | Phiên trấn | 2 |
| Appanage | Phong địa | 2 |
| Fiefdom | Thái ấp | 2 |
| Dominion | Lãnh thổ tự trị | 2 |
| Subject Loyalty | Lòng trung thành của thuộc quốc | 2 |
| Liberty Desire | Khát vọng tự chủ | 2 |
| Diplomacy | Ngoại giao | 2 |
| Alliance | Liên minh | 2 |
| Union | Liên hiệp | 2 |
| Personal Union | Liên hiệp cá nhân | 2 |
| Annexation / Annex | Sáp nhập | 2 |
| Integration / Integrate | Hợp nhất | 2 |
| Guarantee | Bảo đảm | 2 |
| Coalition | Liên quân | 2 |
| Ruler | Người cai trị | Sửa gấp |
| Pops | Nhóm dân cư | Sửa gấp |
| Control | Kiểm soát | Sửa gấp |
| Great Power | Cường quốc | Sửa gấp |
| Regional Power | Cường quốc khu vực | Sửa gấp |
| Overseas | Hải ngoại | Sửa gấp |

**Evidence note:** These terms are present as Approved in `APPROVED_TERMS.md`. The reviewed register does not include term-level Decision IDs. For Coalition, commit `6655cfbfd1bb5c6eb69134a043d846313f6a6173` records application of the approved term, but an implementation commit alone is not treated as an independent formal approval record.

### TRACEABLE — 1 term

| English | Approved Vietnamese | Evidence |
|---|---|---|
| Crown Power | Quyền lực vương quyền | `CROWN_POWER_TERM.md` records Approved status and the term rationale; implementation history includes commits `3e61244827c565fcdb5b4031310b6d3217b3208d`, `07fe2fb826e207bf49d8d32176abb9c208b55cdd`, and merge commit `3f35ba3cb73fd494ddb910aadae9c098eb3a8713`. |

**Evidence limitation:** A distinct formal Decision ID was not located in the reviewed canonical register or term document. `TRACEABLE` describes the supporting documentation and implementation trail, not the presence of a Decision ID.

### CONFLICTING_RECORD — 2 terms

| English | Approved Vietnamese | Conflicting records |
|---|---|---|
| Imperial Circle | Đế khu | `APPROVED_TERMS.md` records Approved (2027-01-02), while `PATCH_07_REPORT.md` describes it as Draft/Pending and says it was not added to the approved register. |
| Circle Leader | Lãnh đạo Đế khu | `APPROVED_TERMS.md` records Approved (2027-01-02), while `PATCH_07_REPORT.md` describes it as Draft/Pending and says it was not added to the approved register. |

Relevant repository history includes commits `d79fd4ed929a41d1496fb7ba1dcfb0fc50e68528`, `ece241184ead67d678ab7e3c56dfdb703751d3aa`, and Patch 7 merge commit `c5b1dc4753f8aa3f6389612545cd0e40c637f613`. These establish repository changes, but the stale report remains a conflicting record and must be reconciled separately.

## Governance and change boundaries

1. This record implements the Project Owner's approval of the **31 / 1 / 2 / 0** evidence classification.
2. It does not change any Vietnamese translation, term lifecycle status, or the contents of `APPROVED_TERMS.md`.
3. It does not resolve the two Patch 7 documentation conflicts. Those remain explicitly open for a separate reconciliation action.
4. Missing term-level Decision IDs are recorded as an evidence limitation; none have been inferred or fabricated.
5. `REGISTER_ONLY`, `TRACEABLE`, `CONFLICTING_RECORD`, and `EVIDENCE_INCOMPLETE` are evidence classes, not replacements for lifecycle states such as Draft, Pending, Approved, Implemented, Validated, Accepted, or Released.

## Source records reviewed

- `documentation/localization/APPROVED_TERMS.md` — canonical approved terminology register.
- `documentation/localization/PATCH_07_REPORT.md` — Patch 7 implementation report; contains the stale Draft/Pending statements noted above.
- `documentation/localization/CROWN_POWER_TERM.md` — Crown Power term decision/rationale record.
