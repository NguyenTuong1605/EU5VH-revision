# EU5VH-ORG-002 — Role & Responsibility Matrix

**Version:** 0.2  
**Status:** DRAFT — Pending Review  
**Parent Commission:** EU5VH-COMMISSION-ORG-001  
**Related Document:** EU5VH-ORG-001 — Operational Model Charter v0.1  
**Related Decision:** D-ORG-001  
**Scope:** Role Definition, Responsibility Assignment, Authority Separation and Operational Controls

---

## 1. Mục tiêu

Tài liệu này xác định vai trò, trách nhiệm, thẩm quyền và cơ chế kiểm soát trong mô hình **One-Person + AI Localization Organization** của EU5VH.

Mục tiêu cụ thể:

1. Xác định chủ thể chịu trách nhiệm thực hiện từng chức năng.
2. Phân định quyền đề xuất, thực hiện, tham vấn, xác minh, quyết định, phê duyệt và nghiệm thu.
3. Ngăn việc AI hoặc Automated Tooling tự cấp thẩm quyền cho chính mình.
4. Thiết lập cơ chế kiểm tra chéo phù hợp với mô hình chỉ có một Project Owner.
5. Phân biệt các đối tượng quản trị và cách ghi nhận tiến độ, không tạo một lifecycle thống nhất hoặc tự nhận là lifecycle của DATA-002.
6. Xác định rõ quyền repository của Copilot Coding Agent theo từng thao tác.

Tài liệu này triển khai các yêu cầu ORG-REV-01, ORG-REV-02 và ORG-REV-03 được ghi nhận trong D-ORG-001, đồng thời xử lý năm nhóm hiệu chỉnh ORG2-COR-01 đến ORG2-COR-05 đã được Project Owner phê duyệt.

## 2. Nguyên tắc phân quyền

### 2.1. Authority belongs to the Project Owner

Project Owner là chủ thể duy nhất có quyền quyết định cuối cùng đối với:

- Phê duyệt tài liệu và quyết định quản trị.
- Phê duyệt bản dịch.
- Phê duyệt quyết định thuật ngữ thuộc phạm vi thẩm quyền.
- Chấp nhận hoặc từ chối kết quả nghiệm thu.
- Cho phép tích hợp và phát hành.
- Ban hành Commission và phê duyệt thay đổi phạm vi.
- Chấp nhận rủi ro vận hành trong giới hạn không trái các yêu cầu bắt buộc của tài liệu hoặc quyết định đã được phê duyệt.

AI, Automated Tooling, Copilot Coding Agent và Independent Reviewer không có thẩm quyền quyết định cuối cùng thay Project Owner.

### 2.2. Execution does not imply approval

Chủ thể thực hiện công việc không mặc nhiên có quyền phê duyệt kết quả công việc đó.

Việc ChatGPT tạo bản dịch, tự rà soát bản dịch hoặc đề xuất sửa đổi không tạo thành quyết định Approved.

Tương tự, việc một công cụ kiểm thử trả về kết quả Passed không đồng nghĩa với việc bản dịch đã được phê duyệt về ngôn ngữ hoặc ngữ nghĩa.

### 2.3. Review, verification and validation are not approval

Các hoạt động sau phải được phân biệt:

- **Review:** xem xét nội dung, phương pháp, lập luận hoặc bằng chứng; có thể đưa ra nhận xét và khuyến nghị.
- **Verification:** kiểm tra một thuộc tính hoặc yêu cầu xác định bằng phương pháp và bằng chứng phù hợp với phạm vi kiểm tra.
- **Technical Validation:** chạy các kiểm tra kỹ thuật đã xác định đối với cấu trúc, token, encoding, cú pháp hoặc tính toàn vẹn kỹ thuật.
- **Acceptance / Approval:** quyết định chính thức của Project Owner đối với kết quả hoặc đối tượng được trình duyệt.

Independent Reviewer có thể đưa ra kết luận review hoặc verification trong phạm vi chuyên môn, nhưng không thay thế quyền phê duyệt cuối cùng của Project Owner.

### 2.4. Evidence before assertion

Mọi kết luận quan trọng phải dựa trên bằng chứng có thể truy nguyên.

Không được biến:

- Suy luận của AI thành bằng chứng nguồn.
- Kết quả kiểm thử tự động thành xác nhận ngữ nghĩa.
- Một lần tự rà soát thành Independent Review.
- Một kết quả review có giới hạn thành phê duyệt vô điều kiện.
- Việc công việc hoàn tất thành bằng chứng rằng đầu ra đã được nghiệm thu.

## 3. Danh mục vai trò

### R-01 — Project Owner

**Loại vai trò:** Human authority / Accountable owner.

**Trách nhiệm:**

- Định hướng và quản trị dự án.
- Phê duyệt phạm vi và Commission.
- Quyết định các vấn đề ngôn ngữ, ngữ nghĩa và thuật ngữ.
- Phê duyệt hoặc từ chối bản dịch.
- Xem xét báo cáo kiểm định và rủi ro.
- Nghiệm thu các deliverables.
- Cho phép tích hợp và phát hành.
- Quản lý thay đổi đối với baseline đã được phê duyệt.
- Quyết định việc tiếp tục, tạm dừng hoặc từ chối công việc trên cơ sở bằng chứng và giới hạn đã ghi nhận.

