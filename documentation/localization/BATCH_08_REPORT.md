# Lô 8: thị trường, biến động mở rộng và tác động tài sản

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 7 khóa trong `game_concepts_l_english.yml`:
- Trade Order short / Orders short.
- Expansion Volatility và mô tả rủi ro giá khi mở rộng công trình.
- Wealth Impact và mô tả thu-chi của đẳng cấp.
- Supply Weight alias trỏ đến Unit Weight description.

## Thuật ngữ

Các thuật ngữ mới trong Lô 8 là Draft/Pending:
- Trade Order = Lệnh / Các lệnh
- Expansion Volatility = Độ biến động mở rộng
- Wealth Impact = Tác động tài sản

Unit Weight giữ theo quyết định Draft/Pending trước đó.

## Kiểm tra

- 7/7 khóa khớp exact dictionary dịch đã kiểm tra.
- 7/7 value: 0 lệch scope/variable, newline, dollar placeholder, icon hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM có; CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa duyệt thêm thuật ngữ mới vào `APPROVED_TERMS.md`.
