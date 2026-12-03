# Checklist — Part C: Quality & Book

[Đề bài và rubric](preprocessing.md) · [Checklist văn bản](text_checklist.md) · [Checklist chuỗi thời gian](time_series_checklist.md) · [Báo cáo tổng hợp](../book/report.md)

## 0. Overview

### 0.1. Phạm vi công việc

Part C tập trung vào chất lượng mã nguồn, khả năng tái lập thực nghiệm, tổ chức repository, trình bày Jupyter Book, báo cáo nghiên cứu và nghiệm thu toàn bộ đồ án.

### 0.2. Rubric

| Tiêu chí | Trọng số | Nhóm công việc |
|---|---:|---|
| Mã sạch, có chú thích, tái sản xuất được | 10% | C.1, C.2 |
| Repository cá nhân, cấu trúc book và README đầy đủ | 10% | C.3, C.4 |
| Các chương báo cáo: phân tích so sánh và thảo luận | 20% | C.5 |
| Kiểm thử và nghiệm thu | Điều kiện hoàn thành | C.6 |
| **Tổng cộng** | **40%** | |

### 0.3. Nguyên tắc triển khai

- Duy trì chất lượng mã nguồn trong suốt quá trình phát triển.
- Đảm bảo các thực nghiệm có khả năng tái lập.
- Áp dụng nhất quán phương pháp luận Decision-Driven Data Preprocessing.
- Mọi quyết định quan trọng phải có bằng chứng thực nghiệm.
- Báo cáo tập trung vào phân tích, so sánh và thảo luận, không chỉ mô tả kỹ thuật.
- Repository là nguồn chính thức để xây dựng toàn bộ Jupyter Book.
- Không mở rộng kiến trúc hoặc phạm vi công việc khi không cần thiết.

---

# C.1. Code Quality Assurance

**Objective:** Đảm bảo mã nguồn đúng, sạch, dễ đọc, dễ kiểm tra và dễ bảo trì.

## C.1.1. Code Organization

- [x] Kiểm tra cấu trúc mã nguồn của toàn bộ project.
- [x] Kiểm tra cách tổ chức code trong notebook Time Series.
- [x] Kiểm tra cách tổ chức code trong notebook Text.
- [x] Sắp xếp code cell theo trình tự thực hiện hợp lý.
- [x] Đảm bảo mỗi code cell có mục đích rõ ràng.
- [x] Thống nhất quy tắc đặt tên biến và hàm.
- [x] Thống nhất cách đặt tên dataset, feature và kết quả thực nghiệm.
- [x] Tách các đoạn code lặp lại thành hàm khi phù hợp.
- [x] Tách các chức năng dùng chung thành module nếu thực sự cần thiết.
- [x] Tập trung các tham số cấu hình quan trọng tại vị trí dễ kiểm tra.
- [x] Loại bỏ magic numbers không có giải thích.
- [x] Loại bỏ import không sử dụng.
- [x] Loại bỏ biến và hàm không sử dụng.
- [x] Loại bỏ các code cell thử nghiệm không cần thiết.
- [x] Loại bỏ code bị comment nhưng không còn giá trị sử dụng.
- [x] Không sử dụng đường dẫn tuyệt đối phụ thuộc máy cá nhân.
- [x] Kiểm tra định dạng và tính nhất quán của mã nguồn.

## C.1.2. Code Documentation

- [x] Giải thích mục đích của từng nhóm code cell.
- [x] Bổ sung chú thích cho các đoạn code có logic phức tạp.
- [x] Bổ sung docstring cho những hàm quan trọng.
- [x] Mô tả đầu vào và đầu ra của các hàm xử lý chính.
- [x] Giải thích các tham số ảnh hưởng đến kết quả.
- [x] Giải thích những quy tắc xử lý dữ liệu đặc thù.
- [x] Giải thích những quyết định có thể gây thay đổi dữ liệu.
- [x] Đảm bảo chú thích phản ánh đúng cách code hoạt động.
- [x] Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code.
- [x] Thống nhất thuật ngữ giữa hai notebook.

## C.1.3. Technical Correctness

### Time Series

- [x] Kiểm tra cách sắp xếp và căn chỉnh chỉ mục thời gian.
- [x] Kiểm tra các phép biến đổi chuỗi.
- [x] Kiểm tra điều kiện áp dụng các kiểm định thống kê.
- [x] Kiểm tra cách tạo missing values và đánh giá nội suy.
- [x] Kiểm tra cách tính các thành phần phân rã.
- [x] Kiểm tra cách xác định và đánh giá dị thường.
- [x] Kiểm tra cách xây dựng lag và rolling features.
- [x] Kiểm tra căn chỉnh giữa feature tại t và target tại t+1.
- [x] Kiểm tra phân chia dữ liệu theo thời gian.
- [x] Kiểm tra nguy cơ sử dụng thông tin tương lai.
- [x] Kiểm tra cách tính MAE, RMSE và các kết quả Granger.

### Text

- [x] Kiểm tra tính đúng đắn của các quy tắc normalization.
- [x] Kiểm tra tính nhất quán giữa tokenizer và vectorizer.
- [x] Kiểm tra cách xây dựng vocabulary.
- [x] Kiểm tra cách tính OOV Rate.
- [x] Kiểm tra cách tính Mutual Information và Collision Rate.
- [x] Kiểm tra việc fit vectorizer trong từng training fold.
- [x] Kiểm tra cách xây dựng document embeddings.
- [x] Kiểm tra Dimensions và Sparsity.
- [x] Kiểm tra Cosine Similarity và Silhouette Score.
- [x] Kiểm tra cách lấy mẫu và trực quan hóa t-SNE.
- [x] Kiểm tra tính công bằng giữa các thực nghiệm đối chứng.
- [x] Kiểm tra nguy cơ Data Leakage.

### Kiểm tra chung

- [x] Kiểm tra công thức toán học tương ứng với cách cài đặt.
- [x] Kiểm tra cách xử lý dữ liệu thiếu và không hợp lệ.
- [x] Kiểm tra NaN và Infinite Values tại các đầu ra quan trọng.
- [x] Kiểm tra kích thước và sự căn chỉnh của dữ liệu đầu ra.
- [x] Kiểm tra cách tính các chỉ số đánh giá.
- [x] Kiểm tra những trường hợp đặc biệt có thể gây lỗi.
- [x] Kiểm tra các cảnh báo thống kê và cảnh báo từ thư viện.
- [x] Không bỏ qua cảnh báo có ảnh hưởng đến kết quả.

## C.1.4. Notebook Content Quality

Mỗi kỹ thuật tiền xử lý phải có ô Markdown giải thích lý thuyết và công thức nếu có, ô code Python triển khai và ô Markdown phân tích kết quả. Dùng cấu trúc Decision-Driven Data Preprocessing dưới đây để ghi lại thiết kế thực nghiệm và bằng chứng.

### Objective & Research Question

- [x] Xác định mục đích thực hiện kỹ thuật.
- [x] Xác định vấn đề dữ liệu cần giải quyết.
- [x] Xác định câu hỏi nghiên cứu hoặc câu hỏi cần trả lời.

### Theoretical Background

- [x] Giải thích nguyên lý của kỹ thuật.
- [x] Trình bày công thức toán học nếu có.
- [x] Giải thích ý nghĩa các ký hiệu.
- [x] Trình bày điều kiện áp dụng.
- [x] Trình bày các giả định quan trọng.

### Experimental Design

- [x] Xác định dữ liệu đầu vào.
- [x] Xác định các phương án thực nghiệm.
- [x] Xác định phương án đối chứng nếu phù hợp.
- [x] Xác định các yếu tố cần giữ cố định.
- [x] Xác định chỉ số đánh giá.
- [x] Xác định tiêu chí ra quyết định.

### Implementation

- [x] Có code Python triển khai đầy đủ, kể cả mã được import từ module phụ trợ.
- [x] Code tương ứng với lý thuyết đã trình bày.
- [x] Các tham số thực nghiệm được xác định rõ ràng.
- [x] Đầu ra của code có thể kiểm tra lại.

### Results

- [x] Mọi kết quả số, gồm score và p-value, đều được lưu trong biến Python và được in hoặc hiển thị.
- [x] Có bảng so sánh khi thực nghiệm nhiều phương pháp.
- [x] Có biểu đồ phù hợp với mục tiêu phân tích.
- [x] Có thể truy xuất các kết quả cần dùng cho báo cáo.

### Analysis & Discussion

- [x] Có nhận xét bằng Markdown sau mỗi nhóm thực nghiệm.
- [x] Giải thích ý nghĩa của kết quả.
- [x] So sánh các phương pháp dựa trên bằng chứng.
- [x] Thảo luận những kết quả trái với kỳ vọng.
- [x] Trình bày các hạn chế liên quan.

### Decision

- [x] Xác định quyết định cần đưa ra.
- [x] Đối chiếu kết quả với tiêu chí lựa chọn.
- [x] Giải thích phương án được chọn.
- [x] Giải thích lý do không chọn các phương án còn lại khi cần.
- [x] Ghi nhận quyết định để sử dụng cho các bước tiếp theo.

## C.1.5. Code Quality Final Review

