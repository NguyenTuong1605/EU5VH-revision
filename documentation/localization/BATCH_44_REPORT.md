# Lô 44: cảnh báo quyết định và bảng hoài bão

**Status:** Đã dịch 6 chuỗi UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `ALERT_CAN_TAKE_GENERIC_DECISION_TITLE`, `ALERT_CAN_TAKE_GENERIC_DECISION_TOOLTIP`
- `ALERT_CAN_TAKE_UNIQUE_DECISION_TITLE`, `ALERT_CAN_TAKE_UNIQUE_DECISION_TOOLTIP`
- `AMBITIONS_TAB_TEXT`, `AMBITIONS_TAB_TT_TEXT`

Giữ nguyên `[decisions|e]` và `[ambitions|e]`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.716 trước / 1.710 sau; 6 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.260 trước / 138.254 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 6 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
