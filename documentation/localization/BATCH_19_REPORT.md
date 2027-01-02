# Lô 19: hành động khẩn cấp, Cải cách và biểu quyết

**Status:** Đã dịch 7 chuỗi trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `estate_emergency_action`, `estate_emergency_war_defender_discount`
- `sponsor_the_reformation`, `sponsor_the_reformation_tt`, `sponsor_the_reformation_no_movements`
- `council_of_trent_withdraw_vote`, `council_of_trent_withdraw_vote_desc`

Giữ nguyên `[country|e]`, `[movement|e]`, `[movement]`, `@trigger_no!` và `[policy|e]`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 285 trước / 278 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.404 trước / 138.397 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