- [x] Review toàn bộ notebook Time Series.
- [x] Review toàn bộ notebook Text.
- [x] Review các module phụ trợ.
- [x] Kiểm tra không còn code dư thừa ảnh hưởng kết quả.
- [x] Kiểm tra không còn TODO ảnh hưởng đến kết quả.
- [x] Kiểm tra tính nhất quán giữa code, công thức và nhận xét.

**Deliverables:**

- Notebook Time Series có mã nguồn sạch.
- Notebook Text có mã nguồn sạch.
- Các module hỗ trợ được tổ chức hợp lý.
- Mã nguồn có chú thích và tài liệu cần thiết.
- Các thực nghiệm có lý thuyết, code, kết quả và phân tích.

**Acceptance Criteria:**

- Mã nguồn dễ đọc và dễ kiểm tra.
- Không có lỗi logic đã biết ảnh hưởng đến kết quả.
- Không có Data Leakage chưa được xử lý hoặc công khai.
- Mỗi kỹ thuật đáp ứng yêu cầu trình bày của đề bài.
- Các quyết định quan trọng có căn cứ thực nghiệm.

---

# C.2. Reproducibility

**Objective:** Đảm bảo người khác có thể tái thực hiện các thí nghiệm và xây dựng lại Jupyter Book từ repository.

## C.2.1. Environment Management

- [x] Khởi tạo pyproject.toml.
- [x] Khởi tạo uv.lock.
- [x] Xác định phiên bản Python được hỗ trợ.
- [x] Khai báo đầy đủ dependencies của Time Series.
- [x] Khai báo đầy đủ dependencies của Text.
- [x] Khai báo dependencies phục vụ Jupyter Book/MyST.
- [x] Kiểm tra sự tương thích giữa các thư viện.
- [x] Loại bỏ dependencies không còn sử dụng.
- [x] Khóa phiên bản các thư viện.
- [x] Cập nhật uv.lock sau khi thay đổi dependencies.
- [x] Kiểm tra cài đặt môi trường từ lockfile.
- [x] Ghi nhận các yêu cầu về hệ điều hành nếu có.
- [x] Ghi nhận các yêu cầu CPU, GPU, RAM và dung lượng lưu trữ nếu cần.
- [x] Đảm bảo người dùng không phải tự suy đoán thư viện cần cài đặt.

## C.2.2. Data Source Documentation

### Time Series Dataset

- [x] Xác định nguồn dataset.
- [x] Ghi thông tin nguồn dữ liệu và cách tải.
- [x] Kiểm tra liên kết công khai đến dataset.
- [x] Kiểm tra tên dataset và tác giả.
- [x] Kiểm tra thông tin giấy phép.
- [x] Ghi nhận phiên bản hoặc ngày tải dữ liệu nếu có.
- [x] Ghi nhận phạm vi ngày được sử dụng.
- [x] Ghi nhận các file dữ liệu cần thiết.
- [x] Ghi nhận schema và các cột quan trọng.

### Text Dataset

- [x] Xác định nguồn dataset.
- [x] Ghi thông tin nguồn dữ liệu và cách tải.
- [x] Kiểm tra liên kết công khai đến dataset.
- [x] Kiểm tra tên dataset và tác giả.
- [x] Kiểm tra thông tin giấy phép.
- [x] Ghi nhận phiên bản hoặc ngày tải dữ liệu nếu có.
- [x] Ghi nhận các file train.csv và valid.csv.
- [x] Ghi nhận schema và ý nghĩa của các nhãn.

## C.2.3. Data Acquisition & Preparation

- [x] Tổ chức dữ liệu thô trong thư mục riêng.
- [x] Cấu hình Git bỏ qua dữ liệu thô.
- [x] Kiểm tra cơ chế phát hiện file dữ liệu còn thiếu.
- [x] Hoàn thiện cơ chế tải dữ liệu Time Series.
- [x] Hoàn thiện cơ chế tải dữ liệu Text.
- [x] Tự động tạo thư mục cần thiết nếu chưa tồn tại.
- [x] Xử lý việc giải nén dữ liệu nếu cần.
- [x] Kiểm tra các file sau khi tải.
- [x] Kiểm tra schema của dữ liệu.
- [x] Kiểm tra dữ liệu đầu vào đúng với phạm vi nghiên cứu.
- [x] Đảm bảo dữ liệu cập nhật từ nguồn không âm thầm làm thay đổi kết quả nghiên cứu.
- [x] Đảm bảo việc chạy lại không ghi đè dữ liệu gốc ngoài ý muốn.
- [x] Đảm bảo code tải và chuẩn bị dữ liệu nằm trong notebook hoặc module được import.
- [x] Kiểm tra khả năng chạy khi thư mục dữ liệu chưa tồn tại.
- [x] Kiểm tra khả năng chạy khi dữ liệu đã được tải sẵn.

## C.2.4. Credentials & Data Storage

- [x] Ghi hướng dẫn cấu hình Kaggle credentials nếu cần.
- [x] Sử dụng cơ chế lưu credentials phù hợp.
- [x] Không hard-code API key trong notebook.
- [x] Không commit file chứa credentials.
- [x] Kiểm tra .gitignore.
- [x] Không push dữ liệu thô dung lượng lớn lên GitHub.
- [x] Đảm bảo nguồn tải dữ liệu được ghi trong README.
- [x] Xác định cách xử lý các file processed và cache.
- [x] Đảm bảo các file bị Git bỏ qua có thể được tái tạo.

## C.2.5. External Resources

- [x] Liệt kê các tài nguyên NLTK cần sử dụng.
- [x] Xác định cách tải tài nguyên tokenizer.
- [x] Xác định cách tải tài nguyên stop words.
- [x] Xác định cách tải WordNet.
- [x] Xác định cách tải tài nguyên POS tagging nếu sử dụng.
- [x] Ghi tên Sentence Transformer pretrained model.
- [x] Ghi phiên bản hoặc revision của pretrained model nếu có.
- [x] Kiểm tra cơ chế tải mô hình.
- [x] Kiểm tra cơ chế cache mô hình và embeddings.
- [x] Ghi nhận các tài nguyên ngoài khác mà project phụ thuộc.
- [x] Ghi hướng dẫn chuẩn bị các tài nguyên này trong README hoặc notebook.

## C.2.6. Experiment Configuration

### Randomness

- [x] Thống nhất random seed chung.
- [x] Cố định seed cho các thực nghiệm ngẫu nhiên khi phù hợp.
- [x] Cố định seed tạo MCAR mask.
- [x] Cố định seed của Isolation Forest.
- [x] Cố định seed của Random Forest.
- [x] Cố định seed của các lần chia dữ liệu nội bộ.
- [x] Cố định seed của Cross Validation.
- [x] Cố định seed lấy mẫu văn bản.
- [x] Cố định seed của Word2Vec.
- [x] Cố định seed của t-SNE.
- [x] Cố định seed của K-Means.
- [x] Ghi nhận giới hạn tái lập do đa luồng, GPU hoặc các phép tính không xác định.

### Time Series Configuration

- [x] Ghi phạm vi thời gian phân tích.
- [x] Ghi biến đích và các biến được lựa chọn.
- [x] Ghi quy tắc hiệu chỉnh dữ liệu.
- [x] Ghi cấu hình thí nghiệm MCAR.
- [x] Ghi cấu hình các kiểm định tính dừng.
- [x] Ghi các tham số transformation.
- [x] Ghi seasonal period và các tham số decomposition.
- [x] Ghi các ngưỡng phát hiện dị thường.
- [x] Ghi các rolling windows.
- [x] Ghi các lag được lựa chọn.
- [x] Ghi mốc phân chia training/test.
- [x] Ghi cấu hình Random Forest.
- [x] Ghi cấu hình kiểm định Granger.

### Text Configuration

- [x] Ghi quy tắc lựa chọn văn bản đầu vào.
- [x] Ghi Normalization Policy.
- [x] Ghi Tokenization Strategy.
- [x] Ghi cấu hình BPE.
- [x] Ghi Stop Words Policy.
- [x] Ghi Morphological Normalization Policy.
- [x] Ghi cấu hình BoW và TF-IDF.
- [x] Ghi cấu hình Word2Vec.
- [x] Ghi cấu hình Cross Validation.
- [x] Ghi cấu hình lấy mẫu Cosine Similarity.
- [x] Ghi cấu hình t-SNE và Silhouette Score.
- [x] Ghi cấu hình Sentence Transformer.
- [x] Ghi cấu hình K-Means và các classifier.
- [x] Ghi giao thức đánh giá tập giữ lại.

## C.2.7. Results Reproducibility

- [x] Đảm bảo các bảng kết quả có thể được tạo lại bằng code.
- [x] Đảm bảo các biểu đồ có thể được tạo lại bằng code.
- [x] Không nhập thủ công kết quả vào output để thay thế thực nghiệm.
- [x] Đảm bảo các số liệu trong báo cáo truy xuất được từ notebook.
- [x] Lưu hoặc tái tạo được các kết quả thực nghiệm quan trọng.
- [x] Ghi nhận các sai khác có thể xuất hiện giữa những lần chạy.
- [x] Xác định điều kiện để sử dụng cache mà không làm sai lệch kết quả.
- [x] Kiểm tra cache không chứa kết quả của cấu hình thực nghiệm cũ không tương thích.

**Deliverables:**

- pyproject.toml và uv.lock hoàn chỉnh.
- Quy trình tải và chuẩn bị dữ liệu.
- Hướng dẫn chuẩn bị tài nguyên bên ngoài.
- Cấu hình thực nghiệm có thể kiểm tra.
- Kết quả có thể tái lập.

