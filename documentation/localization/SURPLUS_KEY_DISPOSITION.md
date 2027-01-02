# Key thừa: phân loại và disposition

**Ngày:** 2027-01-02  
**Trạng thái:** Đã lập phân loại theo manifest; reviewer Tuong pending. Không phải phê duyệt phát hành.

## Nguồn và phạm vi đối chiếu

- 2.468 key từ các dòng `extra_target` trong `semantic-key-audit.csv` (93 file), được tổng hợp trong `semantic-key-extra-by-file.csv`. Đây là inventory đối chiếu lịch sử, không phải số key thừa hiện còn trong target.
- 41 key trong `events/diplomacy/grand_embassy_l_english.yml` tại target baseline `6d3c89da57b0a1f718e7c0f3cd10a52b6685730c`.
- Source đối chiếu là manifest v1.4.10, commit `f00d85d3c54c3f138d0034020319c7b53dc58815`, gồm 584 file.

## Kết quả phân loại

| Tập | Alias/khóa đã chuyển | Nội dung mới hợp lệ | Lỗi thời/ngoài scope | Disposition |
|---|---:|---:|---:|---|
| 2.468 key trong file đối chiếu | 143 | 0 | 2.325 | Chỉ giữ alias ở đường dẫn canonical trong manifest; loại khóa không có trong source v1.4.10 |
| 41 key trong file target-only | 31 | 0 | 10 | Không giữ file cũ; 31 khóa giữ tại file canonical, 10 khóa loại khỏi target v1.4.10 |
| **Tổng 2.509 key** | **174** | **0** | **2.335** | **Không thêm key ngoài manifest** |

**Alias** ở đây nghĩa là exact key tồn tại trong file khác thuộc manifest hiện hành và có target tại đường dẫn canonical đó; không có nghĩa là sao chép lại nội dung cũ. Cả 174 alias đều đã có target ở đường dẫn canonical. **Lỗi thời/ngoài scope** nghĩa là key không xuất hiện trong bất kỳ file nào của manifest source v1.4.10. Không có key nào được xác nhận là nội dung mới hợp lệ: không tìm thấy ngoại lệ scope được duyệt, và bộ key lỗi thời khớp chính xác với 2.335 mục `removed_keys` trong `MIGRATION_REPORT.json`.

## Trạng thái hiện tại và giới hạn review

Snapshot audit hiện tại có 584/584 file, 0 file thừa, 0 key thừa. 2.468 dòng lịch sử không còn ở đường dẫn target cũ; các alias đang nằm ở đường dẫn canonical. File 41 key đã bị loại khỏi active target theo quyết định scope trước đó; review này xác nhận kết quả: không phục hồi file, không chép nội dung cũ, giữ 31 khóa canonical và không đưa 10 khóa ngoài manifest trở lại.

Chi tiết từng key, đường dẫn source/target canonical, evidence và trạng thái reviewer nằm trong [surplus-key-disposition.csv](./surplus-key-disposition.csv). CSV có 2.509 dòng; reviewer Tuong được ghi `PENDING` ở từng dòng. Các disposition là phân loại theo đối chiếu exact key/manifest, chờ reviewer xác nhận. Nếu muốn thêm nội dung ngoài manifest, cần quyết định scope riêng.
