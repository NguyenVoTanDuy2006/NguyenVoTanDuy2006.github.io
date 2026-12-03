# Checklist — Decision-Driven Text Preprocessing

[Đề bài và rubric](preprocessing.md) · [Notebook văn bản](../book/text/text_preprocessing.ipynb) · [Báo cáo tổng hợp](../book/report.md)

## 0. Phạm vi và thiết kế nghiên cứu

### 0.1. Thông tin dataset

| Thành phần | Giá trị |
|---|---|
| Dataset | 60k Stack Overflow Questions with Quality Rating |
| Nguồn | Kaggle |
| Tổng số mẫu | 60.000 |
| Training set | 45.000 |
| Validation set | 15.000 |
| Số lớp | 3 |
| Nhãn | HQ, LQ_EDIT, LQ_CLOSE |
| Phân bố lớp | Cân bằng |
| Thuộc tính văn bản | Title, Body |
| Biến đích | Y |
| Bài toán hỗ trợ đánh giá | Multiclass Classification |
| Hạn nộp theo kế hoạch | 23:59 ngày 05/12/2026 |
| Ngày cập nhật checklist | 01/12/2026 |

### 0.2. Mục tiêu nghiên cứu

Nghiên cứu tác động của các kỹ thuật tiền xử lý văn bản đối với ba khía cạnh:

- **Information Preservation:** Bảo toàn thông tin và ngữ nghĩa hữu ích.
- **Representation Efficiency:** Giảm sự dư thừa, kích thước từ vựng và chi phí biểu diễn.
- **Discriminative Capability:** Cải thiện hoặc bảo toàn khả năng phân biệt các lớp.

### 0.3. Câu hỏi nghiên cứu tổng quát

Làm thế nào để xây dựng một quy trình tiền xử lý phù hợp với dữ liệu câu hỏi Stack Overflow, giúp giảm nhiễu và sự dư thừa mà không làm mất những thông tin hữu ích đối với bài toán phân loại chất lượng câu hỏi?

### 0.4. Nguyên tắc triển khai

Áp dụng Decision-Driven Data Preprocessing theo trình tự:

Problem Identification → Research Question → Decision Criteria → Experimental Design → Implementation → Evidence & Analysis → Decision.

- Xác định mục đích và tiêu chí đánh giá trước khi thực nghiệm.
- Không mặc định mọi kỹ thuật tiền xử lý đều có lợi.
- Không lựa chọn phương pháp chỉ vì được sử dụng phổ biến.
- Đảm bảo mỗi thực nghiệm có phương án đối chứng phù hợp.
- Đảm bảo mọi quyết định quan trọng có bằng chứng hỗ trợ.
- Thực hiện đầy đủ các kỹ thuật trong đề bài, kể cả khi chúng không được lựa chọn cho pipeline cuối cùng.
- Ghi nhận trung thực những kết quả không phù hợp với giả thuyết ban đầu.

### 0.5. Thiết lập thực nghiệm chung

- [x] Xác định dataset và các split có sẵn.
- [x] Thống nhất random seed = 42.
- [x] Giữ nguyên train.csv và valid.csv.
- [x] Xác định giao thức đánh giá nội bộ trên train để lựa chọn phương pháp.
- [x] Giữ valid.csv làm tập đánh giá các cấu hình đã chốt.
- [x] Fit tokenizer, vocabulary, vectorizer và các mô hình cần huấn luyện chỉ trên dữ liệu training tương ứng.
- [x] Sử dụng Stratified 5-fold CV cho thực nghiệm Stemming/Lemmatization.
- [x] Sử dụng Macro F1 làm chỉ số phân loại chính, Accuracy và F1 theo lớp làm chỉ số bổ sung.
- [x] Thống nhất cách lấy mẫu và random seed cho Cosine Similarity, t-SNE và Silhouette Score.
- [x] Ghi lại cấu hình và kết quả của từng thực nghiệm.

---

# 1. Data Understanding & Exploratory Data Analysis

**Objective:** Hiểu bản chất dữ liệu, xác định các đặc điểm có thể ảnh hưởng đến chất lượng biểu diễn và khả năng phân loại.

**Research Question:** Các lớp chất lượng câu hỏi khác nhau như thế nào về nội dung, độ dài, từ vựng và cấu trúc trình bày?

## 1.1. Dataset Understanding

- [x] Lựa chọn dataset đáp ứng yêu cầu tối thiểu 10.000 mẫu và 2 nhãn.
- [x] Giới thiệu nguồn dữ liệu, tác giả, giấy phép và cách tải.
- [x] Ghi thông tin dataset trong trang mở đầu và README.
- [x] Cấu hình Git bỏ qua dữ liệu thô.
- [x] Nạp train.csv và valid.csv.
- [x] Xây dựng nhánh tự tải dữ liệu bằng Kaggle CLI khi thiếu file.
- [x] Kiểm tra cấu trúc dữ liệu và các thuộc tính.
- [x] Kiểm tra và mô tả chính xác ý nghĩa của ba nhãn HQ, LQ_EDIT và LQ_CLOSE dựa trên tài liệu dataset.
- [x] Xác định ý nghĩa của Title và Body đối với bài toán phân loại chất lượng câu hỏi.

## 1.2. Data Quality Assessment

- [x] Kiểm tra số lượng mẫu trong từng split.
- [x] Kiểm tra phân bố nhãn.
- [x] Kiểm tra giá trị thiếu tại Title, Body và Y.
- [x] Kiểm tra ID trùng lặp trong từng split.
- [x] Kiểm tra ID giao nhau giữa train và validation.
- [x] Kiểm tra Title + Body trùng lặp về nội dung trong từng split.
- [x] Kiểm tra nội dung trùng lặp giữa train và validation.
- [x] Kiểm tra văn bản trùng nội dung nhưng có nhãn khác nhau.
- [x] Kiểm tra chuỗi rỗng hoặc chỉ chứa khoảng trắng.
- [x] Xác định cách xử lý nếu phát hiện dữ liệu không hợp lệ hoặc trùng lặp.
- [x] Báo cáo ảnh hưởng của các quyết định xử lý đến số lượng mẫu và phân bố lớp.

**Bằng chứng rà soát CSV gốc.** So khớp chính xác cặp `(Title, Body)` cho kết quả 0 dòng trùng trong từng split, 0 cặp giao giữa hai split và 0 cặp có nhãn xung đột. Số giá trị rỗng hoặc chỉ chứa khoảng trắng ở `Title`, `Body` và `Y` đều bằng 0. Các kiểm tra này đã chạy trực tiếp trên hai CSV. Phần đưa chúng vào notebook và kiểm tra nội dung sau chuẩn hóa vẫn còn mở.

**Decision D1 — Data Quality Policy**

Xác định dữ liệu nào được giữ lại, dữ liệu nào cần loại bỏ hoặc xử lý, dựa trên chất lượng dữ liệu và nguy cơ data leakage.

## 1.3. Class Distribution

- [x] Tính số lượng mẫu theo lớp.
- [x] Tính tỷ lệ mẫu theo lớp.
- [x] Kiểm tra phân bố lớp giữa train và validation.
- [x] Xác nhận mỗi lớp có 15.000 mẫu train và 5.000 mẫu validation.
- [x] Kết luận có cần áp dụng kỹ thuật xử lý mất cân bằng lớp hay không.

## 1.4. Text Length Analysis

- [x] Xác định cách đo số từ và số ký tự.
- [x] Ghép Title và Body sau khi lấy phần chữ bằng HTML parser để thực hiện EDA.
- [x] Giữ riêng Title và Body gốc.
- [x] Tính độ dài văn bản theo số từ.
- [x] Tính độ dài văn bản theo số ký tự.
- [x] Vẽ phân phối độ dài theo lớp.
- [x] Tính Median và Quartiles theo lớp.
- [x] Kiểm tra thêm các phân vị độ dài cao, chẳng hạn P90, P95 và P99.
- [x] Phân tích các văn bản rất ngắn và rất dài.
- [x] Nhận xét sự khác biệt về độ dài giữa các lớp.
- [x] Giải thích ý nghĩa của kết quả đối với normalization, tokenization và giới hạn độ dài embedding.