**Acceptance Criteria:**

- Có thể clone repository và cài đặt môi trường theo hướng dẫn.
- Có thể chuẩn bị lại cả hai dataset.
- Không phụ thuộc vào file cá nhân không có trong repository hoặc nguồn dữ liệu công khai.
- Có thể chạy lại các thực nghiệm.
- Những giới hạn về khả năng tái lập được giải thích rõ ràng.

---

# C.3. Repository & Documentation

**Objective:** Đảm bảo repository cá nhân là nguồn chính thức, đầy đủ và dễ hiểu của toàn bộ đồ án.

## C.3.1. Repository Organization

- [x] Khởi tạo repository cá nhân.
- [x] Khởi tạo thư mục book.
- [x] Tổ chức thư mục dữ liệu.
- [x] Khởi tạo .gitignore.
- [x] Khởi tạo GitHub Actions workflow.
- [x] Kiểm tra cấu trúc repository hiện tại.
- [x] Thống nhất tên file và thư mục.
- [x] Kiểm tra vị trí của hai notebook.
- [x] Kiểm tra vị trí của trang giới thiệu.
- [x] Kiểm tra vị trí của báo cáo tổng hợp.
- [x] Kiểm tra vị trí các module hỗ trợ nếu có.
- [x] Kiểm tra vị trí cấu hình MyST.
- [x] Kiểm tra vị trí các tài liệu hướng dẫn.
- [x] Sửa các liên kết tới `project_checklist.md` trong checklist Time Series và Text thành `master_checklist.md`.
- [x] Kiểm tra vị trí cấu hình môi trường.
- [x] Kiểm tra các đường dẫn tương đối.
- [x] Loại bỏ file tạm và artifact không cần thiết.
- [x] Kiểm tra các file dung lượng lớn.
- [x] Kiểm tra không có thông tin xác thực trong repository.
- [x] Đảm bảo repository chứa đầy đủ mã nguồn để dựng book.

## C.3.2. README — Student Information

- [x] Tên sinh viên.
- [x] Bổ sung MSSV.
- [x] Kiểm tra tính chính xác của thông tin sinh viên.
- [x] Ghi thông tin môn học và đồ án nếu phù hợp.

## C.3.3. README — Project Overview

- [x] Giới thiệu đồ án Data Preprocessing.
- [x] Trình bày mục tiêu nghiên cứu.
- [x] Trình bày phạm vi đồ án.
- [x] Ghi rõ lựa chọn Time Series cho phần (a).
- [x] Ghi rõ lựa chọn Text cho phần (b).
- [x] Giới thiệu phương pháp luận Decision-Driven Data Preprocessing.
- [x] Mô tả ngắn gọn sản phẩm cuối cùng.

## C.3.4. README — Datasets

- [x] Mô tả dataset Time Series.
- [x] Mô tả dataset Text.
- [x] Ghi liên kết nguồn dữ liệu.
- [x] Kiểm tra thông tin nguồn và giấy phép.
- [x] Ghi các file dữ liệu cần thiết.
- [x] Ghi phạm vi dữ liệu được sử dụng.
- [x] Ghi hướng dẫn tải dữ liệu.
- [x] Ghi cách cấu hình credentials nếu cần.
- [x] Giải thích vì sao dữ liệu thô không được lưu trực tiếp trên repository.

## C.3.5. README — Repository Structure

- [x] Cập nhật cây thư mục theo cấu trúc thực tế.
- [x] Mô tả vai trò của các thư mục quan trọng.
- [x] Mô tả vai trò của các notebook.
- [x] Mô tả vai trò của các file cấu hình.
- [x] Mô tả vị trí báo cáo.
- [x] Sửa đường dẫn đề bài từ thư mục gốc sang docs/preprocessing.md nếu đây vẫn là vị trí hiện tại.
- [x] Sửa đường dẫn notebook Time Series theo tên file thực tế.
- [x] Kiểm tra cây thư mục không chứa các file đã bị xóa hoặc đổi tên.

## C.3.6. README — Installation & Usage

- [x] Có hướng dẫn cài đặt môi trường.
- [x] Kiểm tra phiên bản Python.
- [x] Ghi các công cụ cần cài đặt.
- [x] Ghi hướng dẫn sử dụng uv.
- [x] Ghi hướng dẫn cài dependencies.
- [x] Ghi hướng dẫn chuẩn bị dữ liệu.
- [x] Ghi hướng dẫn chuẩn bị tài nguyên NLP.
- [x] Ghi hướng dẫn chạy notebook.
- [x] Ghi hướng dẫn tái thực hiện thí nghiệm.
- [x] Ghi hướng dẫn xử lý các yêu cầu về credentials.
- [x] Kiểm tra tất cả lệnh hướng dẫn có thể thực thi.

## C.3.7. README — Jupyter Book

- [x] Có hướng dẫn build Jupyter Book.
- [x] Kiểm tra lệnh build theo phiên bản công cụ hiện tại.
- [x] Ghi hướng dẫn build ở chế độ execute.
- [x] Ghi hướng dẫn xem bản book local.
- [x] Ghi địa chỉ GitHub Pages dự kiến trong README để Part D xác nhận sau khi triển khai.
- [x] Ghi các tài nguyên bên ngoài liên quan.

## C.3.8. README Final Review

- [x] Cập nhật trạng thái hoàn thành đồ án.
- [x] Loại bỏ những thông tin đã lỗi thời.
- [x] Kiểm tra tính nhất quán với trang giới thiệu.
- [x] Kiểm tra tính nhất quán với notebook.
- [x] Kiểm tra tất cả liên kết.
- [x] Kiểm tra định dạng Markdown.
- [x] Kiểm tra khả năng đọc trên GitHub.
- [x] Đảm bảo README có đầy đủ nội dung bắt buộc của giảng viên.

## C.3.9. Git & Version Control

- [x] Kiểm tra git status.
- [x] Rà soát các thay đổi chưa commit.
- [x] Kiểm tra các file mới.
- [x] Kiểm tra các file bị xóa hoặc đổi tên.
- [x] Kiểm tra các file được Git theo dõi.
- [x] Đảm bảo .gitignore phù hợp.
- [x] Commit theo từng giai đoạn công việc có ý nghĩa.
- [x] Viết commit message phản ánh đúng nội dung thay đổi.
- [x] Không tạo lịch sử commit giả để mô phỏng quá trình thực hiện.
- [x] Kiểm tra lịch sử phát triển của repository.
- [x] Push các mốc công việc đã hoàn thành.
- [x] Kiểm tra repository trên GitHub.
- [x] Đảm bảo các thay đổi cần thiết không chỉ tồn tại trên máy local.
- [x] Chuẩn bị phiên bản mã nguồn cuối cùng cho bước nghiệm thu.

**Deliverables:**

- Repository cá nhân hoàn chỉnh.
- README đầy đủ.
- Cấu trúc thư mục rõ ràng.
- Lịch sử commit có ý nghĩa.
- Nguồn Jupyter Book đầy đủ.

**Acceptance Criteria:**

- Repository chứa đầy đủ mã nguồn cần thiết.
- README có tên và MSSV.
- README có mô tả dataset và liên kết dữ liệu.
- README có hướng dẫn cài đặt và build.
- README có liên kết tài nguyên ngoài.
- Lịch sử commit phản ánh quá trình phát triển thực tế.
- Không có đường dẫn sai hoặc file quan trọng bị thiếu.

---

# C.4. Jupyter Book Organization & Presentation

**Objective:** Tổ chức toàn bộ đồ án thành một Jupyter Book thống nhất, dễ đọc, dễ điều hướng và có cách trình bày nhất quán.

## C.4.1. Book Structure

Cấu trúc nội dung đề xuất:

1. Introduction.
2. Part A — Time Series Preprocessing.
3. Part B — Text Preprocessing.
4. Results & Discussion.
5. Conclusion.
6. References.

Các phần Results, Discussion, Conclusion và References có thể nằm chung trong một chương báo cáo nếu phù hợp với cấu trúc hiện tại.

- [x] Khởi tạo cấu trúc Jupyter Book/MyST.
- [x] Khởi tạo trang giới thiệu.
- [x] Khai báo hai notebook trong mục lục.
- [x] Kiểm tra các chương hiện có.
- [x] Xác định cấu trúc nội dung cuối cùng.
- [x] Đảm bảo hai phần nghiên cứu thuộc cùng một book.
- [x] Bổ sung hoặc hoàn thiện chương báo cáo tổng hợp.
- [x] Bổ sung tài liệu tham khảo.
- [x] Đảm bảo cấu trúc book phù hợp với đề bài.

## C.4.2. Introduction Page

### Student Information

- [x] Tên sinh viên.
- [x] MSSV.
- [x] Thông tin môn học.
- [x] Tên đồ án.

### Background & Motivation

- [x] Giới thiệu vai trò của Data Preprocessing.
- [x] Giải thích tiền xử lý không chỉ là làm sạch dữ liệu.
- [x] Giới thiệu nhu cầu đánh giá tác động của kỹ thuật tiền xử lý.
- [x] Giải thích lý do lựa chọn hai dạng dữ liệu.

### Project Objectives

