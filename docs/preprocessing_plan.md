# Kế hoạch thực hiện đồ án tiền xử lý dữ liệu

**Hạn nộp:** 23:59, thứ Bảy, ngày 5/12/2026  
**Thời gian dự kiến:** 6/11–5/12/2026  
**Dữ liệu:** chuỗi thời gian Ukraine War và văn bản Stack Overflow

Kế hoạch được chia theo mốc công việc trong từng tuần, không yêu cầu lịch làm cố định theo ngày. Có thể chuyển việc chưa hoàn thành sang tuần sau. Dành ngày 4–5/12 làm thời gian dự phòng và nộp bài.

## Tuần 1 — Chốt dữ liệu và hoàn thành EDA

**Thời gian:** 6/11–12/11

### Mốc 1: Dữ liệu tái lập được

- Ghi nguồn, giấy phép, cấu trúc và cách tải lại hai bộ dữ liệu.
- Hoàn thiện phần đọc dữ liệu trong notebook.
- Kiểm tra giá trị thiếu, trùng lặp, kiểu dữ liệu và lỗi định dạng.

### Mốc 2: EDA cho cả hai nhánh

- **Chuỗi thời gian:** kiểm tra ngày thiếu/trùng, vẽ biểu đồ theo thời gian, mô tả các biến và phân biệt số liệu tích lũy với số liệu theo ngày.
- **Văn bản:** xem phân bố nhãn, mất cân bằng lớp, độ dài văn bản theo lớp, từ phổ biến và Zipf.

**Điều kiện hoàn thành tuần:** cả hai notebook đọc được dữ liệu và có biểu đồ, bảng thống kê cùng nhận xét ban đầu.

## Tuần 2 — Hoàn thành phần chuỗi thời gian

**Thời gian:** 13/11–19/11

- Xử lý giá trị thiếu: tạo vùng khuyết MCAR và so sánh các cách điền khuyết.
- Kiểm định tính dừng bằng ADF, KPSS và PP; thử biến đổi hoặc differencing khi phù hợp.
- So sánh phân rã additive, multiplicative và STL.
- Tạo đặc trưng thời gian, rolling statistics và lag features.
- Phát hiện dị thường bằng các phương pháp phù hợp.
- Huấn luyện Random Forest dự báo bước tiếp theo và đánh giá bằng MAE/RMSE.
- Phân tích Granger causality nếu các biến trong dữ liệu đáp ứng điều kiện.

**Điều kiện hoàn thành tuần:** notebook chuỗi thời gian chạy hết; kết quả số được lưu trong biến, in ra và giải thích bằng markdown.

## Tuần 3 — Hoàn thành phần văn bản

**Thời gian:** 20/11–26/11

- So sánh các bước chuẩn hóa; kiểm tra riêng cách xử lý HTML, URL và đoạn code.
- So sánh tokenizer bằng vocabulary size, OOV rate và độ dài token.
- Phân tích tác động của stop words.
- So sánh stemming và lemmatization.
- So sánh BoW/TF-IDF với Sentence Transformer; tính silhouette score và phân tích kết quả.
- Dùng stratified split và chỉ số phù hợp với phân bố nhãn.

**Điều kiện hoàn thành tuần:** notebook văn bản chạy hết; kết quả có so sánh và diễn giải. Nếu thiếu thời gian, ưu tiên các mục rubric chấm điểm trước, rồi mới làm phần thử nghiệm nâng cao.

## Tuần 4 — Viết báo cáo và hoàn thiện book

**Thời gian:** 27/11–3/12

- Viết phần so sánh, giải thích kết quả và giới hạn cho từng nhánh.
- Hoàn thiện `book/report.md`, README, nguồn dữ liệu, giấy phép và hướng dẫn build.
- Kiểm tra mỗi kỹ thuật có đủ lý thuyết, code, kết quả và thảo luận.
- Chạy lại notebook từ đầu đến cuối bằng `--execute` và sửa lỗi.
- Kiểm tra workflow deploy và website sau khi build.

**Điều kiện hoàn thành tuần:** không còn TODO quan trọng; book chạy hết và trang deploy hiển thị đúng.

## Dự phòng và nộp

**Thời gian:** 4/12–5/12

- Chỉ xử lý lỗi, kiểm tra liên kết và xác nhận bản cuối đã được deploy.
- Nộp trước 23:59 ngày 5/12/2026; không để việc deploy hoặc tải dữ liệu lần đầu đến ngày cuối.

## Thứ tự ưu tiên khi bị trễ

1. Hoàn thành các hạng mục rubric chấm điểm.
2. Bảo đảm notebook chạy sạch từ đầu đến cuối.
3. Viết phân tích và thảo luận kết quả.
4. Làm các thử nghiệm nâng cao nếu còn thời gian.

Thứ tự này giúp duy trì một đồ án hoàn chỉnh để nộp, kể cả khi không kịp thử mọi phương pháp.
