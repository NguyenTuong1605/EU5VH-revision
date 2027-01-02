# Lô 58: tùy chọn tự động hóa ngoại giao

**Status:** Đã dịch 12 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATE_DIPLO_CAPACITY_RESERVE_LABEL`, `_TOOLTIP`
- `AUTOMATE_DIPLO_DIPLOMAT_RESERVE_LABEL`, `_TOOLTIP`
- `AUTOMATE_DIPLO_SEND_GIFTS`, `_TOOLTIP`
- `AUTOMATE_DIPLO_CURRY_FAVORS`, `_TOOLTIP`
- `AUTOMATE_DIPLO_ROYAL_MARRIAGES`, `_TOOLTIP`
- `AUTOMATE_DIPLO_SUBJECTS`, `_TOOLTIP`

Dùng nhất quán các cách dịch “thuộc quốc”, “cải thiện quan hệ”, “ân huệ”; giữ nguyên `[diplomatic_capacity|e]` và `[diplomats|e]`.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.615 trước / 1.603 sau; 12 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.159 trước / 138.147 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 12 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
