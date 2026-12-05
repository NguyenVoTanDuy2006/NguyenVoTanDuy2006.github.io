# Astra medium — review Codebook sau build execute

**Build thành công; review còn 4 P2 và 3 P3.** Reviewer độc lập là GPT-6.2
Astra, reasoning medium. Đã xem source và bản HTML mới trên Orca Browser ở
1440×900, đủ năm trang. Chưa sửa findings trong source; đây không phải nghiệm
thu rằng Codebook đã hết vấn đề.

Lượt build dùng `uv run --locked jupyter book build --html --execute
--execute-parallel 1 --strict`, exit code 0. Source không đổi trong lúc chạy.
Temporal đã được thực thi ở attempt 2 rồi dùng lại cache hợp lệ ở attempt 3;
Text được thực thi mới ở attempt 3. Cache có 58/66 entries, 16/14 hình PNG và
không có output error. Các cache MyST chỉ lưu output, không phải notebook
nguồn có thể chạy lại. Bằng chứng nằm trong [build validation](build-validation.json),
[receipt](attempt3-result.json) và [log đã ẩn token](build.log).

## Findings

| Mức | Vị trí | Phát hiện và đề xuất |
|---|---|---|
| P2 | Temporal, Chọn ứng viên, Nhận xét rolling và Thiết kế dự báo; cell `temporal-candidates-title-body`, `temporal-rolling-findings`, `4aac43b8` | Phần chữ còn gọi xe/xe bồn và pháo là hai ứng viên đứng đầu, đồng thời mô tả target được chọn trên toàn kỳ. Bảng thực thi xếp xe 99,2843%, APC 99,1820%, pháo 98,5685% trên 978 ngày đầu. Cần thống nhất cặp xe/APC và phân biệt quy tắc hiện tại với lịch sử từng xem toàn kỳ. |
| P2 | Temporal, cell `temporal-load`; trang tái lập, mục Chạy notebook chuỗi thời gian | Cấu hình đầu notebook ghi VAR tối đa 14 lag và chọn bậc bằng BIC. Hàm thực thi dùng lưới 6/14/21/28 và whiteness lag 33. Đổi `FORECAST_TREES` hoặc `FORECAST_MIN_LEAF` ở đầu notebook không đổi mô hình thực tế. Nên có một nguồn cấu hình được mã fit và hướng dẫn cùng dùng. |
| P2 | Text, cell `5c67f9bf`, `text-nested-cv-intro`; báo cáo, mục Nested CV và Đánh giá cuối | OOF 0,752577 chỉ đánh giá nhánh TF-IDF tự chọn chuẩn hóa, stop words, hình thái và n-gram. Bước chọn giữa E0/E1/E2 không được lặp trong outer fold. Cần ghi rõ phạm vi cạnh điểm OOF; đây không phải phát hiện rò rỉ outer_eval và không làm sai số F1 đã tính. |
| P2 | README, hướng dẫn build với execute | Câu khẳng định `--execute` chạy lại mọi cell chưa nêu điều kiện cache. MyST có thể dùng lại execute cache, như chính Temporal trong attempt 3. Bổ sung cách lưu riêng cache cũ và kiểm tra receipt để xác nhận notebook nào thực sự được chạy mới. |
| P3 | Text, cell `text-heldout-f1-comparison`, `c4-text-heldout-f1-interpretation` | Bảng ngay trước đoạn diễn giải chỉ có E0/E2 và delta E2−E0, trong khi đoạn sau phân tích E1−E0. Nên thêm E1 và delta E1−E0 để người đọc đối chiếu trực tiếp. |
| P3 | Text, cell `a51c4a3e`, `89c12c9b`; bảng chi phí trong báo cáo | Bảng HTML mới đo E0/E1 là 11,088/6,647 giây; phần chữ và báo cáo vẫn ghi 10,098/7,704 giây từ lượt MCP. Dao động thời gian giữa hai lượt là bình thường, nhưng cần gắn nhãn lượt đo hoặc cập nhật chú thích theo output. E2 dùng embedding cache, chưa đo encode mới. |
| P3 | Temporal, Trực quan hóa chuỗi và bảng Granger | Hình EDA 12 ô rộng 1.411 px co còn 722 px, nhãn trục nhỏ ở desktop. Bảng Granger rộng 1.129 px trong vùng cuộn 722 px, phải cuộn mới thấy `p_BH`/`interpret`. Nên chia hình hoặc cho mở kích thước gốc, và đặt cột kết luận gần cặp biến. Không có tràn ngang toàn trang. |

## Phạm vi đã kiểm tra

Reviewer đã đối chiếu chọn target trên prefix 60%, ranh giới outer fold, điều
kiện đủ mask cho Ljung–Box, các đặc trưng chỉ dùng lịch sử và BH trên 32 hướng.
Chưa thấy sai lệch trong Macro F1, lựa chọn APC hoặc kết luận Granger đã đối
chiếu. OOF của lượt CLI có 45.000 Id/vị trí duy nhất, nhãn thật khớp train;
Macro F1 gộp 0,752577. Đây vẫn là OOF của nhánh lexical như nêu ở finding.

Trên browser, đã mở Home, Temporal, Text, Tái lập và Báo cáo. Điều hướng Home
đến Temporal hoạt động; tham chiếu manifest trong báo cáo có preview đúng;
mục lục trang tái lập cuộn tới `#snapshot-du-lieu`. Temporal có 16 hình tải đủ
và 56 bảng; Text có 14 hình tải đủ và 89 bảng. Đã xem trực tiếp hình EDA, Word
Cloud, bảng Granger và bảng chi phí. Root kiểm tra thêm 65 URL cùng origin,
tất cả HTTP 200. Không tuyên bố đã kiểm tra toàn bộ URL bên ngoài hoặc mobile.

[Browser evidence](browser-evidence.json) · [HTTP check](html-http-check.json)
· [OOF check](build-oof-check.json) · [Input audit](input-audit.json)

Ảnh chụp: [Home](screenshots/home.png), [EDA Temporal](screenshots/temporal-eda.png),
[Granger](screenshots/temporal-granger.png), [Text cost](screenshots/text-cost.png),
[Word Cloud](screenshots/text-wordcloud.png), [Report preview](screenshots/report-preview.png).

Attempt 1 bị dừng vì backend Agg làm mất hình; attempt 2 kết thúc SIGTERM sau
khi Temporal đã hoàn tất. Các lần này không được ghi nhận là build toàn bộ
thành công. Attempt 3 là lượt hoàn tất và tạo HTML được review. Không commit,
push hoặc deploy trong yêu cầu này.