**Kết quả hiện có:** Trung vị số từ của HQ, LQ_EDIT và LQ_CLOSE lần lượt là 107, 89 và 74.

## 1.5. Mann–Whitney U Test

- [x] Xác định các cặp lớp cần kiểm định.
- [x] Kiểm định Mann–Whitney U trên số từ.
- [x] Kiểm định Mann–Whitney U trên số ký tự.
- [x] Thực hiện cả ba cặp lớp.
- [x] Hiệu chỉnh p-value bằng Holm correction.
- [x] Báo cáo kết quả và nhận xét chênh lệch độ dài.
- [x] Kiểm tra giả định và trình bày cách diễn giải kiểm định.
- [x] Chú thích hai p-value hiển thị bằng 0 do giới hạn độ chính xác số.
- [x] Tránh diễn giải p-value bằng 0 là xác suất thực sự bằng 0.
- [x] Bổ sung effect size phù hợp, chẳng hạn rank-biserial correlation.
- [x] Phân biệt statistical significance và practical significance.

## 1.6. Word Frequency & Vocabulary Analysis

- [x] Thống kê tần suất từ trên toàn tập train.
- [x] Thống kê tần suất từ theo từng lớp.
- [x] Lập bảng Top-50 từ phổ biến theo lớp.
- [x] Vẽ Word Cloud toàn tập train.
- [x] Vẽ Word Cloud riêng cho HQ.
- [x] Vẽ Word Cloud riêng cho LQ_EDIT.
- [x] Vẽ Word Cloud riêng cho LQ_CLOSE.
- [x] Nhận diện những từ phổ biến chung giữa các lớp.
- [x] Nhận diện những từ có tần suất tương đối nổi bật ở một số lớp.
- [x] Phân tích các thuật ngữ kỹ thuật và token có ý nghĩa đặc biệt.
- [x] Định hướng việc xử lý stop words từ kết quả phân tích.

## 1.7. Type-Token Ratio

- [x] Tính TTR cho toàn tập train.
- [x] Tính TTR cho từng lớp.
- [x] Ghi nhận ảnh hưởng của kích thước corpus đến TTR.
- [x] Phân tích sự khác biệt về độ phong phú từ vựng, đồng thời giới hạn diễn giải TTR thô do độ dài corpus khác nhau.
- [x] Tránh kết luận trực tiếp lớp có TTR cao hơn luôn có ngôn ngữ phong phú hơn nếu độ dài corpus khác nhau đáng kể.

## 1.8. Zipf Analysis

- [x] Xếp hạng các từ theo tần suất.
- [x] Vẽ Zipf log–log plot trên toàn tập train.
- [x] Vẽ Zipf log–log plot theo từng lớp.
- [x] Ước lượng độ dốc trên khoảng hạng 10–1.000.
- [x] Báo cáo và diễn giải kết quả.
- [x] Giải thích lý do lựa chọn khoảng hạng sử dụng để ước lượng.
- [x] Liên hệ phân phối Zipf với rare words, vocabulary size, OOV và sparsity.
- [x] Định hướng các kỹ thuật giảm sự dư thừa từ vựng.

**Kết quả hiện có:** Độ dốc Zipf trên toàn tập train xấp xỉ −0,988. Yêu cầu Zipf trong đề đã có biểu đồ và diễn giải. Các mục đang mở ở phần này là phân tích bổ sung.

## 1.9. Structural Analysis

Thực hiện trên dữ liệu Title và Body gốc trước khi normalization.

**Research Question:** Những thành phần thường bị loại bỏ trong NLP có chứa thông tin liên quan đến chất lượng câu hỏi hay không?

- [x] Kiểm tra tỷ lệ câu hỏi chứa HTML markup.
- [x] Kiểm tra tỷ lệ chứa code block.
- [x] Kiểm tra tỷ lệ chứa inline code.
- [x] Thống kê số lượng hoặc tỷ lệ nội dung code trong mỗi câu hỏi.
- [x] Kiểm tra tỷ lệ chứa URL.
- [x] Kiểm tra tỷ lệ chứa mention và hashtag thực sự.
- [x] Kiểm tra tỷ lệ chứa chữ số.
- [x] Kiểm tra tỷ lệ chứa ký tự đặc biệt.
- [x] Kiểm tra tỷ lệ chữ hoa.
- [x] Phân tích các thuật ngữ kỹ thuật như C++, C#, .NET, tên hàm và mã lỗi.
- [x] Thống kê các đặc điểm trên theo từng lớp.
- [x] Trực quan hóa sự khác biệt giữa các lớp.
- [x] Lấy một số văn bản đại diện để phân tích định tính.
- [x] Xác định những thành phần có khả năng mang thông tin phân loại.
- [x] Xác định những thành phần có khả năng tạo nhiễu hoặc dư thừa.

Không kết luận một thành phần hữu ích cho mô hình chỉ vì tỷ lệ xuất hiện của nó khác nhau giữa các lớp.

## 1.10. Input Selection

**Research Question:** Nên sử dụng Title, Body hay kết hợp cả hai làm đầu vào?

### Các phương án

| Phương án | Nội dung |
|---|---|
| I0 | Title only |
| I1 | Body only |
| I2 | Title + Body |

### Decision Criteria

- Khả năng bảo toàn thông tin về chất lượng câu hỏi.
- Mức độ bổ sung thông tin giữa Title và Body.
- Độ dài và chi phí xử lý.
- Tính phù hợp với mục tiêu nghiên cứu.

### Checklist

- [x] So sánh đặc điểm độ dài của Title và Body.
- [x] Phân tích vai trò của từng trường đối với nhãn chất lượng câu hỏi.
- [x] Giải thích ưu điểm và hạn chế của ba phương án.
- [x] Lựa chọn phương án đầu vào dựa trên kết quả EDA.
- [x] Xác định cách ghép Title và Body nếu lựa chọn I2.
- [x] Giữ riêng dữ liệu gốc để phục vụ các thực nghiệm sau.

**Decision D2 — Input Selection**

Phương án đề xuất ban đầu là Title + Body. Quyết định cuối cùng phải có lập luận phù hợp với kết quả EDA. Không bắt buộc huấn luyện ba mô hình riêng nếu đã có đủ căn cứ lựa chọn.

## 1.11. EDA Summary & Preprocessing Direction

- [x] Tổng hợp các kết quả EDA quan trọng.
- [x] Xác định các vấn đề chất lượng dữ liệu.
- [x] Xác định những đặc điểm có khả năng phân biệt các lớp.
- [x] Xác định nguy cơ mất thông tin khi normalization.
- [x] Đề xuất những thành phần cần giữ, chuẩn hóa, loại bỏ hoặc thay thế.
- [x] Xây dựng các giả thuyết cho những thực nghiệm tiếp theo.

**Deliverables:**

- Dataset đã được kiểm tra.
- Bảng và biểu đồ EDA.
- Kết quả kiểm định thống kê.
- Word Cloud theo lớp.
- Kết quả TTR và Zipf.
- Bảng phân tích cấu trúc văn bản.
- Quyết định lựa chọn đầu vào.
- Định hướng normalization.

---

# 2. Text Normalization

**Objective:** Giảm nhiễu và sự dư thừa trong văn bản nhưng bảo toàn thông tin kỹ thuật và thông tin phân loại.

**Research Question:** Cần làm sạch văn bản đến mức nào để tạo ra dữ liệu phù hợp cho các phương pháp biểu diễn phía sau?

**Hypothesis:** Normalization có thể giảm kích thước từ vựng, nhưng normalization quá mạnh có thể làm mất thông tin hữu ích.

## 2.1. Experimental Design

Xây dựng hai cấu hình chính:

| Configuration | Description |
|---|---|
| N0 | Minimal Normalization: loại markup HTML, chuẩn hóa khoảng trắng trong văn bản thường và bảo toàn thông tin hữu ích |
| N1 | Full Normalization: áp dụng đầy đủ các bước theo những quy tắc được xác định từ EDA |

