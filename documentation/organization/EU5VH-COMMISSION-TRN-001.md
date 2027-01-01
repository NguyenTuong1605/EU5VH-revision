# EU5VH-COMMISSION-TRN-001 — Sản xuất bản Việt hóa v1.4.10

- **Commission ID:** EU5VH-COMMISSION-TRN-001
- **Version:** 0.1
- **Status:** APPROVED — COMMISSIONED (2027-01-01, xem EU5VH-DEC-TRN-002)
- **Date prepared:** 2027-01-01
- **Commission authority:** Project Owner
- **Assignee:** AI Localization Partner (Claude)
- **Repository:** `NguyenTuong1605/EU5VH-revision`

## 1. Mục tiêu
Tạo bản Việt hóa đúng tập key của source English v1.4.10, kế thừa và hiệu đính bản Việt hiện có (v1.2.4).

## 2. Phạm vi
- Toàn bộ key mới; tên riêng mới giữ nguyên tiếng Anh.
- Key văn bản cũ còn là tiếng Anh, theo từng nhóm.
- Hiệu đính bản kế thừa theo nhóm thuật ngữ được duyệt.
- Được sửa: `Europa Universalis V Viet hoa/**/*.yml`, `documentation/localization/**`.

## 3. Loại trừ
- Không sửa `source/`, đặc tả kỹ thuật, corpus hoặc quy chế.
- Không phát hành. Không tự merge, trừ khi Project Owner cấp quyền cho PR cụ thể (ORG-004).

## 4. Quy trình mỗi lô
Duyệt thuật ngữ → dịch → kiểm key/biến/mã → internal cross-check → Draft PR → Project Owner đọc mẫu.

## 5. Tiêu chí nghiệm thu mỗi lô
- Không mất hoặc thừa key; biến và mã khớp source, ngoại lệ được liệt kê và giải thích.
- Dùng đúng thuật ngữ Approved.
- Mẫu do Project Owner đọc đạt yêu cầu.
- Báo cáo lô ghi phạm vi, công cụ, hạn chế.

## 6. Công việc đã thực hiện trước Commission này
PR #9, #10, #29 được thực hiện theo chỉ đạo trực tiếp của Project Owner trong phiên làm việc, ghi tại `documentation/localization/COMMISSION.md` trên các nhánh đó. Commission này thay thế bản ghi đó.