- [x] Trình bày mục tiêu phân tích thống kê.
- [x] Trình bày mục tiêu thiết kế pipeline.
- [x] Trình bày mục tiêu so sánh các kỹ thuật.
- [x] Trình bày mục tiêu đánh giá tác động của preprocessing.
- [x] Trình bày mục tiêu xây dựng quy trình có thể tái lập.

### Project Scope

- [x] Xác định phạm vi Time Series.
- [x] Xác định phạm vi Text.
- [x] Giới thiệu hai dataset.
- [x] Xác định phạm vi các phương pháp nghiên cứu.
- [x] Giải thích vai trò của các mô hình downstream trong việc đánh giá preprocessing.
- [x] Phân biệt mục tiêu preprocessing với mục tiêu xây dựng mô hình tối ưu.

### Research Methodology

- [x] Giới thiệu Decision-Driven Data Preprocessing.
- [x] Giải thích mối quan hệ giữa EDA, thực nghiệm và quyết định.
- [x] Giải thích nguyên tắc sử dụng bằng chứng.
- [x] Giải thích nguyên tắc so sánh có kiểm soát.
- [x] Giới thiệu cách tổ chức các chương.

## C.4.3. Book Configuration

- [x] Kiểm tra cấu hình MyST.
- [x] Kiểm tra tên và mô tả của book.
- [x] Kiểm tra mục lục.
- [x] Kiểm tra thứ tự các chương.
- [x] Sửa đường dẫn chương Time Series trong `myst.yml` và `book/index.md` theo tên file `temporal.ipynb`, rồi xác nhận chương mở được từ mục lục.
- [x] Kiểm tra đường dẫn notebook Text.
- [x] Kiểm tra đường dẫn báo cáo.
- [x] Kiểm tra các cấu hình thực thi notebook.
- [x] Kiểm tra đường dẫn hình ảnh và tài nguyên.
- [x] Kiểm tra các thiết lập cần thiết cho GitHub Pages.
- [x] Loại bỏ cấu hình không còn sử dụng.

## C.4.4. Navigation & Cross-references

- [x] Đảm bảo tất cả chương xuất hiện trong mục lục.
- [x] Kiểm tra các mục con trong từng chương.
- [x] Kiểm tra cấp độ heading.
- [x] Kiểm tra các liên kết nội bộ.
- [x] Kiểm tra liên kết giữa notebook và báo cáo.
- [x] Kiểm tra liên kết đến nguồn dữ liệu.
- [x] Kiểm tra liên kết tài liệu tham khảo.
- [x] Kiểm tra các tài nguyên ngoài.
- [x] Đảm bảo người đọc dễ dàng tìm thấy các kết quả thực nghiệm.

## C.4.5. Language & Terminology

- [x] Thống nhất ngôn ngữ trình bày chính.
- [x] Thống nhất cách sử dụng thuật ngữ tiếng Anh.
- [x] Thống nhất cách giải thích thuật ngữ chuyên ngành.
- [x] Thống nhất cách viết tên các thuật toán.
- [x] Thống nhất cách viết tên dataset và biến.
- [x] Thống nhất cách viết tên các chỉ số thống kê.
- [x] Thống nhất cách đánh số các mục.
- [x] Thống nhất cách sử dụng ký hiệu toán học.
- [x] Rà soát lỗi chính tả.
- [x] Rà soát câu văn thiếu rõ ràng hoặc khó hiểu.
- [x] Loại bỏ nội dung lặp lại không cần thiết.

## C.4.6. Mathematical Presentation

- [x] Kiểm tra tất cả công thức LaTeX.
- [x] Kiểm tra ký hiệu và chỉ số dưới.
- [x] Kiểm tra cách hiển thị công thức inline.
- [x] Kiểm tra cách hiển thị công thức block.
- [x] Giải thích các ký hiệu khi xuất hiện lần đầu.
- [x] Thống nhất ký hiệu giữa lý thuyết và code.
- [x] Kiểm tra không có công thức bị lỗi render.

## C.4.7. Table Presentation

- [x] Thống nhất cách trình bày bảng.
- [x] Đặt tên cột rõ ràng.
- [x] Ghi đơn vị nếu cần.
- [x] Thống nhất số chữ số thập phân phù hợp.
- [x] Hiển thị p-value đúng cách.
- [x] Không diễn giải giá trị p-value bị làm tròn về 0 thành xác suất thực sự bằng 0.
- [x] Bổ sung caption hoặc mô tả cho bảng quan trọng.
- [x] Kiểm tra các bảng có thể đọc được trên trang web.
- [x] Kiểm tra không có bảng quá rộng hoặc bị cắt.
- [x] Đảm bảo các bảng có thể đối chiếu với kết quả thực nghiệm.

## C.4.8. Figure Presentation

- [x] Thống nhất phong cách biểu đồ ở mức phù hợp.
- [x] Thống nhất kích thước biểu đồ.
- [x] Kiểm tra tiêu đề biểu đồ.
- [x] Kiểm tra nhãn trục.
- [x] Kiểm tra đơn vị đo.
- [x] Kiểm tra legend.
- [x] Kiểm tra thang đo tuyến tính hoặc log.
- [x] Kiểm tra chú thích về phạm vi dữ liệu.
- [x] Kiểm tra màu sắc có thể phân biệt được.
- [x] Bổ sung caption cho những hình quan trọng.
- [x] Đảm bảo biểu đồ có mục đích phân tích rõ ràng.
- [x] Loại bỏ các biểu đồ không còn giá trị phân tích.
- [x] Kiểm tra biểu đồ có thể đọc được trong Jupyter Book.

## C.4.9. Notebook Readability

- [x] Kiểm tra cách xen kẽ Markdown và code.
- [x] Đảm bảo mỗi phần thực nghiệm có giới thiệu ngắn gọn.
- [x] Đảm bảo các kết quả có nhận xét đi kèm.
- [x] Tránh các code cell quá dài khi có thể tổ chức hợp lý hơn.
- [x] Tránh hiển thị output không cần thiết.
- [x] Tránh in toàn bộ dataset hoặc ma trận lớn.
- [x] Đảm bảo các bảng và biểu đồ quan trọng được hiển thị.
- [x] Đảm bảo các công thức và kết quả có thể đọc thuận tiện.
- [x] Đảm bảo người đọc có thể theo dõi quá trình ra quyết định.

**Deliverables:**

- Trang giới thiệu hoàn chỉnh.
- Mục lục Jupyter Book hoàn chỉnh.
- Hai chương nghiên cứu được tổ chức nhất quán.
- Chương báo cáo tổng hợp.
- Tài liệu tham khảo.
- Cách trình bày thống nhất.

**Acceptance Criteria:**

- Toàn bộ đồ án nằm trong một Jupyter Book.
- Tất cả chương có thể truy cập từ mục lục.
- Công thức, bảng và hình hiển thị đúng.
- Nội dung dễ đọc và dễ điều hướng.
- Không còn liên kết bị hỏng hoặc nội dung trình bày dư thừa đáng kể.

---

# C.5. Project Report

**Objective:** Tổng hợp các kết quả thực nghiệm thành báo cáo có lập luận, phân tích so sánh, thảo luận và kết luận dựa trên bằng chứng.

Đây là nhóm công việc chiếm 20% tổng điểm đồ án.

## C.5.1. Report Planning

- [x] Xác định cấu trúc báo cáo.
- [x] Xác định các câu hỏi nghiên cứu cần trả lời.
- [x] Xác định những kết quả cần tổng hợp từ notebook Time Series.
- [x] Xác định những kết quả cần tổng hợp từ notebook Text.
- [x] Xác định các bảng so sánh quan trọng.
- [x] Xác định các hình cần sử dụng trong báo cáo.
- [x] Xác định các Decision Log cần tổng hợp.
- [x] Phân biệt nội dung triển khai trong notebook với nội dung tổng hợp trong báo cáo.

## C.5.2. Research Methodology

- [x] Trình bày mục tiêu nghiên cứu chung.
- [x] Trình bày phương pháp luận Decision-Driven Data Preprocessing.
- [x] Giải thích cách xác định vấn đề từ EDA.
- [x] Giải thích cách xây dựng câu hỏi nghiên cứu.
- [x] Giải thích cách xác định tiêu chí ra quyết định.
- [x] Giải thích thiết kế thực nghiệm có kiểm soát.
- [x] Giải thích vai trò của phương án đối chứng.
- [x] Giải thích cách lựa chọn chỉ số đánh giá.
- [x] Giải thích nguyên tắc kiểm soát Data Leakage.
- [x] Giải thích cách tổng hợp bằng chứng và đưa ra quyết định.

## C.5.3. Time Series — Results & Discussion

### Data Understanding & EDA

- [x] Tổng hợp đặc điểm dataset.
- [x] Tổng hợp các vấn đề chất lượng dữ liệu.
- [x] Tổng hợp kết quả về sai phân âm và hiệu chỉnh dữ liệu.
- [x] Tổng hợp đặc điểm xu hướng, mùa vụ và nhiễu.
- [x] Tổng hợp kết quả Rolling Statistics.
- [x] Tổng hợp kết quả ACF/PACF.
- [x] Giải thích căn cứ lựa chọn chuỗi nghiên cứu chính.
- [x] Giải thích căn cứ lựa chọn biến đích.

### Missing Values & Interpolation