### Decision Criteria

- Vocabulary Change.
- Vocabulary Reduction.
- Text Length Distribution.
- Empty Text Rate.
- Khả năng bảo toàn thuật ngữ kỹ thuật.
- Khả năng bảo toàn thông tin liên quan đến nhãn.
- Hiệu năng phân loại nếu cần kiểm chứng.

### Checklist

- [x] Xác định các quy tắc normalization dựa trên Structural Analysis.
- [x] Xác định tokenizer tham chiếu dùng để đo vocabulary.
- [x] Sử dụng cùng tokenizer tham chiếu cho tất cả các giai đoạn.
- [x] Lưu văn bản trước và sau từng bước normalization.
- [x] Xác định các ví dụ kỹ thuật dùng để kiểm tra mất thông tin.

## 2.2. Lowercasing

- [x] Thực hiện chuyển chữ hoa thành chữ thường.
- [x] Phân tích mức giảm vocabulary.
- [x] Kiểm tra tác động đến thuật ngữ kỹ thuật.
- [x] Xem xét sự khác biệt của các identifier phân biệt chữ hoa và chữ thường.
- [x] Minh họa các trường hợp trước và sau xử lý.
- [x] Xác định chính sách lowercase cho nhánh văn bản truyền thống.

## 2.3. HTML & Source Code Handling

- [x] Sử dụng HTML parser để xử lý markup.
- [x] Giữ nội dung văn bản có ý nghĩa.
- [x] Kiểm tra việc giải mã HTML entities.
- [x] Đảm bảo việc loại HTML không làm dính các từ ở hai đoạn khác nhau.
- [x] Nhận diện code block và inline code trước khi loại bỏ markup.
- [x] So sánh hai phương án giữ và loại bỏ source code trên cùng dữ liệu.
- [x] Cân nhắc sử dụng placeholder cho code nếu có căn cứ.
- [x] Minh họa tác động của từng phương án trên các mẫu đại diện.
- [x] Đánh giá nguy cơ mất thông tin kỹ thuật và thông tin cấu trúc.
- [x] Quyết định cách xử lý source code.

## 2.4. URL, Mention & Hashtag Handling

- [x] Nhận diện URL.
- [x] Thực hiện loại bỏ URL theo pipeline yêu cầu.
- [x] Nhận diện và loại bỏ mention phù hợp.
- [x] Nhận diện và xử lý hashtag thực sự.
- [x] Kiểm tra các trường hợp nhận diện nhầm ký hiệu trong source code.
- [x] Đảm bảo không xem C# là hashtag.
- [x] Cân nhắc giữ tín hiệu xuất hiện bằng placeholder nếu kết quả EDA cho thấy cần thiết.
- [x] Đánh giá tác động của từng bước.

## 2.5. Special Character Handling

- [x] Thống kê những ký tự đặc biệt thường gặp.
- [x] Phân biệt ký tự tạo nhiễu với ký tự mang ý nghĩa kỹ thuật.
- [x] Xây dựng quy tắc loại bỏ hoặc bảo toàn ký tự.
- [x] Kiểm tra các trường hợp như C++, C#, .NET, đường dẫn và tên hàm.
- [x] Minh họa các trường hợp mất thông tin do loại bỏ ký tự quá mạnh.
- [x] Đánh giá tác động đến vocabulary và độ dài văn bản.

## 2.6. Number Handling

- [x] Xác định các dạng chữ số xuất hiện trong corpus.
- [x] Phân biệt số thông thường, phiên bản phần mềm và mã lỗi.
- [x] Xây dựng quy tắc xử lý chữ số có điều kiện.
- [x] Cân nhắc chuẩn hóa số thành placeholder khi phù hợp.
- [x] Kiểm tra nguy cơ làm mất thông tin kỹ thuật.
- [x] Đánh giá tác động đến vocabulary và độ dài.

## 2.7. Whitespace Normalization

- [x] Chuẩn hóa khoảng trắng dư thừa.
- [x] Xử lý tab và newline phù hợp.
- [x] Loại bỏ khoảng trắng ở đầu và cuối văn bản.
- [x] Bảo toàn thông tin thụt dòng trong code nếu cần.
- [x] Kiểm tra văn bản rỗng sau normalization.

## 2.8. Quantitative Evaluation

- [x] Tính Vocabulary Size trước và sau từng bước.
- [x] Định nghĩa công thức Vocabulary Change Rate.
- [x] Định nghĩa công thức Vocabulary Reduction Rate.
- [x] Ghi rõ mẫu số và cách tính thay đổi từ vựng.
- [x] Tính độ dài văn bản theo số từ.
- [x] Tính độ dài văn bản theo số ký tự.
- [x] Tính Empty Text Rate.
- [x] So sánh phân phối độ dài trước và sau từng bước.
- [x] Lập bảng kết quả normalization theo từng bước.
- [x] Trực quan hóa sự thay đổi vocabulary.
- [x] Trực quan hóa sự thay đổi phân phối độ dài.
- [x] Phân tích tác động tích lũy của pipeline.
- [x] Kiểm tra các ví dụ bị mất thông tin.
- [x] Phân tích các trường hợp normalization không tạo ra thay đổi đáng kể.

## 2.9. Normalization Policy Selection

- [x] So sánh Minimal Normalization và Full Normalization.
- [x] Xác định những bước làm giảm sự dư thừa hiệu quả.
- [x] Xác định những bước có nguy cơ làm mất thông tin.
- [x] Sử dụng đánh giá phân loại nội bộ nếu các bằng chứng mô tả chưa đủ để lựa chọn.
- [x] Lập bảng chính sách xử lý cho từng thành phần văn bản.
- [x] Xác định phiên bản văn bản sử dụng cho Tokenization.
- [x] Giữ phiên bản chuẩn hóa nhẹ để sử dụng cho Sentence Transformer.
- [x] Lưu cấu hình pipeline đã chọn.

**Decision D3 — Normalization Policy**

Với mỗi thành phần văn bản, lựa chọn một trong bốn hành động: Preserve, Normalize, Remove hoặc Replace.

Không lựa chọn phương án chỉ dựa trên tỷ lệ giảm vocabulary lớn nhất.

**Deliverables:**

- Normalization pipeline.
- Minimal Normalization corpus.
- Full Normalization corpus.
- Bảng Vocabulary Change và Text Length.
- Ví dụ trước và sau xử lý.
- Normalization Policy.

---

# 3. Tokenization

**Objective:** Đánh giá sự phù hợp của các đơn vị biểu diễn văn bản khác nhau.

**Research Question:** Chiến lược tokenization nào có sự cân bằng phù hợp giữa kích thước từ vựng, khả năng xử lý token chưa biết và độ dài chuỗi?

**Hypothesis:** Tokenization ở mức nhỏ hơn có thể giảm OOV nhưng làm tăng độ dài chuỗi và thay đổi mức độ bảo toàn thông tin.

## 3.1. Experimental Design

- [x] Sử dụng cùng phiên bản văn bản đã normalization.
- [x] Xây dựng vocabulary từ train.
- [x] Sử dụng giao thức đánh giá thống nhất.
- [x] Xác định cách đếm token và vocabulary.
- [x] Xác định cách nhận diện OOV.
- [x] Xác định cách xử lý special tokens và unknown tokens.
- [x] Ghi rõ split sử dụng để tính từng chỉ số.

## 3.2. Word-level Tokenization

- [x] Cài đặt bằng NLTK hoặc spaCy.
- [x] Xây dựng vocabulary trên train.
- [x] Kiểm tra cách xử lý dấu câu và thuật ngữ kỹ thuật.
- [x] Tính Vocabulary Size.
- [x] Tính OOV Rate.
- [x] Tính Average Sequence Length.
- [x] Lưu một số ví dụ tokenization.

## 3.3. Sentence-level Tokenization

- [x] Cài đặt sentence tokenizer.
- [x] Xác định cách phân tách câu.
- [x] Kiểm tra các trường hợp dấu câu trong source code hoặc tên phiên bản.
- [x] Xây dựng vocabulary ở mức câu trên train.
- [x] Tính Vocabulary Size.
- [x] Tính OOV Rate.
- [x] Tính Average Sequence Length.
- [x] Giải thích giới hạn của việc xem toàn bộ câu là một token.