**Giới hạn:**

- Không được xem một kết quả tự kiểm tra của AI là đánh giá độc lập.
- Khi không có Independent Reviewer, phải ghi nhận rõ giới hạn đánh giá và rủi ro tồn dư.
- Không được miễn trừ hoặc ghi đè các điều kiện bắt buộc của DATA-002 chỉ vì thiếu nguồn lực đánh giá.
- Không được diễn giải việc chấp nhận rủi ro thành xác nhận rằng rủi ro hoặc điểm chưa được kiểm chứng đã được loại bỏ.

### R-02 — AI Localization Partner (ChatGPT)

**Loại vai trò:** AI execution and advisory partner.

**Trách nhiệm:**

- Phân tích source localization và ngữ cảnh gameplay.
- Đề xuất bản dịch.
- Hiệu đính ngôn ngữ và văn phong lịch sử.
- Đối chiếu thuật ngữ và phát hiện xung đột.
- Đề xuất Lexeme, Sense, TermRevision và ContextRule theo mô hình dữ liệu được áp dụng.
- Phân tích bằng chứng và ghi nhận mức độ chắc chắn.
- Thực hiện review và phản biện kiến trúc.
- Soạn báo cáo chất lượng, rủi ro và đề xuất xử lý.

**Giới hạn:**

- Không tự phê duyệt bản dịch do mình tạo.
- Không tự xác nhận một thuật ngữ Critical khi chưa đáp ứng yêu cầu Independent Review bắt buộc.
- Không tự chuyển Draft hoặc Pending thành Approved.
- Không được tự sửa baseline Approved ngoài phạm vi được ủy quyền.
- Không được tuyên bố mình là Independent Reviewer đối với kết quả do chính mình tạo hoặc quyết định.
- Không được coi một phiên làm việc AI khác hoặc một lần tự phản biện là đánh giá độc lập.

### R-03 — Automated Tooling

**Loại vai trò:** Rule-based execution and evidence generation.

**Trách nhiệm:**

- Kiểm tra key, version và cấu trúc tệp.
- Kiểm tra biến, scope, formatting tag, icon và ký tự thoát.
- Kiểm tra encoding, newline và cú pháp.
- Chạy Technical Integrity Test Corpus.
- Thực hiện kiểm tra hồi quy theo quy tắc đã xác định.
- Xuất báo cáo kết quả và bằng chứng kiểm thử.

**Giới hạn:**

- Không phê duyệt bản dịch.
- Không thay đổi trạng thái Approved.
- Không tự quyết định thuật ngữ hoặc Sense.
- Không tự kết luận ngữ nghĩa đúng chỉ từ kết quả kiểm tra kỹ thuật.
- Không phát hành sản phẩm.
- Không sửa baseline đã được phê duyệt.
- Không tự triển khai database, API, service hoặc lifecycle engine chưa được phê duyệt.
- Không tự mở rộng bộ quy tắc kiểm tra hoặc diễn giải kết quả ngoài đặc tả được phê duyệt.

### R-04 — Independent Reviewer

**Loại vai trò:** Conditional independent review.

Đây là vai trò kiểm soát được kích hoạt khi công việc hoặc quyết định cần đánh giá độc lập. Không mặc định đây là nhân sự thường trực.

**Trách nhiệm:**

- Đánh giá độc lập các thuật ngữ hoặc quyết định Critical khi được yêu cầu.
- Kiểm tra các trường hợp có rủi ro ngữ nghĩa cao.
- Rà soát các thay đổi ảnh hưởng đến nhiều hệ thống gameplay.
- Đánh giá các kết luận quan trọng mà AI đã đề xuất.
- Ghi nhận nhận xét, bằng chứng, bất đồng và giới hạn đánh giá.

**Điều kiện độc lập:**

- Người đánh giá phải có khả năng xem xét kết quả độc lập với quá trình tạo ra kết quả đang được xem xét.
- Phải có đủ chuyên môn phù hợp với đối tượng review.
- Phải có quyền tiếp cận bằng chứng cần thiết và được phép nêu kết luận trái với đề xuất ban đầu.
- Không được xem việc đổi tên AI, tạo một phiên làm việc mới hoặc yêu cầu cùng một AI tự đóng vai người phản biện là Independent Review.
- Nếu người đánh giá không có đủ chuyên môn hoặc bằng chứng, kết quả phải ghi rõ giới hạn và không được mô tả là review đầy đủ.

**Giới hạn:**

- Không tự động có quyền phê duyệt bản dịch hoặc quyết định quản trị.
- Không thay thế trách nhiệm cuối cùng của Project Owner.
- Không được xác nhận những nội dung nằm ngoài chuyên môn hoặc bằng chứng đã xem xét.

### R-05 — Copilot Coding Agent

**Loại vai trò:** Commission-bound repository execution agent.

Vai trò này chỉ được sử dụng khi có nhu cầu thực hiện công việc repository hoặc kỹ thuật.