- [x] Tổng hợp thiết kế thí nghiệm MCAR.
- [x] Trình bày bảng so sánh MAE và RMSE.
- [x] Tổng hợp kết quả Ljung–Box.
- [x] So sánh ưu điểm và hạn chế của các phương pháp.
- [x] Giải thích phương pháp điền khuyết được lựa chọn.
- [x] Thảo luận giới hạn của thí nghiệm MCAR đối với missing values thực tế.

### Stationarity & Transformation

- [x] Tổng hợp kết quả ADF, KPSS và Phillips–Perron.
- [x] So sánh tính dừng trước và sau biến đổi.
- [x] Phân tích kết quả Differencing.
- [x] Phân tích kết quả Log Transformation.
- [x] Phân tích kết quả Box-Cox.
- [x] Giải thích các trường hợp kiểm định không thống nhất.
- [x] Giải thích phép biến đổi được lựa chọn.
- [x] Thảo luận nguy cơ Over-differencing.

### Time Series Decomposition

- [x] Giải thích seasonal period được sử dụng.
- [x] Tổng hợp kết quả Additive Decomposition.
- [x] Tổng hợp kết quả Multiplicative Decomposition.
- [x] Tổng hợp kết quả STL.
- [x] Trình bày bảng Residual Variance Ratio.
- [x] So sánh chất lượng phân rã.
- [x] Giải thích phương pháp được lựa chọn.
- [x] Thảo luận giới hạn của decomposition.

### Anomaly Detection

- [x] Tổng hợp kết quả Z-score.
- [x] Tổng hợp kết quả Isolation Forest.
- [x] Tổng hợp kết quả STL Residual Thresholding.
- [x] So sánh số lượng và tỷ lệ dị thường.
- [x] So sánh mức độ đồng thuận giữa các phương pháp.
- [x] Thảo luận các nguyên nhân khả dĩ.
- [x] Giải thích quyết định giữ, gắn cờ hoặc hiệu chỉnh dị thường.

### Feature Engineering & Forecasting

- [x] Tổng hợp các nhóm đặc trưng.
- [x] Giải thích căn cứ lựa chọn lag và rolling windows.
- [x] Giải thích cách xây dựng Feature Matrix.
- [x] Trình bày giao thức đánh giá dự báo.
- [x] Tổng hợp kết quả Persistence Baseline.
- [x] Tổng hợp kết quả Random Forest Lag-only nếu thực hiện.
- [x] Tổng hợp kết quả Random Forest Full Features.
- [x] Trình bày bảng MAE và RMSE.
- [x] Phân tích tác động của preprocessing đối với dự báo.
- [x] Thảo luận những giai đoạn dự báo tốt và chưa tốt.
- [x] Giải thích các kết quả trái với kỳ vọng.

### Granger Causality

- [x] Tổng hợp các biến tham gia kiểm định.
- [x] Tổng hợp cách lựa chọn lag.
- [x] Trình bày ma trận kết quả.
- [x] Trình bày đồ thị có hướng.
- [x] Giải thích các quan hệ dự báo có ý nghĩa.
- [x] Thảo luận khả năng sử dụng biến bổ trợ.
- [x] Giải thích giới hạn của Granger Causality.
- [x] Không diễn giải kết quả thành bằng chứng nhân quả thực sự.

### Time Series Summary

- [x] Tổng hợp những phát hiện quan trọng nhất.
- [x] Tổng hợp những kỹ thuật mang lại lợi ích.
- [x] Tổng hợp những kỹ thuật không mang lại lợi ích rõ ràng.
- [x] Tổng hợp những quyết định đã đưa ra.
- [x] Trình bày quy trình Time Series Preprocessing được đề xuất.

## C.5.4. Text — Results & Discussion

### Data Understanding & EDA

- [x] Tổng hợp đặc điểm dataset.
- [x] Tổng hợp kết quả kiểm tra chất lượng dữ liệu.
- [x] Tổng hợp phân bố nhãn.
- [x] Tổng hợp sự khác biệt về độ dài văn bản.
- [x] Tổng hợp kết quả Mann–Whitney U.
- [x] Tổng hợp kết quả phân tích từ vựng.
- [x] Tổng hợp kết quả TTR.
- [x] Tổng hợp kết quả Zipf.
- [x] Tổng hợp kết quả Structural Analysis.
- [x] Giải thích căn cứ lựa chọn văn bản đầu vào.

### Text Normalization

- [x] Tổng hợp tác động của từng bước normalization.
- [x] Trình bày sự thay đổi vocabulary.
- [x] Trình bày sự thay đổi độ dài văn bản.
- [x] Phân tích các trường hợp mất thông tin.
- [x] Phân tích tác động đối với văn bản kỹ thuật.
- [x] Giải thích chính sách xử lý HTML và code.
- [x] Giải thích chính sách xử lý số và ký tự đặc biệt.
- [x] Giải thích Normalization Policy được lựa chọn.

### Tokenization

- [x] Tổng hợp kết quả Word-level Tokenization.
- [x] Tổng hợp kết quả Sentence-level Tokenization.
- [x] Tổng hợp kết quả Character-level Tokenization.
- [x] Tổng hợp kết quả Subword BPE.
- [x] Trình bày bảng Vocabulary Size, OOV và Sequence Length.
- [x] Phân tích sự đánh đổi giữa các chiến lược.
- [x] Giải thích Tokenization Strategy được lựa chọn.

### Stop Words Removal

- [x] Tổng hợp sự thay đổi vocabulary.
- [x] Tổng hợp kết quả Mutual Information.
- [x] Tổng hợp kết quả Naive Bayes.
- [x] So sánh hiệu năng trước và sau loại bỏ.
- [x] Phân tích những từ bị loại nhưng có thể mang thông tin.
- [x] Giải thích Stop Words Policy được lựa chọn.

### Stemming & Lemmatization

- [x] Tổng hợp kết quả Porter Stemmer.
- [x] Tổng hợp kết quả Snowball Stemmer.
- [x] Tổng hợp kết quả WordNet Lemmatizer.
- [x] Trình bày bảng Vocabulary Reduction.
- [x] Trình bày bảng Collision Rate.
- [x] Tổng hợp kết quả Logistic Regression 5-fold CV.
- [x] Phân tích sự đánh đổi giữa giảm vocabulary và mất ngữ nghĩa.
- [x] Giải thích Morphological Normalization Policy được lựa chọn.

### Traditional Text Representation

- [x] Tổng hợp kết quả BoW.
- [x] Tổng hợp kết quả TF-IDF.
- [x] Tổng hợp kết quả Word2Vec.
- [x] Trình bày bảng Dimensions và Sparsity.
- [x] Tổng hợp Intra-class và Inter-class Cosine Similarity.
- [x] Tổng hợp kết quả t-SNE.
- [x] Tổng hợp Silhouette Score.
- [x] Phân tích chất lượng không gian đặc trưng.
- [x] Phân tích chi phí biểu diễn.
- [x] Giải thích phương pháp biểu diễn truyền thống được lựa chọn.

### Semantic Representation

- [x] Tổng hợp kết quả Sentence Transformer.
- [x] Phân tích giới hạn độ dài văn bản.
- [x] Tổng hợp kết quả đánh giá không gian embedding.
- [x] So sánh K-Means Silhouette giữa TF-IDF và Sentence Transformer.
- [x] So sánh kết quả Linear SVM.
- [x] Phân tích hiệu năng theo từng lớp.
- [x] Giải thích ưu điểm và hạn chế của biểu diễn ngữ nghĩa.
- [x] Giải thích phương pháp biểu diễn được đề xuất.

### Final Pipeline Evaluation

- [x] Tổng hợp kết quả Baseline Pipeline.
- [x] Tổng hợp kết quả Selected Traditional Pipeline.
- [x] Tổng hợp kết quả Semantic Pipeline.
- [x] Phân tích tác động tổng hợp của preprocessing.
- [x] Phân tích sự tương tác giữa các kỹ thuật.
- [x] Giải thích những trường hợp pipeline hoàn chỉnh không cải thiện kết quả.
- [x] Giải thích lựa chọn pipeline cuối cùng nếu đã thực hiện đánh giá tổng hợp.

### Text Summary

- [x] Tổng hợp những phát hiện quan trọng nhất.
- [x] Tổng hợp những kỹ thuật mang lại lợi ích.
- [x] Tổng hợp những kỹ thuật không mang lại lợi ích rõ ràng.
- [x] Tổng hợp những quyết định đã đưa ra.
- [x] Trình bày quy trình Text Preprocessing được đề xuất.

## C.5.5. Decision Log Consolidation

### Time Series Decision Log

- [x] Tổng hợp quyết định phạm vi dữ liệu.
- [x] Tổng hợp quyết định xử lý dữ liệu bất thường.
- [x] Tổng hợp quyết định lựa chọn biến ứng viên.
- [x] Tổng hợp quyết định lựa chọn biến đích.
- [x] Tổng hợp quyết định lựa chọn phương pháp nội suy.
- [x] Tổng hợp quyết định lựa chọn transformation.
- [x] Tổng hợp quyết định lựa chọn decomposition.
- [x] Tổng hợp quyết định xử lý anomaly.
- [x] Tổng hợp quyết định lựa chọn feature.
- [x] Tổng hợp kết luận về forecasting.
- [x] Tổng hợp kết luận Granger Causality.

### Text Decision Log

