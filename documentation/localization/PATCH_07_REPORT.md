# Patch 7: HRE, vòng đế quốc và khế ước thừa kế

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 19 khóa trong `game_concepts_l_english.yml` thuộc:
- Decision(s), Subsidies.
- Chivalric Order(s).
- Imperial Circle(s), Circle Leader(s), Circle Satisfaction.
- Inheritance Contract(s).

## Thuật ngữ

Các thuật ngữ mới trong Patch 7 là **Draft/Pending**:
- Decision(s) = Quyết định/Các quyết định
- Subsidies = Các khoản trợ cấp
- Chivalric Order = Dòng Hiệp sĩ
- Imperial Circle = Vòng đế quốc
- Circle Leader = Lãnh đạo vòng
- Circle Satisfaction = Sự hài lòng của vòng
- Inheritance Contract = Khế ước thừa kế

Chưa ghi các thuật ngữ này vào `APPROVED_TERMS.md`.

## Kiểm tra

- 19/19 khóa khớp exact dictionary dịch đã kiểm tra.
- 19/19 value thay đổi: 0 lệch scope/variable, newline, dollar placeholder, icon hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM có; CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa duyệt thêm thuật ngữ mới vào `APPROVED_TERMS.md`.
- Chưa xử lý các mô tả hoặc nhãn HRE ngoài 19 key được chọn.
