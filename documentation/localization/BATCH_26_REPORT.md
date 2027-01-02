# Lô 26: giao diện chính sách và tổ chức quốc tế

**Status:** Đã dịch 8 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `support_the_krstjani_monasteries_no_monasteries_tt`
- `POLICY_PICKER_ACTIVE_HEADER`
- `council_of_trent_withdraw_vote_locked_tt`
- `TAX_BASE_LEADER_COMPARISON`, `UNION_ECONOMICAL_BASE_COMPARED_TO_SENIOR_PARTNER`
- `POLICY_BIAS_PRINCE_SUPPORTS`, `POLICY_BIAS_VOTE_WITH_EMPEROR`, `POLICY_BIAS_VOTE_WITH_LEADER`

Giữ nguyên các scope, `[policy|e]`, `[tax_base|e]`, `[international_organization_leader_short|e]`, `[economical_base|e]`, `[senior_partner_scope.GetName]` và `$imperial_authority$`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 249 trước / 241 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.368 trước / 138.360 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
