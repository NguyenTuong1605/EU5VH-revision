# Lô 3: kinh tế, thuế quan, di cư và dân cư

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

Dịch 49 khóa khái niệm kinh tế/dân cư trong `game_concepts_l_english.yml`:
- GDP bình quân đầu người: tên và mô tả.
- Tỷ lệ thuế và mức thiết lập công trình.
- Chế độ nô lệ; di cư đi/nhập cư đến; di cư thuộc địa; sức hút di cư; tăng trưởng dân số.
- Chuyển nhượng thương nhân; trọng lượng đơn vị.
- Thuế quan nhập khẩu/xuất khẩu; trợ giá nhập khẩu/xuất khẩu; miễn trừ thuế quan; cấm vận và các dạng số nhiều/dạng tham gia.

## Thuật ngữ

Các thuật ngữ dưới đây là **Draft/Pending** và chưa được Project Owner duyệt:
- GDP per capita = GDP bình quân đầu người
- Tax Ratio = Tỷ lệ thuế
- Establishment = Mức độ thiết lập
- Slavery = Chế độ nô lệ
- Emigrated = Di cư đi
- Immigrated = Nhập cư đến
- Migration = Di cư
- Colonial Migration = Di cư thuộc địa
- Migration Attraction = Sức hút di cư
- Population Growth = Tăng trưởng dân số
- Merchant Transfer = Chuyển nhượng thương nhân
- Unit Weight = Trọng lượng đơn vị
- Import Tariff = Thuế quan nhập khẩu
- Export Tariff = Thuế quan xuất khẩu
- Tariff = Thuế quan
- Subvention = Trợ giá
- Tariff Exemption = Miễn trừ thuế quan
- Embargo = Cấm vận
- Embargoed = Bị cấm vận
- Embargoing = Đang cấm vận

Chỉ các thuật ngữ đã có trong `APPROVED_TERMS.md` mới được ghi Approved. Trong Lô 3, Approved Terms được tôn trọng cho các khái niệm liên quan: `Country`, `Location`, `Region/Area`, `Pops`, `Estate/Subject` chỉ khi đã được Approved trong tài liệu.

## Kiểm tra kỹ thuật

- 49/49 khóa khớp exact với dictionary dịch đã kiểm tra.
- 49/49 key thay đổi: 0 lệch scope/variable, newline, icon, dollar placeholder hoặc escape quote với source.
- `game_concepts_l_english.yml`: 2.218 entry; 0 parse error; 0 duplicate key.
- UTF-8 BOM: có.
- Dòng kết thúc: CRLF toàn file; không có bare LF.
- Không sửa `source/`.
- Không thay đổi thứ tự key, comment hoặc tập key.
- Chưa thử trong game.

## Ngoài phạm vi

- Chưa dịch các nhóm term kinh tế/chính trị chưa được duyệt ngoài 49 key này.
- Chưa cập nhật `APPROVED_TERMS.md` với các thuật ngữ mới của Batch 3.
- Chưa sửa các mô tả kế thừa khác trong cùng họ economy nếu không thuộc 49 key mục tiêu.
