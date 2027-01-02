# Lô 65: điều hướng và tài khoản

**Status:** Đã dịch 9 nhãn UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATION_FILTER_TOGGLE_CATEGORY`, `AUTOMATION_PANEL_FILTER_CATEGORY_NAME`
- `CLOSE_TIMELINE_MODE`, `GAME_RULES_OPEN_WINDOW`
- `GOTO_GOVERNMENT`, `GO_TO_TRADING`
- `CREATE_ACCOUNT`, `LOGIN`, `LOGOUT`

Không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.550 trước / 1.541 sau; 9 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.094 trước / 138.085 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 9 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
