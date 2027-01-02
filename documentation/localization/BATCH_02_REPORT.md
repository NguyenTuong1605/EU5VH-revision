# Lô 2: khái niệm game, liên hiệp/kiểm soát/lõi và hiệu đính liên quan

**Status:** Implemented; đã kiểm tra tĩnh (parser/token/BOM/CRLF); chưa thử trong game.

## Phạm vi đã làm

### 1. 153 key mới trong `game_concepts_l_english.yml`
- Dịch toàn bộ 153 key mới từ placeholder tiếng Anh sang tiếng Việt.
- Giữ nguyên tên riêng theo quyết định của Project Owner.
- Không đánh dấu Approved bất kỳ thuật ngữ mới nào; toàn bộ thuật ngữ mới dưới đây là **Draft/Pending** (chưa được Project Owner duyệt):
  - Religious Order = Dòng tu; Religious Order Type = Loại dòng tu; Zeal = Nhiệt tâm; Calling = Ơn gọi; Holding = Cơ sở; Standing = Vị thế dòng tu (short: Vị thế).
  - Secondary Culture = Văn hóa thứ cấp; Graphical Culture = Văn hóa đồ họa; Ethnicity = Dân tộc; Discriminated Culture = Văn hóa bị phân biệt đối xử; Discriminate = Phân biệt đối xử; Discrimination = Sự phân biệt đối xử; Heresy = Dị giáo; Heathenry = Ngoại đạo.
  - Historical Capital = Thủ đô lịch sử; Trade Order = Lệnh thương mại (short: Lệnh/Các lệnh); Tariff = Thuế quan; Import/Export Tariff = Thuế quan nhập khẩu/Thuế quan xuất khẩu; Subvention = Trợ giá; Tariff Exemption = Miễn trừ thuế quan; Embargo = Cấm vận; Embargoed = Bị cấm vận; Embargoing = Đang cấm vận.
  - Expansion Volatility = Độ biến động mở rộng; Unit Family = Họ đơn vị; Unit Weight = Trọng lượng đơn vị; Liturgical Dialect = Phương ngữ phụng vụ; Court Dialect = Phương ngữ triều đình; Estate Culture = Văn hóa đẳng cấp; Estate Religion = Tôn giáo đẳng cấp.
  - Government Bond = Trái phiếu chính phủ; Bond Interest = Lãi suất trái phiếu; Central Bank = Ngân hàng trung ương; Creditworthiness = Uy tín tín dụng; Political Influence = Ảnh hưởng chính trị.
  - Betrothal = Hôn ước; Betrothed = Đã đính ước; Betroth = Đính ước; Betrothing = Đang đính ước; Alliance Bloc = Khối liên minh; Unconditionally Surrenders = Đầu hàng vô điều kiện; Intelligence Fog = Sương mù tình báo; Regional Power = Cường quốc khu vực; Private Regiment = Trung đoàn tư nhân.
  - Colonial Charter Goal = Mục tiêu hiến chương thuộc địa; Conquest = Chinh phục; Situation Tension = Căng thẳng; Expedition = Viễn chinh; Establishment = Mức độ thiết lập; Tax Ratio = Tỷ lệ thuế; Slavery = Chế độ nô lệ; Emigrated = Di cư đi; Immigrated = Nhập cư đến; Merchant Transfer = Chuyển nhượng thương nhân; GDP per capita = GDP bình quân đầu người; Subsidies = Các khoản trợ cấp.
  - Great Power Points = Điểm cường quốc (short: Điểm); Decision(s) = Quyết định/Các quyết định; Bureaucracy Type = Loại bộ máy hành chính; Chivalric Order = Dòng Hiệp sĩ; Imperial Circle = Vòng đế quốc; Circle Leader = Lãnh đạo vòng; Circle Satisfaction = Sự hài lòng của vòng; Inheritance Contract = Khế ước thừa kế.