## 3.4. Character-level Tokenization

- [x] Cài đặt tokenizer theo ký tự.
- [x] Xác định cách xử lý khoảng trắng và Unicode.
- [x] Xây dựng vocabulary trên train.
- [x] Tính Vocabulary Size.
- [x] Tính OOV Rate.
- [x] Tính Average Sequence Length.
- [x] Phân tích khả năng biểu diễn từ hiếm và thuật ngữ kỹ thuật.

## 3.5. Subword BPE Tokenization

- [x] Giải thích nguyên lý Byte Pair Encoding.
- [x] Sử dụng thư viện Hugging Face Tokenizers.
- [x] Xác định vocabulary size.
- [x] Xác định minimum frequency.
- [x] Xác định special tokens.
- [x] Xác định unknown token và cách nhận diện OOV.
- [x] Huấn luyện BPE chỉ trên train.
- [x] Tính Vocabulary Size.
- [x] Tính OOV Rate.
- [x] Tính Average Sequence Length.
- [x] Phân tích cách BPE phân tách từ hiếm và thuật ngữ kỹ thuật.

## 3.6. Tokenization Comparison

- [x] Lập bảng so sánh bốn tokenizer.
- [x] So sánh Vocabulary Size.
- [x] So sánh OOV Rate.
- [x] So sánh Average Sequence Length.
- [x] Trực quan hóa phân phối độ dài chuỗi token.
- [x] So sánh kết quả tokenization trên cùng các ví dụ.
- [x] Phân tích khả năng bảo toàn thông tin kỹ thuật.
- [x] Giải thích sự đánh đổi giữa vocabulary, OOV và sequence length.
- [x] Giải thích giới hạn khi so sánh OOV giữa các đơn vị token khác nhau.
- [x] Báo cáo OOV trên valid.csv theo yêu cầu đề bài sau khi các cấu hình đã được xác định.

## 3.7. Tokenization Strategy Selection

### Decision Criteria

- Khả năng tương thích với các kỹ thuật phía sau.
- Khả năng bảo toàn thông tin.
- Vocabulary Size.
- OOV Rate.
- Sequence Length.
- Chi phí xử lý.

### Checklist

- [x] Xác định tokenizer dùng cho Stop Words Removal.
- [x] Xác định tokenizer dùng cho Stemming/Lemmatization.
- [x] Xác định tokenizer dùng cho BoW và TF-IDF.
- [x] Xác định tokenizer dùng cho Word2Vec.
- [x] Sử dụng tokenizer có sẵn của Sentence Transformer cho nhánh embedding.
- [x] Giải thích lý do không lựa chọn các chiến lược còn lại cho từng phương pháp.

**Decision D4 — Tokenization Strategy**

Không bắt buộc chọn một tokenizer duy nhất cho toàn bộ pipeline. Phương án mặc định cho các kỹ thuật NLP truyền thống là word-level tokenizer; Sentence Transformer sử dụng tokenizer của mô hình.

**Deliverables:**

- Bốn tokenizer.
- Vocabulary của từng tokenizer.
- Bảng Vocabulary Size, OOV Rate và Average Sequence Length.
- Biểu đồ độ dài chuỗi.
- Quyết định sử dụng tokenizer.

---

# 4. Stop Words Removal & Information Analysis

**Objective:** Xác định tác động của việc loại bỏ stop words đối với lượng thông tin và khả năng phân loại.

**Research Question:** Stop words có thực sự là thông tin dư thừa trong dataset chất lượng câu hỏi Stack Overflow hay không?

**Hypothesis:** Loại bỏ stop words có thể giảm vocabulary nhưng có nguy cơ làm mất các từ mang thông tin về ngữ nghĩa hoặc phong cách trình bày.

## 4.1. Experimental Design

| Configuration | Description |
|---|---|
| S0 | Giữ stop words |
| S1 | Loại bỏ stop words |

Hai cấu hình sử dụng cùng normalization, tokenizer, vectorizer, classifier và giao thức đánh giá.

- [x] Lựa chọn danh sách stop words tiếng Anh.
- [x] Ghi nguồn danh sách stop words.
- [x] Xác định các từ phủ định và từ kỹ thuật cần chú ý.
- [x] Xây dựng hai phiên bản dữ liệu.
- [x] Đảm bảo hai cấu hình chỉ khác ở Stop Words Removal.
- [x] Sử dụng cùng BoW và Multinomial Naive Bayes.
- [x] Xác định giao thức đánh giá nội bộ.

## 4.2. Vocabulary Analysis

- [x] Tính Vocabulary Size trước khi loại bỏ.
- [x] Tính Vocabulary Size sau khi loại bỏ.
- [x] Tính Vocabulary Reduction Rate.
- [x] Thống kê số lượng token bị loại bỏ.
- [x] Thống kê các stop words xuất hiện phổ biến.
- [x] Kiểm tra văn bản rỗng sau loại bỏ.
- [x] Trực quan hóa sự thay đổi vocabulary.

## 4.3. Mutual Information Analysis

- [x] Giải thích Mutual Information giữa đặc trưng từ và nhãn.
- [x] Xác định cách biểu diễn sự xuất hiện của từ, chẳng hạn đặc trưng nhị phân.
- [x] Tính MI cho các đặc trưng từ trên train.
- [x] Tính Mean MI trước khi loại bỏ stop words.
- [x] Tính Mean MI sau khi loại bỏ stop words.
- [x] Ghi rõ tập đặc trưng và mẫu số dùng để tính Mean MI.
- [x] Phân tích MI của nhóm từ bị loại bỏ.
- [x] So sánh MI của stop words với các từ được giữ lại.
- [x] Phân tích các stop words có khả năng chứa thông tin.
- [x] Giải thích giới hạn của việc so sánh Mean MI khi kích thước vocabulary thay đổi.

## 4.4. Naive Bayes Evaluation

- [x] Fit BoW và Multinomial Naive Bayes cho S0.
- [x] Fit BoW và Multinomial Naive Bayes cho S1.
- [x] Đảm bảo vectorizer chỉ được fit trên dữ liệu training tương ứng.
- [x] Đánh giá hai cấu hình trên cùng dữ liệu.
- [x] Tính Accuracy.
- [x] Tính Macro F1.
- [x] Tính F1 theo từng lớp.
- [x] Trình bày Confusion Matrix nếu cần.
- [x] Lập bảng so sánh hiệu năng trước và sau loại bỏ stop words.
- [x] Phân tích những lớp được cải thiện hoặc suy giảm.

## 4.5. Stop Words Policy Selection

### Decision Criteria

| Kết quả | Hướng quyết định |
|---|---|
| Macro F1 tăng, vocabulary giảm | Ưu tiên loại bỏ |
| Macro F1 gần như không đổi, vocabulary giảm | Cân nhắc loại bỏ để tăng hiệu quả biểu diễn |
| Macro F1 suy giảm đáng kể | Ưu tiên giữ |
| Một số stop words có thông tin quan trọng | Cân nhắc điều chỉnh danh sách |

- [x] Xác định trước ngưỡng chênh lệch Macro F1 được xem là nhỏ hoặc sử dụng độ biến thiên CV để hỗ trợ đánh giá.
- [x] Tổng hợp kết quả Vocabulary, MI và Naive Bayes.
- [x] Phân tích tác động của stop words theo từng lớp.
- [x] Quyết định giữ, loại bỏ hoặc điều chỉnh danh sách stop words.
- [x] Nếu sử dụng danh sách điều chỉnh, kiểm chứng lại bằng cùng giao thức.
- [x] Đánh giá các cấu hình đã chốt trên tập giữ lại.
- [x] Giải thích quyết định và giới hạn khi chuyển kết luận từ Naive Bayes sang các mô hình khác.

**Decision D5 — Stop Words Policy**

Không bắt buộc loại bỏ stop words. Quyết định phải dựa trên bằng chứng định lượng và phân tích thông tin.

