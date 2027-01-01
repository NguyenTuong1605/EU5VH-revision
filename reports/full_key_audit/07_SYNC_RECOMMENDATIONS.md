# 07_SYNC_RECOMMENDATIONS.md

## Đề xuất triển khai

1. **Trả về bản source mới trước:** Lập scope theo `NEW_FILE`, ưu tiên UI/core/gameplay và DLC.
2. **Đồng bộ key mới:** Dịch theo source; phân loại `NEW_KEY` trước, không tự động ghép key thừa.
3. **Xác minh ứng viên đổi tên/thay thế:** Chỉ HIGH_CONFIDENCE sau reviewer; MEDIUM/LOW vào hàng đợi thủ công.
4. **Hiệu chỉnh kỹ thuật:** Xử lý biến, scope, tags, icon, placeholder và newline trước khi dịch lại nội dung.
5. **Key không còn:** Giữ archive cho đến phê duyệt; Viet-only không bị xóa dựa trên thiếu tên file.
6. **Nội dung thay đổi:** Soạn lại bản dịch từng key, không ghi đè machine/dự đoán.

Các bước trên không thực hiện thay đổi localization trong giai đoạn audit.
