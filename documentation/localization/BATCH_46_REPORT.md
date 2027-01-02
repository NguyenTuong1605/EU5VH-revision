# Lô 46: mô tả bộ lọc tự động hóa

**Status:** Đã dịch 8 mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATION_FILTER_ADVANCES_DESC`
- `AUTOMATION_FILTER_DIPLOMACY_DESC`
- `AUTOMATION_FILTER_ECONOMY_DESC`
- `AUTOMATION_FILTER_EXPANSION_DESC`
- `AUTOMATION_FILTER_GOVERNMENT_DESC`
- `AUTOMATION_FILTER_MILITARY_DESC`
- `AUTOMATION_FILTER_PRODUCTION_DESC`
- `AUTOMATION_FILTER_SOCIETY_DESC`

Không thay đổi key, source hay token.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.702 trước / 1.694 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.246 trước / 138.238 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
