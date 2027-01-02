# Lô 45: danh mục bộ lọc tự động hóa

**Status:** Đã dịch 8 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATION_FILTER_ADVANCES_NAME`
- `AUTOMATION_FILTER_DIPLOMACY_NAME`
- `AUTOMATION_FILTER_ECONOMY_NAME`
- `AUTOMATION_FILTER_EXPANSION_NAME`
- `AUTOMATION_FILTER_GOVERNMENT_NAME`
- `AUTOMATION_FILTER_MILITARY_NAME`
- `AUTOMATION_FILTER_PRODUCTION_NAME`
- `AUTOMATION_FILTER_SOCIETY_NAME`

Giữ nguyên 8 icon panel tương ứng (`@...!`); không đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.710 trước / 1.702 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.254 trước / 138.246 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; chữ ký icon/protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
