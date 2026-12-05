# Astra medium — review nguồn trước khi có HTML mới

Reviewer: GPT-6.2 Astra, reasoning medium. Review độc lập, chỉ đọc source.
Chưa chốt phần hiển thị HTML/desktop. Ghi nhận bốn P2 và một P3; chưa có bằng
chứng các mục này làm sai Macro F1, MAE hoặc kết quả Granger đã tính.

| Mức | Vị trí | Phát hiện và đề xuất |
|---|---|---|
| P2 | Temporal: `temporal-candidates-title-body`, `temporal-rolling-findings`, `4aac43b8` | Phần chữ còn gọi xe/pháo là hai biến đứng đầu và nói target được chọn từ toàn kỳ. Selector thật chọn xe/APC trên 978 ngày đầu; activity lần lượt xe 99,2843%, APC 99,1820%, pháo 98,5685%. Cần thống nhất cặp xe/APC và tách lịch sử xem toàn kỳ khỏi giao thức hiện tại. |
| P2 | Temporal: `temporal-load`; trang tái lập, mục Chạy notebook chuỗi thời gian | Tham số giới thiệu VAR14/BIC và whiteness kiểu cũ không khớp lưới 6/14/21/28, horizon 33 trong helper. `FORECAST_TREES`/`FORECAST_MIN_LEAF` ở đầu notebook không được truyền vào fit. Nên có một nguồn cấu hình thực sự được dùng. |
| P2 | Text: `5c67f9bf`, `text-nested-cv-intro`; report, mục Nested CV và Đánh giá cuối | OOF 0,752577 chỉ chấm quy trình chọn cấu hình nhánh lexical TF-IDF. Nó không lặp bước chọn giữa E0/E1/E2 trong outer fold. Cần ghi rõ phạm vi cạnh điểm OOF; không suy phát hiện này thành rò rỉ outer_eval. |
| P2 | README: hướng dẫn build với execute | MyST có thể dùng cache khi --execute; câu khẳng định mọi cell luôn được chạy lại từ kernel sạch chưa đủ điều kiện. Cần hướng dẫn lưu cache cũ riêng và kiểm tra receipt thực thi mới. |
| P3 | Text: `text-heldout-f1-comparison`, `c4-text-heldout-f1-interpretation` | Bảng chỉ có E0/E2 và delta E2−E0 nhưng đoạn sau phân tích E1−E0. Nên thêm E1 và delta tương ứng để đối chiếu trực tiếp. |

Reviewer đã đối chiếu prefix 60%, điều kiện đủ mask của Ljung–Box, các đặc trưng
chỉ dùng lịch sử và BH trên đủ 32 hướng. Các đích liên kết file từ năm trang
nguồn có tồn tại trong working tree. Kiểm tra liên kết HTML, hình, bảng và bố
cục desktop còn chờ build mới. Chưa tự sửa findings trong source.
