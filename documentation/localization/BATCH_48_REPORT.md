# Lô 48: tín dụng và tự động mở rộng

**Status:** Đã dịch 9 nhãn/mô tả tự động hóa trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATED_SYSTEM_CREDIT`, `_DESC`, `_CLICK`
- `AUTOMATED_SYSTEM_EXPANDBUILDINGS`, `_DESC`, `_CLICK`
- `AUTOMATED_SYSTEM_EXPANDRGO`, `_DESC`, `_CLICK`

Giữ nguyên `[loans|e]`, `[government_bonds|e]`, `[building|e]`, `[rgo|e]` và `[location|e]`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.685 trước / 1.676 sau; 9 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.229 trước / 138.220 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 9 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