**Trách nhiệm:**

- Thực hiện các thay đổi repository được giao.
- Tạo hoặc cập nhật tài liệu, mã kiểm thử và cấu trúc tệp trong phạm vi được ủy quyền.
- Chạy kiểm thử kỹ thuật khi môi trường hỗ trợ.
- Báo cáo commit, file path, kết quả kiểm thử và giới hạn thực thi.

**Giới hạn:**

- Không tự mở rộng Commission.
- Không tự phê duyệt nội dung.
- Không tự quyết định thuật ngữ.
- Không tự merge hoặc phát hành nếu chưa được cho phép rõ ràng.
- Không sửa tài liệu Approved hoặc baseline ngoài phạm vi ủy quyền cụ thể.
- Không được hiểu quyền tạo commit là quyền merge commit vào nhánh đích hoặc quyền phát hành.
- Không được tự thay đổi branch protection, repository settings hoặc quyền truy cập.

Copilot Coding Agent là công cụ tùy chọn, không phải điều kiện bắt buộc để mô hình One-Person + AI vận hành.

## 4. Ma trận trách nhiệm theo chức năng

### 4.1. Quy ước

- **A — Accountable:** Chủ thể chịu trách nhiệm cuối cùng và có quyền quyết định đối với chức năng hoặc kết quả thuộc phạm vi.
- **R — Responsible:** Chủ thể trực tiếp thực hiện công việc.
- **C — Consulted:** Chủ thể được tham vấn hoặc cung cấp ý kiến.
- **V — Verifier:** Chủ thể kiểm tra hoặc xác minh theo phạm vi chuyên môn, tiêu chí và bằng chứng xác định.
- **—:** Không có trách nhiệm mặc định.

A không đồng nghĩa với việc Project Owner phải tự thực hiện mọi thao tác. R không bao hàm quyền phê duyệt. V không bao hàm quyền nghiệm thu. Một chủ thể có thể giữ nhiều vai trò trong một công việc, nhưng sự kiêm nhiệm không được dùng để tuyên bố có Independent Review.

### 4.2. Ma trận

| Chức năng | Project Owner | ChatGPT | Automated Tooling | Independent Reviewer | Copilot |
|---|---|---|---|---|---|
| Architecture & Governance | A | R/C | — | C/V* | R* |
| Source Intelligence | A | R | V* | C* | R* |
| Translation Production | A | R | V* | C/V* | R* |
| Terminology Management | A | R | V* | V* | R* |
| Linguistic & Semantic QA | A | R | — | V* | — |
| Technical Validation | A | C | R/V | C* | R* |
| Integration & Release | A | C | V | C* | R* |
| Maintenance & Regression | A | R/C | R/V | C* | R* |

**Điều kiện áp dụng:**

- Dấu * chỉ áp dụng khi có phạm vi công việc và sự ủy quyền rõ ràng.
- A của Project Owner là quyền và trách nhiệm quyết định cuối cùng; không có nghĩa mọi hoạt động đều do Project Owner trực tiếp thực hiện.
- Automated Tooling chỉ xác minh các điều kiện có thể kiểm tra bằng quy tắc đã xác định.
- Independent Reviewer chỉ tham gia khi có nhu cầu đánh giá độc lập; V chỉ có giá trị trong phạm vi được giao và bằng chứng đã xem xét.
- Copilot chỉ thực hiện công việc repository hoặc kỹ thuật được ủy quyền.
- Ma trận này không cấp quyền phê duyệt cho bất kỳ chủ thể nào ngoài Project Owner.
- Khi một hàng có cả R và V ở cùng một chủ thể hoặc nhóm công cụ, kết quả tự kiểm tra đó không được coi là Independent Review.

## 5. Ma trận thẩm quyền quyết định

| Hoạt động | Project Owner | ChatGPT | Automated Tooling | Independent Reviewer | Copilot |
|---|---|---|---|---|---|
| Đề xuất bản dịch | Quyết định hướng xử lý | Được đề xuất | — | Có thể góp ý | — |
| Tạo Translation Draft | Giám sát | Được thực hiện | Hỗ trợ theo quy tắc | — | Chỉ khi được giao |
| Review ngôn ngữ | Quyết định nghiệm thu | Tự rà soát, không độc lập | — | Đánh giá độc lập khi được kích hoạt | — |
| Technical Validation | Xem xét và chấp nhận kết quả | Phân tích kết quả | Thực hiện theo quy tắc | Có thể rà soát phạm vi kiểm tra | Có thể chạy công cụ khi được giao |
| Đề xuất thuật ngữ | Quyết định | Được đề xuất | Chỉ phát hiện theo quy tắc | Đánh giá khi cần | — |
| Phê duyệt thuật ngữ | Có quyền | Không | Không | Không | Không |
| Phê duyệt bản dịch | Có quyền | Không | Không | Không | Không |
| Thay đổi Approved baseline | Có quyền theo Change Control | Không | Không | Không | Chỉ thực hiện thao tác cụ thể khi được ủy quyền |
| Phát hành | Có quyền | Tư vấn | Cung cấp kết quả kiểm tra | Có thể đánh giá | Chỉ thực hiện thao tác cụ thể khi được ủy quyền |
| Commission công việc | Có quyền | Đề xuất | Không | Không | Không |