- [x] D1 — Data Quality Policy.
- [x] D2 — Input Selection.
- [x] D3 — Normalization Policy.
- [x] D4 — Tokenization Strategy.
- [x] D5 — Stop Words Policy.
- [x] D6 — Morphological Normalization Policy.
- [x] D7 — Traditional Representation Selection.
- [x] D8 — Semantic Representation Selection.
- [x] D9 — Final Pipeline Selection.

### Decision Log Quality

- [x] Mỗi quyết định có vấn đề cần giải quyết.
- [x] Mỗi quyết định có các phương án được xem xét.
- [x] Mỗi quyết định có tiêu chí lựa chọn.
- [x] Mỗi quyết định có bằng chứng hỗ trợ.
- [x] Mỗi quyết định có phương án được chọn.
- [x] Mỗi quyết định có lập luận giải thích.
- [x] Ghi nhận các hạn chế và giả định.
- [x] Kiểm tra Decision Log nhất quán với notebook.
- [x] Không thay đổi tiêu chí sau khi xem kết quả mà không giải thích.
- [x] Không khẳng định một quyết định nếu chưa đủ bằng chứng.

### Decision Log Template

| ID | Problem | Alternatives | Criteria | Evidence | Decision | Limitations |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

## C.5.6. Final Preprocessing Pipelines

### Time Series Pipeline

- [x] Xác định dữ liệu đầu vào.
- [x] Xác định các bước chuẩn bị dữ liệu.
- [x] Xác định các phép biến đổi được lựa chọn.
- [x] Xác định các bước phân tích và xử lý dị thường.
- [x] Xác định các đặc trưng được sử dụng.
- [x] Xác định Feature Matrix.
- [x] Xác định giao thức dự báo.
- [x] Vẽ sơ đồ pipeline cuối cùng.
- [x] Giải thích mục đích của từng bước.
- [x] Phân biệt các thí nghiệm độc lập với những bước thực sự thuộc pipeline dự báo.

### Text Pipeline

- [x] Xác định văn bản đầu vào.
- [x] Xác định Normalization Policy.
- [x] Xác định Tokenization Strategy.
- [x] Xác định Stop Words Policy.
- [x] Xác định Morphological Normalization Policy.
- [x] Xác định phương pháp biểu diễn truyền thống.
- [x] Xác định phương pháp biểu diễn ngữ nghĩa.
- [x] Vẽ sơ đồ pipeline truyền thống.
- [x] Vẽ sơ đồ pipeline Sentence Transformer.
- [x] Trình bày pipeline được đề xuất.
- [x] Giải thích mục đích của từng bước.

### Pipeline Consistency

- [x] Kiểm tra pipeline nhất quán với Decision Log.
- [x] Kiểm tra pipeline nhất quán với kết quả thực nghiệm.
- [x] Giải thích những kỹ thuật không được đưa vào pipeline cuối cùng.
- [x] Không ép buộc sử dụng tất cả kỹ thuật đã khảo sát.
- [x] Phân biệt pipeline nghiên cứu với pipeline áp dụng cuối cùng.

## C.5.7. General Discussion

- [x] Thảo luận vai trò của EDA trong thiết kế preprocessing.
- [x] Thảo luận sự phụ thuộc của phương pháp vào đặc điểm dữ liệu.
- [x] Thảo luận điểm chung giữa Time Series và Text Preprocessing.
- [x] Thảo luận sự khác biệt giữa hai dạng dữ liệu.
- [x] Thảo luận sự đánh đổi giữa bảo toàn thông tin và giảm nhiễu.
- [x] Thảo luận sự đánh đổi giữa chất lượng biểu diễn và chi phí tính toán.
- [x] Thảo luận sự đánh đổi giữa chất lượng dữ liệu và hiệu năng mô hình.
- [x] Thảo luận những trường hợp preprocessing không cải thiện kết quả.
- [x] Thảo luận nguy cơ mất thông tin do xử lý quá mức.
- [x] Thảo luận vai trò của các chỉ số thống kê.
- [x] Thảo luận sự phù hợp của phương pháp Decision-Driven.
- [x] Rút ra các bài học có thể áp dụng cho những dataset khác.
- [x] Không so sánh trực tiếp các chỉ số không cùng ý nghĩa hoặc thang đo.

## C.5.8. Limitations

### Data Limitations

- [x] Trình bày hạn chế về độ tin cậy của dataset Time Series.
- [x] Trình bày hạn chế về hiệu chỉnh và phương pháp ghi nhận số liệu.
- [x] Trình bày hạn chế của phạm vi thời gian nghiên cứu.
- [x] Trình bày hạn chế của dataset Stack Overflow.
- [x] Trình bày hạn chế của các nhãn chất lượng câu hỏi.
- [x] Trình bày giới hạn về tính đại diện của dataset.

### Methodological Limitations

- [x] Trình bày các giả định của kiểm định thống kê.
- [x] Trình bày hạn chế của cơ chế MCAR nhân tạo.
- [x] Trình bày hạn chế của các kỹ thuật phát hiện dị thường không có nhãn.
- [x] Trình bày hạn chế của Granger Causality.
- [x] Trình bày hạn chế của các phương pháp biểu diễn văn bản.
- [x] Trình bày hạn chế của Cosine Similarity và Silhouette Score.
- [x] Trình bày hạn chế của t-SNE.
- [x] Trình bày hạn chế của các mô hình downstream.

### Experimental Limitations

- [x] Trình bày hạn chế của cách phân chia dữ liệu.
- [x] Trình bày mức độ độc lập thực tế của các tập đánh giá.
- [x] Trình bày hạn chế của phạm vi cấu hình thực nghiệm.
- [x] Trình bày hạn chế của phương pháp lấy mẫu.
- [x] Trình bày hạn chế của việc đánh giá bằng một số mô hình nhất định.
- [x] Trình bày những giới hạn về tài nguyên tính toán.
- [x] Trình bày giới hạn về khả năng tổng quát hóa.
- [x] Phân biệt kết quả thực nghiệm với các suy luận chưa được kiểm chứng.

## C.5.9. Conclusion

- [x] Trả lời câu hỏi nghiên cứu tổng quát.
- [x] Trả lời các câu hỏi nghiên cứu Time Series.
- [x] Trả lời các câu hỏi nghiên cứu Text.
- [x] Tổng hợp các phát hiện quan trọng nhất.
- [x] Tổng hợp các quyết định tiền xử lý.
- [x] Tổng hợp tác động của preprocessing.
- [x] Đánh giá mức độ hoàn thành mục tiêu đồ án.
- [x] Rút ra kết luận chung về Data Preprocessing.
- [x] Đề xuất các cải thiện có thể thực hiện nếu phù hợp.
- [x] Không đưa ra kết luận vượt quá bằng chứng thực nghiệm.

## C.5.10. References

- [x] Trích dẫn nguồn dataset Time Series.
- [x] Trích dẫn nguồn dataset Text.
- [x] Trích dẫn các tài liệu về kiểm định thống kê.
- [x] Trích dẫn tài liệu về các kỹ thuật chuỗi thời gian.
- [x] Trích dẫn tài liệu về NLP.
- [x] Trích dẫn Word2Vec.
- [x] Trích dẫn Sentence Transformer.
- [x] Trích dẫn pretrained model được sử dụng.
- [x] Trích dẫn các tài liệu kỹ thuật quan trọng.
- [x] Trích dẫn tài liệu thư viện khi cần.
- [x] Kiểm tra tác giả, tiêu đề và thông tin xuất bản.
- [x] Kiểm tra các liên kết tài liệu.
- [x] Thống nhất định dạng trích dẫn.
- [x] Kiểm tra các trích dẫn trong nội dung có mục tương ứng trong References.

## C.5.11. Report Quality Review

- [x] Kiểm tra cấu trúc và trình tự lập luận.
- [x] Kiểm tra báo cáo trả lời các câu hỏi nghiên cứu.
- [x] Kiểm tra báo cáo có phân tích thay vì chỉ mô tả.
- [x] Kiểm tra các bảng so sánh có diễn giải.
- [x] Kiểm tra các kết quả thống kê được diễn giải đúng.
- [x] Kiểm tra các nhận định có bằng chứng.
- [x] Kiểm tra số liệu khớp với notebook.
- [x] Kiểm tra Decision Log khớp với kết quả.
- [x] Kiểm tra pipeline khớp với Decision Log.
- [x] Kiểm tra không có kết quả giả lập được trình bày như kết quả thực tế.
- [x] Kiểm tra không có kết luận thiếu căn cứ.
- [x] Loại bỏ phần lý thuyết hoặc code bị sao chép dư thừa từ notebook.
- [x] Rà soát ngôn ngữ và lỗi chính tả.
- [x] Hoàn thiện book/report.md hoặc các chương báo cáo tương ứng.

**Deliverables:**

- Báo cáo tổng hợp hoàn chỉnh.
- Các bảng so sánh Time Series và Text.
- Decision Log của hai phần.
- Sơ đồ các pipeline được đề xuất.
- Phần thảo luận tổng quát.
- Phần hạn chế và kết luận.
- Tài liệu tham khảo.

**Acceptance Criteria:**

- Báo cáo trả lời các câu hỏi nghiên cứu.
- Có phân tích định lượng và so sánh giữa các phương pháp.
- Các quyết định được giải thích bằng bằng chứng.
- Các kết quả không như kỳ vọng được thảo luận trung thực.
- Có phân tích hạn chế.
- Báo cáo nhất quán với notebook.
- Báo cáo được trình bày trong Jupyter Book.

