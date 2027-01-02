# Lô sửa biến runtime bị thiếu

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Dịch lại 236 chuỗi thiếu biến runtime so với source v1.4.10 (chủ yếu tooltip trong `effects`).
- Sửa 11 khóa `END_OF_TIME_*` để ghép đúng vào câu "cho đến khi ...".
- Kiểm tự động mã, biến, icon, thẻ và `\n` của 236 chuỗi: khớp source.

## Lưu ý
- Không sửa `diplomacy_l_english.yml` để tránh xung đột với PR #34; các chuỗi thiếu biến trong file này (14) và hai chuỗi hỏng mã sẽ sửa sau khi #34 được merge.

## Còn lại
- Câu còn tiếng Anh và việc rà văn phong chưa làm.
- Chưa internal cross-check.