### 2. Nhãn kế thừa và khái niệm lõi
- Dịch 4 nhãn kế thừa còn nguyên tiếng Anh: `game_concept_ally` = Đồng minh; `game_concept_avatar` = Hóa thân; `game_concept_crown_power` = Quyền lực vương miện; `game_concept_cardinal_s` = Hồng y.
- Giữ nguyên 5 tên riêng: `game_concept_dynastic_power_hausmacht` = Hausmacht; `game_concept_yanantin` = Yanantin; `game_concept_katun` = K'atun; `game_concept_gold` = Ducats; `game_concept_hre` = HRE.
- `game_concept_avatars`: "Ảnh đại diện" → "Các hóa thân".
- Liên hiệp (Union): `union` = Liên hiệp; `personal_unions` = Các liên hiệp cá nhân; `union_partner(s)` = Đối tác liên hiệp/Các đối tác liên hiệp; `union_integration_level` = Mức độ hợp nhất liên hiệp; short = Mức độ hợp nhất; member = Mức độ hợp nhất thành viên. `union_desc` và `union_integration_level_desc` được viết lại theo source v1.4.10, thống nhất cách dùng "hợp nhất liên hiệp".
- Kiểm soát (Control): `control`/`controls` = Kiểm soát; `controller` = Bên kiểm soát; `controlled` = Được kiểm soát. `control_desc` được viết lại theo source v1.4.10, bỏ token `[promotion|e]` không có trong source và sửa "Vị trí" → "Địa điểm".
- Lõi (Core): `core` = Lõi; `cores` = Các lõi; `cored` = Có lõi; `core_list_title` = "Một [location] Lõi nhận được các hiệu ứng sau:".
- `game_concept_heretic`: "Kẻ dị giáo" → "Dị giáo" (dùng tính từ `[heretic|e]`); giữ `game_concept_heretics` = "Những kẻ dị giáo".
- `game_concept_great_power_points` short = Điểm, dạng đầy đủ = `$game_concept_great_power_points_short$ cường quốc`; chuẩn hóa `great_power_rank`/`great_power_score` thành `$..._short$ cường quốc`.
- `owned` = "Thuộc sở hữu" và `controlled` = "Được kiểm soát" giữ nguyên; `owned` tạm hoãn vì còn 82 chỗ dùng `[owned]` trên toàn repo.
- Đã sửa nhãn các họ khái niệm kế thừa: age, building, bureaucracy, cabinet, character, court, curia, estate, good/goods, great_power, power_projection, interest, levy, market, pop, society_of_pops, primary_culture/primary_religion, ruler, subject, trade/trade_order, wealth, proximity, debt, dynamic_historical_event (kể cả các dạng số nhiều/short liên quan).
- Chỉ viết lại mô tả trong phạm vi: `union_desc`, `union_integration_level_desc`, `control_desc`; các tiêu đề/yếu tố liên hiệp - hợp nhất liên quan.

### 3. Hiệu đính thuật ngữ liên hiệp/kiểm soát/vùng lõi trên toàn repo
- Liên hiệp:
  - Sửa các chỗ dịch sai nghĩa "công đoàn" và "liên minh cá nhân" trong ngữ cảnh Personal Union/Union cơ chế sang "liên hiệp"/"liên hiệp cá nhân".
  - Sửa thêm các chỗ dịch sai nghĩa Personal Union: `flavor_plc.18.historical_info` ("sự hợp nhất cá nhân"), `flavor_nap.12.historical_info` ("Hiệp ước Cá nhân"), `POL_accept_marriage`/`POL_accept_betrothal` ("sự kết hợp cá nhân").
  - Sửa các chỗ "liên minh" dùng cho Union cơ chế trong `international_organizations`, `laws_and_policies`, `scripted_relations`, `messages`, `diplomacy`, `country_interactions`, `offer_peace`, `hints`, `government`, `modifier_types`, `opinions`, `player_profiling`, `ship_names`, `static_modifiers`, `declare_war`, `diplomatic_status` và các sự kiện liên quan.
  - Viết lại `international_organizations::union_mechanic_tooltip` theo source v1.4.10.
  - Chuẩn hóa tên "Union of Crowns Pact" đang lẫn "Liên minh"/"thống nhất" thành "Hiệp ước Liên hiệp các vương miện".
  - Giữ nguyên "công đoàn" cho công đoàn lao động: `flavor_eng.238.historical_info`, `the_combination_act`/`_desc`, `trade_unions_law`/`_desc`.
  - Giữ "liên minh" cho liên minh/liên bang chung hoặc tên sự kiện/lịch sử (ví dụ `union_assured_offense_policy_desc`, `union_federal_union_policy_desc`, `union_unification_of_crowns_law_desc`, `SCA_f_desc`, các tên như Habsburg/Kalmar/Iberian Union, Protestant Union...).
- Kiểm soát:
  - Sửa "bộ điều khiển"/"người điều khiển"/"kẻ điều khiển"/"điều khiển" trong ngữ cảnh cơ chế Control thành "bên kiểm soát"/"kiểm soát": mapmode, tooltip, trigger, effect, tutorial, interface, quân sự (đổi bên kiểm soát pháo đài), đơn vị, hints.
  - Không đổi "điều khiển" ngoài cơ chế Control (camera, tốc độ game, Control Groups, lái tàu, văn xuôi...).
