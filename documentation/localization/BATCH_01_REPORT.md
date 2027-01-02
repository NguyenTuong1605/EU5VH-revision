# Lô 1: lãnh thổ và quốc gia

**Status:** Implemented, chưa Validated; chưa thử trong game.

## Đã làm
- Key khái niệm nhóm 1; key còn tiếng Anh có chứa thuật ngữ viết hoa.
- Đổi "khu vực" thành "vùng" ở key giao diện, cơ chế và cạnh [ShowRegionName].
- Internal cross-check (không phải Independent Review theo ORG-002/003): một phiên AI phụ rà 220 key; các phát hiện trong phạm vi đã được sửa theo đánh giá của người thực hiện. Các sửa sau rà soát chưa được rà lại.

## Chưa làm
- Rà toàn bộ key dùng thuật ngữ viết thường trong câu văn.
- Rà các câu "in the region" còn dùng "khu vực".

## Vấn đề ngoài phạm vi, cần xử lý ở nhóm sau
- `game_concept_union` = "Công đoàn" (sai nghĩa).
- `game_concept_control` = "Điều khiển".
- "Vùng trung tâm" / "vùng lõi" lệch với "Vùng cốt lõi".
- Tên khái niệm `owned`, `controlled` ("Thuộc sở hữu", "Được kiểm soát") khó ghép câu.