**Nguyên tắc:** quyền thực hiện thao tác kỹ thuật không đồng nghĩa với quyền quyết định nội dung hoặc phê duyệt kết quả. Việc Project Owner giao Copilot tạo branch, sửa file hoặc commit không tự động cho phép Copilot merge, phát hành hoặc thay đổi baseline.

## 6. Cơ chế Independent Review

### 6.1. Phân loại yêu cầu review

Các trường hợp được phân thành ba nhóm:

**A. Bắt buộc theo DATA-002**

- Thuật ngữ, Sense hoặc quyết định được DATA-002 phân loại Critical và yêu cầu Independent Review.
- Các điều kiện bắt buộc khác được quy định trực tiếp trong DATA-002 hoặc quyết định đã được phê duyệt có liên quan.

Các yêu cầu thuộc nhóm này không thể được miễn trừ bằng quyết định chấp nhận rủi ro của Project Owner. Nếu chưa đáp ứng điều kiện bắt buộc, không được ghi nhận đối tượng là đã được phê duyệt theo yêu cầu đó.

**B. Bắt buộc theo quyết định kiểm soát của Project Owner**

Project Owner có thể yêu cầu Independent Review đối với:

1. Quyết định ngữ nghĩa có ảnh hưởng đến nhiều cơ chế gameplay.
2. Trường hợp có nhiều cách diễn giải hợp lý nhưng dẫn đến bản dịch khác nhau đáng kể.
3. Thay đổi thuật ngữ đã được sử dụng rộng rãi trong nhiều tệp.
4. Kết luận có rủi ro cao nhưng bằng chứng nguồn còn hạn chế.
5. Trường hợp có xung đột lợi ích hoặc nguy cơ tự xác nhận.
6. Các thay đổi quản trị hoặc kỹ thuật có tác động lớn mà Project Owner xác định cần kiểm tra độc lập.

Khi Project Owner đã yêu cầu review theo nhóm này, công việc phải được xử lý theo quyết định đó; không được tự chuyển thành không cần review chỉ vì thiếu người đánh giá.

**C. Khuyến nghị review**

Với các nội dung không thuộc hai nhóm trên, AI hoặc Project Owner có thể đề xuất Independent Review khi mức độ bất định, tác động hoặc chi phí sửa sai đủ lớn. Project Owner quyết định có kích hoạt hay không và ghi nhận cơ sở quyết định khi vấn đề có ý nghĩa trọng yếu.

Danh sách tiêu chí này là kiểm soát vận hành. Nó không thay thế phân loại Critical, cấu trúc dữ liệu hoặc quy tắc cụ thể trong DATA-002.

### 6.2. Xử lý khi không có Independent Reviewer

Nếu không thể bố trí người đánh giá độc lập:

- Không được ghi nhận rằng Independent Review đã hoàn thành.
- Không được thay thế bằng AI tự rà soát, kể cả khi dùng phiên làm việc khác.
- Ghi nhận rõ review đang chưa được thực hiện hoặc chưa thể thực hiện; các nhãn như “Unavailable” hay “Review Required” nếu dùng chỉ là mô tả hồ sơ, không phải trạng thái dữ liệu DATA-002.
- Ghi rõ bằng chứng đã có, phần chưa được xác minh, nguyên nhân thiếu reviewer và rủi ro tồn dư.
- Đối với yêu cầu bắt buộc theo DATA-002, phải giữ nguyên điều kiện chưa đáp ứng; không được phê duyệt đối tượng nếu việc phê duyệt đó đòi hỏi Independent Review chưa hoàn tất.
- Đối với yêu cầu do Project Owner đặt ra, phải tuân thủ quyết định kiểm soát đã ban hành; muốn thay đổi yêu cầu phải có quyết định mới được ghi nhận.
- Đối với review chỉ mang tính khuyến nghị, Project Owner có thể quyết định tiếp tục hoặc tạm dừng, với điều kiện ghi nhận giới hạn và rủi ro khi quyết định có ý nghĩa trọng yếu.

Không có reviewer không tạo ra một ngoại lệ mặc định đối với DATA-002.

### 6.3. Xử lý bất đồng

Khi Independent Reviewer không đồng ý với đề xuất của ChatGPT hoặc kết luận ban đầu:

1. Ghi riêng kết luận của từng bên; không xóa hoặc làm mờ bất đồng.
2. Xác định điểm bất đồng thuộc dữ kiện nguồn, ngữ nghĩa, cách diễn giải cơ chế, thuật ngữ hay phạm vi kiểm tra.
3. Đối chiếu bằng chứng nguồn và phạm vi chuyên môn của người đánh giá.
4. Nếu có thể, yêu cầu bổ sung bằng chứng hoặc đánh giá chuyên môn phù hợp hơn.
5. Project Owner quyết định cách xử lý trong phạm vi thẩm quyền, nhưng không được mô tả ý kiến bất đồng là đã được giải quyết nếu bằng chứng chưa đủ.
6. Nếu bất đồng liên quan đến điều kiện bắt buộc của DATA-002, phải đáp ứng điều kiện đó trước khi ghi nhận phê duyệt tương ứng.

