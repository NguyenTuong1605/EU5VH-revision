# Lô sửa biến runtime bị thiếu

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Dịch lại 250 chuỗi thiếu biến runtime so với source v1.4.10 (chủ yếu tooltip trong `effects`).
- Sửa 11 khóa `END_OF_TIME_*` để ghép đúng vào câu "cho đến khi ...".
- Kiểm tự động mã, biến, icon, thẻ và `\n` của 250 chuỗi: khớp source.

## Lưu ý
- Có sửa `diplomacy_l_english.yml` (gồm `GOOD_BAD_RATIO`); PR #34 cũng sửa file này, có thể xung đột khi merge.

## Còn lại
- `TOTAL_COST_OF_PEACE_REQUIREMENTS_T` vẫn hỏng thẻ định dạng.
- Câu còn tiếng Anh và việc rà văn phong chưa làm.
- Chưa internal cross-check.
