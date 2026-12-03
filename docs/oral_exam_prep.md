# Ôn tập vấn đáp

Các câu trả lời dưới đây bám theo flow của đồ án. Khi luyện nói, giải thích kỹ thuật là gì, nó tác động đến dữ liệu hoặc bước sau ra sao, rồi nêu kết quả phản ánh điều gì và giới hạn nào còn lại. Dùng số liệu để chứng minh phần giải thích, không chỉ đọc lại con số.

## Câu hỏi và đáp án gợi ý

### 1. Mục tiêu đồ án

**Hỏi:** Decision-Driven Data Preprocessing là gì, và flow đó được dùng ra sao trong đồ án?

**Đáp:** Đây là cách chọn bước tiền xử lý dựa trên câu hỏi nghiên cứu, bằng chứng từ dữ liệu và kết quả ở tác vụ phía sau. Flow đi từ kiểm tra dữ liệu và EDA, đặt lựa chọn cần so sánh, giữ giao thức và metric cố định, rồi chọn phương án khi kết quả đạt tiêu chí đã nêu. Trong đồ án, persistence, Random Forest, Naive Bayes và Logistic Regression đo ảnh hưởng của preprocessing; chúng không thay câu hỏi nghiên cứu về tiền xử lý.

**Mở:** [Báo cáo, Câu hỏi và giao thức](../book/report.md), [trang mở đầu](../book/index.md).

**Gợi sâu:** Nếu bỏ bước EDA hoặc đổi metric sau khi xem kết quả, quyết định còn trả lời đúng câu hỏi ban đầu không?

### 2. Lựa chọn dữ liệu

**Hỏi:** Vì sao chọn hai bộ dữ liệu này, và nhãn `HQ`, `LQ_EDIT`, `LQ_CLOSE` có nghĩa gì?

**Đáp:** Chuỗi thời gian ghi tổn thất thiết bị theo ngày, phù hợp để khảo sát nội suy và dự báo thay đổi theo thời gian. Tập Stack Overflow có 45.000 câu hỏi train và 15.000 câu hỏi validation, đủ để so sánh pipeline phân loại. Các nhãn mô tả trạng thái chất lượng theo bộ dữ liệu và hành vi cộng đồng. Chúng không phải phép đo khách quan, phổ quát về chất lượng câu hỏi.