**Deliverables:**

- Hai cấu hình dữ liệu.
- Bảng Vocabulary Size.
- Bảng Mutual Information.
- Kết quả Naive Bayes.
- Stop Words Policy.

---

# 5. Stemming & Lemmatization

**Objective:** Đánh giá tác động của chuẩn hóa hình thái từ đối với vocabulary, ngữ nghĩa và hiệu năng phân loại.

**Research Question:** Việc gộp các biến thể hình thái của từ có giúp cải thiện biểu diễn văn bản hay làm mất thông tin quan trọng?

**Hypothesis:** Stemming và Lemmatization có thể giảm kích thước từ vựng nhưng cũng có thể tạo ra những collision không mong muốn.

## 5.1. Experimental Design

| Configuration | Method |
|---|---|
| M0 | None |
| M1 | Porter Stemmer |
| M2 | Snowball Stemmer |
| M3 | WordNet Lemmatizer |

- [x] Sử dụng cùng normalization và word-level tokenizer.
- [x] Giữ cố định chính sách stop words đã lựa chọn.
- [x] Xác định cấu hình đối chứng M0.
- [x] Sử dụng cùng phương pháp vector hóa.
- [x] Sử dụng cùng cấu hình Logistic Regression.
- [x] Xác định Stratified 5-fold CV trên train.
- [x] Sử dụng cùng các fold cho bốn cấu hình.
- [x] Xác định công thức Collision Rate trước khi thực nghiệm.

## 5.2. Porter Stemmer

- [x] Giải thích nguyên lý stemming dựa trên quy tắc.
- [x] Cài đặt Porter Stemmer.
- [x] Áp dụng lên corpus.
- [x] Lưu mapping từ token gốc sang stem.
- [x] Tính Vocabulary Size.
- [x] Tính Vocabulary Reduction Rate.
- [x] Tính Collision Rate.
- [x] Lấy ví dụ collision.

## 5.3. Snowball Stemmer

- [x] Giải thích nguyên lý Snowball Stemmer.
- [x] Cài đặt Snowball Stemmer cho tiếng Anh.
- [x] Áp dụng lên corpus.
- [x] Lưu mapping từ token gốc sang stem.
- [x] Tính Vocabulary Size.
- [x] Tính Vocabulary Reduction Rate.
- [x] Tính Collision Rate.
- [x] Lấy ví dụ collision.

## 5.4. WordNet Lemmatizer

- [x] Giải thích nguyên lý Lemmatization.
- [x] Chuẩn bị tài nguyên WordNet.
- [x] Xác định cách sử dụng POS tagging.
- [x] Ánh xạ POS tags sang các nhóm POS được WordNet hỗ trợ nếu áp dụng.
- [x] Cài đặt WordNet Lemmatizer.
- [x] Áp dụng lên corpus.
- [x] Lưu mapping từ token gốc sang lemma.
- [x] Tính Vocabulary Size.
- [x] Tính Vocabulary Reduction Rate.
- [x] Tính Collision Rate.
- [x] Lấy ví dụ collision.
- [x] Ghi nhận hạn chế đối với thuật ngữ kỹ thuật.

## 5.5. Collision Analysis

- [x] Xác định cùng tập vocabulary train để so sánh.
- [x] Tính Collision Rate theo định nghĩa đã chọn.
- [x] Lập bảng so sánh ba phương pháp.
- [x] Xác định các nhóm từ được ánh xạ về cùng dạng gốc.
- [x] Phân tích các collision hợp lý.
- [x] Phân tích các collision không mong muốn.
- [x] Kiểm tra nguy cơ gộp những thuật ngữ kỹ thuật khác nhau.
- [x] Phân tích sự đánh đổi giữa giảm vocabulary và mất thông tin ngữ nghĩa.

## 5.6. Logistic Regression Evaluation

- [x] Xây dựng pipeline cho M0, M1, M2 và M3.
- [x] Thực hiện Stratified 5-fold CV.
- [x] Fit vectorizer bên trong từng training fold.
- [x] Đảm bảo không sử dụng vocabulary của validation fold khi fit.
- [x] Tính Macro F1 cho từng fold.
- [x] Tính Accuracy cho từng fold.
- [x] Báo cáo Mean và Standard Deviation.
- [x] Lập bảng so sánh kết quả.
- [x] So sánh mỗi phương pháp với cấu hình None.
- [x] Phân tích sự ổn định của kết quả giữa các fold.

## 5.7. Morphological Policy Selection

### Decision Criteria

- Macro F1 trung bình qua CV.
- Độ ổn định giữa các fold.
- Vocabulary Reduction.
- Collision Rate.
- Mức độ nghiêm trọng của collision.
- Khả năng bảo toàn thuật ngữ kỹ thuật.

### Checklist

- [x] Tổng hợp kết quả vocabulary và collision.
- [x] Đối chiếu với kết quả Logistic Regression.
- [x] Xác định các phương pháp cải thiện hoặc làm giảm hiệu năng.
- [x] Nếu hiệu năng tương đương, ưu tiên phương án đơn giản và ít làm mất thông tin hơn.
- [x] Chọn None, Porter, Snowball hoặc WordNet.
- [x] Giải thích lý do lựa chọn.
- [x] Ghi nhận giới hạn của quyết định đối với các phương pháp biểu diễn khác.

**Decision D6 — Morphological Normalization Policy**

Có thể chọn None nếu stemming và lemmatization không mang lại lợi ích thuyết phục.

**Deliverables:**

- Ba phương pháp chuẩn hóa hình thái.
- Mapping token.
- Bảng Vocabulary Reduction và Collision Rate.
- Kết quả Logistic Regression 5-fold CV.
- Morphological Normalization Policy.

---

# 6. Text Vectorization & Feature Space Analysis

**Objective:** Chuyển văn bản thành các vector số và đánh giá chất lượng của không gian đặc trưng.

**Research Question:** Phương pháp biểu diễn truyền thống nào tạo ra không gian đặc trưng có khả năng phân biệt lớp phù hợp với chi phí biểu diễn?

**Hypothesis:** Biểu diễn dựa trên tần suất và biểu diễn dựa trên ngữ cảnh có những ưu điểm và hạn chế khác nhau đối với văn bản kỹ thuật.

## 6.1. Experimental Design

| Configuration | Representation |
|---|---|
| V0 | Bag of Words |
| V1 | TF-IDF Unigram |
| V2 | TF-IDF Bigram |
| V3 | TF-IDF Trigram |
| V4 | Word2Vec |

- [x] Xác định phiên bản corpus sau các quyết định tiền xử lý.
- [x] Sử dụng cùng corpus cho các phương pháp biểu diễn truyền thống.
- [x] Kiểm tra vectorizer không vô tình tokenize lại làm mất các token đã xử lý.
- [x] Xác định cách xử lý rare words.
- [x] Ghi cấu hình min_df, max_df và max_features nếu sử dụng.
- [x] Xác định phương pháp lấy mẫu đánh giá.
- [x] Sử dụng cùng tập mẫu và cặp văn bản khi so sánh.

## 6.2. Bag of Words

- [x] Giải thích nguyên lý và cách xây dựng Document-Term Matrix.
- [x] Cài đặt BoW.
- [x] Fit vocabulary trên train.
- [x] Transform dữ liệu đánh giá.
- [x] Lưu ma trận đặc trưng.
- [x] Báo cáo kích thước ma trận.
- [x] Minh họa biểu diễn của một số văn bản.

## 6.3. TF-IDF

- [x] Giải thích Term Frequency.
- [x] Giải thích Inverse Document Frequency.
- [x] Trình bày công thức TF-IDF tương ứng với cách cài đặt.
- [x] Xác định cấu hình N-gram.

Cấu hình đề xuất để phân tích tác động của việc bổ sung ngữ cảnh:

| Configuration | ngram_range |
|---|---|
| V1 | (1, 1) |
| V2 | (1, 2) |
| V3 | (1, 3) |

