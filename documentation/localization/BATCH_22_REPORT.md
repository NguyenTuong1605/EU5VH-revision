# Lô 22: thuế và yêu cầu hỗ trợ từ đẳng cấp

**Status:** Đã dịch 7 nhãn trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `extraordinary_taxes`, `EXTRAORDINARY_TAXES_T`, `extraordinary_taxes_cooldown`
- `estate_emergency_favor_cooldown`
- `ask_clergy_for_legitimacy`, `ask_nobility_for_diplomats`, `ask_burghers_for_loan`

Không thay đổi key, source hay token.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 264 trước / 257 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.383 trước / 138.376 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