### 6.4. Hồ sơ Independent Review

Một hồ sơ đánh giá độc lập cần ghi nhận tối thiểu:

- Đối tượng được đánh giá.
- Phiên bản hoặc revision được đánh giá.
- Người đánh giá và cơ sở xác định tính độc lập.
- Năng lực/chuyên môn liên quan đến đối tượng.
- Bằng chứng được sử dụng.
- Phạm vi review và phương pháp xem xét.
- Kết luận, điểm bất đồng và khuyến nghị.
- Giới hạn đánh giá.
- Ngày đánh giá.
- Quyết định xử lý tiếp theo của Project Owner.

Đây là yêu cầu ghi nhận vận hành. Không được tuyên bố hồ sơ này là một đối tượng dữ liệu DATA-002 hoàn chỉnh nếu mô hình hiện hành chưa đặc tả đầy đủ cấu trúc tương ứng.

## 7. Phân biệt đối tượng quản trị và cách ghi nhận

### 7.1. Nguyên tắc

EU5VH quản lý nhiều loại đối tượng khác nhau: tài liệu, quyết định, Commission, công việc thực thi, bản dịch, kết quả kiểm định kỹ thuật và hồ sơ Independent Review. Các đối tượng này có mục đích, chủ thể chịu trách nhiệm và tiêu chí hoàn tất khác nhau.

Bảng dưới đây chỉ phân biệt **đối tượng cần quản lý**, **thông tin cần ghi nhận** và **chủ thể có thẩm quyền**. Bảng không định nghĩa một lifecycle thống nhất, không bổ sung state machine cho DATA-002 và không tuyên bố mọi nhãn trong ví dụ là trạng thái chính thức của mô hình dữ liệu.

### 7.2. Bảng phân biệt

| Đối tượng | Nội dung cần ghi nhận | Chủ thể có thẩm quyền / tạo kết quả |
|---|---|---|
| Tài liệu quản trị | Mã tài liệu, phiên bản, trạng thái phê duyệt, quyết định liên quan và lịch sử sửa đổi | Project Owner quyết định phê duyệt |
| Quyết định | Mã quyết định, nội dung, phạm vi, cơ sở, người quyết định và thời điểm | Project Owner |
| Commission | Mã Commission, phạm vi, deliverables, giới hạn, điều kiện và quyết định liên quan | Project Owner |
| Công việc thực thi | Mã công việc, người thực hiện, đầu vào, kết quả, trở ngại và bằng chứng hoàn tất | Chủ thể được giao cập nhật kết quả; Project Owner giám sát |
| Bản dịch | Source reference, translation draft/revision, bằng chứng ngữ nghĩa, review và quyết định phê duyệt | ChatGPT/Copilot có thể thực hiện theo phân công; Project Owner phê duyệt |
| Kết quả kiểm định kỹ thuật | Đối tượng kiểm tra, phiên bản công cụ, quy tắc, kết quả từng phép kiểm tra, lỗi và điều kiện chưa kiểm tra | Automated Tooling tạo kết quả; Project Owner xem xét |
| Hồ sơ Independent Review | Đối tượng, revision, reviewer, cơ sở độc lập, bằng chứng, phạm vi, kết luận và giới hạn | Independent Reviewer lập hồ sơ; Project Owner quyết định xử lý |

### 7.3. Giới hạn về trạng thái và lifecycle

- Các nhãn như Draft, Pending, Approved hoặc Superseded chỉ được sử dụng trong phạm vi quy ước quản trị hoặc tài liệu đã xác định rõ chúng áp dụng cho đối tượng nào.
- Các nhãn công việc như Not Started, In Progress, Blocked hoặc Completed là mô tả tiến độ thực thi; không phải trạng thái phê duyệt của đầu ra.
- Các kết quả Passed, Failed, Review Required hoặc Not Checked chỉ được dùng cho phạm vi kiểm định kỹ thuật khi phù hợp với quy tắc kiểm thử áp dụng; không chuyển thành Translation Approval.
- Các từ ngữ mô tả tiến độ review như “chưa yêu cầu”, “đang chờ”, “đang thực hiện”, “đã hoàn tất” hoặc “chưa thể bố trí reviewer” là thông tin hồ sơ. Không tự coi chúng là state hoặc transition của DATA-002.
- Việc dùng một nhãn trong báo cáo không làm nhãn đó trở thành một trường dữ liệu chính thức của DATA-002.
- Không suy diễn quan hệ chuyển trạng thái, điều kiện chuyển trạng thái hoặc tự động hóa chuyển trạng thái nếu tài liệu có thẩm quyền chưa đặc tả.
- Khi chưa có quy tắc rõ ràng, ghi nhận bằng hồ sơ thủ công và giữ nguyên điểm chưa xác định.
- Trạng thái hoàn tất của công việc không đồng nghĩa với Approved của sản phẩm đầu ra.
- Technical Validation Passed không đồng nghĩa với Translation Approved.

### 7.4. Tuân thủ DATA-002