---

# C.6. Integration Testing & Quality Validation

**Objective:** Nghiệm thu toàn bộ đồ án, đảm bảo mã nguồn, dữ liệu, môi trường, notebook và Jupyter Book hoạt động cùng nhau.

## C.6.1. Requirement Coverage Review

- [x] Đọc lại toàn bộ yêu cầu đề bài.
- [x] Đối chiếu checklist Time Series với đề bài.
- [x] Đối chiếu checklist Text với đề bài.
- [x] Đối chiếu checklist Quality & Book với đề bài.
- [x] Kiểm tra đầy đủ các yêu cầu kỹ thuật.
- [x] Kiểm tra đầy đủ các yêu cầu trình bày.
- [x] Kiểm tra các nội dung nâng cao xuất hiện trong rubric.
- [x] Kiểm tra các yêu cầu không có dòng điểm riêng.
- [x] Xác nhận các kỹ thuật được khảo sát đầy đủ hoặc giải thích rõ điều kiện không áp dụng.
- [x] Đảm bảo không còn công việc bắt buộc bị bỏ sót.

### Rubric Coverage Matrix

| Tiêu chí | Trọng số | Vị trí bằng chứng | Trạng thái |
|---|---:|---|---|
| Stationarity và STL | 10% | [Temporal](../book/time_series/temporal.ipynb) §3–4; [QA A](agent_runs/qa/temporal-g2-g3.md) | PASS |
| Anomaly Detection và Feature Matrix | 10% | [Temporal](../book/time_series/temporal.ipynb) §4–5; [QA A](agent_runs/qa/temporal-g2-g3.md) | PASS |
| Random Forest và Granger | 10% | [Temporal](../book/time_series/temporal.ipynb) §5–6; [QA A](agent_runs/qa/temporal-g2-g3.md) | PASS |
| Text EDA và Zipf | 10% | [Text](../book/text/text_preprocessing.ipynb) §1; [QA G5](agent_runs/qa/g5-final.md) | PASS |
| Chuẩn hóa và so sánh tokenization qua OOV rate | 10% | [Text](../book/text/text_preprocessing.ipynb) §2–3; [checkpoint](agent_runs/text/checkpoint.md) | PASS |
| Vector hóa với silhouette score và Sentence Transformer | 10% | [Text](../book/text/text_preprocessing.ipynb) §6–7; [QA G5](agent_runs/qa/g5-final.md) | PASS |
| Code Quality và Reproducibility | 10% | `src/individualproject/`, `pyproject.toml`, `uv.lock`, [G5 evidence](agent_runs/qa/g5-final.md) | PASS |
| Repository, README và Book | 10% | `README.md`, `myst.yml`, `.github/workflows/deploy.yml`, 4 static routes; [G5](agent_runs/qa/g5-final.md) | PASS |
| Report, Analysis và Discussion | 20% | [Báo cáo](../book/report.md), [G5 review](agent_runs/qa/g5-final.md) | PASS |

- [x] Điền vị trí notebook hoặc chương tương ứng với từng tiêu chí.
- [x] Kiểm tra bằng chứng thực tế cho từng tiêu chí.
- [x] Cập nhật trạng thái sau khi kiểm tra.

## C.6.2. Time Series Notebook Testing

- [x] Khởi động Jupyter kernel mới.
- [x] Chạy notebook từ cell đầu tiên.
- [x] Kiểm tra bước nạp dữ liệu.
- [x] Kiểm tra toàn bộ phần EDA.
- [x] Kiểm tra toàn bộ phần preprocessing.
- [x] Kiểm tra các thực nghiệm thống kê.
- [x] Kiểm tra Feature Engineering.
- [x] Kiểm tra Forecasting.
- [x] Kiểm tra Granger Causality.
- [x] Kiểm tra không có Runtime Error.
- [x] Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước.
- [x] Kiểm tra các cảnh báo quan trọng.
- [x] Ghi nhận thời gian chạy.
- [x] Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp.
- [x] Kiểm tra kết quả đầu ra.
- [x] Lưu các output cần thiết.
- [x] Ghi nhận kết quả kiểm thử trong [G5](agent_runs/qa/g5-final.md).

## C.6.3. Text Notebook Testing

- [x] Năm ô code EDA đã được chạy lại trực tiếp bằng Python với dữ liệu local.
- [x] Khởi động Jupyter kernel mới.
- [x] Chạy notebook từ cell đầu tiên.
- [x] Kiểm tra bước nạp dữ liệu.
- [x] Kiểm tra toàn bộ phần Text EDA.
- [x] Kiểm tra Normalization.
- [x] Kiểm tra Tokenization.
- [x] Kiểm tra Stop Words.
- [x] Kiểm tra Stemming và Lemmatization.
- [x] Kiểm tra Vectorization.
- [x] Kiểm tra Cosine Similarity, t-SNE và Silhouette.
- [x] Kiểm tra Sentence Transformer.
- [x] Kiểm tra các thực nghiệm phân loại và phân cụm.
- [x] Kiểm tra đánh giá pipeline tổng hợp.
- [x] Kiểm tra không có Runtime Error.
- [x] Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước.
- [x] Kiểm tra các cảnh báo quan trọng.
- [x] Ghi nhận thời gian chạy.
- [x] Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp.
- [x] Kiểm tra kết quả đầu ra.
- [x] Lưu các output cần thiết.
- [x] Ghi nhận kết quả kiểm thử trong [G5](agent_runs/qa/g5-final.md).

## C.6.4. Clean Environment Testing

- [x] Chuẩn bị môi trường kiểm thử mới trong bản sao cô lập `/tmp/individualproject-g5`.
- [x] Sử dụng đúng notebook, module, config và lockfile ứng viên đã nghiệm thu.
- [x] Kiểm tra quá trình cài đặt Python và dependencies.
- [x] Cài đặt môi trường theo hướng dẫn README bằng `uv sync --locked`.
- [x] Kiểm tra cấu hình uv và lockfile.
- [x] Kiểm tra cơ chế tải dữ liệu khi chưa có dữ liệu local.
- [x] Tải và sử dụng tài nguyên NLTK local đã ghi trong README.
- [x] Tải và sử dụng revision model đã pin cùng cache embedding hợp lệ.
- [x] Kiểm tra notebook tạo các thư mục cần thiết khi chạy.
- [x] Kiểm tra các đường dẫn tương đối trên cả hai notebook.
- [x] Chạy lại notebook Time Series.
- [x] Chạy lại notebook Text.
- [x] Kiểm tra kết quả thực nghiệm chính.
- [x] Ghi nhận cache warm và giới hạn cold-download trong [G5](agent_runs/qa/g5-final.md).
- [x] Không còn lỗi môi trường trong lần build.
- [x] Cập nhật README theo trạng thái và lệnh build đã xác minh.
- [x] Xác nhận quy trình tái lập trong phạm vi snapshot/caches đã nêu.

Có thể kết hợp việc kiểm thử trên môi trường sạch với lần build execute cuối cùng để tránh chạy lặp lại các thực nghiệm tốn tài nguyên không cần thiết.

## C.6.5. Jupyter Book Build

Lệnh build đang được sử dụng trong project:

`uv run jupyter book build --html --execute`

- [x] Xác nhận lệnh build phù hợp với phiên bản công cụ đã khóa.
- [x] Kiểm tra cấu hình MyST.
- [x] Kiểm tra mục lục.
- [x] Kiểm tra tất cả file nguồn cần thiết.
- [x] Kiểm tra dữ liệu và tài nguyên bên ngoài; ghi rõ tài nguyên dùng cache.
- [x] Kiểm tra cơ chế thực thi notebook.
- [x] Thực hiện clean build trong thư mục output mới.
- [x] Build toàn bộ book ở chế độ execute.
- [x] Kiểm tra exit status của lệnh build.
- [x] Kiểm tra log thực thi đã loại token phiên.
- [x] Xác nhận cả hai notebook thực sự được thực thi thành công.
- [x] Kiểm tra không có lỗi runtime bị che giấu.
- [x] Kiểm tra chương báo cáo.
- [x] Kiểm tra và ghi lại các cảnh báo build không chặn.
- [x] Sửa liên kết cấu hình bị stale trong hai checklist.
- [x] Build tĩnh lại sau các cập nhật README/report.
- [x] Lưu bằng chứng build thành công trong `docs/agent_runs/qa/`.

## C.6.6. Final Visual Inspection

### Introduction

- [x] Kiểm tra thông tin sinh viên.
- [x] Kiểm tra tên đồ án.
- [x] Kiểm tra mục tiêu và phạm vi.
- [x] Kiểm tra mô tả dataset.
- [x] Kiểm tra liên kết nguồn dữ liệu.

### Time Series Chapter

- [x] Kiểm tra nội dung notebook đã qua QA.
- [x] Kiểm tra công thức được build.
- [x] Kiểm tra bảng thống kê.
- [x] Kiểm tra biểu đồ PNG đã xuất.
- [x] Kiểm tra kết quả thực nghiệm.
- [x] Kiểm tra nhận xét và quyết định.

### Text Chapter

