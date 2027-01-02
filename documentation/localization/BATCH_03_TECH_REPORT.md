# Lô sửa lỗi mã hiển thị

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Dịch lại 527 chuỗi từ source v1.4.10 (121 file) thuộc nhóm: ngoặc vuông hỏng, thẻ định dạng `#...#!` không khớp, lời gọi dữ liệu không có trong source, biến `$...$` không tồn tại.
- Kiểm tự động mã, biến, icon, thẻ và `\n` của từng chuỗi với source.

## Khác biệt mã có chủ ý
- Lược đại từ sở hữu cho đúng tiếng Việt: `flavor_*`/chuỗi có `GetHerHis`, `GetHisHer` (3 chuỗi).
- `Select_CString(..., 'Their', 'Our')` đổi thành `'họ', 'chúng ta'` (chữ hiển thị).

## Còn lại
- `diplomacy_l_english.yml` (PR #34 đang sửa): `TOTAL_COST_OF_PEACE_REQUIREMENTS_T`, `GOOD_BAD_RATIO` vẫn hỏng thẻ định dạng; file này chưa được rà trong lô.
- Khoảng 226 chuỗi thiếu biến runtime so với source (tooltip mất số liệu).
- Khoảng 10.400 câu còn tiếng Anh (~278.000 từ, ước lượng theo heuristic).
- Chưa internal cross-check.