DATA-002 v0.8 được sử dụng theo trạng thái hiện hành và các giới hạn của D-07. ORG-002 không bổ sung schema, enum, state machine, lifecycle engine, quan hệ chuyển trạng thái hoặc quy tắc ngữ nghĩa mới cho DATA-002.

Đặc biệt:

- Không tự động phê duyệt Sense, TermBinding hoặc thuật ngữ Critical.
- Không suy diễn việc vắng mặt của dữ liệu hoặc trạng thái nếu mô hình chưa cho phép kết luận đó.
- Không tự tạo quan hệ hoặc vòng tham chiếu dữ liệu chỉ để làm cho hồ sơ vận hành có vẻ đầy đủ.
- Các Known Architecture Limitations phải tiếp tục được ghi nhận; quy ước vận hành trong ORG-002 không thay thế Correction Pass của DATA-002.

## 8. Kiểm soát Automated Tooling

Automated Tooling chỉ được hoạt động trong phạm vi quy tắc đã xác định và có thể truy nguyên.

Mỗi báo cáo kiểm tra nên ghi nhận:

- Tên công cụ và phiên bản nếu có.
- Đối tượng được kiểm tra.
- Phiên bản nguồn hoặc commit liên quan.
- Quy tắc hoặc Test Corpus được sử dụng.
- Kết quả từng phép kiểm tra.
- Lỗi và cảnh báo.
- Những điều kiện không được kiểm tra.
- Thời điểm thực hiện.

Các kết quả kiểm tra phải giữ nguyên ý nghĩa trong phạm vi định nghĩa của công cụ và quy tắc tương ứng. Không được tự động chuyển một kết quả kiểm định kỹ thuật thành quyết định phê duyệt ngôn ngữ hoặc ngữ nghĩa.

Không cho phép công cụ tự thay đổi baseline, quyết định hoặc trạng thái Approved. Việc tự động sửa file, nếu được cho phép trong một Commission riêng, vẫn phải được giới hạn theo phạm vi, có diff/bằng chứng và không tự động tạo ra approval.

## 9. Kiểm soát tự nghiệm thu trong mô hình One-Person + AI

Do Project Owner vừa điều hành vừa nghiệm thu, EU5VH phải sử dụng các biện pháp kiểm soát bù trừ:

1. **Separation of Evidence:** Tách bằng chứng nguồn, đề xuất của AI, kết quả kiểm thử và quyết định của Project Owner.
2. **Independent Review:** Bắt buộc áp dụng khi DATA-002 yêu cầu; áp dụng thêm khi Project Owner đã ban hành yêu cầu review cho công việc cụ thể.
3. **Explicit Limitations:** Công khai các phần chưa được đánh giá độc lập hoặc chưa đủ bằng chứng.
4. **Reproducibility:** Lưu source, revision, commit, Test Corpus và báo cáo liên quan.
5. **No Silent Approval:** Không chuyển trạng thái chỉ vì công việc đã hoàn thành hoặc kiểm thử đã Passed.
6. **Change Control:** Không sửa baseline đã Approved ngoài quy trình thay đổi.
7. **Risk Acceptance:** Nếu Project Owner chấp nhận tiếp tục khi còn rủi ro, phải ghi nhận rõ rủi ro, phạm vi chấp nhận và điều kiện kiểm soát; không được diễn giải việc này thành bằng chứng rằng rủi ro đã được loại bỏ.
8. **Independent Review Boundary:** Không được dùng cùng một chủ thể vừa tạo kết quả vừa tự xác nhận là Independent Reviewer.

### 9.1. Hồ sơ Risk Acceptance

Khi Project Owner quyết định tiếp tục công việc trong khi còn rủi ro hoặc giới hạn đánh giá trọng yếu, hồ sơ Risk Acceptance phải ghi nhận tối thiểu:

- Risk ID hoặc mã tham chiếu duy nhất.
- Công việc, tài liệu, bản dịch hoặc quyết định bị ảnh hưởng.
- Mô tả rủi ro và nguyên nhân.
- Mức độ/tác động dự kiến và phạm vi ảnh hưởng đã biết.
- Bằng chứng hiện có và nguồn của bằng chứng.
- Phần chưa được xác minh hoặc chưa có reviewer.
- Các yêu cầu bắt buộc có liên quan và xác nhận rằng quyết định tiếp tục không vi phạm các điều kiện không thể miễn trừ.
- Các phương án đã cân nhắc, gồm tiếp tục, tạm dừng hoặc thu hẹp phạm vi.
- Lý do chọn phương án.
- Biện pháp giảm thiểu, người chịu trách nhiệm và điều kiện theo dõi.
- Quyết định rõ ràng của Project Owner, ngày quyết định và phạm vi chấp nhận.
- Điều kiện xem xét lại, đóng hoặc chuyển cấp rủi ro.

Risk Acceptance chỉ ghi nhận quyết định quản trị đối với rủi ro trong phạm vi Project Owner có thẩm quyền chấp nhận. Nó không thay thế Independent Review bắt buộc, không biến bằng chứng thiếu thành bằng chứng có, không hợp thức hóa vi phạm DATA-002 và không tự động phê duyệt bản dịch hoặc thuật ngữ.

