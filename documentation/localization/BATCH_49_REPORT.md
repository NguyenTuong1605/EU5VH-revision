# Lô 49: mục tiêu cải thiện quan hệ

**Status:** Đã dịch 8 chuỗi UI ngoại giao trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATE_DIPLO_IMPROVE_OPINION`, `_TOOLTIP`
- `AUTOMATE_DIPLO_IMPROVE_RELATIONS_POOL`, `_TOOLTIP`, `_ADD`, `_REMOVE`, `_LIST_HEADER`, `_EMPTY`

Chọn “cải thiện quan hệ” nhất quán với cách dùng hiện có trong nội dung ngoại giao; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.676 trước / 1.668 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.220 trước / 138.212 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; không có protected-token lệch trong lô.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
