# Lô 37: đơn vị thời gian hành hương

**Status:** Đã dịch 1 đơn vị hiển thị trong `actions_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `PILGRIMAGE_HOLY_SITE_TRAVEL_MONTHS`: dịch đơn vị “months” thành “tháng”; giữ nguyên `$MONTHS|0$`.
- Các nhãn địa danh Shugo Mutsu, Dewa, Wakasa và Iki được giữ nguyên vì là tên riêng, không phải văn xuôi cần dịch.

## Kiểm tra lô

- `actions_l_english.yml`: 1.384 key trước / 1.384 sau.
- Exact nonempty English matches trong file: 184 trước / 183 sau; 1 mục dịch, 4 tên riêng giữ nguyên.
- Exact nonempty source-target matches còn lại toàn bộ: 138.303 trước / 138.302 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Giá trị sau dịch không rỗng; chữ ký placeholder/protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 13 protected-token findings chưa duyệt ở các key khác; 0 empty chưa duyệt và 0 key thiếu.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt; không tự phê duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