- [x] Cài đặt TF-IDF Unigram.
- [x] Cài đặt TF-IDF Unigram + Bigram.
- [x] Cài đặt TF-IDF Unigram + Bigram + Trigram.
- [x] Giải thích rõ các cấu hình là N-gram tích lũy.
- [x] Fit vocabulary và IDF trên train.
- [x] Transform dữ liệu đánh giá.
- [x] Lưu các ma trận đặc trưng.
- [x] Phân tích tác động của N-gram đến vocabulary và kích thước đặc trưng.

## 6.4. Word2Vec

- [x] Giải thích nguyên lý Word2Vec.
- [x] Giải thích CBOW và Skip-gram.
- [x] Lựa chọn một kiến trúc và nêu lý do.
- [x] Xác định vector size.
- [x] Xác định context window.
- [x] Xác định min_count.
- [x] Xác định epochs.
- [x] Ghi random seed và cấu hình workers.
- [x] Huấn luyện Word2Vec trên train.
- [x] Lưu hoặc tái tạo được word embeddings.
- [x] Kiểm tra một số từ tương đồng trong không gian embedding.
- [x] Xác định cách tổng hợp word embeddings thành document embedding.
- [x] Áp dụng Mean Pooling hoặc phương pháp đã chọn.
- [x] Xác định cách xử lý từ ngoài vocabulary.
- [x] Xác định cách xử lý văn bản không có token hợp lệ.
- [x] Tạo document embeddings cho dữ liệu đánh giá.

## 6.5. Dimensions & Sparsity Analysis

- [x] Tính số chiều của từng biểu diễn.
- [x] Tính số phần tử bằng 0.
- [x] Tính Sparsity Ratio.
- [x] Sử dụng phép tính tương thích với sparse matrix.
- [x] Tránh chuyển toàn bộ sparse matrix sang dense không cần thiết.
- [x] Thống kê số văn bản có vector toàn 0.
- [x] Ước lượng hoặc đo chi phí lưu trữ nếu cần.
- [x] Lập bảng so sánh Dimensions và Sparsity.
- [x] Trực quan hóa kết quả.
- [x] Phân tích sự đánh đổi giữa số chiều, độ thưa và chi phí biểu diễn.

## 6.6. Cosine Similarity Analysis

- [x] Giải thích công thức Cosine Similarity.
- [x] Xác định tập cặp văn bản cùng lớp.
- [x] Xác định tập cặp văn bản khác lớp.
- [x] Sử dụng cùng tập cặp cho tất cả biểu diễn.
- [x] Xác định số lượng cặp và random seed.
- [x] Xác định cách xử lý vector toàn 0.
- [x] Tính Intra-class Cosine Similarity.
- [x] Tính Inter-class Cosine Similarity.
- [x] Tính Mean và các thống kê phân phối.
- [x] Tính chênh lệch Intra-class và Inter-class Similarity.
- [x] Trực quan hóa phân phối cosine similarity.
- [x] So sánh khả năng phân biệt lớp giữa các phương pháp.

## 6.7. t-SNE Visualization

- [x] Giải thích mục đích của t-SNE.
- [x] Xác định kích thước mẫu phù hợp với tài nguyên.
- [x] Lấy mẫu phân tầng theo nhãn.
- [x] Cố định random seed.
- [x] Sử dụng cùng các ID mẫu cho mọi biểu diễn.
- [x] Xác định cách xử lý biểu diễn sparse và dense.
- [x] Áp dụng Truncated SVD hoặc bước giảm chiều trước t-SNE nếu cần.
- [x] Ghi số chiều trước và sau giảm chiều.
- [x] Ghi cấu hình perplexity và các tham số t-SNE.
- [x] Vẽ t-SNE 2D cho BoW.
- [x] Vẽ t-SNE 2D cho ba cấu hình TF-IDF.
- [x] Vẽ t-SNE 2D cho Word2Vec.
- [x] Tô màu theo nhãn thật.
- [x] Phân tích mức độ chồng lấn và tách biệt giữa các lớp.
- [x] Giải thích giới hạn của t-SNE trong việc bảo toàn khoảng cách và cấu trúc toàn cục.

## 6.8. Silhouette Score

- [x] Giải thích công thức Silhouette Score.
- [x] Xác định metric khoảng cách, ưu tiên cosine khi phù hợp.
- [x] Sử dụng cùng tập mẫu cho tất cả biểu diễn.
- [x] Tính silhouette theo nhãn thật.
- [x] Xác định rõ không gian đặc trưng được sử dụng.
- [x] Không mặc định tính silhouette trên tọa độ t-SNE.
- [x] Tính silhouette trung bình.
- [x] Cân nhắc phân tích silhouette theo lớp.
- [x] Lập bảng so sánh kết quả.
- [x] Đối chiếu kết quả với cosine similarity và t-SNE.

## 6.9. Representation Comparison & Selection

### Bảng kết quả cần có

| Method | Dimensions | Sparsity | Intra-class Cosine | Inter-class Cosine | Silhouette |
|---|---|---|---|---|---|
| BoW | — | — | — | — | — |
| TF-IDF (1,1) | — | — | — | — | — |
| TF-IDF (1,2) | — | — | — | — | — |
| TF-IDF (1,3) | — | — | — | — | — |
| Word2Vec | — | — | — | — | — |

### Decision Criteria

- Khả năng tách lớp theo silhouette.
- Chênh lệch cosine similarity giữa cùng lớp và khác lớp.
- Khả năng biểu diễn thông tin kỹ thuật.
- Số chiều và chi phí lưu trữ.
- Tính dễ giải thích.
- Độ ổn định và giới hạn của các phép đánh giá.

### Checklist

- [x] Tổng hợp kết quả của năm cấu hình.
- [x] Phân tích điểm mạnh và hạn chế của từng biểu diễn.
- [x] Đối chiếu kết quả định lượng với biểu đồ.
- [x] Xác định phương pháp biểu diễn truyền thống phù hợp.
- [x] Lựa chọn một cấu hình TF-IDF làm đối chứng cho Sentence Transformer.
- [x] Giải thích căn cứ lựa chọn TF-IDF.
- [x] Không lựa chọn phương pháp chỉ dựa trên t-SNE hoặc Sparsity.

**Decision D7 — Traditional Representation Selection**

Lựa chọn biểu diễn truyền thống phù hợp với mục tiêu nghiên cứu. Nếu các chỉ số đưa ra kết luận khác nhau, cần ghi nhận sự đánh đổi thay vì khẳng định một phương pháp tốt nhất tuyệt đối.

**Deliverables:**

- Năm ma trận biểu diễn.
- Bảng Dimensions và Sparsity.
- Kết quả Cosine Similarity.
- Biểu đồ t-SNE.
- Silhouette Scores.
- Traditional Representation Selection.
- TF-IDF baseline cho phần Sentence Transformer.

---

# 7. Sentence Transformer & Semantic Representation

**Objective:** Đánh giá khả năng biểu diễn ngữ nghĩa của mô hình pretrained so với biểu diễn thống kê truyền thống.

**Research Question:** Sentence Transformer có tạo ra biểu diễn phù hợp hơn TF-IDF đối với bài toán phân loại chất lượng câu hỏi Stack Overflow hay không?

**Hypothesis:** Sentence Transformer có thể biểu diễn ngữ nghĩa theo ngữ cảnh tốt hơn, nhưng TF-IDF vẫn có thể có lợi thế đối với các tín hiệu từ vựng và thuật ngữ kỹ thuật.

Đây là phần nâng cao trong nội dung đề bài nhưng xuất hiện trực tiếp trong rubric chấm điểm.

## 7.1. Experimental Design

- [x] Lựa chọn pretrained Sentence Transformer, đề xuất all-MiniLM-L6-v2.
- [x] Ghi tên mô hình và phiên bản sử dụng.
- [x] Ghi số chiều embedding.
- [x] Xác định phiên bản TF-IDF đối chứng.
- [x] Xác định phiên bản văn bản đầu vào của mỗi biểu diễn.
- [x] Phân biệt thí nghiệm so sánh representation với thí nghiệm so sánh pipeline hoàn chỉnh.
- [x] Sử dụng cùng các split và mẫu đánh giá.
- [x] Xác định cấu hình K-Means và Linear SVM trước khi thực nghiệm.

