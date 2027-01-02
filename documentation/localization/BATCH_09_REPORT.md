# Lô 9: thủ đô lịch sử, tình báo và quyền lực vương miện

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 6 khóa trong `game_concepts_l_english.yml`:
- Historical Capital(s) = Thủ đô lịch sử / Các thủ đô lịch sử.
- Historical Capital description.
- Crown Power = Quyền lực vương miện.
- Intelligence Fog = Sương mù tình báo.
- Intelligence Fog description.

## Thuật ngữ

Các thuật ngữ mới trong Lô 9 được ghi Draft/Pending:
- Historical Capital = Thủ đô lịch sử
- Intelligence Fog = Sương mù tình báo

Crown Power được giữ theo từ đã được chấp thuận trong Batch trước: “Quyền lực vương miện”.

## Kiểm tra

- 6/6 khóa khớp exact dictionary dịch đã kiểm tra.
- 6/6 value: 0 lệch scope/variable, newline, dollar placeholder, icon hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM có; CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa duyệt thêm thuật ngữ mới vào `APPROVED_TERMS.md`.
- Các i-token spy/network không thay đổi.
