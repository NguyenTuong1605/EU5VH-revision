# Lô 63: giao diện tập hợp lính đánh thuê

**Status:** Đã dịch 7 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTO_GATHER_BUTTON`, `_MERCENARY_ARMY`, `_MERCENARY_NAVY`
- `AUTO_GATHER_NO_CAPTAIN`, `_NO_FREE_CAPTAIN`, `_SHIFT_DESC`, `_TT_HEADER`

Giữ nguyên `@trigger_no!`, `[mercenary|e]`, các biến tên/địa điểm và thẻ tooltip; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.562 trước / 1.555 sau; 7 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.106 trước / 138.099 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 7 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
