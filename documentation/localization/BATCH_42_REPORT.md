# Lô 42: chú giải thương mại và ý muốn chinh phục

**Status:** Đã dịch 6 nhãn trong `interfaces_l_english.yml`; reviewer Tuong: pending.

## Phạm vi

- `LEGEND_KEY_TRADE_RANGE_MARKET_CENTER`, `LEGEND_KEY_TRADE_RANGE_OUTSIDE`
- `LEGEND_KEY_AI_DESIRE_SELF`, `LEGEND_KEY_AI_DESIRE_LOW`, `LEGEND_KEY_AI_DESIRE_NEUTRAL`, `LEGEND_KEY_AI_DESIRE_HIGH`

Không thay đổi key, source hay token.

## Kiểm tra lô

- Exact nonempty English matches trong `interfaces_l_english.yml`: 1.728 trước / 1.722 sau; 6 mục đã chọn hiện khác source.
- Exact nonempty source-target matches còn lại toàn bộ: 138.272 trước / 138.266 sau. Đây là số ứng viên máy móc, chưa phải số chuỗi chắc chắn cần dịch.
- Cả 6 giá trị không rỗng; chữ ký protected-token khớp source.
- Snapshot audit: 584/584 file; 0 file/key thiếu hoặc thừa; 1.346 empty; 3.424 protected-token mismatch.
- Corpus validation: 49 fixture đạt; bộ unit tests: 58/58 đạt.
- Gate riêng file này: BLOCKED — 9 empty và 202 protected-token findings chưa duyệt trong file; không tự phê duyệt.
- Gate toàn bộ tập file thay đổi: BLOCKED — 16 empty và 693 protected-token findings chưa duyệt.
- Reviewer Tuong: pending. Chưa kiểm thử trong game.
