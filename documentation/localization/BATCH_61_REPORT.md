# Lô 61: hướng dẫn tab và thao tác quyết định

**Status:** Đã dịch 6 chuỗi UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `TAB_TOOLTIP_CONTENT_TITLE`, `_CONTENT_TEXT`
- `TAB_TOOLTIP_DECISIONS_TITLE`, `_DECISIONS_TEXT`
- `DECISION_LEFT_CLICK_PERFORM`
- `DECISION_ALREADY_IN_PROGRESS`

Giữ nguyên placeholder `[Player.GetAdjectiveWithNoTooltip]` và `[decision|e]`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.575 trước / 1.569 sau; 6 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.119 trước / 138.113 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 6 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