## 7.2. Input Preparation

- [x] Sử dụng Title + Body hoặc đầu vào đã chọn tại EDA.
- [x] Áp dụng Minimal Normalization phù hợp với mô hình.
- [x] Không mặc định sử dụng stemming và lemmatization.
- [x] Không mặc định loại bỏ stop words.
- [x] Sử dụng tokenizer có sẵn của Sentence Transformer.
- [x] Kiểm tra giới hạn token của mô hình.
- [x] Tính phân phối độ dài theo tokenizer của mô hình.
- [x] Tính tỷ lệ văn bản vượt giới hạn token.
- [x] Phân tích nguy cơ mất nội dung do truncation.
- [x] Lựa chọn truncation hoặc chunking dựa trên kết quả và tài nguyên.
- [x] Ghi rõ phương pháp tổng hợp embedding nếu sử dụng chunking.

## 7.3. Embedding Extraction

- [x] Tải pretrained model.
- [x] Ghi cấu hình thiết bị CPU/GPU.
- [x] Xác định batch size.
- [x] Tạo embeddings cho train.
- [x] Tạo embeddings cho dữ liệu đánh giá.
- [x] Kiểm tra thứ tự embedding và nhãn.
- [x] Kiểm tra kích thước embedding matrix.
- [x] Kiểm tra NaN, Infinite Values và vector toàn 0.
- [x] Xác định cách chuẩn hóa embedding.
- [x] Lưu hoặc cache embeddings để tái sử dụng.
- [x] Ghi nhận thời gian và chi phí tính toán nếu cần.

## 7.4. Semantic Feature Space Analysis

- [x] Báo cáo Dimensions và Sparsity.
- [x] Tính Intra-class Cosine Similarity.
- [x] Tính Inter-class Cosine Similarity.
- [x] Tính chênh lệch giữa hai nhóm.
- [x] Vẽ t-SNE trên cùng tập mẫu đã dùng cho các biểu diễn truyền thống.
- [x] Tính Silhouette Score theo nhãn thật.
- [x] So sánh với TF-IDF.
- [x] Phân tích một số cặp văn bản có nội dung tương đồng hoặc khác biệt.
- [x] Thảo luận khả năng biểu diễn ngữ nghĩa kỹ thuật.

## 7.5. K-Means Clustering Evaluation

- [x] Xác định k = 3 dựa trên số lớp của dataset.
- [x] Ghi nhận việc sử dụng số lớp để thiết kế thực nghiệm.
- [x] Xác định random seed.
- [x] Xác định n_init và các tham số K-Means.
- [x] Xác định cách chuẩn hóa vector.
- [x] Thực hiện K-Means trên TF-IDF.
- [x] Thực hiện K-Means trên Sentence Transformer embeddings.
- [x] Sử dụng cùng tập mẫu và giao thức phân cụm.
- [x] Tính Silhouette Score theo nhãn cụm.
- [x] Ghi rõ metric khoảng cách.
- [x] Phân biệt silhouette theo nhãn cụm và silhouette theo nhãn thật.
- [x] Lập bảng so sánh.
- [x] Phân tích đặc điểm các cụm.

## 7.6. Linear SVM Classification

- [x] Sử dụng TF-IDF làm phương án đối chứng.
- [x] Sử dụng Sentence Transformer embeddings làm phương án so sánh.
- [x] Huấn luyện Linear SVM trên từng biểu diễn.
- [x] Sử dụng cùng giao thức lựa chọn cấu hình mô hình.
- [x] Không lựa chọn tham số dựa trên kết quả tập giữ lại.
- [x] Đánh giá trên cùng tập giữ lại.
- [x] Tính Accuracy.
- [x] Tính Macro F1.
- [x] Tính F1 theo từng lớp.
- [x] Vẽ hoặc trình bày Confusion Matrix.
- [x] Lập bảng so sánh hiệu năng.
- [x] Phân tích những lớp được cải thiện hoặc suy giảm.
- [x] Giải thích sự khác biệt dựa trên đặc điểm biểu diễn.

## 7.7. Semantic Representation Selection

### Decision Criteria

- Linear SVM Macro F1.
- Hiệu năng phân loại theo lớp.
- K-Means Silhouette.
- Label-based Silhouette.
- Khả năng bảo toàn thông tin ngữ nghĩa.
- Tỷ lệ mất nội dung do giới hạn token.
- Chi phí trích xuất embedding.

### Checklist

- [x] Tổng hợp kết quả TF-IDF và Sentence Transformer.
- [x] Phân tích sự khác biệt giữa đánh giá clustering và classification.
- [x] Xác định lợi thế của từng biểu diễn.
- [x] Giải thích trường hợp Sentence Transformer không cải thiện kết quả.
- [x] Phân tích sự đánh đổi giữa hiệu năng và chi phí.
- [x] Xác định phương pháp phù hợp hơn đối với mục tiêu phân loại.
- [x] Ghi nhận nếu hai phương pháp phù hợp với các mục tiêu khác nhau.

**Decision D8 — Semantic Representation Selection**

Không mặc định biểu diễn pretrained tốt hơn. Quyết định phải dựa trên kết quả thực nghiệm.

**Deliverables:**

- Sentence Transformer embeddings.
- Bảng đánh giá không gian embedding.
- Kết quả K-Means.
- Kết quả Linear SVM.
- Bảng so sánh TF-IDF và Sentence Transformer.
- Kết luận về biểu diễn ngữ nghĩa.

---

# 8. Final Pipeline Selection & Impact Assessment

**Objective:** Kiểm chứng tác động tổng hợp của các quyết định tiền xử lý và xây dựng pipeline phù hợp với dataset.

**Research Question:** Pipeline được lựa chọn qua các thực nghiệm riêng lẻ có thực sự mang lại lợi ích khi kết hợp lại hay không?

Đây là phần bổ sung theo hướng Decision-Driven, không phải một nhóm thuật toán bắt buộc mới của đề bài.

## 8.1. Decision Log

- [x] Tổng hợp toàn bộ các quyết định từ D1 đến D8.
- [x] Ghi câu hỏi cần giải quyết của từng quyết định.
- [x] Ghi các phương án đã xem xét.
- [x] Ghi tiêu chí lựa chọn.
- [x] Ghi bằng chứng thực nghiệm.
- [x] Ghi phương án được chọn.
- [x] Ghi lý do không chọn các phương án còn lại.
- [x] Ghi hạn chế và giả định của quyết định.

### Bảng Decision Log

| ID | Decision | Evidence | Selected Option | Limitation |
|---|---|---|---|---|
| D1 | Data Quality Policy | Data quality checks | — | — |
| D2 | Input Selection | EDA | — | — |
| D3 | Normalization Policy | Vocabulary, Length, Structural Analysis | — | — |
| D4 | Tokenization Strategy | Vocabulary, OOV, Sequence Length | — | — |
| D5 | Stop Words Policy | MI, Naive Bayes | — | — |
| D6 | Morphological Policy | Collision Rate, Logistic Regression CV | — | — |
| D7 | Traditional Representation | Cosine, Sparsity, Silhouette | — | — |
| D8 | Semantic Representation | K-Means, Linear SVM | — | — |
| D9 | Final Pipeline Selection | Integrated Evaluation | — | — |

## 8.2. Integrated Experiment Design

### E0 — Baseline Pipeline

Minimal Normalization → TF-IDF → Linear SVM.

### E1 — Selected Traditional Pipeline

Selected Normalization → Word Tokenization → Selected Stop Words Policy → Selected Morphological Policy → TF-IDF → Linear SVM.

### E2 — Semantic Pipeline

Minimal Normalization → Pretrained Tokenizer → Sentence Transformer → Linear SVM.

- [x] Xây dựng ba cấu hình pipeline.
- [x] Giữ cùng cấu hình N-gram và các thiết lập TF-IDF giữa E0 và E1.
- [x] Giữ cùng giao thức huấn luyện Linear SVM.
- [x] Sử dụng cùng dữ liệu đánh giá.
- [x] Tái sử dụng các kết quả đã có nếu cấu hình và giao thức tương ứng hoàn toàn.
- [x] Không thay đổi các phương án đã chốt sau khi xem tập giữ lại mà vẫn gọi kết quả đó là đánh giá độc lập.