- Vùng lõi:
  - Chuẩn hóa "Core Region" thành "Vùng lõi" tại `actions_l_english.yml` (6 chỗ cơ chế, kèm chuẩn hóa khoảng trắng `#Y Vùng lõi#!` tại `rot_has_selected_core_region_tt`), `messages_l_english.yml` (4 chỗ: `PERFORM_..._SETUP`, `PERFORM_..._EFFECTS`, `WE_PERFORM_..._SETUP`, `WE_PERFORM_..._LOG`), `static_modifiers_l_english.yml` (tên `STATIC_MODIFIER_NAME_rot_timurs_core_region` và mô tả `STATIC_MODIFIER_DESC_timmy_wants_to_play`).
  - Không đổi "vùng trung tâm"/"cốt lõi" trong văn xuôi chung hoặc địa danh.

### 4. Sửa token kỹ thuật trong các entry có sửa
Các entry được chạm tới đã được đưa về đúng token/thứ tự của source:
- `messages`: `WE_PERFORM_request_union_of_crowns_pact_ACTION_EFFECTS` và `ACTION_request_union_of_crowns_pact_PERFORMED_ON_US_EFFECTS`: `[union|e]` → `[union_partner|e]`.
- `diplomacy`: `WAR_GOAL_CONTROLLER_ATTACKER`/`WAR_GOAL_CONTROLLER_DEFENDER`: khôi phục `\n` cuối chuỗi.
- `international_organizations::union_mechanic_tooltip`: khôi phục đủ token (`#Y 125%#!`, `[economical_base|e]`, `[SelectLocalization(...)]`).
- `declare_war::INTERVENE_WAR_UNION_MEMBER_WARNING_DESC`: `@[COUNTRY.GetFlag]!` → `[COUNTRY.GetFlagIconWithNoTooltip]`.
- `events/DHE/flavor_fra_l_english.yml::flavor_fra.2104.desc`: chuẩn hóa token `[naples_country...]` và `GetShortNameWithNoTooltip`.
- `player_profiling::NOR_scenario_desc`: khôi phục `#W Na Uy#!`.
- `hints::hint_norway_hint_text`: khôi phục `[proximity]` trong câu về Chế độ Bản đồ.
- `triggers::THIRD_CONTROLS_TRIGGER`: khôi phục `[COUNTRY.GetName|U]`.

## Chưa làm / ngoài phạm vi
- Chưa viết lại các mô tả kế thừa đã lỗi thời so với source v1.4.10 (ví dụ `great_power_desc`, `great_power_score_desc`, `trade_orders_desc`, `power_projection_desc`, `heretic_desc`, `market_desc`, `estate_desc`, `subject_desc`, `curia_desc`...); chỉ sửa các mô tả được nêu trong phạm vi.
- Chưa xử lý `owned` trên toàn repo (còn 82 chỗ dùng `[owned]`).
- Chưa rà các chuỗi còn tiếng Anh ngoài phạm vi Lô 2 (ví dụ `_achievements::ACHIEVEMENT_DESC_the_catalan_atlas`, `flavor_decisions_pol::pol_privilege_of_koszyce_decision.historical_info`, `flavor_iberian_union.2.desc`, một số nhãn trong `international_organizations_l_english.yml`).
- Chưa duyệt thuật ngữ mới; chưa đưa thuật ngữ mới vào `APPROVED_TERMS.md` (chỉ thuật ngữ được Project Owner duyệt mới được ghi Approved).
- Chưa kiểm thử trong game.

## Kiểm tra
- Tổng thay đổi: 38 file YAML, 388 entry (270 entry trong `game_concepts_l_english.yml` gồm 153 key mới + 117 nhãn/sửa thuật ngữ; 118 entry mục tiêu tại 37 file còn lại).
- Tất cả 388 entry thay đổi đều khớp token kỹ thuật theo đúng thứ tự với source (0 lệch).
- Không đổi tập key, không thêm key trùng, không đổi thứ tự entry/comment; tất cả file đã sửa giữ nguyên UTF-8 BOM và CRLF.
- Chạy `scripts/full_key_audit_corrected.py`: 584 file nguồn/584 file Việt, 253.404 composite key khớp, 0 key thiếu/thừa, 0 key trùng trong file và xuyên file, 0 ứng viên rename. Audit toàn repo vẫn ghi nhận các lệch kỹ thuật tồn đọng ở entry kế thừa ngoài phạm vi lô này.
- `source/` không bị sửa.
