# Hiệu chỉnh thuật ngữ Crown Power

**Status:** Approved; technical validation đã chạy.

## Thuật ngữ
- Crown Power = **Quyền lực vương quyền**

## Mô tả game concept
`game_concept_crown_power_desc` được đối chiếu với source v1.4.10 và được giữ nghĩa:
- Là quyền lực vương quyền trong một quốc gia.
- Quyền lực càng cao, quốc gia càng mạnh và hiệu quả.
- Quá nhiều đặc quyền Estate làm mức này thấp hơn và có thể gây hình phạt.
- Advances qua các Ages làm tăng Crown Power, đặc biệt ở Age of Absolutism.

## Phạm vi
- Cập nhật tên `game_concept_crown_power`.
- Cập nhật các prose/hints/tutorial/mapmode/modifier names dùng Crown Power.
- Giữ Imperial Authority/HRE là “Quyền lực Hoàng gia”, không thay thế nhầm.

## Kiểm tra
- 29 key crown_power-candidate ở 5 file: 0 lệch scope/variable/newline/icon/placeholder với source.
- Không đổi token [crown_power|e], [estate_privileges|e], [advances|e], [ages|e], [ShowAgeName(...)].
- Không sửa source.
