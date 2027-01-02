# Lô 60: danh mục và bộ lọc quyết định

**Status:** Đã dịch 14 nhãn/mô tả UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `DECISIONS_TAB`, `_LIST_EMPTY`, `_TOGGLE_CATEGORY_TOOLTIP`
- `DECISIONS_CATEGORY_FILTER_NAME`, `_DESC`
- `DECISIONS_DONE_HEADER`, `_DONE_TOOLTIP_DESC`, `_UNIQUE_HEADER`, `_LIST_TOOLTIP_EMPTY`
- `DECISION_CATEGORY_EXPANSION`, `_GOVERNMENT`, `_RELIGIOUS`, `_ECONOMY`, `_OTHER`

Giữ nguyên placeholder `$NAME$`; dùng nhất quán “quyết định” trong giao diện; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.589 trước / 1.575 sau; 14 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.133 trước / 138.119 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 14 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