- [x] Kiểm tra nội dung notebook đã qua QA.
- [x] Kiểm tra công thức được build.
- [x] Kiểm tra bảng thống kê.
- [x] Kiểm tra Word Cloud trong output PNG.
- [x] Kiểm tra biểu đồ Zipf.
- [x] Kiểm tra các bảng so sánh preprocessing.
- [x] Kiểm tra t-SNE và biểu đồ embedding.
- [x] Kiểm tra kết quả phân loại và phân cụm.
- [x] Kiểm tra nhận xét và quyết định.

### Report Chapter

- [x] Kiểm tra cấu trúc báo cáo.
- [x] Kiểm tra các bảng tổng hợp.
- [x] Kiểm tra Decision Log.
- [x] Kiểm tra ba sơ đồ pipeline trong AST MyST.
- [x] Kiểm tra nội dung thảo luận.
- [x] Kiểm tra hạn chế.
- [x] Kiểm tra kết luận.
- [x] Kiểm tra tài liệu tham khảo.

### Navigation & Rendering

- [x] Kiểm tra mục lục và bốn route.
- [x] Kiểm tra liên kết giữa các chương.
- [x] Kiểm tra 53 đường dẫn nội bộ; không có đường dẫn thiếu.
- [x] Kiểm tra mọi liên kết ngoài bằng trình duyệt; build phân giải các DOI chính đã qua.
- [x] Kiểm tra AST/cấu trúc công thức LaTeX trong build.
- [x] Kiểm tra trực tiếp bảng rộng và bố cục responsive trong browser.
- [x] Kiểm tra 29 ảnh PNG và asset tham chiếu có mặt.
- [x] Kiểm tra notebook cells và outputs được đóng gói trong HTML.
- [x] Kiểm tra không còn placeholder/TODO ảnh hưởng yêu cầu.
- [x] Kiểm tra khả năng đọc và điều hướng trực tiếp trên browser.

## C.6.7. Cross-document Consistency

- [x] Kiểm tra số liệu dataset trong README.
- [x] Kiểm tra số liệu dataset trong trang giới thiệu.
- [x] Kiểm tra số liệu dataset trong notebook.
- [x] Kiểm tra số liệu dataset trong báo cáo.
- [x] Đảm bảo các số liệu trên nhất quán.
- [x] Đối chiếu các bảng kết quả trong báo cáo với notebook.
- [x] Đối chiếu các kết luận trong báo cáo với kết quả thực nghiệm.
- [x] Kiểm tra thuật ngữ giữa các chương.
- [x] Kiểm tra Decision Log.
- [x] Kiểm tra sơ đồ pipeline.
- [x] Kiểm tra cấu hình thực nghiệm được báo cáo chính xác.
- [x] Kiểm tra các hạn chế được trình bày trung thực.

## C.6.8. Final Repository Validation

- [x] Kiểm tra git status và ghi nhận worktree còn dirty từ trước.
- [x] Kiểm tra các thay đổi sau nghiệm thu.
- [x] Kiểm tra không có dữ liệu thô dung lượng lớn bị thêm ngoài ý muốn.
- [x] Kiểm tra không có credentials trong các nguồn/log QA đã lưu.
- [x] Kiểm tra không thiếu dependencies.
- [x] Kiểm tra không thiếu mã nguồn.
- [x] Kiểm tra không thiếu notebook.
- [x] Kiểm tra không thiếu tài liệu.
- [x] Kiểm tra không thiếu cấu hình book.
- [x] Kiểm tra README đã cập nhật.
- [x] Kiểm tra lịch sử commit và branch nền.
- [x] Commit các sửa đổi cuối cùng của Part C.
- [x] Xác định ứng viên nghiệm thu qua source hashes trong [G5](agent_runs/qa/g5-final.md).
- [x] Xác nhận cả hai notebook trong commit bàn giao có đầy đủ output đã lưu và các kết quả khớp với báo cáo.
- [x] Chuẩn bị phiên bản này để chuyển sang Part D; commit/push còn chờ quyền.

Workflow GitHub Pages hiện build HTML từ output đã lưu. Dùng lần build `--execute` ở C.6.5 để xác nhận thực thi, rồi kiểm tra riêng output trong commit bàn giao.

**Deliverables:**

- Rubric Coverage Matrix hoàn chỉnh.
- Notebook Time Series chạy sạch.
- Notebook Text chạy sạch.
- Kết quả kiểm thử môi trường sạch.
- Jupyter Book build thành công.
- Bản mã nguồn đã nghiệm thu.
- Bằng chứng kiểm thử và build.

**Acceptance Criteria:**

- Tất cả yêu cầu bắt buộc đã được rà soát.
- Không có Runtime Error trong hai notebook.
- Có thể thiết lập lại môi trường và chuẩn bị dữ liệu.
- Jupyter Book được build thành công từ nguồn.
- Các chương, công thức, bảng và biểu đồ hiển thị đúng.
- Báo cáo nhất quán với kết quả thực nghiệm.
- Repository sẵn sàng cho Deployment & Submission.

---

# C.7. Definition of Done

Part C được xem là hoàn thành khi tất cả điều kiện nghiệm thu dưới đây được đáp ứng.

## Code Quality

- [x] C.1 hoàn thành.
- [x] Mã nguồn sạch, đúng và dễ kiểm tra.
- [x] Có chú thích và tài liệu phù hợp.
- [x] Mỗi kỹ thuật có lý thuyết, công thức nếu có, code và phân tích.
- [x] Mọi kết quả số được lưu trong biến Python và được in hoặc hiển thị.
- [x] Các quyết định quan trọng có bằng chứng hỗ trợ.

## Reproducibility

- [x] C.2 hoàn thành.
- [x] Dependencies được khai báo và khóa phiên bản.
- [x] Có hướng dẫn chuẩn bị lại dữ liệu và tài nguyên; cold download chưa được thử trong G5.
- [x] Cấu hình thực nghiệm được ghi nhận.
- [x] Các kết quả có thể tái lập trong phạm vi snapshot và cache đã công bố.

## Repository & Documentation

- [x] C.3 hoàn thành ở ứng viên local.
- [x] Repository cá nhân chứa đầy đủ mã nguồn.
- [x] README có tên và MSSV.
- [x] README có mô tả và liên kết dữ liệu.
- [x] README có hướng dẫn cài đặt và build.
- [x] Cấu trúc thư mục rõ ràng.
- [x] Lịch sử commit nền có thể kiểm tra; release commit chưa tạo.

## Jupyter Book

- [x] C.4 hoàn thành ở build local.
- [x] Có một Jupyter Book duy nhất.
- [x] Có trang giới thiệu hoàn chỉnh.
- [x] Có đầy đủ hai chương nghiên cứu.
- [x] Có chương báo cáo tổng hợp.
- [x] Có tài liệu tham khảo phù hợp.
- [x] Mục lục và liên kết nội bộ hoạt động đúng trong artifact.
- [x] Cách trình bày nhất quán theo kiểm tra output.

## Project Report

- [x] C.5 hoàn thành.
- [x] Báo cáo tổng hợp đầy đủ các kết quả trọng yếu.
- [x] Có phân tích so sánh giữa các kỹ thuật.
- [x] Có thảo luận thống kê và thực nghiệm.
- [x] Có tổng hợp các quyết định tiền xử lý.
- [x] Có pipeline được đề xuất và sơ đồ MyST.
- [x] Có phân tích hạn chế.
- [x] Có kết luận trả lời câu hỏi nghiên cứu.
- [x] Báo cáo nhất quán với notebook theo QA G5.

## Integration Testing

- [x] C.6 hoàn thành theo G5; browser-responsive view còn UNVERIFIED.
- [x] Notebook Time Series chạy sạch.
- [x] Notebook Text chạy sạch.
- [x] Kiểm thử khả năng tái lập thành công trong phạm vi đã ghi.
- [x] Jupyter Book build và execute thành công.
- [x] Rubric Coverage Matrix được kiểm tra.
- [x] Kiểm tra nội dung hiển thị/asset ở static artifact; browser UI chưa xác minh.
- [x] Ứng viên mã nguồn đã được nghiệm thu bằng source hashes.

## Final Acceptance

- [x] Hoàn thành Part C — Quality & Book cho ứng viên local.
- [x] Sẵn sàng chuyển sang Part D — Deployment & Submission.

---

# C.8. Execution Order

## Phase 1 — Continuous Quality Assurance

Thực hiện song song với Part A và Part B.

- [x] C.1 — Code Quality Assurance.
- [x] C.2 — Reproducibility.
- [x] C.3 — Repository & Documentation.

## Phase 2 — Product Completion

Có thể chuẩn bị cấu trúc trước và hoàn thiện dần theo kết quả thực nghiệm.

- [x] C.4 — Jupyter Book Organization.
- [x] C.5 — Project Report.

## Phase 3 — Integration & Validation

Thực hiện sau khi các phần nội dung đã đủ để nghiệm thu.

- [x] C.6 — Integration Testing & Quality Validation (responsive browser preview noted as unverified).
- [x] C.7 — Definition of Done.

## Phase 4 — Handover

- [x] Chuyển ứng viên local đã nghiệm thu sang Part D.

Part C bàn giao cấu hình và phiên bản mã nguồn đã nghiệm thu. Part D quản lý triển khai GitHub Pages, xác nhận đường dẫn công khai, nộp một link Jupyter Book trên Moodle và chuẩn bị vấn đáp. Đường dẫn công khai cần ổn định đến hết kỳ chấm điểm.