### 9.2. Điều kiện không thể miễn trừ

Không được dùng Risk Acceptance để:

- Miễn Independent Review mà DATA-002 quy định là bắt buộc.
- Tự động phê duyệt thuật ngữ Critical chưa đáp ứng điều kiện.
- Bỏ qua Technical Integrity requirement đã được phê duyệt.
- Thay đổi baseline hoặc phạm vi Commission mà không có quyết định phù hợp.
- Tuyên bố đã kiểm chứng những nội dung chưa được kiểm chứng.

Các biện pháp này làm tăng khả năng kiểm soát nhưng không loại bỏ hoàn toàn rủi ro do thiếu một người nghiệm thu độc lập thường trực.

## 10. Quyền repository và kiểm soát Copilot Coding Agent

### 10.1. Nguyên tắc

Copilot Coding Agent chỉ có quyền thực hiện thao tác repository trong phạm vi Commission hoặc ủy quyền cụ thể. Quyền thao tác phải được xác định theo từng hành động; không suy ra quyền rộng hơn từ một quyền hẹp hơn.

### 10.2. Ma trận quyền repository

| Thao tác | Quyền mặc định của Copilot | Điều kiện |
|---|---|---|
| Đọc repository và file | Được phép trong phạm vi repository được giao | Tuân thủ quyền truy cập hiện có và phạm vi công việc |
| Tạo branch | Không mặc định | Được phép khi Commission/ủy quyền nêu rõ nhánh hoặc quy tắc đặt tên và base |
| Tạo file mới | Không mặc định | Được phép khi có deliverable/path hoặc phạm vi file được xác định |
| Sửa file hiện có | Không mặc định | Được phép khi file và phạm vi sửa đổi nằm trong ủy quyền |
| Chạy kiểm thử | Được phép khi cần cho công việc được giao | Phải báo cáo lệnh, kết quả và giới hạn môi trường |
| Tạo commit | Không mặc định | Chỉ được phép khi ủy quyền nêu rõ việc commit, nhánh đích và phạm vi thay đổi |
| Push/update branch | Không mặc định | Cần ủy quyền rõ ràng; không được force-push trừ khi được cho phép riêng |
| Tạo Pull Request | Không mặc định | Cần ủy quyền rõ ràng về PR và base branch |
| Sửa tài liệu Approved hoặc baseline | Không được phép mặc định | Cần Change Control và ủy quyền cụ thể nêu rõ đối tượng |
| Merge Pull Request | Không được phép mặc định | Chỉ Project Owner quyết định/cho phép; ủy quyền thao tác riêng không chuyển quyền phê duyệt |
| Phát hành/release | Không được phép mặc định | Chỉ thực hiện theo quyết định phát hành của Project Owner |
| Thay đổi repository settings/branch protection | Không được phép mặc định | Cần quyết định và ủy quyền riêng của Project Owner |

### 10.3. Phân biệt commit, push, PR, merge và release

- **Commit:** tạo một đối tượng commit trong lịch sử Git. Commit không có nghĩa thay đổi đã được merge vào nhánh chính.
- **Push/update branch:** cập nhật branch reference trên remote. Đây là thao tác riêng với việc tạo commit.
- **Pull Request:** đề xuất tích hợp thay đổi vào một nhánh đích để xem xét.
- **Merge:** tích hợp thay đổi vào nhánh đích. Đây là quyết định tích hợp, không phát sinh tự động từ việc tạo PR.
- **Release:** cho phép phát hành một sản phẩm hoặc baseline. Đây là quyết định riêng của Project Owner.

Không được gộp các thao tác này thành một quyền “repository access” chung.

### 10.4. Bằng chứng và truy nguyên

Mỗi Commission có thao tác repository cần ghi nhận:

- Repository và branch liên quan.
- Base commit hoặc revision đầu vào.
- Danh sách file được phép tạo/sửa/xóa.
- Thao tác được phép: branch, file change, test, commit, push, PR.
- Các thao tác bị cấm hoặc cần phê duyệt riêng.
- Commit SHA, PR URL và diff khi có.
- Kết quả kiểm thử, lỗi và giới hạn môi trường.
- Xác nhận của Project Owner đối với nghiệm thu, merge hoặc release nếu có.

Ủy quyền thao tác không đồng nghĩa với ủy quyền quyết định. Copilot không được tự mở rộng danh sách file, thay đổi baseline hoặc suy diễn rằng việc hoàn thành task đồng nghĩa với được merge.

## 11. Hồ sơ và truy nguyên trách nhiệm

Mỗi công việc quan trọng cần có hồ sơ tối thiểu:

- Work Item ID hoặc mã tham chiếu.
- Phạm vi và mục tiêu.
- Người hoặc công cụ thực hiện.
- Đầu vào và nguồn tham chiếu.
- Kết quả thực hiện.
- Kết quả review.
- Kết quả Technical Validation nếu có.
- Quyết định phê duyệt hoặc nghiệm thu.
- Các vấn đề chưa giải quyết.
- Rủi ro được chấp nhận, nếu có, và hồ sơ Risk Acceptance tương ứng.
- Người có thẩm quyền quyết định và thời điểm quyết định.
- Commit/PR/revision liên quan khi công việc có thay đổi repository.

