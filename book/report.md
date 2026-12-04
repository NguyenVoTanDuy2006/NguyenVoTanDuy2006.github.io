# Báo cáo tổng hợp

Đồ án khảo sát cách tiền xử lý ảnh hưởng đến việc biểu diễn và dự báo trên chuỗi thời gian tổn thất trang thiết bị, đồng thời ảnh hưởng đến phân loại câu hỏi Stack Overflow theo nhãn chất lượng của bộ dữ liệu. Các kết quả kiểm tra tính dừng, nội suy, cấu trúc đặc trưng, từ vựng và biểu diễn được dùng để đưa ra quyết định cụ thể cho từng pipeline. Mô hình ở bước sau là thước đo trong giao thức đã chọn, không phải mục tiêu tối ưu hóa riêng.

## Câu hỏi và giao thức

Với chuỗi thời gian, các câu hỏi chính là phương pháp nào khôi phục tốt hơn 5% quan sát bị che ngẫu nhiên, phép biến đổi nào làm các kiểm định tính dừng đồng thuận, đặc trưng nào giúp dự báo mức thay đổi ngày kế tiếp và bằng chứng Granger có đủ điều kiện để diễn giải hay không. Kết quả dự báo dùng cách chia theo thời gian 80/20, với 326 ngày giữ lại cuối kỳ. Dữ liệu đầu vào là các CSV có checksum ghi trong [manifest snapshot](reproducibility.md#snapshot-du-lieu): dữ liệu Ukraine được dựng từ [GitHub commit cố định](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/commit/cc985b81dd7abf2e2a38b3740e5495019ffa6270), còn Stack Overflow lấy từ [Kaggle phiên bản 13](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate/versions/13). Chuỗi Ukraine đã hiệu chỉnh hồi cứu theo quy tắc được nêu ở chương Temporal.

Với văn bản, các câu hỏi là mức độ bảo toàn nội dung kỹ thuật qua chuẩn hóa, đơn vị token nào phù hợp với từng phép thử, việc bỏ stop words hay chuẩn hóa hình thái có cải thiện phân loại đủ lớn để biện minh cho độ phức tạp hay không, và TF-IDF (term frequency-inverse document frequency, tần suất từ và nghịch đảo tần suất tài liệu) có cạnh tranh với biểu diễn ngữ nghĩa không. Giao thức hiện tại chọn tokenizer trên split nội bộ có phân tầng của `train.csv` rồi đo tỷ lệ token ngoài từ vựng (out-of-vocabulary, OOV) trên tập giữ lại (`valid.csv`) sau khi khóa cấu hình. Ở giao thức cũ, OOV của tập này đã ảnh hưởng đến lựa chọn tokenizer. Việc đổi giao thức loại thông tin đó khỏi quyết định hiện tại, nhưng không xóa được lịch sử đã xem của `valid.csv`; đánh giá độc lập hơn cần một tập test mới.

Phương pháp luận Decision-Driven Data Preprocessing đi từ phân tích khám phá dữ liệu (EDA) đến quyết định: xác định vấn đề trong dữ liệu, đặt câu hỏi có thể kiểm tra, ghi tiêu chí lựa chọn trước khi so sánh, giữ nguyên tập dữ liệu và đối chứng trong từng phép thử, rồi đối chiếu kết quả với giới hạn đã định. Chuỗi thời gian dùng cùng mặt nạ thiếu hoàn toàn ngẫu nhiên (MCAR, missing completely at random) cho mọi phương pháp điền khuyết và chia train/test theo thời gian; đặc trưng dự báo chỉ lấy từ lịch đã biết hoặc lịch sử đến trước ngày đích. MAE là sai số tuyệt đối trung bình, còn RMSE là căn bậc hai của sai số bình phương trung bình. Nhánh văn bản dùng split nội bộ phân tầng trên train để khóa cấu hình, sau đó báo cáo trên tập giữ lại. Các lựa chọn và giới hạn được gom trong sổ quyết định; notebook giữ mã và kết quả trung gian để truy vết, còn báo cáo tập trung vào bằng chứng cho câu hỏi nghiên cứu. Báo cáo chọn bảng so sánh cho nội suy, kiểm định tính dừng, dị thường, dự báo, tokenizer và biểu diễn; các hình t-SNE (t-distributed stochastic neighbor embedding, phương pháp nhúng láng giềng ngẫu nhiên theo phân phối t) vẫn nằm ở notebook vì chúng hỗ trợ quan sát mẫu. Sơ đồ trong báo cáo tóm tắt các nhánh xử lý và pipeline được chọn.

## Chuỗi thời gian

Chi tiết mã và kết quả trung gian nằm trong [chương tiền xử lý chuỗi thời gian](time_series/temporal.ipynb).

Phân tích giữ 1.631 ngày liên tục từ 01/05/2022 đến 17/10/2026, sau khi bỏ 65 ngày đầu vì nguồn đổi cách phân nhóm thiết bị. Từ đó có 1.630 sai phân theo ngày trên 12 nhóm thiết bị; sau khi áp dụng hiệu chỉnh đã ghi nhận, bảng EDA không còn sai phân âm. Hai ứng viên đứng đầu theo tỷ lệ ngày có thay đổi là `vehicles and fuel tanks` (99,57%) và `field artillery` (99,14%). Cả hai có độ phủ giống nhau. Sau khi trừ trung bình trượt 30 ngày trước, hàm tự tương quan (ACF) của hai chuỗi gần nhau ở độ trễ 1; chuỗi xe cao hơn ở độ trễ 2, 3 và 7. Trung bình trượt và độ lệch chuẩn trượt cũng thay đổi theo thời gian ở cả hai chuỗi; tỷ số giữa phân vị 90 và phân vị 10 (P90/P10) của độ lệch chuẩn trượt thấp hơn ở pháo binh. Chuỗi xe có trung vị 57, phân vị 90 là 253 và cực đại 727. Vì mục tiêu là khảo sát cấu trúc trễ và biến động, chuỗi này được chọn; biến đích là thay đổi theo ngày.

| Chuỗi ứng viên | Ngày có thay đổi | ACF sau khi trừ trung bình 30 ngày trước, lag 1 / 2 / 3 / 7 | Nhận xét |
|---|---:|---:|---|
| `vehicles and fuel tanks` | 99,57% | 0,423 / 0,246 / 0,174 / 0,173 | Giữ tự tương quan cao hơn ở lag 2, 3 và 7; trung vị ngày 57, P90 là 253. |
| `field artillery` | 99,14% | 0,430 / 0,184 / 0,031 / 0,081 | ACF lag 1 tương tự; các lag 2, 3 và 7 thấp hơn. |

| Ngày báo cáo | `field artillery` trong CSV | Bản tin Bộ Quốc phòng Ukraine | Nguồn |
|---|---:|---:|---|
| 03/03/2026 | 37.842 | 37.842 | [Bản tin ngày 3/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku) |
| 04/03/2026 | 37.832 | 37.874 | [Bản tin ngày 4/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku) |
| 05/03/2026 | 37.915 | 37.915 | [Bản tin ngày 5/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku) |

Giá trị `field artillery` ngày 04/03/2026 được đặt thành 37.874 theo bản tin, làm sai phân ngày đó đổi từ −10 thành +32 và sai phân hôm sau từ +83 thành +41. Hai khoản hiệu chỉnh khác chưa khớp bản tin vẫn giữ theo CSV. Đây là hiệu chỉnh hồi cứu theo nguồn được dẫn ở bảng; nó không tạo nhãn dị thường.

| Quyết định | Kết quả thực nghiệm | Lựa chọn và giới hạn |
|---|---|---|
| Điền khoảng trống | Cùng một mask MCAR che 82/1.630 ngày. MAE/RMSE lần lượt là 20,852/34,130 với nội suy tuyến tính, 23,683/39,178 với forward fill, 24,013/39,960 với đa thức bậc 2, 24,614/41,084 với bậc 3 và 24,640/41,150 với spline bậc 3. Ljung–Box trên thứ tự các điểm che cho tuyến tính p = 0,954. | Chọn tuyến tính cho khoảng trống hồi cứu tương tự. Đây không phải bằng chứng rằng nội suy nhìn hai phía phù hợp làm đặc trưng cho dự báo thời gian thực. |
| Tính dừng | Trong các biến đổi đã thử từ mức lũy kế đã hiệu chỉnh, sai phân bậc hai là lựa chọn duy nhất làm ADF (Augmented Dickey–Fuller), KPSS (Kwiatkowski–Phillips–Schmidt–Shin) và PP (Phillips–Perron) đồng thuận theo đặc tả đã nêu. Box–Cox trên chuỗi lũy kế dương cho λ = 0,04542. | Ghi nhận sai phân bậc hai theo tiêu chí tiền định. ACF(1) giảm từ 0,948 xuống −0,354, nhưng độ lệch chuẩn 90 ngày thay đổi từ 9,63 lên 109,69. Đồng thuận kiểm định tính dừng chưa xác nhận phương sai không đổi trong các cửa sổ đã đo. ADF kiểm tra nghiệm đơn vị [Dickey và Fuller](https://doi.org/10.1080/01621459.1979.10482531); KPSS đặt tính dừng làm giả thuyết gốc [Kwiatkowski và cộng sự](https://doi.org/10.1016/0304-4076(92)90104-Y); PP hiệu chỉnh tự tương quan và phương sai thay đổi bằng ước lượng dài hạn phi tham số [Phillips và Perron](https://doi.org/10.1093/biomet/75.2.335). Phép biến đổi Box–Cox theo [Box và Cox](https://doi.org/10.1111/j.2517-6161.1964.tb00553.x). |
| Phân rã | Trên 1.624 ngày chung và cùng thang đo, tỷ lệ phương sai phần dư là 4,99% cho phân rã cộng, 5,20% cho phân rã nhân và 5,95% với STL robust (phân rã mùa vụ–xu hướng bằng hồi quy làm trơn cục bộ). | Phân rã cộng có tỷ lệ phương sai phần dư thấp nhất theo tiêu chí này. STL được giữ để khảo sát xu hướng và phần dư thích ứng theo thời gian [Cleveland và cộng sự](https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/stl-a-seasonal-trend-decomposition-procedure-based-on-loess.pdf). Chu kỳ tuần có tín hiệu yếu, nên kết quả phân rã là mô tả chứ không xác nhận mùa vụ mạnh. |
| Dị thường | Z-score trên chuỗi đã loại mùa vụ gắn cờ 39 ngày, Isolation Forest trên cửa sổ trượt gắn cờ 33, ngưỡng độ lệch tuyệt đối trung vị (median absolute deviation, MAD) trên phần dư STL gắn cờ 285. Có 303 ngày chung được ít nhất một phương pháp gắn cờ. | Giữ các cờ để rà soát, không tự động xóa hoặc sửa điểm. Không cờ nào trùng sai phân âm ở biến đích hoặc ngày hiệu chỉnh của biến đích trong snapshot này. |
| Dự báo | Trên cùng 326 ngày, mốc đối chứng giữ giá trị gần nhất đạt MAE/RMSE 57,813/77,386. Random Forest chỉ dùng độ trễ đạt 147,441/197,323. Random Forest với 38 đặc trưng đạt 154,790/206,103. | Mốc đối chứng gần nhất tốt nhất trong khoảng đánh giá. Tập test có mức thay đổi lớn hơn tập train, với cực đại 727 so với 312, nên kết quả không chứng minh mốc đối chứng luôn tốt hơn. Đặc trưng được tạo theo nguyên tắc chỉ dùng thông tin có sẵn trước ngày đích. |
| Granger | Mô hình tự hồi quy vector (VAR) bậc 6 được chọn theo tiêu chí thông tin Bayes (BIC). P-value sau hiệu chỉnh Benjamini–Hochberg (BH) là 0,000878 cho xe → pháo binh và 0,000258 cho chiều ngược lại. Kiểm định phần dư trắng cho p = 4,689 × 10⁻¹⁵. | Hai cạnh chỉ là kết quả danh nghĩa của đặc tả đã thử. Phần dư còn tự tương quan, do đó **chưa đủ bằng chứng** để khẳng định quan hệ dự báo Granger [Granger](https://doi.org/10.2307/1912791). Không dùng pháo binh làm đặc trưng dự báo của biến đích. |

### Tính dừng, chu kỳ và dị thường

| Biến đổi chuỗi đích | ADF p | KPSS p | PP p | Đồng thuận dừng |
|---|---:|---:|---:|---|
| Mức lũy kế đã tách hiệu chỉnh | 0,9986 | ≤0,01 | 1,0000 | Không |
| Sai phân bậc một | 0,9990 | ≤0,01 | 0,000003 | Không |
| Sai phân bậc hai | <0,001 | ≥0,10 | <0,001 | Có |
| Log mức lũy kế | 0,9359 | ≤0,01 | 0,0691 | Không |
| Box–Cox mức lũy kế (λ = 0,04542) | 0,9928 | ≤0,01 | 0,6472 | Không |

Sai phân bậc hai là biến đổi duy nhất trong bảng làm cả ba kiểm định đồng thuận. Log và Box–Cox không loại bỏ kết luận về nghiệm đơn vị theo ADF, còn KPSS tiếp tục bác bỏ giả thuyết dừng. Đồng thuận này không chứng minh phương sai ổn định: ACF(1) của sai phân bậc hai là −0,354, còn độ lệch chuẩn trong các cửa sổ 90 ngày đầu và cuối tăng từ 9,634 lên 109,688. Dấu hiệu tự tương quan âm mạnh là lý do cần xem nguy cơ sai phân quá mức; kết quả này phục vụ phép thử tính dừng, trong khi biến đích backtest vẫn là sai phân ngày, không phải sai phân bậc hai.

Chu kỳ 7 ngày được đặt theo nhịp tuần của báo cáo. Khi so sánh các ứng viên 7, 14 và 30 ngày trên chuỗi đã loại nền, ACF/công suất phổ lần lượt là 0,1733/2.068,24; 0,0265/3.381,79; và 0,0778/2.253,81. Trong ba chu kỳ được chọn trước, công suất cao nhất ở 14 ngày nên bảng này không xác nhận riêng một mùa vụ tuần mạnh; 7 ngày vẫn được giữ làm giả định phân rã theo lịch. Trên 1.624 ngày chung, tỷ lệ phương sai phần dư là 4,99% cho phân rã cộng, 5,20% cho phân rã nhân và 5,95% cho STL. Phân rã cộng đạt tỷ lệ thấp nhất; STL vẫn có ích để ước lượng thành phần cục bộ trong các cửa sổ lịch sử. Các tỷ lệ không đo mức phù hợp ngoài mẫu.

| Phương pháp phân rã | Số ngày chung | Tỷ lệ phương sai phần dư |
|---|---:|---:|
| Cộng | 1.624 | 4,99% |
| Nhân | 1.624 | 5,20% |
| STL robust | 1.624 | 5,95% |

Ba cách gắn cờ dị thường có số ngày giao nhau khác nhau. Trên ngày chung, Z-score và Isolation Forest cùng gắn 12 ngày; Z-score và STL–MAD cùng gắn 36; Isolation Forest và STL–MAD cùng gắn 18. STL–MAD gắn 285 ngày, nhiều hơn Z-score (39) và Isolation Forest (33); hợp của ba phương pháp là 303 ngày. Không phương pháp nào có nhãn chuẩn để tính precision/recall. Vì vậy các cờ được giữ để rà soát, không dùng làm quy tắc xóa hoặc sửa dữ liệu.

| Phương pháp gắn cờ | Số ngày đánh giá | Số ngày gắn cờ | Tỷ lệ |
|---|---:|---:|---:|
| Z-score | 1.630 | 39 | 2,393% |
| Isolation Forest | 1.624 | 33 | 2,032% |
| STL–MAD | 1.630 | 285 | 17,485% |

Mẫu số khác nhau vì Isolation Forest cần cửa sổ trượt đầy đủ. Các điểm lệch có thể phản ánh biến động thực, thay đổi cách tổng hợp hoặc thời điểm báo cáo, hay sai sót nguồn. Snapshot không có nhãn xác nhận nguyên nhân cho từng ngày, nên các khả năng này chỉ là giả thuyết để rà soát; không thể gán một cờ thành sự kiện thực tế.

### Đặc trưng và diễn biến dự báo

Tự tương quan riêng phần (PACF) trên tập train dẫn đến 14 độ trễ; quy tắc giữ mốc xa nhất trong lag 1–14 có khoảng tin cậy từng điểm 95% không chứa 0. Ma trận 38 cột gồm 14 lag, 15 thống kê rolling (mean, độ lệch chuẩn, min, max, skew trên cửa sổ 7/30/90 ngày), bốn thành phần sin/cos cho thứ và tháng, hai cờ lịch Ukraine/24-02, cùng ba thành phần STL. Rolling và STL chỉ dùng lịch sử kết thúc trước ngày đích; STL được tính lại từ 90 quan sát trước ngày đó với chu kỳ 7 ngày.

Các cửa sổ rolling 7, 30 và 90 ngày được đặt để mô tả biến động ngắn hạn theo tuần, mức nền theo tháng và mức nền dài hơn theo quý. Đây là các quy mô lịch sử được định trước, chưa phải bộ cửa sổ đã tối ưu hoặc được chứng minh tốt nhất bằng ablation riêng.

Backtest dùng 1.214 ngày train và 326 ngày test theo thời gian, từ 26/11/2025 đến 17/10/2026. Sai số MAE tháng là 23,285 trong 5 ngày test của tháng 11/2025 và 50,186 vào tháng 4/2026; sau đó tăng lên 123,418 vào tháng 5, 273,461 vào tháng 6 và 339,147 trong 17 ngày test của tháng 10/2026. Mức thay đổi cực đại trong test là 727, cao hơn mức 312 trong train. Sai số trung bình toàn kỳ vì thế che khuất dự báo kém ở giai đoạn cuối. Persistence có sai số thấp nhất trên 326 ngày; RF với đủ 38 cột có sai số cao hơn RF chỉ dùng lag.

| Granger: nguồn → đích | F | p thô | p sau BH | Diễn giải trong báo cáo |
|---|---:|---:|---:|---|
| Xe → pháo binh | 3,806 | 0,000878 | 0,000878 | Cạnh danh nghĩa trong VAR bậc 6. |
| Pháo binh → xe | 4,561 | 0,000129 | 0,000258 | Cạnh danh nghĩa trong VAR bậc 6. |

Ma trận p-value sau BH dưới đây đọc theo hàng nguồn → cột đích; dấu gạch là quan hệ với chính biến đó, không được kiểm định.

| Nguồn → đích | Xe | Pháo binh |
|---|---:|---:|
| Xe | — | 0,000878 |
| Pháo binh | 0,000258 | — |

Hai chiều có p sau BH dưới 0,05, nhưng kiểm định phần dư của VAR cho p = 4,689 × 10⁻¹⁵. Bởi vậy ma trận và đồ thị mô tả kết quả của đặc tả đã thử, không chứng minh quan hệ nhân quả hoặc cung cấp biến bổ trợ đáng tin cậy cho mô hình dự báo.

```{mermaid}
flowchart LR
    V["vehicles and fuel tanks"] -. "pBH = 0,000878; danh nghĩa" .-> A["field artillery"]
    A -. "pBH = 0,000258; danh nghĩa" .-> V
```

Hai cạnh nét đứt thể hiện p-value sau BH của VAR bậc 6. Chúng chỉ là kết quả danh nghĩa; phần dư tự tương quan khiến kết luận cuối vẫn là chưa đủ bằng chứng.

Chuỗi đo tổn thất lũy kế và số hiệu chỉnh được công bố lại qua thời gian. Vì vậy, hiệu chỉnh hồi cứu có thể dùng thông tin không sẵn có tại thời điểm xảy ra. Thử nghiệm dự báo kiểm tra việc tạo đặc trưng chỉ từ tiền tố dữ liệu và dùng chia theo thời gian, song target ban đầu được chọn sau khi đã xem EDA toàn kỳ. Điểm số dự báo cần được hiểu trong các giới hạn này.

## Văn bản

Chi tiết mã và kết quả trung gian nằm trong [chương tiền xử lý văn bản](text/text_preprocessing.ipynb).

**Trạng thái số liệu Text.** Notebook hiện tại đã lưu output của các cell kết quả cuối. QA đang đối chiếu báo cáo với các output này; lượt chạy sạch từ kernel mới vẫn thuộc nghiệm thu C6. Người dùng đã cung cấp bằng chứng tải MiniLM với `HF_HOME` tách biệt cho C2.5. Nghiệm thu tích hợp cuối vẫn chờ hai notebook được chạy từ kernel mới và lưu output; sau đó QA sẽ đối chiếu kết quả và dựng Jupyter Book ở chế độ render-only.

Tập dữ liệu có 45.000 câu hỏi train và 15.000 câu hỏi trong tập giữ lại (`valid.csv`), với ba nhãn cân bằng. Không có cặp `(Title, Body)` lặp trong hoặc giữa hai split, không có `Body` trùng giữa hai split và chỉ có một tiêu đề trùng riêng lẻ. Trung vị độ dài là 107 từ cho HQ, 89 cho LQ_EDIT và 74 cho LQ_CLOSE. Kiểm định Mann–Whitney sau hiệu chỉnh Holm cho thấy khác biệt độ dài có ý nghĩa thống kê ở các cặp, còn độ lớn tuyệt đối của rank-biserial từ 0,076 đến 0,295 cho thấy kích thước hiệu ứng thay đổi theo cặp. Với cỡ mẫu lớn, không diễn giải p-value như bằng chứng về khác biệt thực tiễn lớn.

Độ dốc Zipf ước lượng trên các hạng 10–1.000 là −0,988 cho toàn bộ train và nằm từ −1,044 đến −0,939 theo lớp. Phân bố có đuôi dài, vì vậy biểu diễn từ vựng tạo ra ma trận thưa và nhiều đơn vị hiếm. Tỷ lệ kiểu từ trên tổng số token (type-token ratio, TTR) quan sát được là 0,0277 cho HQ, 0,0304 cho LQ_CLOSE và 0,0356 cho LQ_EDIT. Thứ tự TTR quan sát được là LQ_EDIT, LQ_CLOSE rồi HQ; số mẫu bằng nhau nhưng số token tương ứng là 2,00 triệu ở LQ_EDIT, 1,61 triệu ở LQ_CLOSE và 2,16 triệu ở HQ. TTR thô phụ thuộc độ dài corpus, nên thứ tự này không đủ để xếp hạng độ phong phú ngôn ngữ giữa các lớp.

Nội dung cấu trúc có khác biệt rõ giữa các nhãn. Khung HTML nhận diện được ở 100% HQ, 100% LQ_CLOSE và 0,24% LQ_EDIT, trong khi cú pháp có vẻ giống thẻ HTML xuất hiện ở 100%, 100% và 11,63%. Thẻ `pre` được đọc thành code block ở 63,56%, 54,99% và 0,02%. Các dòng không có khung HTML vẫn có thể chứa code thô. Những tỷ lệ này mô tả định dạng và cách thu thập corpus, không chứng minh nguyên nhân của nhãn hoặc việc thiếu code trong một lớp. Bộ đọc dùng heuristic theo wrapper mở đầu; một phần cú pháp trộn lẫn hoặc không chuẩn có thể được nhận diện thiếu hoặc nhầm.

Một tác nhân AI rà toàn bộ 410 dấu literal `@` và `#` còn lại sau khi bỏ URL và vùng mã parser nhận diện, trên mẫu 900 câu hỏi train (300 mỗi nhãn, seed 20261201). Có 37 tài liệu chứa `@`, 75 chứa `#`, và 105 chứa ít nhất một loại dấu. Rà soát ghi nhận 0 mention thật, 0 hashtag chủ đề và 0 trường hợp mơ hồ. Tỷ lệ quan sát của mỗi loại là 0/300 theo nhãn (Wilson 95% từ 0 đến 1,264%) và 0/900 khi gộp mẫu (0 đến 0,425%). Chỉ một tác nhân rà nên chưa đo độ đồng thuận. Kết quả áp dụng cho dấu literal còn lại trong văn bản qua parser và tập train được lấy mẫu; tỷ lệ regex toàn train vẫn là chỉ báo proxy. Với riêng nhóm regex đánh dấu, có 29 tài liệu candidate mention và 16 tài liệu candidate hashtag; các mẫu số này dùng để kiểm tra tỷ lệ xác nhận của bộ dò. Dấu vân tay SHA-256 của danh sách ID mẫu theo thứ tự là `12f32917ff1a80b7610055226386af3d162cf005deb3b937de3ceaf2525d2216`. [Bằng chứng rà soát](../agent_runs/qa/text-marker-manual-audit-seed-20261201.json)

### Chuẩn hóa và bảo toàn nội dung kỹ thuật

| Giai đoạn | Từ vựng | Trung vị / phân vị 95 số từ |
|---|---:|---:|
| Gốc | 288.240 | 101 / 366 |
| Chữ thường | 255.933 | 101 / 366 |
| Bỏ HTML | 249.840 | 89 / 327 |
| Bỏ URL | 242.315 | 89 / 326 |
| Xử lý mention | 242.273 | 89 / 325 |
| Xử lý hashtag | 242.090 | 89 / 325 |
| Chuẩn hóa ký tự đặc biệt | 231.557 | 89 / 329 |
| Chuẩn hóa số độc lập | 226.650 | 87 / 321 |
| Chuẩn hóa khoảng trắng | 226.651 | 87 / 321 |

Các bước HTML và URL rút độ dài trung vị từ 101 xuống 89 từ; bước xử lý ký tự làm phân vị thứ 95 (P95) tăng nhẹ từ 325 lên 329 do cách tách token. Bộ đọc loại phần lớn HTML, nhưng quy tắc trên Body thô không nhận diện hoàn hảo mọi vùng code. N0 tối thiểu giữ từ vựng 282.161; bỏ code làm con số này còn 177.507 và giảm trung vị độ dài từ 89 xuống 70 từ. Điều đó cho thấy bỏ toàn bộ đoạn code làm thay đổi mạnh nội dung đầu vào.

| Dạng kỹ thuật | Số occurrence gốc | Còn nguyên token sau N1 | Tỷ lệ giữ nguyên |
|---|---:|---:|---:|
| `C++` | 2.473 | 2.319 | 93,77% |
| `C#` | 2.345 | 2.323 | 99,06% |
| Candidate regex: standalone `.NET` or `ASP.NET` | 1.711 | 1.000 | 58,45% |
| Tên hàm không đối số | 47.214 | 45.308 | 95,96% |
| Mã lỗi/exception | 349 | 230 | 65,90% |

Các số trong bảng dùng `train.csv`: mẫu số đếm match của regex candidate trong Title + Body gốc; tử số đếm các match còn xuất hiện như token đầy đủ, không phân biệt hoa thường, sau khi Body được parse và áp dụng N1. Candidate `.NET` gộp dạng `.NET` đứng riêng và `ASP.NET`, nên 58,45% là tỷ lệ giữ token cho nhóm regex kết hợp. Một kiểm tra riêng cho token `.net` đứng độc lập cho tỷ lệ 27,4%; con số này không mô tả mọi chuỗi chứa `.net`. N1 giữ nhiều match `C++`, `C#` và tên hàm. Trong các câu hỏi có Body không được nhận diện là HTML wrapper, kiểm tra ghi nhận 450 câu hỏi chứa `@Override` và 7 câu hỏi chứa `#import` trong Body thô; các marker này đều vắng sau N1 ở những câu hỏi đó. Đây là số câu hỏi có marker, mỗi câu hỏi được đếm một lần, không phải số lần marker xuất hiện. Các con số là phép so khớp token trên toàn pipeline, không đo riêng tác động của một bước chuẩn hóa.

### Tokenizer, stop words và hình thái

| Tokenizer | Quy mô từ vựng sau huấn luyện | OOV / tổng token | Tỷ lệ OOV | Token TB / câu hỏi | P95 token / câu hỏi |
|---|---:|---:|---:|---:|---:|
| Word | 246.136 | 76.373 / 1.075.344 | 7,10% | 119,48 | 307 |
| Sentence | 46.443 | 11.719 / 11.868 | 98,74% | 1,32 | 3 |
| Character | 886 | 488 / 6.991.134 | 0,007% | 776,79 | 2.211,1 |
| BPE (byte-pair encoding, thuật toán gộp cặp ký hiệu thường gặp) | 7.999 | 488 / 1.743.141 | 0,028% | 193,68 | 565,05 |

Phép thử này huấn luyện trên 36.000 và đánh giá trên 9.000 câu hỏi từ `train.csv`. OOV được tính trên đơn vị của từng tokenizer: từ, câu, ký tự hoặc subword. Vì vậy tỷ lệ 98,74% của Sentence phản ánh từ vựng theo chuỗi câu, còn tỷ lệ rất nhỏ của Character/BPE đếm các đơn vị nhỏ hơn; các tỷ lệ không tạo thành thứ hạng trực tiếp về chất lượng. Độ dài cũng khác đáng kể: Character trung bình có 776,79 đơn vị mỗi câu hỏi, còn Word là 119,48. Word được dùng cho TF-IDF vì các phép thử stop words, hình thái và n-gram thao tác trên từ; MiniLM giữ tokenizer đi kèm mô hình cho nhánh ngữ nghĩa.

Stop words mang tín hiệu phân loại ở một số từ. Nhóm bị loại có thông tin tương hỗ (mutual information, MI) trung bình 0,001739 nat; `there`, `does`, `the` và `is` lần lượt có MI 0,014260, 0,011525, 0,010197 và 0,008611. Loại stop words giảm token count từ 5.464.042 xuống 3.695.858, nhưng từ vựng chỉ giảm từ 291.804 xuống 291.662 (0,049%). Trên phép thử Naive Bayes, Macro F1 (trung bình không trọng số của điểm F1 theo từng lớp) tăng từ 0,6967 lên 0,7012, tức 0,0045, dưới ngưỡng 0,005; F1 của LQ_CLOSE giảm từ 0,6522 xuống 0,6449. Tiêu chí không đạt và tác động theo lớp trái chiều, nên chọn S0, giữ stop words.

| Cấu hình hình thái | Từ vựng | Giảm từ vựng | Gộp từ | Macro F1 (kiểm định chéo 5 phần có phân tầng; trung bình ± độ lệch chuẩn (SD)) |
|---|---:|---:|---:|---:|
| Không biến đổi | 291.804 | 0% | 0% | 0,7557 ± 0,0050 |
| Porter | 278.737 | 4,48% | 7,08% | 0,7549 ± 0,0044 |
| Snowball | 278.888 | 4,43% | 6,94% | 0,7554 ± 0,0046 |
| WordNet | 288.616 | 1,09% | 2,17% | 0,7556 ± 0,0032 |

Không cấu hình nào tăng Macro F1 ít nhất 0,005 so với đối chứng. Các trường hợp gộp từ (collision) gồm `design` với `designate` ở Porter/Snowball và `axes` với `ax` ở WordNet; chúng cho thấy giảm từ vựng có thể đưa các từ khác nghĩa về cùng một dạng. WordNet chỉ chạy với POS (part of speech, nhãn từ loại) cố định ở danh từ. Vì tiêu chí hiệu năng không đạt, pipeline giữ nguyên hình thái.

### Biểu diễn truyền thống và embedding

| Biểu diễn | Chiều | Độ thưa | Bộ nhớ đo được (MiB) | Cosine trong / ngoài lớp | Silhouette theo nhãn |
|---|---:|---:|---:|---:|---:|
| BoW (bag of words, mô hình túi từ) | 51.986 | 99,882% | 25,34 | 0,2315 / 0,2251 | −0,0090 |
| TF-IDF unigram | 51.986 | 99,882% | 16,94 | 0,0381 / 0,0357 | 0,0012 |
| TF-IDF 1–2 gram | 303.821 | 99,957% | 36,02 | 0,0170 / 0,0155 | 0,0007 |
| TF-IDF 1–3 gram | 571.959 | 99,970% | 47,10 | 0,0127 / 0,0114 | 0,0005 |
| Word2Vec mean ([Mikolov và cộng sự](https://arxiv.org/abs/1301.3781)) | 100 | 0% | 13,73 | 0,8884 / 0,8775 | −0,0113 |

Cosine trong lớp và ngoài lớp gần nhau ở các cấu hình TF-IDF; silhouette theo nhãn cũng gần 0. Các thước đo này cho thấy phân tách yếu giữa nhãn. Word2Vec có cosine 0,8884 trong lớp và 0,8775 ngoài lớp, chênh 0,0109; silhouette theo nhãn là −0,0113. Các giá trị này cho thấy nhãn chưa tạo cụm rõ trong không gian Word2Vec. Khi tăng n-gram từ unigram lên 1–3 gram, chiều và bộ nhớ tăng còn silhouette giảm nhẹ. Trên cùng 9.000 câu hỏi nội bộ, TF-IDF 1–2 gram có Macro F1 cao nhất trong ba mức n-gram (0,7521), là cơ sở chọn dải ngắn nhất trong biên 0,005.

Hình t-SNE dùng cùng mẫu phân tầng gồm 600 câu hỏi, 200 mỗi lớp. Trước phép chiếu, biểu diễn thưa được giảm bằng SVD (singular value decomposition, phân rã giá trị kỳ dị) xuống 50 chiều; Word2Vec vào t-SNE ở 100 chiều. Ba nhãn chồng lấn đáng kể trên các biểu đồ, cùng với silhouette theo nhãn gần 0. Tọa độ t-SNE chỉ dùng để quan sát mẫu, không tham gia chọn pipeline. Ở nhánh ngữ nghĩa, [Sentence-BERT](https://aclanthology.org/D19-1410/) dùng [all-MiniLM-L6-v2 tại revision đã khóa](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) tạo vector 384 chiều. MiniLM có K-Means silhouette 0,0285 so với 0,0007 của TF-IDF trên cùng mẫu. Silhouette theo nhãn tương ứng là 0,0096 và 0,0005. Đây là hai phép đo hình học; kết quả phân loại được đánh giá riêng.

| Nhóm quyết định | Kết quả và quyết định |
|---|---|
| Chuẩn hóa | Chính sách N1 xử lý chữ hoa/thường, URL, mention, hashtag, dấu câu và số theo quy tắc bảo vệ token kỹ thuật. Từ vựng tham chiếu giảm từ 288.240 xuống 226.651. Macro F1 nội bộ tăng từ 0,6713 ở N0 tối thiểu lên 0,7459 ở N1, vượt ngưỡng thực tiễn tiền định 0,005. Chọn N1, đồng thời chấp nhận rằng một số token hiếm vẫn có thể bị chuẩn hóa sai. |
| Tách token | Trên split nội bộ 36.000/9.000 của `train.csv`, từ vựng Word có 246.136 mục và OOV 76.373/1.075.344 (7,10%); Sentence có 11.719/11.868 (98,74%); Character có 488/6.991.134 (0,007%); BPE có 488/1.743.141 (0,028%). Sau khi khóa cấu hình, tập giữ lại ghi Word 121.985/1.820.664 (6,70%), Sentence 19.763/20.146 (98,10%), Character 411/11.928.086 (0,0034%) và BPE 411/2.969.331 (0,0138%). Các mẫu số đo những đơn vị khác nhau nên không thể xếp hạng trực tiếp tỷ lệ OOV giữa các tokenizer. Word được dùng cho TF-IDF truyền thống; MiniLM dùng tokenizer đi kèm mô hình. |
| Stop words | Naive Bayes nội bộ đạt Macro F1 0,6967 khi giữ và 0,7012 khi bỏ stop words. Mức tăng 0,0045 thấp hơn ngưỡng 0,005, còn từ vựng giảm 0,0487%. Chọn S0 và giữ stop words. Điểm trên tập giữ lại được báo cáo sau khi khóa quyết định, lần lượt là 0,7000 và 0,7015. |
| Hình thái | Hồi quy logistic qua kiểm định chéo 5 phần có phân tầng đạt Macro F1 trung bình 0,7557 với đối chứng không biến đổi, 0,7549 với Porter, 0,7554 với Snowball và 0,7556 với WordNet. Tỷ lệ gộp từ là 7,08%, 6,94% và 2,17%. Chọn M0, không stemming hoặc lemmatization, vì ba biến đổi không tăng điểm. WordNet trong khảo sát chỉ dùng POS danh từ. |
| Vector hóa truyền thống | TF-IDF unigram, 1–2 gram và 1–3 gram có Macro F1 nội bộ 0,7459, 0,7521 và 0,7484. Chọn 1–2 gram. Chiều ma trận tăng từ 51.986 lên 303.821 và 571.959; độ thưa lần lượt là 99,88%, 99,96% và 99,97%. Trên mẫu chung 600 câu hỏi, silhouette theo nhãn là 0,0012 cho unigram, 0,0007 cho 1–2 gram và 0,0005 cho 1–3 gram. Khác biệt nhỏ cho thấy không gian thưa này tách nhãn yếu theo silhouette. Word2Vec tạo vector 100 chiều, nhưng silhouette theo nhãn là −0,0113. |
| Sentence Transformer | all-MiniLM-L6-v2 ở revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` tạo vector 384 chiều. Trên cùng mẫu 600 câu, silhouette cụm K-Means là 0,0285 cho MiniLM và 0,0007 cho TF-IDF; silhouette theo nhãn là 0,0096 và 0,0005. Silhouette theo nhãn dùng khoảng cách cosine trên đặc trưng gốc; silhouette cụm K-Means dùng Euclid trong đánh giá đã nêu. Với ma trận thưa, t-SNE chỉ trực quan hóa đầu vào đã giảm chiều bằng SVD; MiniLM và Word2Vec được đưa vào t-SNE từ vector dày. Tỷ lệ cắt ngắn của văn bản train là 29,34%, khác nhau theo lớp, với trung bình 115,15 token bị mất. Chunk không chồng lấp được ước tính cần 73.219 cửa sổ cho 45.000 câu hỏi, thêm 28.219 cửa sổ (62,7%) trước chi phí mã hóa và pooling. Vì MiniLM chỉ là đối chứng và Macro F1 nội bộ thấp hơn TF-IDF N0 (0,6650 so với 0,6863), giữ chính sách cắt phần đầu để giới hạn tài nguyên trong phạm vi này. Đây là lựa chọn vận hành dựa trên độ dài và chi phí ước tính, không phải bằng chứng rằng cắt phần đầu chính xác hơn; chunking, pooling và runtime chưa được thực nghiệm. Chọn TF-IDF cho pipeline cuối. |

Các điểm phân loại dưới đây lấy từ output đã lưu trên toàn bộ tập giữ lại (`valid.csv`), sau khi khóa cấu hình theo split nội bộ. E1 dùng N1, tách token theo từ, giữ stop words, không chuẩn hóa hình thái và TF-IDF 1–2 gram. E2 dùng Sentence Transformer trên cùng đầu vào mức N0 để so sánh cách biểu diễn theo thiết kế.

| Pipeline | Accuracy trên tập giữ lại | Macro F1 trên tập giữ lại | F1 HQ | F1 LQ_CLOSE | F1 LQ_EDIT |
|---|---:|---:|---:|---:|---:|
| E0, mốc đối chứng TF-IDF | 0,6921 | 0,6893 | 0,8247 | 0,6009 | 0,6422 |
| E1, TF-IDF được chọn | 0,7619 | 0,7606 | 0,8304 | 0,6927 | 0,7587 |
| E2, Sentence Transformer | 0,6861 | 0,6819 | 0,8206 | 0,6026 | 0,6224 |

E1 đạt Macro F1 cao hơn E0 0,0713 trong giao thức này. E2 có silhouette cụm cao hơn trên mẫu khảo sát, nhưng điểm phân loại trên tập giữ lại thấp hơn E0 và E1. Chỉ số phân cụm và phân loại đo các thuộc tính khác nhau, nên kết quả này không mâu thuẫn. Không diễn giải chênh lệch E1/E2 như tác động của riêng một bước tiền xử lý vì hai pipeline dùng representation và chuẩn hóa khác nhau.

## Sổ quyết định

| Quyết định / vấn đề | Phương án và tiêu chí | Bằng chứng và lựa chọn | Giới hạn |
|---|---|---|---|
| Phạm vi và hiệu chỉnh Time Series | Dùng toàn kỳ hay chỉ giai đoạn có cách phân loại ổn định; sửa theo bản tin hay giữ CSV. Giữ các ngày từ khi hai nhóm thiết bị được ghi nhất quán. | Bắt đầu 01/05/2022, giữ 1.631/1.696 ngày. Sửa riêng `field artillery` ngày 04/03/2026 thành 37.874 theo bản tin; hai sai khác khác giữ theo CSV. | Dữ liệu được hiệu chỉnh hồi cứu; snapshot không lưu lịch sử phiên bản công bố tại từng thời điểm. |
| Biến ứng viên và biến đích | Sàng lọc 12 biến theo độ phủ và tỷ lệ sai phân khác 0; so sánh ACF sau khi trừ trung bình 30 ngày trước. | `vehicles and fuel tanks` (99,57%) và `field artillery` (99,14%) đứng đầu. Chọn chuỗi xe vì ACF cao hơn ở lag 2, 3 và 7; dự báo thay đổi ngày kế tiếp. | Target được chọn sau EDA toàn kỳ nên backtest thời gian vẫn có ảnh hưởng của lựa chọn hậu nghiệm. |
| Nội suy | Năm phương pháp dùng cùng mask MCAR 82/1.630 điểm; xếp theo MAE rồi RMSE. | Linear đạt 20,852/34,130, thấp nhất; chọn cho phục hồi hồi cứu. | Mặt nạ MCAR không mô phỏng thiếu theo đoạn hoặc thay đổi quy trình; nội suy hai phía không dùng cho dự báo thời gian thực. |
| Biến đổi để kiểm tra tính dừng | Mức, sai phân 1/2, log và Box–Cox; tiêu chí là ADF, KPSS và PP cùng cho kết luận dừng. | Chỉ sai phân bậc hai đạt đồng thuận. Backtest vẫn dự báo sai phân ngày để giữ đúng target đã định. | ACF(1) sai phân bậc hai là −0,354 và độ lệch chuẩn (SD) của cửa sổ 90 ngày tăng mạnh; cần lưu ý sai phân quá mức. |
| Phân rã | Phân rã cộng, phân rã nhân và STL robust; so sánh tỷ lệ phương sai phần dư trên cùng ngày. Dùng chu kỳ tuần cho thành phần mùa vụ. | Phân rã cộng thấp nhất (4,99%); STL (5,95%) được giữ để ước lượng thành phần cục bộ trong đặc trưng dự báo. | Công suất phổ ứng viên 14 ngày cao hơn 7 ngày; chu kỳ tuần là giả định theo lịch, không phải mùa vụ mạnh đã xác nhận. |
| Dị thường | Z-score, Isolation Forest và STL–MAD; chưa có nhãn chuẩn để xếp hạng theo precision/recall. | Giữ cờ để rà soát; không tự xóa hoặc sửa. STL–MAD gắn 285 ngày và có hợp ba phương pháp là 303 ngày. | Các phương pháp dùng tiêu chí khác nhau; cờ không xác nhận lỗi dữ liệu hay sự kiện thực. |
| Đặc trưng và dự báo | Persistence, Random Forest lag-only và Random Forest đủ 38 cột; so sánh MAE/RMSE trên cùng test theo thời gian. | Chọn persistence làm mốc dự báo ưu tiên: 57,813/77,386, thấp hơn RF lag-only và RF đủ đặc trưng. Ma trận RF dùng lag, rolling, lịch và STL theo thông tin trước ngày đích. | Kết quả áp dụng cho một cửa sổ 326 ngày; sai số tăng rõ khi test vượt mức thay đổi quan sát trong train. |
| Granger | Hai hướng trong VAR, chọn lag bằng BIC đến 14, hiệu chỉnh BH cho hai phép thử; chỉ vẽ cạnh khi p sau hiệu chỉnh ≤0,05. | VAR bậc 6 cho hai p sau BH dưới 0,05, nhưng p kiểm định phần dư trắng là 4,689 × 10⁻¹⁵. Kết luận: chưa đủ bằng chứng; không thêm pháo binh vào dự báo. | Bậc VAR chọn trên cùng dữ liệu, phần dư còn tự tương quan; không suy ra quan hệ nhân quả. |
| D1 — Chất lượng dữ liệu | Giữ dữ liệu hay loại hàng/đổi split; chỉ loại nếu có hàng không hợp lệ hoặc trùng. | CSV không thiếu/rỗng, không trùng cặp `Title/Body` giữa split và không trùng `Id`; giữ hàng và split gốc. | Chưa rà near-duplicate hoặc phụ thuộc theo người đăng. |
| D2 — Đầu vào | Title-only, Body-only hay ghép cả hai; ưu tiên giữ cả phần tóm tắt lẫn chi tiết. | Chọn Title + Body theo thứ tự đó; Title có median 8–9 từ, Body 65–98 theo lớp. | Đầu vào dài có thể bị MiniLM cắt ở giới hạn 256 token. |
| D3 — Chuẩn hóa | N0 tối thiểu, N1 hoặc bỏ code; N1 phải tăng Macro F1 nội bộ ít nhất 0,005 và giữ được ví dụ kỹ thuật chính. | N0/N1 đạt 0,6713/0,7459; chọn N1, tăng 0,0746. | Body thô không tách hết code; `@Override` và `#import` bị mất ở bước xóa mention/hashtag. |
| D4 — Tokenizer | Word, Sentence, Character, BPE; so sánh từ vựng, OOV và độ dài trên split nội bộ, theo mục đích của từng pipeline. | Chọn Word cho nhánh truyền thống và tokenizer tích hợp MiniLM cho E2. OOV trên tập giữ lại chỉ được đo sau khi khóa cấu hình. Lượt chạy cũ từng dùng OOV trên tập giữ lại khi chọn tokenizer; giới hạn này vẫn áp dụng cho kết quả được báo cáo. | OOV dùng đơn vị khác nhau giữa các tokenizer và không thể xếp hạng trực tiếp. |
| D5 — Stop words | Chọn S1 (bỏ stop words) nếu Macro F1 Naive Bayes tăng ≥0,005 hoặc gần hòa cùng giảm từ vựng ≥5%. | S0/S1 là 0,6967/0,7012; chênh 0,0045 và từ vựng giảm 0,049%. Chọn S0, giữ stop words. | Kết luận dựa trên Naive Bayes; một số lớp thay đổi theo hướng khác nhau. |
| D6 — Hình thái | Chọn Porter, Snowball hoặc WordNet nếu Macro F1 tăng ≥0,005 qua kiểm định chéo 5 phần có phân tầng; các trường hợp gộp từ cho thấy nguy cơ nhập những từ khác nghĩa. | M0/M1/M2/M3 đạt 0,7557/0,7549/0,7554/0,7556. Chọn M0, không chuẩn hóa hình thái. | WordNet chỉ thử POS danh từ; kết quả không bao quát ngôn ngữ khác hoặc token code. |
| D7 — Biểu diễn truyền thống | So sánh BoW, TF-IDF 1/2/3-gram và Word2Vec mean; ưu tiên Macro F1, dùng cosine, silhouette, kích thước và hình chiếu làm bằng chứng phụ. | TF-IDF đạt 0,7459/0,7521/0,7484; chọn 1–2 gram trong biên 0,005. | Không gian thưa có silhouette nhãn gần 0; t-SNE chỉ để xem hình, không bảo toàn khoảng cách toàn cục. |
| D8 — Biểu diễn ngữ nghĩa | E2 chỉ thay E0 nếu Macro F1 nội bộ tăng ≥0,005; xét thêm giới hạn độ dài và chi phí. | E0/E2 đạt 0,6863/0,6650 trên split nội bộ; chọn E0 làm đối chứng ngữ nghĩa, không chọn MiniLM. | Embedding bị giới hạn 256 token; mức chồng lặp corpus pretrained chưa xác định. |
| D9 — Pipeline Text cuối | Khóa E0/E1/E2 theo Macro F1 nội bộ; trong biên 0,005 ưu tiên E0 rồi E1 rồi E2. | E0/E1/E2 đạt 0,6863/0,7521/0,6650; chọn E1 gồm N1, Word, S0, M0 và TF-IDF 1–2 gram. | E1 là một gói lựa chọn; so sánh không cô lập tác động của từng bước. |

## Pipeline được đề xuất

Với chuỗi thời gian, giữ chuỗi ngày đã hiệu chỉnh cho phân tích mô tả. Sai phân bậc hai là kết quả của nhánh kiểm tra tính dừng; target của backtest là sai phân ngày. Nội suy tuyến tính chỉ dùng cho phục hồi hồi cứu. Phân rã cộng là phương án có tỷ lệ phương sai dư thấp nhất, còn STL cung cấp các thành phần tính từ lịch sử trước ngày đích cho phép thử RF. Cờ dị thường và Granger giữ vai trò chẩn đoán. Trong test đã lưu, persistence có sai số thấp nhất; RF lag-only và RF đủ đặc trưng là đối chứng.

Với văn bản, nối Title và Body để giữ phần tóm tắt cùng ngữ cảnh, điều kiện và ví dụ/code. E1 dùng N1, Word tokenizer, giữ stop words, không biến đổi hình thái và TF-IDF 1–2 gram. Cấu hình được khóa theo split nội bộ; Macro F1 trên tập giữ lại đã lưu là 0,7606. E2 dùng Sentence Transformer làm đối chứng ngữ nghĩa, không phải pipeline được chọn.

### Quy trình nghiên cứu và đánh giá

```{mermaid}
flowchart TD
    A["Snapshot + kiểm tra hiệu chỉnh"] --> B["EDA và khóa target: thay đổi ngày của xe"]
    B --> C["MCAR: so sánh nội suy hồi cứu"]
    B --> D["ADF / KPSS / PP: so sánh biến đổi"]
    B --> E["Chu kỳ, phân rã và cờ dị thường"]
    B --> F["Backtest dự báo một bước theo thời gian"]
    B --> G["Granger hai biến: chẩn đoán thăm dò"]
    E -. "không xóa quan sát" .-> F
    G -. "không đưa biến vào RF" .-> F
```

Sơ đồ này tách các phép khảo sát độc lập khỏi mô hình dự báo. Sai phân bậc hai, MCAR, phân rã cộng và Granger trả lời câu hỏi riêng; chúng không được ghép thành chuỗi tiền xử lý bắt buộc cho RF. STL chỉ vào ma trận RF dưới dạng các đặc trưng ước lượng từ cửa sổ lịch sử trước ngày đích.

```{mermaid}
flowchart TD
    A["Target: thay đổi ngày đích d"] --> B["Chia thời gian: train 1.214 / test 326"]
    B --> C["Tạo đặc trưng từ dữ liệu đến d−1"]
    C --> D["lag_1: E0 persistence"]
    C --> E["14 lag: E1 RF lag-only"]
    C --> F["38 cột: 14 lag + 15 rolling + 6 lịch + 3 STL"]
    F --> G["E2 RF đủ đặc trưng"]
    D --> H["So sánh trên cùng 326 ngày test"]
    E --> H
    G --> H
    H --> I["MAE + RMSE; E0 thấp nhất trong snapshot"]
```

```{mermaid}
flowchart TD
    A["Train: Title + Body"] --> B["N1: chuẩn hóa có bảo vệ token kỹ thuật"]
    B --> C["Word tokenizer"]
    C --> D["Giữ stop words; không stemming/lemmatization"]
    D --> E["TF-IDF unigram + bigram"]
    E --> F["Linear SVM — E1 được chọn"]
    F --> G["Macro F1 nội bộ để khóa cấu hình; valid báo cáo sau đó"]
```

```{mermaid}
flowchart TD
    A["Train: Title + Body"] --> B["Đầu vào N0 dùng cho đối chứng"]
    B --> C["all-MiniLM-L6-v2, revision cố định"]
    C --> D["Vector 384 chiều; đoạn cuối có thể bị cắt"]
    D --> E["K-Means: kiểm tra hình học trên mẫu 600"]
    D --> F["Linear SVM: E2 đối chứng phân loại"]
    E --> G["Silhouette không thay thế đánh giá phân loại"]
    F --> H["So sánh với E0/E1; E2 không được chọn"]
```

E1 kết hợp N1, Word, S0, M0 và TF-IDF 1–2 gram; hiệu quả của chuẩn hóa có thể phụ thuộc cách tách token và tạo n-gram. E0/E1/E2 thay đổi nhiều thành phần cùng lúc, nên chênh lệch điểm đo tác động của cả gói cấu hình. Các phép thử từng bước hỗ trợ quyết định cục bộ; thiết kế này chưa cô lập được tương tác giữa các kỹ thuật. Cần ablation theo tổ hợp trên cùng split để đo riêng các tương tác đó.

### Thảo luận liên miền

Trong chuỗi thời gian, target được chọn sau khi xem EDA toàn kỳ. Chia theo ngày ngăn mô hình dùng quan sát tương lai khi tạo đặc trưng, nhưng không loại được ảnh hưởng của việc chọn target từ toàn bộ giai đoạn. Nội suy tuyến tính thắng trên mask MCAR khi phục hồi hồi cứu; phép nội suy này không dùng trong đặc trưng dự báo vì cần quan sát ở hai phía điểm thiếu. Random Forest với 38 đặc trưng cũng không giảm sai số so với persistence trên test. Với chuỗi có dịch mức, thêm đặc trưng lịch sử không bảo đảm dự báo tốt hơn.

Trong nhánh văn bản, các quyết định được khóa trên split nội bộ của train. Notebook đo OOV trên tập giữ lại sau khi khóa tokenizer. N1 tăng Macro F1 nội bộ 0,0746, còn bỏ stop words và chuẩn hóa hình thái không vượt các ngưỡng đặt ra. Trên `valid.csv`, E1 tăng F1 lần lượt 0,0057 ở HQ, 0,0918 ở LQ_CLOSE và 0,1165 ở LQ_EDIT so với E0. MiniLM có silhouette cụm K-Means cao hơn trên mẫu khảo sát, nhưng Macro F1 trên tập giữ lại thấp hơn E1. Hai chỉ số đo các thuộc tính khác nhau và cần được đọc riêng.

Hai nhánh cùng cho thấy quyết định preprocessing phụ thuộc mục đích và cách đo: chuỗi thời gian cần bảo toàn thứ tự thời gian, còn văn bản kỹ thuật cần cân bằng giữa chuẩn hóa nhiễu và giữ cú pháp. Điểm số chỉ so sánh được trong cùng bài toán, split và thước đo. MAE/RMSE của chuỗi thời gian, F1 phân loại, OOV và silhouette không cùng thang đo. Trên dataset khác, cần kiểm tra lại giả định thiếu dữ liệu, cấu trúc nhãn, dạng token và giao thức đánh giá trước khi dùng lại lựa chọn ở đây.

## Giới hạn của nghiên cứu

### Chuỗi thời gian

Ba CSV Ukraine được dựng từ JSON tại commit đã ghim và khớp checksum trong manifest, nhưng chưa xác định được phiên bản Kaggle gốc của hai bảng chính. Kết quả áp dụng cho snapshot đã phân tích.

Thí nghiệm chuỗi thời gian dùng một snapshot đã hiệu chỉnh, một split 80/20 theo thời gian và một mask MCAR nhân tạo. Không có nhãn dị thường để kiểm tra chất lượng các cờ. Granger được chọn lag trên dữ liệu và phần dư VAR còn tự tương quan. ADF/PP đặt nghiệm đơn vị làm giả thuyết gốc, còn KPSS đặt tính dừng làm giả thuyết gốc; p-value cũng phụ thuộc cách chọn lag/bandwidth và có thể bị ảnh hưởng khi chuỗi đổi chế độ. Backtest một bước giả định báo cáo của ngày trước đã có; lịch sử phiên bản xuất bản chưa đủ để xác nhận thời điểm dữ liệu thực sự khả dụng. Persistence có MAE/RMSE thấp nhất trong 326 ngày test đã dùng để so sánh; đây là kết luận trên snapshot này, không phải lựa chọn đã được kiểm chứng bằng một tập giữ lại thứ hai. Kết quả dự báo suy giảm ở cuối test khi mức thay đổi vượt vùng quan sát trong train.

### Văn bản

Nhãn Stack Overflow tuân theo quy tắc của nhà phát hành và có thể chứa tín hiệu định dạng hoặc quy trình chọn mẫu. Chưa rà trùng lặp gần đúng và quan hệ giữa các bài của cùng tác giả. MiniLM có thể đã gặp nội dung Stack Exchange trong dữ liệu tiền huấn luyện; mức trùng với 60.000 dòng hiện tại chưa được đo. Tokenizer được chọn trên một split nội bộ của train, còn tập giữ lại đã xuất hiện trong giao thức cũ; vì vậy điểm trên tập này chưa phải đánh giá độc lập. WordNet chỉ thử POS danh từ. OOV có mẫu số khác nhau giữa từ, câu, ký tự và subword. Silhouette phụ thuộc khoảng cách và mẫu được chọn; t-SNE làm biến dạng khoảng cách khi chiếu xuống hai chiều.

Thí nghiệm Text dùng một split nội bộ và một mô hình phân loại tuyến tính. MiniLM chạy CPU với batch 64 và hai luồng, giới hạn đầu vào 256 token; 29,34% văn bản train bị cắt trong cấu hình này. Chunking chỉ được ước tính về số cửa sổ, chưa đo chi phí chạy hoặc đánh giá hiệu quả. Kết quả chưa xác nhận khả năng tổng quát hóa sang nguồn câu hỏi khác hoặc nhãn khác.

Cùng một split nội bộ được dùng để chọn chuẩn hóa, stop words, hình thái và dải n-gram. E1 giữ stop words và không biến đổi hình thái, nên chênh lệch E1 so với E0 trong giao thức này gắn với thay đổi chuẩn hóa. So sánh E2 với E0 thay đổi cả cách tách token và biểu diễn. Các kết quả này chưa cô lập được tác động của từng thành phần hoặc khả năng suy rộng theo thời gian.

Lượt rà ký hiệu @ và # sử dụng nhãn ngữ cảnh do một tác nhân AI thực hiện, chưa có kiểm tra đồng thuận độc lập. Khoảng Wilson mô tả bất định lấy mẫu, không bao gồm nguy cơ phân loại ngữ cảnh sai. Mẫu chưa có ca dương xác nhận để ước lượng recall; các kết luận còn phụ thuộc phần văn bản parser giữ lại và định nghĩa ký hiệu được dùng.

Hướng dẫn cài môi trường, khôi phục snapshot, chạy notebook và quản lý cache được trình bày riêng trong [Tái lập hai notebook](reproducibility.md).

## Hướng nghiên cứu tiếp theo

### Chuỗi thời gian

Cần dữ liệu có lịch sử phiên bản công bố để đánh giá dự báo theo đúng thông tin đã có tại từng thời điểm. Thử nhiều giai đoạn kiểm tra có dịch mức sẽ giúp xác định khi nào persistence hoặc mô hình có đặc trưng lịch sử phù hợp hơn. Một mẫu dị thường được gán nhãn và đối chiếu nguồn cũng cho phép đo độ chính xác của các phương pháp gắn cờ.

### Văn bản

Đánh giá trên một tập Text mới, chưa từng dùng để xem OOV hoặc chọn cấu hình, sẽ giúp kiểm tra khả năng tổng quát hóa. Các thử nghiệm bổ sung có thể được thiết kế trên train trước khi khóa cấu hình:

- So sánh giữ và bỏ code được parser nhận diện trên cùng split nội bộ; đo Macro F1 và F1 từng lớp để kiểm tra ảnh hưởng của định dạng và code.
- So sánh thay số đứng riêng bằng placeholder với giữ nguyên phiên bản và mã lỗi; kiểm tra cả điểm phân loại lẫn những token bị gộp hoặc mất sau chuẩn hóa.
- So sánh cắt đầu vào ở 256 WordPiece với chia đoạn không chồng lấp rồi gộp embedding theo câu hỏi. Cần đo Macro F1, tổng số cửa sổ và thời gian mã hóa khi cache trống; bảng ước lượng số chunk hiện tại chưa kiểm định hiệu quả của cách này.

Các thử nghiệm trên là đề xuất tiếp theo, chưa được thực hiện và không thay đổi pipeline đã báo cáo.

## Kết luận

Mục tiêu so sánh các quyết định tiền xử lý được đáp ứng trong phạm vi snapshot và giao thức đã thử. Nội suy tuyến tính có MAE thấp nhất trên mask MCAR; sai phân bậc hai là biến đổi duy nhất đạt đồng thuận ADF/KPSS/PP; cờ dị thường và Granger chỉ phù hợp để rà soát. Với Stack Overflow, E1 — N1, Word, S0, M0 và TF-IDF 1–2 gram — có Macro F1 trên tập giữ lại là 0,7606 và là pipeline phân loại được chọn. Các câu hỏi nghiên cứu đã có câu trả lời theo bằng chứng hiện tại; khả năng tổng quát hóa vẫn cần một tập đánh giá chưa từng xem.

## Tài liệu tham khảo

- Box, G. E. P., & Cox, D. R. (1964). *An Analysis of Transformations*. Journal of the Royal Statistical Society: Series B, 26(2), 211–243. [doi:10.1111/j.2517-6161.1964.tb00553.x](https://doi.org/10.1111/j.2517-6161.1964.tb00553.x).
- Cleveland, R. B., Cleveland, W. S., McRae, J. E., & Terpenning, I. (1990). *STL: A Seasonal-Trend Decomposition Procedure Based on Loess*. Journal of Official Statistics, 6(1), 3–73. [Bản lưu Statistics Sweden](https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/stl-a-seasonal-trend-decomposition-procedure-based-on-loess.pdf).
- Dickey, D. A., & Fuller, W. A. (1979). *Distribution of the Estimators for Autoregressive Time Series with a Unit Root*. Journal of the American Statistical Association, 74(366a), 427–431. [doi:10.1080/01621459.1979.10482531](https://doi.org/10.1080/01621459.1979.10482531).
- Granger, C. W. J. (1969). *Investigating Causal Relations by Econometric Models and Cross-spectral Methods*. Econometrica, 37(3), 424–438. [doi:10.2307/1912791](https://doi.org/10.2307/1912791).
- Kwiatkowski, D., Phillips, P. C. B., Schmidt, P., & Shin, Y. (1992). *Testing the Null Hypothesis of Stationarity Against the Alternative of a Unit Root: How Sure Are We That Economic Time Series Have a Unit Root?* Journal of Econometrics, 54(1–3), 159–178. [doi:10.1016/0304-4076(92)90104-Y](https://doi.org/10.1016/0304-4076(92)90104-Y).
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). *Efficient Estimation of Word Representations in Vector Space*. [arXiv:1301.3781](https://arxiv.org/abs/1301.3781).
- Phillips, P. C. B., & Perron, P. (1988). *Testing for a Unit Root in Time Series Regression*. Biometrika, 75(2), 335–346. [doi:10.1093/biomet/75.2.335](https://doi.org/10.1093/biomet/75.2.335).
- Reimers, N., & Gurevych, I. (2019). *Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks*. In Proceedings of EMNLP-IJCNLP 2019. [ACL Anthology](https://aclanthology.org/D19-1410/).
- Bộ Quốc phòng Ukraine. (2026, 3 tháng 3). *Бойові втрати ворога на 3 березня 2026 року*. [Bản tin](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku).
- Bộ Quốc phòng Ukraine. (2026, 4 tháng 3). *Бойові втрати ворога на 4 березня 2026 року*. [Bản tin](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku).
- Bộ Quốc phòng Ukraine. (2026, 5 tháng 3). *Бойові втрати ворога на 5 березня 2026 року*. [Bản tin](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku).
- piterfm. (2022–2026). *2022 Russia Ukraine War*. Kaggle dataset. The analyzed CSV snapshot was reconstructed from Petro Ivaniuk's repository at commit `cc985b81dd7abf2e2a38b3740e5495019ffa6270` (17 October 2026). [Kaggle dataset](https://www.kaggle.com/datasets/piterfm/2022-ukraine-russian-war); [pinned GitHub commit](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/commit/cc985b81dd7abf2e2a38b3740e5495019ffa6270).
- imoore. (2020). *60k Stack Overflow Questions with Quality Rating*. Kaggle dataset, version 13 (updated 12 October 2020). [Dataset and version history](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate/versions/13).
- [all-MiniLM-L6-v2, revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41).