**Mở:** [Báo cáo, phần Câu hỏi và giao thức](../book/report.md), [chương Text](https://nguyenvotanduy2006.github.io/text-preprocessing/), [manifest dữ liệu](dataset_snapshot.md).

**Gợi sâu:** Vì sao `HQ`, `LQ_EDIT` và `LQ_CLOSE` là nhãn vận hành của bộ dữ liệu, không phải thước đo chất lượng khách quan?

### 3. Lý thuyết chuỗi thời gian

**Hỏi:** Vì sao phải phân biệt chuỗi lũy kế với thay đổi theo ngày? Kết quả kiểm tra tính dừng nói gì?

**Đáp:** Chuỗi lũy kế có thể tăng dù mức tổn thất từng ngày biến động mạnh. Sai phân bậc nhất cho thay đổi theo ngày. Trong các biến đổi đã thử, sai phân bậc hai là biến đổi duy nhất làm ADF, KPSS và PP đồng thuận về tính dừng. Tuy vậy, ACF(1) trở thành −0,354 và độ lệch chuẩn của cửa sổ 90 ngày tăng từ 9,63 lên 109,69, nên đồng thuận kiểm định không chứng minh phương sai ổn định.

**Mở:** [Báo cáo, Tính dừng, chu kỳ và dị thường](../book/report.md), [notebook Time Series](https://nguyenvotanduy2006.github.io/temporal/).

**Gợi sâu:** Sai phân bậc hai làm chuỗi thay đổi thế nào? Vì sao ACF âm và độ lệch chuẩn tăng khiến em phải dè chừng sai phân quá mức?

**Hỏi:** MCAR mask là gì, và vì sao các phương pháp nội suy dùng cùng một mask?

**Đáp:** MCAR che điểm thiếu ngẫu nhiên, không dựa vào giá trị bị che hay vị trí của nó. Cùng một mask giữ nguyên các ngày bị che giữa các phương pháp, nên MAE/RMSE so sánh trên cùng quan sát. Tuyến tính đạt 20,852/34,130, thấp nhất trong phép thử. Kết quả chỉ hỗ trợ phục hồi hồi cứu với mẫu thiếu này; nội suy hai phía có thể dùng thông tin tương lai nếu đem áp vào dự báo thời gian thực.

**Mở:** [Báo cáo, quyết định Điền khoảng trống](../book/report.md), [notebook Time Series](https://nguyenvotanduy2006.github.io/temporal/).

### 4. Lý thuyết văn bản

**Hỏi:** OOV là gì, và vì sao tỷ lệ OOV của bốn tokenizer không thể xếp hạng trực tiếp?

**Đáp:** OOV là đơn vị xuất hiện khi đánh giá nhưng không có trong vocabulary đã fit. Word đếm từ, Sentence đếm chuỗi câu, còn Character và BPE đếm các đơn vị nhỏ hơn. Mẫu số khác nhau nên tỷ lệ không cùng thang đo. Word phù hợp với TF-IDF, stop words và hình thái trong nhánh truyền thống; MiniLM giữ tokenizer đi kèm mô hình. Ví dụ, 98,74% OOV của Sentence chủ yếu phản ánh việc cả câu thường không lặp nguyên văn, chứ không có nghĩa tokenizer đó kém hơn BPE.

**Mở:** [Báo cáo, Tokenizer, stop words và hình thái](../book/report.md), [chương Text](https://nguyenvotanduy2006.github.io/text-preprocessing/).

**Gợi sâu:** Vì sao Character có OOV rất thấp nhưng tạo gần 777 đơn vị mỗi câu hỏi, và điều đó ảnh hưởng bộ nhớ hoặc độ dài chuỗi thế nào?

### 5. Công thức và chỉ số

**Hỏi:** Vì sao dùng Macro F1? MAE và RMSE khác nhau thế nào?

**Đáp:** Macro F1 tính F1 riêng cho từng lớp rồi lấy trung bình, nên mỗi lớp có trọng số như nhau. MAE là trung bình sai số tuyệt đối. RMSE lấy căn bậc hai của trung bình bình phương sai số, nên sai số lớn ảnh hưởng mạnh hơn. F1 dùng cho phân loại; MAE và RMSE dùng cho dự báo liên tục.

**Mở:** [notebook Text, đánh giá phân loại](https://nguyenvotanduy2006.github.io/text-preprocessing/), [notebook Time Series, dự báo](https://nguyenvotanduy2006.github.io/temporal/).

**Gợi sâu:** Nếu có một sai số dự báo rất lớn, chỉ số nào sẽ phạt nó mạnh hơn, và vì sao Macro F1 phù hợp hơn Accuracy khi các lớp cần trọng số ngang nhau?

### 6. Kiểm định thống kê

**Hỏi:** ADF, KPSS và PP có giả thuyết gốc giống nhau không? Có thể kết luận Granger từ p-value nhỏ không?

**Đáp:** ADF và PP kiểm tra nghiệm đơn vị; KPSS lấy tính dừng làm giả thuyết gốc. Vì vậy cần đọc kết quả cùng nhau theo đặc tả đã chọn. Granger hỏi liệu quá khứ của biến X có giúp dự báo Y thêm sau khi đã tính đến quá khứ của Y hay không. Hai chiều trong VAR bậc 6 có p-value sau hiệu chỉnh BH dưới 0,05, nhưng kiểm định phần dư trắng cho p = 4,689 × 10⁻¹⁵. Phần dư còn tự tương quan, nên báo cáo không xem đây là bằng chứng đủ để kết luận quan hệ dự báo Granger, càng không phải quan hệ nhân quả.

**Mở:** [Báo cáo, bảng Granger và kiểm tra phần dư](../book/report.md), [notebook Time Series](https://nguyenvotanduy2006.github.io/temporal/).

**Gợi sâu:** Vì sao một p-value nhỏ ở kiểm định Granger chưa đủ nếu phần dư VAR vẫn còn tự tương quan?

### 7. Thiết kế thực nghiệm

**Hỏi:** Đồ án tránh dùng dữ liệu tương lai trong đánh giá thế nào?

**Đáp:** Backtest Time Series giữ lại 326 ngày cuối theo thứ tự thời gian. Đặc trưng dự báo chỉ dùng lịch sử trước ngày đích. Với Text, các cấu hình được chọn trên split nội bộ có phân tầng của `train.csv`, sau đó mới báo cáo điểm trên `valid.csv`. Báo cáo cũng ghi giới hạn của lượt giao thức cũ từng dùng `valid.csv` khi lựa chọn tokenizer.

**Mở:** [Báo cáo, Câu hỏi và giao thức](../book/report.md), [sổ quyết định Text](../book/report.md).

### 8. Kết quả chính

**Hỏi:** Feature engineering có cải thiện dự báo so với mốc persistence không?

**Đáp:** Trong 326 ngày test, persistence đạt MAE/RMSE 57,813/77,386. Random Forest chỉ dùng độ trễ đạt 147,441/197,323; Random Forest với 38 đặc trưng đạt 154,790/206,103. Mốc persistence tốt nhất trong tập test này. Mức thay đổi cực đại của test là 727, cao hơn 312 của train, nên kết quả không chứng minh persistence luôn tốt hơn.

**Mở:** [Báo cáo, quyết định Dự báo](../book/report.md), [notebook Time Series](https://nguyenvotanduy2006.github.io/temporal/).

**Hỏi:** Các biểu đồ t-SNE có chứng minh nhãn tạo thành cụm riêng không?

**Đáp:** Không. Ba nhãn chồng lấn đáng kể và silhouette theo nhãn gần 0. t-SNE dùng để quan sát mẫu 600 câu hỏi, không tham gia chọn pipeline. MiniLM có silhouette K-Means 0,0285 so với 0,0007 của TF-IDF trên mẫu đó; đây là phép đo hình học, còn quyết định phân loại dựa trên Macro F1.

**Mở:** [Báo cáo, biểu diễn truyền thống và embedding](../book/report.md), [chương Text](https://nguyenvotanduy2006.github.io/text-preprocessing/).

### 9. Lựa chọn tham số

**Hỏi:** Vì sao dùng VAR bậc 6, và chu kỳ tuần có được dữ liệu xác nhận mạnh không?

**Đáp:** BIC cân bằng độ khớp với độ phức tạp của mô hình; VAR bậc 6 được chọn theo tiêu chí này. Chu kỳ tuần được dùng như giả định theo lịch để so sánh phân rã. Tín hiệu phổ 7 ngày yếu hơn ứng viên 14 ngày, nên báo cáo không gọi đây là mùa vụ mạnh đã xác nhận. Bậc VAR và chu kỳ phân rã trả lời hai câu hỏi khác nhau.

**Mở:** [Báo cáo, phân rã và Granger](../book/report.md), [notebook Time Series](https://nguyenvotanduy2006.github.io/temporal/).

**Gợi sâu:** Chọn VAR bậc lớn hơn có thể làm mô hình thay đổi ra sao khi chỉ có một số ngày hữu hạn?

### 10. Data leakage

**Hỏi:** Nêu một nguy cơ leakage trong mỗi nhánh và cách xử lý.

**Đáp:** Với dự báo, dùng rolling feature có chứa ngày đích sẽ làm lộ thông tin tương lai; pipeline căn đặc trưng tại thời điểm t với target tại t+1 và chỉ dùng lịch sử trước ngày đích. Với Text, fit tokenizer hoặc vectorizer trên validation trước khi khóa cấu hình sẽ làm validation tham gia lựa chọn. Giao thức mới chọn trên split train nội bộ, nhưng báo cáo giữ rõ giới hạn của lượt dùng `valid.csv` trước đó.

**Mở:** [notebook Time Series, Feature Engineering](https://nguyenvotanduy2006.github.io/temporal/), [báo cáo, giao thức Text](../book/report.md).

### 11. Bảo vệ quyết định tiền xử lý

**Hỏi:** Pipeline Text cuối gồm những gì, và vì sao không bỏ stop words hoặc stemming?

**Đáp:** E1 dùng N1, Word tokenizer, giữ stop words, không stemming/lemmatization và TF-IDF unigram cùng bigram. Ngưỡng 0,005 là mức cải thiện thực tiễn đã đặt trước cho phép thử, không phải ngưỡng ý nghĩa thống kê. Bỏ stop words tăng Macro F1 Naive Bayes 0,0045; một số lớp còn giảm điểm. Các cấu hình hình thái cũng không tăng Macro F1 ít nhất 0,005 qua kiểm định chéo 5 phần. E1 đạt Macro F1 0,7606 trên `valid.csv` theo giao thức báo cáo.

**Mở:** [Báo cáo, sổ quyết định Text](../book/report.md), [chương Text](https://nguyenvotanduy2006.github.io/text-preprocessing/).

### 12. Hạn chế và cải thiện

**Hỏi:** Kết quả nào cần diễn giải thận trọng nhất?

**Đáp:** Dữ liệu Ukraine được hiệu chỉnh hồi cứu; cờ dị thường không có nhãn chuẩn; phần dư VAR còn tự tương quan; nhãn Stack Overflow không đo chất lượng khách quan; tokenizer OOV dùng các đơn vị không cùng thang đo. MiniLM cắt ngắn 29,34% văn bản train, trung bình 115,15 token bị mất. Chunking chưa được thử. Giao thức tokenizer cũ từng dùng validation khi chọn cấu hình, nên giới hạn này cần đi cùng kết quả được báo cáo.

**Mở:** [Báo cáo, Hạn chế và tái lập](../book/report.md), [notebook Text](https://nguyenvotanduy2006.github.io/text-preprocessing/).

### 13. Tái lập và kỹ thuật

**Hỏi:** Người khác tái lập kết quả bằng cách nào, và làm sao lần theo một kết quả đến code?

**Đáp:** Bắt đầu ở mục notebook nêu kết quả, lần ngược đến cell tạo bảng hoặc biểu đồ rồi kiểm tra hàm dùng lại trong `src/individualproject/`. Để tái lập, cài dependency từ `uv.lock`, khôi phục đúng snapshot theo checksum và dùng revision MiniLM đã pin. GitHub Actions dùng build render-only, không execute notebook. Lượt clean execution đã ghi nhận kéo dài khoảng 16 phút 41 giây. Sau lượt đó, ô in đường dẫn cache trong notebook Text được chỉnh; chưa có lần chạy sạch mới cho đúng revision hiện tại.

**Mở:** [README, cài đặt và build](../README.md), [biên nhận execute](../agent_runs/qa/c6-execute-final-20261203/receipt.json), [biên nhận D.2 render-only](../agent_runs/qa/d2-render-only-20261203.json).

### 14. Câu trả lời dựa trên bằng chứng

**Hỏi:** Nếu bị hỏi “kết quả nào khiến em chọn pipeline cuối?”, nên trả lời ra sao?

**Đáp:** Với Time Series, persistence đạt sai số thấp nhất trong test đã chọn, nên RF nhiều đặc trưng chưa cho thấy cải thiện trong giao thức này. Với Text, E1 đạt Macro F1 0,7606 trên validation, cao hơn E0 là 0,6893 và E2 là 0,6819. Các điểm này hỗ trợ lựa chọn trong giao thức cụ thể; chúng không chứng minh pipeline sẽ thắng trên mọi dữ liệu.

**Mở:** [Báo cáo, bảng kết quả pipeline](../book/report.md).

## Các câu hỏi thầy đã nêu

### Sentence Transformer

**Hỏi:** Sentence Transformer biến câu thành vector thế nào? Đồ án có tự huấn luyện mô hình này không?

**Đáp:** Luồng xử lý là văn bản → tokenizer tạo token ID và attention mask → encoder Transformer tạo vector theo token → mean pooling gộp thành vector câu 384 chiều → chuẩn hóa L2 → Linear SVM phân loại. Đồ án tải checkpoint pretrained `all-MiniLM-L6-v2` ở revision đã khóa để tạo embedding; không huấn luyện lại hoặc fine-tune encoder. Sentence Transformer dùng cùng encoder để mã hóa các câu độc lập, nhờ vậy vector có thể so sánh bằng cosine. Trong đồ án, nó là nhánh đối chứng ngữ nghĩa. Nếu cần dùng kỹ thuật truyền thống đã học trong môn, TF-IDF là phương án thay thế; E1 TF-IDF đạt Macro F1 0,7606, còn E2 MiniLM đạt 0,6819 trên `valid.csv`. Kết quả này không cho thấy embedding pretrained cải thiện phân loại trong giao thức đã thử.

**Gợi sâu:** 384 chiều là số đặc trưng của mỗi câu. Việc cắt ở 256 word piece làm mất trung bình 115,15 token ở văn bản train; vì vậy embedding có thể bỏ qua nội dung nằm cuối câu hỏi. Tỷ lệ cắt ngắn là 29,34%, nên đây là giới hạn cần nêu khi diễn giải E2.

**Mở:** [notebook Text, Sentence Transformer](https://nguyenvotanduy2006.github.io/text-preprocessing/), [báo cáo, so sánh embedding](../book/report.md).

### Residual trong phân rã và kiểm định Ljung–Box

**Hỏi:** Residual là giá trị thực hay sai số giữa giá trị thực và dự đoán? Residual của STL có giống residual của mô hình dự báo không?

**Đáp:** Tên gọi phụ thuộc phép tính. Trong phân rã STL cộng, remainder là phần còn lại sau khi trừ trend và seasonality khỏi chuỗi quan sát: $R_t = y_t - T_t - S_t$. STL ở đây phân rã chuỗi, không dự đoán từng điểm. Trong thí nghiệm MCAR, sai số là giá trị nội suy trừ giá trị thật tại ngày bị che; Ljung–Box kiểm tra tự tương quan của dãy sai số này. Các p-value đều trên 0,05, nên phép thử không bác bỏ giả thuyết không có tự tương quan ở 10 độ trễ đã xét. Tuy vậy, ngày bị che cách nhau không đều; khi nén chúng thành dãy, phép thử không xác nhận phụ thuộc theo độ trễ ngày lịch. Trong VAR, residual là phần mô hình chưa giải thích được; kiểm định whiteness cho $p=4,689 \times 10^{-15}$, cho thấy phần dư còn tự tương quan. Vì vậy Granger chỉ là kết quả danh nghĩa của đặc tả đã thử, chưa đủ bằng chứng cho kết luận dự báo xác nhận.

**Gợi sâu:** Nếu phần dư VAR còn tự tương quan, điều gì cho thấy mô hình chưa mô tả hết cấu trúc chuỗi, và vì sao điều đó làm kiểm định Granger kém đáng tin hơn?

**Mở:** [notebook Time Series, nội suy và Ljung–Box](https://nguyenvotanduy2006.github.io/temporal/), [báo cáo, Granger](../book/report.md).

### Granger và kết quả Random Forest

**Hỏi:** Granger có chứng minh biến này gây ra biến kia không? Có thể dùng Granger để kết luận Random Forest nên thêm đặc trưng nào không?

**Đáp:** Không. Kiểm định Granger hỏi liệu các giá trị quá khứ của X có thêm thông tin dự báo Y khi đã xét quá khứ của Y trong VAR hay không. Đây là quan hệ dự báo tuyến tính có điều kiện, không chứng minh nguyên nhân vật lý. Nó cũng không phải phép chọn đặc trưng của Random Forest. Trong kết quả đồ án, VAR bậc 6 cho p-value hai chiều sau BH là 0,000878 và 0,000258, nhưng kiểm định phần dư trắng thất bại rất mạnh ($p=4,689 \times 10^{-15}$), nên kết luận chính thức vẫn là chưa đủ bằng chứng. Với dự báo, persistence có sai số thấp hơn cả RF lag-only và RF 38 đặc trưng trong 326 ngày test. Granger và Random Forest phục vụ hai mục tiêu phân tích riêng.

**Gợi sâu:** Nếu rubric dành một tỷ trọng điểm riêng cho Granger, em nên trình bày đúng phương pháp và giới hạn của kết quả; tỷ trọng chấm điểm không làm thay đổi điều kiện thống kê để diễn giải.

**Mở:** [notebook Time Series, VAR và Granger](https://nguyenvotanduy2006.github.io/temporal/), [báo cáo, Granger và dự báo](../book/report.md).

## Trình bày ngắn

1. Mở bằng câu hỏi nghiên cứu, hai dạng dữ liệu và mục tiêu so sánh các quyết định tiền xử lý.
2. Nêu một điểm EDA: dữ liệu thiết bị có 1.696 ngày; phần phân tích giữ 1.631 ngày liên tục sau khi nguồn đổi cách phân loại. Với Text, median Title là 8 đến 9 từ còn Body là 65 đến 98 từ tùy lớp.
3. Tóm tắt pipeline Time Series: kiểm tra snapshot và hiệu chỉnh, khảo sát dữ liệu thiếu và tính dừng, rồi dự báo thay đổi ngày kế tiếp bằng persistence và Random Forest.
4. Tóm tắt pipeline Text: nối Title và Body, so sánh chuẩn hóa/tokenizer, giữ stop words và hình thái theo ngưỡng Macro F1, rồi chọn TF-IDF unigram cùng bigram.
5. Dùng bảng sai số dự báo để chỉ ra persistence tốt nhất trên test đã chọn. Dùng bảng Macro F1 và biểu đồ t-SNE để phân biệt kết quả phân loại với hình học cụm.
6. Kết thúc bằng các giới hạn: validation từng tham gia lựa chọn tokenizer trong giao thức cũ, Granger chưa đủ điều kiện diễn giải, và các quyết định chỉ áp dụng trong phạm vi dữ liệu đã thử.
7. Kết luận rằng lựa chọn tiền xử lý phụ thuộc loại dữ liệu, mục tiêu downstream và tiêu chí đã khóa; mỗi kết quả cần đi cùng giới hạn của nó.

Các vị trí cần mở nhanh: [trang mở đầu](../book/index.md), [chương Time Series](https://nguyenvotanduy2006.github.io/temporal/), [chương Text](https://nguyenvotanduy2006.github.io/text-preprocessing/) và [báo cáo](../book/report.md). Trong chương Time Series, mở phần nội suy và tính dừng để giải thích lựa chọn; trong Text, mở bảng tokenizer/OOV và bảng đánh giá pipeline.

Phần mock exam vẫn cần bạn tự thực hiện. Sau khi trả lời, ghi lại câu còn vướng và ôn đúng phần notebook hoặc report đó.
