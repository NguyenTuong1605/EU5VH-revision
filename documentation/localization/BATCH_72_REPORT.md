# Lô 72: điều khiển lệnh thuê Conquistador

**Status:** Đã dịch 5 nhãn/nội dung UI trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `CANCEL_CONQUISTADOR_COMMISSION`
- `CANCEL_CONQUISTADOR_COMMISSION_DESC`
- `CANCEL_ALL_CONQUISTADOR_COMMISSIONS`
- `CANCEL_ALL_CONQUISTADOR_COMMISSIONS_DESC`
- `NO_CONQUISTADOR_COMMISSIONS_TO_CANCEL`

Giữ nguyên tên vai trò “Conquistador” ở nhãn và toàn bộ token `[conquistador|e]` / `[conquistadors|e]` trong mô tả.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.511 trước / 1.506 sau; 5 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.055 trước / 138.050 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 5 giá trị không rỗng; protected-token multiset của từng mục khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt; `git diff --check` đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
