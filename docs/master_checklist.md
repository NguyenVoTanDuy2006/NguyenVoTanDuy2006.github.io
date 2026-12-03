# Master Checklist — Data Preprocessing Project

Hạn nộp theo kế hoạch: **23:59 ngày 05/12/2026** (đối chiếu Moodle).

Checklist cấp cao để theo dõi toàn bộ đồ án. Chỉ đánh dấu một mục khi các công việc tương ứng trong checklist chi tiết đã hoàn thành và có bằng chứng nghiệm thu. Các mục chưa tick không đồng nghĩa với chưa bắt đầu.

## Part A — Time Series Preprocessing (30%)

Chi tiết: `time_series_checklist.md`.

- [x] A.1. Data Understanding & EDA — chất lượng dữ liệu, chọn ứng viên và biến đích.
- [x] A.2. Missing Values & Interpolation — MCAR, so sánh nội suy, MAE/RMSE và Ljung–Box.
- [x] A.3. Stationarity & Transformation — ADF, KPSS, PP và lựa chọn phép biến đổi.
- [x] A.4. Decomposition & Anomaly Detection — Additive, Multiplicative, STL và ba phương pháp dị thường.
- [x] A.5. Temporal Feature Engineering & Forecasting — feature matrix, Random Forest, MAE/RMSE, kiểm soát leakage.
- [x] A.6. Granger Causality — kiểm định, ma trận và đồ thị có hướng.
- [x] Nghiệm thu nội dung Part A: kết quả, nhận xét và quyết định có căn cứ.

## Part B — Text Preprocessing (30%)

Chi tiết: `text_checklist.md`.

- [x] B.1. Data Understanding & EDA — độ dài, Mann–Whitney U, Top-50, Word Cloud, TTR, Zipf, phân tích cấu trúc và chọn đầu vào.
- [x] B.2. Text Normalization — đánh giá từng bước và chọn chính sách chuẩn hóa.
- [x] B.3. Tokenization — bốn chiến lược, vocabulary, OOV, sequence length.
- [x] B.4. Stop Words Removal — vocabulary, MI và Naive Bayes.
- [x] B.5. Stemming & Lemmatization — Porter, Snowball, WordNet, collision rate, Logistic Regression 5-fold CV.
- [x] B.6. Traditional Vectorization — BoW, TF-IDF, Word2Vec, dimensions, sparsity, cosine, t-SNE, silhouette.
- [x] B.7. Sentence Transformer — so sánh TF-IDF bằng K-Means và Linear SVM.
- [x] B.8. Final Pipeline Selection — tổng hợp quyết định, đánh giá pipeline nếu thực hiện.
- [x] Nghiệm thu nội dung Part B: kết quả, nhận xét và quyết định có căn cứ.

## Part C — Quality & Book (40%)

Chi tiết: [Quality & Book](Quality%26Book.md).

- [x] C.1. Code Quality Assurance — mã sạch, chú thích, lý thuyết, công thức, kết quả số và nhận xét Markdown.
- [x] C.2. Reproducibility — môi trường, dữ liệu, tài nguyên ngoài và cấu hình thực nghiệm.
- [x] C.3. Repository & Documentation — repository cá nhân, README đầy đủ (tên, MSSV, dữ liệu, cài đặt, build và tài nguyên ngoài), lịch sử commit.
- [x] C.4. Jupyter Book Organization — một book duy nhất, cấu trúc, mục lục, liên kết và trình bày.
- [x] C.5. Project Report — phân tích so sánh, thảo luận, quyết định, hạn chế và kết luận (20% tổng điểm).
- [x] C.6. Integration Testing & Quality Validation — chạy sạch hai notebook, kiểm thử khả năng tái lập, build execute, đối chiếu rubric và hiển thị artifact.
- [x] Nghiệm thu Part C và bàn giao phiên bản đã kiểm thử cho Part D.

G5 PASS theo biên bản QA. Trình duyệt tương tác/responsive chưa xác minh do môi trường browser không khả dụng; xem [biên bản G5](agent_runs/qa/g5-final.md).

## Part D — Finalization & Delivery

Chi tiết: `finalization_checklist.md`.

- [ ] D.1. Release Preparation — chốt, commit và push phiên bản đã nghiệm thu.
- [ ] D.2. GitHub Pages Deployment — xuất bản Jupyter Book.
- [ ] D.3. Production Validation — kiểm tra website công khai, nội dung và phiên bản triển khai.
- [ ] D.4. Submission — xác nhận hạn chính thức, nộp duy nhất một link trên Moodle, xác nhận nộp thành công và duy trì URL.
- [ ] D.5. Oral Examination Preparation — hiểu lý thuyết, code, thực nghiệm, kết quả và bảo vệ quyết định.

## Milestones

- [x] M1 — Part A & B: nội dung nghiên cứu hoàn thành.
- [x] M2 — Part C: sản phẩm đã nghiệm thu, sẵn sàng phát hành.
- [ ] M3 — D.1–D.4: đồ án đã được xuất bản và nộp thành công trước hạn.
- [ ] M4 — D.5: sẵn sàng vấn đáp.

## Execution Principles

- Part A & B: Decision-Driven Data Preprocessing.
- Part C: Continuous Quality Assurance & Integration; thực hiện xuyên suốt A và B, nghiệm thu cuối trước D.
- Part D: Release & Delivery; D.5 có thể chuẩn bị song song.
- Ưu tiên các yêu cầu bắt buộc và các tiêu chí rubric; các đề xuất mở rộng không được làm chậm việc nộp bài.
- Master Checklist theo dõi mốc hoàn thành; checklist chi tiết quản lý công việc cụ thể. Không tính phần trăm checkbox là phần trăm điểm.