Có thể sử dụng Markdown, Git và các công cụ hiện có. Không yêu cầu xây dựng database, API, service hoặc lifecycle automation mới.

## 12. Quan hệ với các tài liệu quản trị

ORG-002 phải được áp dụng nhất quán với:

- EU5VH-ORG-001 v0.1 — Operational Model Charter.
- D-ORG-001 — Approval of EU5VH-ORG-001 v0.1.
- DATA-001 v0.4.
- DATA-002 v0.8 theo trạng thái và giới hạn của D-07.
- Các quyết định và Commission đã được Project Owner phê duyệt.

ORG-002 không sửa đổi hoặc thay thế các tài liệu trên.

Nếu phát hiện mâu thuẫn, phải ghi nhận vấn đề và đề xuất xử lý theo Change Control; không tự ý sửa baseline. Khi có khác biệt giữa quy ước ghi nhận vận hành của ORG-002 và yêu cầu của DATA-002, phải tuân thủ tài liệu có thẩm quyền cao hơn và ghi nhận xung đột để Project Owner xử lý; không dùng ORG-002 để tạo ngoại lệ cho DATA-002.

## 13. Tiêu chí nghiệm thu ORG-002

ORG-002 chỉ đủ điều kiện trình phê duyệt khi đáp ứng:

1. Mọi vai trò đều có phạm vi trách nhiệm và giới hạn thẩm quyền rõ ràng.
2. Không có quyền phê duyệt ngầm dành cho AI, Automated Tooling hoặc Copilot.
3. RACI phân biệt rõ Accountable, Responsible, Consulted và Verifier; review/verification không bị đồng nhất với approval.
4. Independent Review được phân biệt với AI self-review.
5. Có tiêu chí kích hoạt, tiêu chí độc lập, cách xử lý bất đồng và phương án khi không có Independent Reviewer.
6. Không có cơ chế Risk Acceptance nào ghi đè yêu cầu bắt buộc của DATA-002.
7. Các đối tượng quản trị được phân biệt mà không tạo lifecycle hoặc state machine mới cho DATA-002.
8. Translation Approval và Technical Validation được tách biệt.
9. Có hồ sơ Risk Acceptance và cơ chế truy nguyên tự nghiệm thu.
10. Quyền repository của Copilot được phân biệt theo từng thao tác, đặc biệt commit, push, PR, merge và release.
11. Không mâu thuẫn với ORG-001, DATA-001 hoặc DATA-002.
12. Không tạo ra yêu cầu triển khai hạ tầng ngoài phạm vi Commission.

## 14. Correction Pass 1 — Change Record

Bản v0.2 thực hiện các hiệu chỉnh đã được Project Owner phê duyệt:

| Correction ID | Phạm vi | Thay đổi trong v0.2 |
|---|---|---|
| ORG2-COR-01 | Section 4–5 | Làm rõ định nghĩa A/R/C/V; phân biệt trách nhiệm thực hiện, xác minh, review và quyền nghiệm thu. |
| ORG2-COR-02 | Section 6 | Phân loại review bắt buộc theo DATA-002, review theo quyết định Project Owner và review khuyến nghị; bổ sung điều kiện độc lập, xử lý bất đồng và trường hợp không có reviewer. |
| ORG2-COR-03 | Section 7 | Thay bảng lifecycle/state bằng bảng phân biệt đối tượng và thông tin cần ghi nhận; xác định rõ nhãn vận hành không phải state DATA-002. |
| ORG2-COR-04 | Section 9, 11 | Bổ sung hồ sơ Risk Acceptance, điều kiện không thể miễn trừ và liên kết truy nguyên. |
| ORG2-COR-05 | Section 3–5, 10 | Phân định quyền Copilot; bổ sung ma trận thao tác repository và phân biệt commit, push, PR, merge, release. |

**Giới hạn Correction Pass:**

- Không sửa EU5VH-ORG-001 v0.1 đã Approved.
- Không thay đổi DATA-001 v0.4 hoặc DATA-002 v0.8.
- Không xây dựng database, API, service hoặc lifecycle engine.
- Không mở rộng Commission EU5VH-COMMISSION-ORG-001.
- Không phê duyệt ORG-002 bằng chính Correction Pass này.

## 15. Trạng thái tài liệu

**Current Status:** DRAFT — Pending Review

**Version:** 0.2

**Correction Pass 1:** Nội dung hiệu chỉnh đã được soạn theo phạm vi được Project Owner phê duyệt.

**Verification Status:** Chờ Independent/Architecture Verification theo quy trình dự án; không tuyên bố đã có đánh giá độc lập.

**Approval Status:** Chưa phê duyệt.

**Implementation Status:** Tài liệu được chuẩn bị để lưu trong repository; không triển khai hệ thống hoặc thay đổi dữ liệu vận hành khác.

**Next Step:** Verification Pass, sau đó Project Owner xem xét và quyết định phê duyệt ORG-002 v0.2.

---

**End of Document**
