# Lô 36: ngoại giao Andorra và điều kiện lãnh đạo Ireland

**Status:** Đã dịch 5 nhãn/tooltip trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `IRE_high_kingship_f_leader_tt`, `IRE_lordship_of_ireland_f_leader_tt`
- `mediate_co_princes`, `mediate_co_princes_desc`, `mediate_co_princes_active`

Giữ nguyên mọi scope, tên tổ chức/vùng và token định dạng `#Y`/`#!`. Không thay đổi key hay source.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 189 trước / 184 sau; 5 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.308 trước / 138.303 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 5 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
