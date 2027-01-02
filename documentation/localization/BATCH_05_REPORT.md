# Lô 5: tôn giáo, văn hóa và dị giáo

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 30 khóa khái niệm trong `game_concepts_l_english.yml` thuộc nhóm:
- Dòng tu, loại dòng tu, nhiệt tâm, ơn gọi, cơ sở và vị thế dòng tu.
- Văn hóa thứ cấp, văn hóa đồ họa, dân tộc.
- Văn hóa bị phân biệt đối xử, phân biệt đối xử và sự phân biệt đối xử.
- Dị giáo và ngoại đạo.

## Thuật ngữ

Tất cả thuật ngữ mới trong Lô 5 đều là **Draft/Pending** và chưa được Project Owner duyệt:
- Religious Order = Dòng tu
- Religious Order Type = Loại dòng tu
- Zeal = Nhiệt tâm
- Calling = Ơn gọi
- Holding = Cơ sở
- Standing = Vị thế
- Secondary Culture = Văn hóa thứ cấp
- Graphical Culture = Văn hóa đồ họa
- Ethnicity = Dân tộc
- Discriminated Culture = Văn hóa bị phân biệt đối xử
- Discriminate = Phân biệt đối xử
- Discrimination = Sự phân biệt đối xử
- Heresy = Dị giáo
- Heathenry = Ngoại đạo

Chưa ghi thuật ngữ nào trong lô này vào `APPROVED_TERMS.md`.

## Kiểm tra

- 30/30 khóa khớp exact dictionary dịch đã kiểm tra.
- 30/30 value thay đổi: 0 lệch scope/variable, newline, icon, dollar placeholder hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM có; CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa duyệt thêm thuật ngữ mới vào `APPROVED_TERMS.md`.
- Chưa xử lý các mô tả hoặc nhãn ngoài 30 key được inventory.
