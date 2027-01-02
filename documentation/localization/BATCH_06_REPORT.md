# Lô 6: họ đơn vị và loại bộ máy hành chính

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 7 khóa trong `game_concepts_l_english.yml`:
- Unit Family / Unit Families = Họ đơn vị / Các họ đơn vị.
- Unit Family description = mô tả giới hạn tuyển quân theo họ.
- Supply Weight / alias = Trọng lượng đơn vị.
- Bureaucracy Type / description = Loại bộ máy hành chính / mô tả bản thiết kế bộ máy.

## Thuật ngữ

Các thuật ngữ mới trong Lô 6 là **Draft/Pending**:
- Unit Family = Họ đơn vị
- Bureaucracy Type = Loại bộ máy hành chính
- Unit Weight = Trọng lượng đơn vị

Chưa ghi các thuật ngữ này vào `APPROVED_TERMS.md`.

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
- Các i-token như `@morale!`, `@army_tradition!`, `@navy_tradition!` không dịch.
