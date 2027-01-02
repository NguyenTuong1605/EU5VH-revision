# EU5VH — Glossary Schema

> **Phiên bản:** Draft v0.1  
> **Trạng thái tài liệu:** DRAFT  
> **Mốc nguồn:** `53fb23f02e3ea45beff5e84bbe0c3d936583f397`  
> **Mục đích:** Định nghĩa cấu trúc bản ghi và cách biểu đạt trạng thái; không phê duyệt thuật ngữ.

## 1. Nguyên tắc mô hình dữ liệu

Một bản ghi thuật ngữ phải tách biệt ba trục thông tin:

1. **Nội dung thuật ngữ:** thuật ngữ gốc, bản dịch và phân nhóm.
2. **Lifecycle status:** trạng thái quản trị thuật ngữ (ví dụ Approved).
3. **Evidence classification:** mức độ truy nguyên căn cứ (ví dụ REGISTER_ONLY).

Không được dùng evidence classification để thay đổi lifecycle status. Một mục có thể đồng thời là `Approved` và `REGISTER_ONLY` hoặc `Approved` và `CONFLICTING_RECORD`.

## 2. Cấu trúc bản ghi

| Trường | Bắt buộc | Mô tả |
|---|---|---|
| `term_id` | Có khi định danh chính thức | Mã ổn định, duy nhất; không tự cấp trong bản hợp nhất nếu chưa có quy tắc cấp mã được duyệt. |
| `english_term` | Có | Thuật ngữ tiếng Anh đúng như nguồn chuẩn. |
| `vietnamese_term` | Có | Bản dịch được ghi trong sổ chuẩn. |
| `source_group` | Có | Nhóm nguồn nguyên trạng, ví dụ Group 1, Group 2, Sửa gấp, Patch 7, Crown Power. |
| `lifecycle_status` | Có | Trạng thái vòng đời được ghi nhận trong nguồn có thẩm quyền. |
| `evidence_classification` | Có | Phân loại mức độ bằng chứng. |
| `approval_date` | Nếu nguồn có | Ngày duyệt đúng như sổ chuẩn; không suy đoán ngày. |
| `decision_id` | Nếu được xác minh | Mã quyết định có bằng chứng trực tiếp; nếu không có, ghi “Not located / not verified”, không tự tạo. |
| `source_records` | Có | Đường dẫn/tên hồ sơ và mốc commit hoặc phiên bản dùng để truy nguyên. |
| `conflict_note` | Khi có xung đột | Mô tả chính xác các hồ sơ bất tương thích, không tự hòa giải. |
| `notes` | Không | Ghi chú phạm vi hoặc ranh giới nghĩa có nguồn hỗ trợ. |

## 3. Giá trị chuẩn cho lifecycle status

Các giá trị dưới đây phản ánh từ vựng quản trị hiện hành; việc liệt kê không tự chuyển trạng thái bất kỳ mục nào.

| Giá trị | Ý nghĩa |
|---|---|
| `IDEA` | Ý tưởng, chưa thành đề xuất chính thức. |
| `DRAFT` | Bản nháp đang được xây dựng. |
| `PENDING` | Chờ Project Owner xem xét/quyết định. |
| `APPROVED` | Được Project Owner phê duyệt. |
| `REJECTED` | Đã bị bác bỏ. |
| `DEPRECATED` | Không còn khuyến nghị dùng làm chuẩn hiện hành. |
| `SUPERSEDED` | Được thay thế bởi quyết định/phiên bản mới có căn cứ. |

Các trạng thái công việc và tài liệu như `COMMISSIONED`, `IMPLEMENTED`, `VALIDATED`, `ACCEPTED`, `RELEASED` thuộc vòng đời thực hiện/kiểm định, không phải giá trị thay thế cho trạng thái thuật ngữ.

## 4. Giá trị chuẩn cho evidence classification

| Giá trị | Điều kiện sử dụng | Không được suy diễn |
|---|---|---|
| `REGISTER_ONLY` | Có mục trong sổ thuật ngữ đã duyệt; chưa tìm thấy hồ sơ quyết định độc lập gắn trực tiếp. | Không có nghĩa là thuật ngữ chưa được duyệt. |
| `TRACEABLE` | Có tài liệu hoặc lịch sử thay đổi hỗ trợ truy nguyên thuật ngữ và trạng thái. | Không tự tạo Decision ID hoặc khẳng định có quyết định riêng nếu nguồn không chứng minh. |
| `CONFLICTING_RECORD` | Hai hay nhiều hồ sơ có thông tin trạng thái không tương thích. | Không tự chọn hồ sơ để sửa hoặc xóa xung đột. |
| `EVIDENCE_INCOMPLETE` | Có dấu vết liên quan nhưng chưa đủ để xác lập nguồn gốc/trạng thái. | Không được tự nâng thành TRACEABLE hoặc REGISTER_ONLY nếu chưa có đánh giá. |

## 5. Quy tắc ghi dữ liệu thiếu

- Không biết/không tìm thấy Decision ID: ghi `Not located` hoặc `Not verified`; không để trống theo cách khiến người đọc hiểu là không cần thiết.
- Không có ngày trong nguồn: ghi `Not recorded`; không suy đoán.
- Không có xung đột: ghi `None identified` nếu cần biểu diễn rõ.
- Không được điền định nghĩa, domain, ví dụ, biến thể hoặc từ cấm chỉ bằng suy luận ngôn ngữ.
- Giữ nguyên nhãn nhóm nguồn; không tái phân nhóm vì tiện trình bày.

## 6. Quy tắc kiểm tra tính hợp lệ

Một bản ghi chỉ hợp lệ khi:
1. Có English term và Vietnamese term đối chiếu được với nguồn chuẩn.
2. Source group được giữ nguyên.
3. Lifecycle status có nguồn cụ thể.
4. Evidence classification có mô tả căn cứ.
5. Decision ID chỉ xuất hiện khi được xác minh.
6. Mọi xung đột hồ sơ được ghi rõ và không bị làm phẳng thành một trạng thái duy nhất.
7. Thay đổi bản dịch hoặc lifecycle status có tham chiếu quyết định Project Owner mới; cập nhật bản ghi không tự tạo ra quyết định đó.

## 7. Quan hệ nguồn

- `APPROVED_TERMS.md` là sổ chuẩn hiện hành cho danh sách và bản dịch đã duyệt.
- `TERMINOLOGY_EVIDENCE_RECONCILIATION.md` là hồ sơ phân loại bằng chứng được Project Owner phê duyệt.
- `MASTER_GLOSSARY.md` là bản hợp nhất Draft, không thay thế hai nguồn trên.
- Hồ sơ chuyên biệt và báo cáo Batch là nguồn truy nguyên bổ sung; khi mâu thuẫn, phải ghi nhận xung đột và xin quyết định, không tự sửa ngược nguồn chuẩn.

**Trạng thái:** DRAFT v0.1 — chờ Project Owner review/approval.
