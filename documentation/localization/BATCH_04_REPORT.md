# Lô 4: chính trị, tài chính, đẳng cấp và viễn chinh

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 42 khóa khái niệm trong `game_concepts_l_english.yml` thuộc nhóm:
- Phương ngữ phụng vụ và phương ngữ triều đình.
- Văn hóa/tôn giáo đẳng cấp.
- Trái phiếu chính phủ, lãi suất trái phiếu, ngân hàng trung ương, uy tín tín dụng.
- Ảnh hưởng chính trị và hôn ước.
- Cường quốc khu vực, trung đoàn tư nhân, mục tiêu hiến chương thuộc địa.
- Chinh phục, căng thẳng tình thế, viễn chinh và điểm cường quốc.

## Thuật ngữ

Các thuật ngữ mới trong lô này vẫn là **Draft/Pending** trừ khi đã có trong `APPROVED_TERMS.md`:
- Liturgical Dialect = Phương ngữ phụng vụ
- Court Dialect = Phương ngữ triều đình
- Estate Culture/Religions = Văn hóa/Tôn giáo đẳng cấp
- Government Bond = Trái phiếu chính phủ
- Bond Interest = Lãi suất trái phiếu
- Central Bank = Ngân hàng trung ương
- Creditworthiness = Uy tín tín dụng
- Political Influence = Ảnh hưởng chính trị
- Betrothed/Betroth/Betrothing = Đã đính ước/Đính ước/Đang đính ước
- Private Regiment = Trung đoàn tư nhân
- Colonial Charter Goal = Mục tiêu hiến chương thuộc địa
- Conquest = Chinh phục
- Situation Tension = Căng thẳng
- Expedition = Viễn chinh

Các thuật ngữ đã được Project Owner duyệt được giữ theo tài liệu hiện tại, bao gồm `Regional Power` = Cường quốc khu vực và `Great Power` = Cường quốc.

## Kiểm tra

- 42/42 khóa khớp exact dictionary dịch đã kiểm tra.
- 42/42 value thay đổi: 0 lệch scope/variable, newline, icon, dollar placeholder hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM có; CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa duyệt thêm thuật ngữ mới vào `APPROVED_TERMS.md`.
- Chưa xử lý các mô tả hoặc nhãn ngoài 42 key được inventory.
