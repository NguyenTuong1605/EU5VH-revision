# Lô 47: tự động hóa bộ máy quan liêu và nội các

**Status:** Đã dịch 9 ứng viên exact-English và hiệu đính 2 nhãn nội các liên quan trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `AUTOMATED_SYSTEM_BUREAUCRACY`, `_DESC`, `_CLICK`
- `AUTOMATED_SYSTEM_CABINETMEMBERS`, `_DESC`, `_CLICK`
- `AUTOMATED_SYSTEM_CABINETACTIONS`, `_DESC`, `_CLICK`
- Hiệu đính nhất quán `AUTOMATED_SYSTEM_CABINET` và `_CLICK` từ “Tủ” sang “Nội các”.

Giữ nguyên `[bureaucracy|e]`, `[character|e]`, `[cabinet_seat|e]`, `[cabinet_action|e]` và `[cabinet_member|e]`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.694 trước / 1.685 sau; 9 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.238 trước / 138.229 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- 11 giá trị đã kiểm tra đều không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
