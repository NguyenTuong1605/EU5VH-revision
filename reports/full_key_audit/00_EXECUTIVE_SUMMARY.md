# 00_EXECUTIVE_SUMMARY.md

## Kết quả audit

- Repository: `NguyenTuong1605/EU5VH-revision`
- Branch: `main`
- Commit SHA: `a14427c2652454f8aa5394ec22aa91163ed1184b`
- Thời điểm: `2026-12-31T06:11:23.036984+00:00`
- Source: EU5 v1.4.10
- Viet hóa: bản cũ EU5 v1.2.4

## Quy mô thực tế

- Tệp source đã quét: **584**
- Tệp Việt hóa đã quét: **518**
- Tệp trùng đường dẫn: **517**
- Tệp chỉ có trong source: **67**
- Tệp chỉ có trong Việt hóa: **1**
- Tệp trùng blob: **50**
- Tệp trùng đường dẫn có blob thay đổi: **467**
- Key source duy nhất đã phân tích: **253404**
- Key Việt hóa duy nhất đã phân tích: **220970**
- Key thiếu: **27651**
- Key thừa: **2468**
- Ứng viên đổi tên/thay thế: **4753**
  - HIGH_CONFIDENCE: **1002**
  - MEDIUM_CONFIDENCE: **2342**
  - LOW_CONFIDENCE: **1409**
- Sai khác kỹ thuật: **6300 dòng/key-loại**

## Phân loại file

- NEW_FILE: **67**
- REMOVED_FILE: **1**
- UNCHANGED blob: **50**
- MODIFIED_VALUE blob: **467**

Nhóm source-only:
- Colonization: **2** tệp
- Decisions: **17** tệp
- Events: **33** tệp
- Gameplay/general: **11** tệp
- Location names: **3** tệp
- Religion: **1** tệp

## Sai khác kỹ thuật theo loại

- DOLLAR_PLACEHOLDER: **830**
- ESCAPED_QUOTE: **3**
- FORMAT_TAG: **609**
- ICON: **53**
- NEWLINE: **188**
- QUOTE_STRUCTURE: **1422**
- SCOPE_OR_VARIABLE: **3195**

## Rủi ro quan trọng

- Tổng key thiếu/thừa không chứng minh một key thừa tương ứng với một key thiếu.
- Tệp Việt hóa-only có thể chứa key cần kiểm tra cross-file trước khi archive/loại bỏ.
- Value similarity không thể kết luận chính xác bằng dịch máy vì cặp giá trị là English vs Vietnamese.
- Các dòng không theo parser thông thường được đưa vào hàng đợi thủ công.
- Không có duplicate key trong bộ phân tích: **0** bản ghi trùng.

## Thứ tự triển khai

1. Hiệu chỉnh sai khác kỹ thuật bắt buộc.
2. Xác minh HIGH_CONFIDENCE rồi MEDIUM_CONFIDENCE.
3. Bổ sung NEW_FILE/NEW_KEY theo source.
4. Kiểm tra REMOVED_FILE và REMOVED_KEY cross-file.
5. Đánh giá MODIFIED_VALUE và các trường UNCERTAIN.

## Phương pháp và giới hạn

- Đọc `.yml` relative-path; UTF-8/UTF-8-BOM.
- Parser regex dòng: key ở cột 0, header `l_english`.
- Key duplicate được ghi nhận; không tự động sửa.
- Phát hiện candidate chỉ trong cùng file, kết hợp name/token/value/technical skeleton.
- Name/value similarity không thay thế kiểm tra gameplay và con người.
- Báo cáo không thực hiện dịch hoặc chỉnh localization.
- 0 file có cảnh báo parser; 0 key trùng.