## 8.3. Pipeline Evaluation

- [x] Đánh giá E0.
- [x] Đánh giá E1.
- [x] Đánh giá E2.
- [x] Báo cáo Accuracy.
- [x] Báo cáo Macro F1.
- [x] Báo cáo F1 theo lớp.
- [x] Báo cáo Dimensions.
- [x] Báo cáo chi phí biểu diễn nếu có.
- [x] Lập bảng kết quả tổng hợp.

### Bảng so sánh

| Pipeline | Accuracy | Macro F1 | Dimensions | Computational Cost |
|---|---|---|---|---|
| E0 — Baseline | — | — | — | — |
| E1 — Selected Traditional | — | — | — | — |
| E2 — Semantic | — | — | — | — |

## 8.4. Impact Analysis

- [x] So sánh E0 và E1 để đánh giá tác động tổng hợp của normalization và word processing.
- [x] So sánh E0 và E2 để đánh giá TF-IDF và Sentence Transformer dưới mức chuẩn hóa nhẹ.
- [x] So sánh E1 và E2 để đánh giá hai pipeline hoàn chỉnh.
- [x] Phân tích sự cải thiện hoặc suy giảm theo từng lớp.
- [x] Đối chiếu kết quả với các thực nghiệm Stop Words và Morphological Processing.
- [x] Thảo luận khả năng tương tác giữa các kỹ thuật tiền xử lý.
- [x] Giải thích nếu pipeline tổng hợp không cải thiện hiệu năng.
- [x] Không quy toàn bộ chênh lệch giữa hai pipeline cho một kỹ thuật duy nhất khi có nhiều yếu tố thay đổi.

## 8.5. Final Pipeline Selection

### Decision Criteria

- Macro F1 và hiệu năng theo lớp.
- Khả năng bảo toàn thông tin.
- Chi phí lưu trữ và tính toán.
- Tính đơn giản và khả năng giải thích.
- Tính ổn định của kết quả.
- Khả năng tái lập.

### Checklist

- [x] Xác định pipeline truyền thống được đề xuất.
- [x] Xác định pipeline ngữ nghĩa được đề xuất.
- [x] Chọn pipeline phù hợp nhất nếu bằng chứng cho phép.
- [x] Giải thích trường hợp không có một pipeline tốt nhất tuyệt đối.
- [x] Vẽ sơ đồ pipeline cuối cùng.
- [x] Mô tả đầu vào và đầu ra của từng bước.
- [x] Giải thích các quyết định giữ hoặc bỏ kỹ thuật.
- [x] Lưu cấu hình cuối cùng.

**Decision D9 — Final Pipeline Selection**

Lựa chọn pipeline dựa trên bằng chứng thực nghiệm. Không bắt buộc pipeline cuối cùng phải sử dụng tất cả các kỹ thuật đã khảo sát.

**Deliverables:**

- Decision Log hoàn chỉnh.
- Ba cấu hình pipeline đánh giá.
- Bảng so sánh tổng hợp.
- Final Preprocessing Pipeline.
- Kết luận về tác động của tiền xử lý.

---

# 9. Results, Discussion & Reproducibility

Theo dõi việc viết báo cáo, rà soát môi trường, chạy lại notebook và nộp bài trong [checklist tổng thể của đồ án](master_checklist.md).

---

# 10. Definition of Done

Phần Text Preprocessing được xem là hoàn thành khi đáp ứng các điều kiện sau.

## 10.1. Technical Requirements

- [x] Dataset đáp ứng yêu cầu đề bài.
- [x] Hoàn thành Text EDA và Mann–Whitney U Test.
- [x] Hoàn thành Word Cloud, Top-50 Words và TTR theo lớp.
- [x] Hoàn thành Zipf Analysis.
- [x] Hoàn thành đầy đủ các bước Text Normalization.
- [x] Đo lường tác động của từng bước Normalization.
- [x] So sánh đủ bốn chiến lược Tokenization.
- [x] Báo cáo Vocabulary Size, OOV và Average Sequence Length.
- [x] Hoàn thành Stop Words Removal và Mutual Information Analysis.
- [x] Hoàn thành đánh giá bằng Naive Bayes.
- [x] Hoàn thành Porter, Snowball và WordNet.
- [x] Hoàn thành Collision Rate Analysis.
- [x] Hoàn thành Logistic Regression 5-fold CV.
- [x] Hoàn thành BoW, TF-IDF và Word2Vec.
- [x] Hoàn thành Dimensions và Sparsity Analysis.
- [x] Hoàn thành Cosine Similarity Analysis.
- [x] Hoàn thành t-SNE và Silhouette Score.
- [x] Hoàn thành Sentence Transformer.
- [x] Hoàn thành so sánh K-Means và Linear SVM.

## 10.2. Decision-Driven Requirements

- [x] Có căn cứ lựa chọn văn bản đầu vào.
- [x] Có Data Quality Policy.
- [x] Có Normalization Policy.
- [x] Có Tokenization Strategy.
- [x] Có Stop Words Policy.
- [x] Có Morphological Normalization Policy.
- [x] Có Traditional Representation Selection.
- [x] Có Semantic Representation Selection.
- [x] Có Final Pipeline Selection.
- [x] Có Decision Log tổng hợp.
- [x] Có đánh giá tác động tổng hợp của pipeline.
- [x] Các quyết định được hỗ trợ bởi bằng chứng thay vì giả định chủ quan.

## 10.3. Quality & Reproducibility Requirements

- [x] Các thực nghiệm có thể tái lập trong phạm vi cache và snapshot đã công bố.
- [x] Có kiểm soát Data Leakage.
- [x] Các kỹ thuật có lý thuyết, công thức, code và nhận xét.
- [x] Các kết quả số được lưu trong biến Python và hiển thị.
- [x] Notebook chạy sạch từ đầu đến cuối.
- [x] Báo cáo tổng hợp hoàn chỉnh.
- [x] Jupyter Book build thành công local.
- [x] Nội dung được xuất bản và kiểm tra trên GitHub Pages.

---

# 11. Rubric Coverage

| Tiêu chí | Trọng số | Giai đoạn tương ứng |
|---|---:|---|
| Text EDA và Zipf | 10% | Giai đoạn 1 |
| Normalization và Tokenization qua OOV | 10% | Giai đoạn 2, 3 |
| Vectorization, Silhouette và Sentence Transformer | 10% | Giai đoạn 6, 7 |
| Tổng phần Text | 30% | |
| Chất lượng code và khả năng tái lập | Thuộc 40% chung | Giai đoạn 9 |
| Repository, Jupyter Book và README | Thuộc 40% chung | Giai đoạn 9 |
| Báo cáo phân tích, so sánh và thảo luận | Thuộc 40% chung | Giai đoạn 8, 9 |

Stop Words Removal và Stemming/Lemmatization vẫn phải được thực hiện đầy đủ theo nội dung đề bài, dù không có dòng chấm điểm riêng.

# 12. Development Flow

Data Understanding & EDA  
→ Input Selection  
→ Text Normalization  
→ Normalization Policy  
→ Tokenization  
→ Tokenization Strategy  
→ Stop Words Removal  
→ Stop Words Policy  
→ Stemming & Lemmatization  
→ Morphological Policy  
→ Traditional Vectorization  
→ Traditional Representation Selection  
→ Sentence Transformer  
→ Semantic Representation Selection  
→ Integrated Pipeline Evaluation  
→ Final Pipeline Selection  
→ Results & Discussion  
→ Reproducibility & Deployment.

Nhánh Sentence Transformer lấy văn bản từ phiên bản Minimal Normalization phù hợp, không bắt buộc đi qua các quyết định Stop Words và Morphological Normalization của nhánh NLP truyền thống.

**Development Philosophy:**

Decision-driven in design, data-driven in execution, evidence-based in conclusions.
