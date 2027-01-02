# Lô 51: giao diện trái phiếu và khoản vay

**Status:** Đã dịch 8 nhãn/mô tả trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `BANK_INTEREST_OF_COUNTRY`
- `BONDS_HEADER_INTEREST_LABEL`, `_SIZE_LABEL`, `_SLOTS_LABEL`
- `BONDS_TAB_TITLE`
- `BOND_BUTTON_EFFECT`, `BOND_BUTTON_TEXT`
- `BOND_INTEREST_OF_COUNTRY`

Giữ nguyên `[Loan.GetAmount|2V]`, `[gold_i]`, `[Loan.GetMonthlyCost|-=2]` và `[Loan.GetNameWithNoTooltip]`; không thay đổi key hay source.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.659 trước / 1.651 sau; 8 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.203 trước / 138.195 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 8 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
