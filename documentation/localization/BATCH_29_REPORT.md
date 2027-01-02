# Lô 29: mục tiêu thuộc địa và can thiệp chiến tranh

**Status:** Đã dịch 6 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `set_colonial_charter_goal_select_charter`, `set_colonial_charter_goal_select_goal`
- `set_colonial_charter_goal_no_goals`, `set_colonial_charter_goal_no_subjects`
- `iw_intervene_in_war_no_countries`, `choose_war_to_intervene_in`

Giữ nguyên `@trigger_no!`, `[colonial_charter|e]`, `[colonial_charter_goal|e]`, `[subject|e]` và `[war|e]`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 231 trước / 225 sau; 6 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.350 trước / 138.344 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 6 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
