# Lô 2b-2: giao diện ngoại giao (`diplomacy`)

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Dịch key còn tiếng Anh và thay thuật ngữ cũ (thuộc quốc, tông chủ, bảo đảm) trong `diplomacy_l_english.yml`.
- Giữ nguyên các key chỉ có biến, chuỗi Latin `Oderint dum metuant!`.
- Sửa tên khái niệm (ảnh hưởng toàn game, chưa duyệt theo nhóm): Naval Range = Tầm hoạt động hải quân; Treasury = Ngân khố; Tariffs = Thuế quan; Occupied = Bị chiếm đóng; Betrothal = Hôn ước (thay "Hứa hôn" của lô 2b-1 vì cần danh từ).

## Kiểm tra
- Source và bản Việt: cùng 253.403 key.
- Internal cross-check bằng một phiên AI phụ, một lượt; đã sửa các lỗi nêu ra. Theo ORG-002/003: **Independent Review Unavailable**. Các sửa sau lượt này chỉ được kiểm tự động.

## Chưa làm
- Chưa rà chất lượng các key `diplomacy` đã có bản dịch cũ, ngoài các key chứa thuật ngữ cũ.
