# Báo cáo tổng hợp

Đồ án dùng **Decision-Driven Data Preprocessing**: đặt câu hỏi từ vấn đề dữ liệu,
khóa tiêu chí so sánh, chạy đối chứng trên cùng mẫu, rồi chọn phương án trong
phạm vi bằng chứng. Các kiểm tra bổ sung ngày 05/12/2026 giữ lại giới hạn của
snapshot và lịch sử đã xem dữ liệu; chúng chưa thay thế một tập đánh giá mới.

Dữ liệu Ukraine có 1.631 ngày lũy kế trong phạm vi phân tích và 1.630 thay đổi
ngày. Stack Overflow có 45.000 câu train và 15.000 câu valid, ba nhãn HQ,
LQ_CLOSE, LQ_EDIT. Dữ liệu được khôi phục theo [manifest snapshot](reproducibility.md#snapshot-du-lieu),
Ukraine tại commit cố định và Stack Overflow phiên bản 13. Mã và output nằm ở
[Temporal](time_series/temporal.ipynb) và [Text](text/text_preprocessing.ipynb).

## Giao thức và ranh giới đánh giá

Temporal chọn hai ứng viên và target chỉ từ 60% ngày đầu, dùng danh sách 12
thiết bị khóa theo schema. EDA toàn kỳ phục vụ mô tả. Các backtest mở rộng dùng
thông tin lịch sử trước ngày đích; snapshot vẫn chứa hiệu chỉnh hồi cứu và quy
tắc chọn được sửa sau khi đã biết dữ liệu, nên đây chưa phải đăng ký trước.

Text dùng một hàm chọn cấu hình TF-IDF cho giao thức chính và từng outer fold. Trong
phần train được phép, inner_fit/inner_eval có tỷ lệ 80/20; CV hình thái 5 fold
chỉ nằm trong inner_fit. Outer CV 3 fold chấm mỗi Id train đúng một lần ngoài
phần lựa chọn. EDA dùng valid để kiểm tra chất lượng, phân bố lớp và trùng lặp;
mọi quyết định cấu hình dùng train. Sau khóa mới chấm mô hình và OOV trên valid.
Valid từng được khảo sát ở giao thức cũ, nên điểm của nó không được gọi là kết
quả trên test độc lập. Nested CV chỉ kiểm tra nhánh TF-IDF, không lặp bước
chọn giữa E0/E1/E2; nó cũng có giới hạn EDA và thiết kế đã xem corpus.

## Chuỗi thời gian: kết quả mới trên APC

### Chọn chuỗi nghiên cứu

Câu hỏi là chuỗi nào đủ dữ liệu, hoạt động thường xuyên và còn phụ thuộc lag 7
sau xử lý mức nền. Sàng lọc chỉ dùng 978 ngày đầu, từ 02/05/2022 đến 03/01/2025.
Hai biến đứng đầu activity là xe/xe bồn (99,284%) và APC (99,182%). Sau trừ
trung bình của 30 ngày trước, ACF(7) tương ứng là 0,0050 và 0,1500. Theo quy tắc
đã khóa, chọn **APC**, thay cho biến xe của phiên bản trước.

Kiểm tra thay toàn bộ 40% cuối bằng NaN, hằng số hoặc cực trị vẫn giữ nguyên
schema, hai ứng viên và target. Điều này kiểm tra luồng lựa chọn mới, không xóa
lịch sử đã xem toàn kỳ. Các số forecast/Granger của xe và pháo binh ở phiên bản
trước không được gán cho target hoặc cặp mới.

### Hiệu chỉnh dữ liệu nguồn

| Ngày báo cáo | `field artillery` trong CSV | Bản tin Bộ Quốc phòng Ukraine | Nguồn |
|---|---:|---:|---|
| 03/03/2026 | 37.842 | 37.842 | [Bản tin ngày 3/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku) |
| 04/03/2026 | 37.832 | 37.874 | [Bản tin ngày 4/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku) |
| 05/03/2026 | 37.915 | 37.915 | [Bản tin ngày 5/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku) |

Giá trị `field artillery` ngày 04/03/2026 được đặt thành 37.874 theo bản tin, làm sai phân ngày đó đổi từ −10 thành +32 và sai phân hôm sau từ +83 thành +41. Hai khoản hiệu chỉnh khác chưa khớp bản tin vẫn giữ theo CSV. Đây là hiệu chỉnh hồi cứu theo nguồn được dẫn ở bảng; nó không tạo nhãn dị thường.


### Nội suy: quyết định phụ thuộc kiểu thiếu

Năm phương pháp dùng cùng mặt nạ trong mỗi lượt và cùng tập ngày điền được để
xếp hạng. Mỗi mask MCAR che 82 ngày; bảng ghi riêng số ngày điền được từng
phương pháp và số ngày chung, tránh so điểm trên mẫu khác nhau.

Lượt chạy sau sửa có đủ 82/82 ngày chung cho cả năm phương pháp ở đoạn liên
tục. Kiểm định Ljung–Box theo ngày chỉ chạy khi tập ngày chung khớp toàn bộ
đoạn che; mất điểm đầu hoặc cuối cũng phải bỏ phép kiểm định.

| Thiết kế | Seed | Thấp nhất theo MAE | MAE | RMSE |
|---|---|---|---|---|
| MCAR | 42 | Linear | 8,157 | 13,722 |
| MCAR | 43 | Linear | 8,530 | 11,583 |
| MCAR | 44 | Linear | 6,256 | 9,530 |
| Contiguous | đoạn cố định | Forward fill | 7,232 | 8,927 |

Tuyến tính đứng đầu cả ba mask MCAR. Với đoạn liên tục 82 ngày được đặt trước,
forward fill đứng đầu; do đó chọn tuyến tính cho thiếu MCAR đã thử, không mở
rộng thành tốt nhất cho mọi loại khoảng trống. Sai số của đoạn liên tục từ
14/06 đến 03/09/2024 cách nhau đúng một ngày; Ljung–Box lag 10 của forward fill
cho p=0,5312, chưa phát hiện tự tương quan theo phép thử này. Ljung–Box trên
MCAR chỉ có lag theo vị trí điểm che, không phải lag ngày lịch. Các phương pháp
nhìn hai phía dùng phục hồi hồi cứu, không đưa trực tiếp vào đặc trưng dự báo.

### Tính dừng và phân rã

Sai phân ngày APC có ADF p=0,0191 và PP dưới miền xấp xỉ nhưng KPSS p≤0,01.
Sai phân bậc hai là biến đổi duy nhất đạt đồng thuận: ADF p≈1,02×10⁻²⁶,
PP dưới miền xấp xỉ, KPSS p≥0,10. ACF(1)=−0,4391 cảnh báo nguy cơ sai phân quá
mức; độ lệch chuẩn hai cửa sổ 90 ngày là 10,061 và 5,834 nên chưa thể kết luận
phương sai không đổi. Sai phân bậc hai phục vụ nhánh kiểm định, còn target dự
báo vẫn là mức thay đổi thiết bị/ngày. Box–Cox λ=0,75989 chưa tạo đồng thuận.

Period=7 là giả định lịch tuần. Sau trừ nền, ACF(7)=0,1110; công suất gần chu kỳ
14 ngày cao hơn 7 ngày (252,09 so với 63,37), chưa xác nhận mùa vụ tuần mạnh.
So phân rã trên cùng ngày và thang gốc bằng tỷ lệ phương sai sai lệch tái tạo:

| Phân rã | Ngày chung | Var(sai lệch)/Var(y) |
|---|---|---|
| Nhân | 1624 | 43,384% |
| Cộng | 1624 | 43,508% |
| STL | 1624 | 45,343% |

Dạng nhân thấp nhất, song chỉ cách dạng cộng 0,124 điểm phần trăm; chưa có bằng
chứng chênh lệch đó ổn định. Tỷ lệ này không phải phần trăm phương sai được giải
thích hay hiệu năng ngoài mẫu. STL giữ vai trò mô tả thành phần cục bộ. Chuỗi
bỏ xu hướng có ACF(7)=0,0578, còn phần dư là −0,0453; ba chuỗi bỏ xu hướng,
bỏ mùa vụ và phần dư được tách riêng trong notebook.

### Dị thường: ngân sách rà soát và độ nhạy

Cấu hình gốc Z-score gắn 26/1.630 ngày, IF gắn 33/1.624 ngày và STL–MAD gắn
251/1.630 ngày (15,399%). Z-score đổi ngưỡng 2,5→3,5 làm số cờ từ 43 xuống 13;
MAD đổi 3→4,5 làm số cờ từ 267 xuống 202. IF contamination=0,02 cho 33 cờ ở cả ba
seed; số lượng bằng nhau chưa chứng minh cùng ngày được chọn. Bảng Jaccard
trong cùng detector kiểm tra điều đó riêng với bảng đồng thuận giữa detector.

Jaccard MAD/IF ở cấu hình gốc là 0,0441 trên 1.624 ngày chung. Không có nhãn chuẩn
để gọi các cờ là đúng/sai; giữ cờ để rà soát, không tự xóa hoặc sửa. Hai tập cờ
rỗng có Jaccard không xác định, không được xem như phát hiện tốt.

### Dự báo: thêm đặc trưng có giảm sai số không?

Trong mỗi cửa sổ, PACF chọn 9 lag từ train; ma trận đầy đủ có 33 cột gồm 9 lag,
15 rolling, 6 lịch và 3 STL. Rolling dịch một ngày, STL chỉ fit 90 ngày trước đích.
Mọi mô hình trong cùng cửa sổ được chấm cùng ngày test. Kết quả 80/20 được tính
một lần và dùng lại cho bảng chính, ablation và diễn biến MAE tháng của E2.

| Cửa sổ | Mô hình | MAE | RMSE |
|---|---|---|---|
| 60/10 | E0 – ngày gần nhất | 9,914 | 14,958 |
| 60/10 | E1 – RF lag | 8,596 | 12,462 |
| 60/10 | E2 – RF đầy đủ | 9,498 | 12,994 |
| 70/10 | E0 – ngày gần nhất | 4,761 | 8,117 |
| 70/10 | E1 – RF lag | 5,757 | 7,011 |
| 70/10 | E2 – RF đầy đủ | 7,647 | 8,614 |
| 80/20 | E0 – ngày gần nhất | 4,110 | 5,705 |
| 80/20 | E1 – RF lag | 3,619 | 4,651 |
| 80/20 | E2 – RF đầy đủ | 3,273 | 4,587 |

RF đầy đủ giảm MAE khoảng 9,58% so với RF lag ở 80/20, nhưng kết luận không giữ
trên hai cửa sổ sớm. Trong toàn bộ ablation, MAE thấp nhất lần lượt là RF
lag+lịch (8,571) ở 60/10, persistence (4,761) ở 70/10 và RF lag+rolling (3,235)
ở 80/20. Riêng 80/20, RF đầy đủ bỏ STL có RMSE=4,557, thấp hơn RF lag+rolling
(RMSE=4,577). Thước đo và giai đoạn có thể đưa ra lựa chọn khác nhau. Giữ
persistence làm đối chứng bắt buộc; chưa chọn mô hình duy nhất để dùng ở mọi kỳ.
Các phép thử cô lập nhóm đặc trưng, chưa đo riêng từng cột hoặc tương tác tất cả
nhóm trên nhiều snapshot độc lập.

### Granger: đủ 32 hướng và gate chẩn đoán

Cặp mới là xe/xe bồn và APC. Lưới khóa gồm mức ngày/sai phân ngày × trend c/ct ×
lag 6/14/21/28. Mọi likelihood dùng cùng ngày hiệu dụng; chỉ so BIC trong cùng
biến đổi/trend. BH tính một lần trên đủ 32 hướng; một fit lỗi vẫn giữ dòng với
p dùng cho BH=1. Khi trend=ct, kiểm định dừng cũng dùng thành phần xu hướng.

Cả hai hướng có **0/16** đặc tả qua đủ chẩn đoán và **0/16** qua cả chẩn đoán/BH;
ở từng biến đổi đều là 0/8. Nhánh sai phân đạt dừng và ổn định nhưng p adjusted
whiteness cao nhất vẫn chỉ khoảng 0,000128, dưới 0,05. Vì vậy kết luận **chưa đủ
bằng chứng** về quan hệ dự báo Granger trong lưới này. Đồ thị không có cạnh;
bảng 32 dòng là kết quả chính. Counts theo đặc tả không phải số lần xác nhận
độc lập, và không có cạnh chưa chứng minh không tồn tại mọi quan hệ.

## Văn bản: chọn cấu hình và kiểm tra ngoài fold

### EDA định hướng phép thử

EDA kiểm tra chất lượng dữ liệu, độ dài, từ vựng và khác biệt theo nhãn, rồi dùng
Mann–Whitney U với hiệu chỉnh Holm cho các so sánh độ dài. Khác biệt có ý nghĩa
thống kê cần đọc cùng kích thước hiệu ứng; p nhỏ với nhiều mẫu chưa bảo đảm
chênh lệch đủ lớn để có ích cho phân loại. TTR phụ thuộc độ dài tài liệu; Zipf,
top từ và word cloud mô tả từ vựng, không quyết định pipeline bằng nhãn valid.

Body có wrapper HTML ở 100% HQ và LQ_CLOSE nhưng chỉ khoảng 0,24% LQ_EDIT.
Đây là dấu hiệu định dạng nguồn gắn với nhãn. Parser chỉ nhận vùng code khi có
wrapper và thẻ phù hợp; Body thô dễ lẫn cú pháp @/# với mention/hashtag. Lượt rà
410 dấu trong 105 tài liệu chưa xác nhận trường hợp sử dụng xã hội hoặc hashtag
chủ đề; không có ca dương nên chưa ước lượng được recall. Lượt rà do một tác nhân
AI thực hiện, chưa có đo đồng thuận độc lập.

### Chuẩn hóa có điều kiện bảo toàn kỹ thuật

Ba nhánh dùng cùng Word tokenizer mới. Trong phép so TF-IDF unigram trên split
nội bộ, N0, N1 legacy và N1 bảo toàn đạt Macro F1 0,6712; 0,7451; 0,7455.
N1 bảo toàn vượt N0 ít nhất 0,005 và đạt các ví dụ kỹ thuật bắt buộc nên được
chọn. Chênh lệch với legacy chỉ khoảng 0,0004; chưa chứng minh bảo toàn token
tự nó làm tăng hiệu năng ổn định. Hàng legacy dùng tokenizer mới, nên không
đồng nhất với điểm pipeline lịch sử.

Trong nhóm Body thô, N1 bảo toàn giữ marker ở cả 450 câu có `@Override` và 7 câu
có `#import`; legacy làm mất toàn bộ marker này. Retention theo occurrence regex
và token nguyên vẹn đạt 93,73% cho C++, 99,06% cho C#, 99,30% cho nhóm .NET/ASP.NET,
95,69% cho tên hàm không đối số và 64,47% cho mã lỗi/exception. Hàng `.NET` trong
output gộp .NET và ASP.NET, không đo riêng `.net` đứng độc lập. Các tỷ lệ phụ
thuộc mẫu regex và parser; nhiều dạng mã lỗi vẫn chưa giữ được nguyên token.

### Tokenization và đối chứng Punkt

Word phục vụ TF-IDF, stop words, hình thái và Word2Vec. MiniLM dùng tokenizer
tích hợp của checkpoint. Sentence coi câu nguyên dạng là một mục từ; Character
và BPE dùng đơn vị nhỏ hơn, nên OOV của bốn cách không có cùng mẫu số ngữ nghĩa.

Đối chứng Punkt dùng hai đầu vào giống nhau đến trước thao tác xử lý dấu `.?!`.
Trên 9.000 tài liệu inner_eval, giữ dấu sinh 43.608 lượt câu, bỏ dấu sinh 11.871.
Có 8.100/9.000 tài liệu (90%) đổi số câu. Tỷ lệ này dùng số tài liệu làm mẫu số.
OOV cấp câu dùng số lượt câu riêng của mỗi nhánh: 40.667/43.608 (93,26%) khi giữ
dấu và 11.722/11.871 (98,74%) khi bỏ dấu. Câu OOV lặp lại được đếm từng lượt.
Kết quả cho thấy phân đoạn nhạy với dấu câu; chưa có nhãn ranh giới để đánh giá
độ chính xác phân đoạn.

### Stop words, hình thái và n-gram

Naive Bayes nội bộ đạt Macro F1 0,6947 với S0 và 0,7000 với S1. Mức tăng khoảng
0,0052 đạt ngưỡng 0,005 nên chọn S1; không cần đạt thêm mức giảm vocabulary 5%.
Vocabulary inner_fit chỉ giảm khoảng 0,0571%. Lợi ích không đồng đều: F1 LQ_EDIT
tăng 0,6709→0,6930, còn LQ_CLOSE giảm 0,6513→0,6442. MI đơn biến toàn train chỉ
dùng mô tả và không thay bằng chứng chọn chính sách trong từng fold.

CV hình thái chỉ nằm trong inner_fit, với TF-IDF học lại từng training fold.
Macro F1 trung bình ± độ lệch chuẩn của M0, Porter, Snowball và WordNet lần lượt
là 0,7467 ± 0,0059; 0,7459 ± 0,0028; 0,7457 ± 0,0041; 0,7444 ± 0,0044. Không
phép biến đổi nào tăng ít nhất 0,005 nên giữ M0. WordNet chỉ dùng POS danh từ;
collision đo mức gộp dạng từ, chưa bảo đảm giữ nghĩa kỹ thuật.

Sau các lựa chọn trên, TF-IDF 1–1, 1–2 và 1–3 đạt Macro F1 nội bộ 0,7391;
0,7503; 0,7488. Theo quy tắc ưu tiên miền ngắn trong biên 0,005 của điểm cao
nhất, chọn 1–2. Cấu hình chính là N1 bảo toàn/S1/M0/Word/TF-IDF 1–2, với
Linear SVM C=1. Điểm nội bộ này dùng chọn cấu hình, không phải điểm khái quát.

### Biểu diễn từ vựng và MiniLM

BoW, ba miền TF-IDF và Word2Vec được khảo sát bằng cosine, silhouette theo nhãn
và t-SNE. Word2Vec skip-gram dùng 100 chiều, cửa sổ 5, min_count=3, 5 epoch và
một worker. Ma trận tài liệu lấy trung bình vector từ; các hàng không có vector
được kiểm tra trước khi chọn mẫu chung.

Với mỗi seed mẫu 42/43/44, lấy giao hàng khác 0 ở mọi biểu diễn trước, rồi lấy
đúng 600 câu phân tầng và lưu Id. K-Means và lấy cặp cosine giữ seed 42; mọi
biểu diễn trong một lượt dùng chung Id/cặp. Các mẫu có thể giao nhau, nên mức
dao động mô tả độ nhạy theo mẫu dưới cấu hình thuật toán cố định. Chỉ vẽ t-SNE
cho mẫu seed 42; tọa độ t-SNE không dùng chọn mô hình.

Trên cùng đầu vào N0, silhouette theo nhãn của MiniLM qua ba mẫu nằm trong
0,00898–0,00958, cao hơn TF-IDF N0 (0,00030–0,00064). Silhouette cụm K-Means
tương ứng là 0,02553–0,02891 và 0,00063–0,00105. Cả hai loại silhouette trả lời
câu hỏi khác nhau và không thay Macro F1. Word2Vec trên N1/S1 có silhouette
nhãn 0,01562–0,01642; khác đầu vào nên chưa tách riêng tác động embedding.

MiniLM dùng revision đã ghim, CPU, batch 64, vector 384 chiều chuẩn L2. Model
giữ tối đa 256 WordPiece, kể cả token đánh dấu; phần vượt giới hạn ở cuối bị
cắt. Title ghép trước Body. Trong train, 29,34% câu hỏi vượt giới hạn này; chưa
có đối chứng dài hơn để quy chênh lệch F1 riêng cho việc cắt. Trong đối chứng
cùng N0, E2 không vượt E0 về Macro F1 nội bộ dù silhouette cao hơn.

### Nested CV: đánh giá quy trình chọn cấu hình TF-IDF

Mỗi outer fold chọn cấu hình chỉ trên 30.000 câu outer_train, gồm 24.000
inner_fit và 6.000 inner_eval; CV hình thái 5 fold chỉ dùng inner_fit. Sau khóa,
fit lại trên outer_train rồi chấm 15.000 câu outer_eval. Kiểm tra chỉ số xác nhận
outer_eval không tham gia chọn cấu hình, CV hình thái hoặc fit từ vựng của fold.

| Outer fold | Stop words | N-gram | Macro F1 ngoài fold |
|---|---|---|---|
| 1 | S0 | 1–3 | 0,7500 |
| 2 | S0 | 1–2 | 0,7479 |
| 3 | S0 | 1–2 | 0,7598 |

Cả ba fold chọn N1 bảo toàn và M0. Có 45.000 dự đoán OOF với Id/vị trí dòng duy
nhất; đối chiếu nhãn thật với train khớp từng dòng. Macro F1 gộp là 0,752577;
trung bình theo fold là 0,752565, độ lệch chuẩn mẫu 0,006359. Đây là đánh giá
quy trình chọn chuẩn hóa, stop words, hình thái và n-gram của nhánh TF-IDF;
bước chọn giữa E0/E1/E2 không được lặp trong outer fold. Điểm này cũng không
đánh giá riêng cấu hình S1 cuối: cả ba outer fold chọn S0,
trong khi giao thức chính chọn S1. Lựa chọn stop words còn nhạy với tập train và
cách chia. OOF không xóa lịch sử thiết kế đã xem corpus.

### Ablation: giải thích thay đổi, không chọn lại cấu hình

Mọi hàng ablation được tạo mới mỗi lần vào cell, kể cả sau một lần chạy bị
ngắt. Lượt chạy lại toàn bộ xác nhận Macro F1 0,9163 của hàng bỏ HTML; kết quả
khớp lượt trước, không có căn cứ từ lỗi tái sử dụng để bác bỏ số đo đó.

Các hàng giữ cố định S1/M0, Word tokenizer mới, TF-IDF 1–2, split và Linear SVM;
mỗi hàng fit lại trên inner_fit. Mốc luôn là N1 bảo toàn đầy đủ; mỗi biến thể
bỏ đúng một thao tác. N0 và legacy là hai đối chứng riêng. N0 ở đây dùng S1,
khác E0 dùng S0.

| Đối chứng / bước bị bỏ | Macro F1 nội bộ | Δ so N1 đầy đủ |
|---|---|---|
| N1 bảo toàn đầy đủ | 0,7503 | 0,00000 |
| N0 đối chứng (S1) | 0,6749 | -0,07539 |
| N1 legacy + tokenizer mới | 0,7503 | 0,00001 |
| Bỏ lowercase | 0,7461 | -0,00412 |
| Bỏ HTML | 0,9163 | 0,16601 |
| Bỏ xử lý URL | 0,7571 | 0,00680 |
| Bỏ xử lý mention | 0,7504 | 0,00012 |
| Bỏ xử lý hashtag | 0,7502 | -0,00011 |
| Bỏ xử lý ký tự đặc biệt | 0,7184 | -0,03188 |
| Bỏ xử lý số | 0,7404 | -0,00990 |
| Bỏ gộp khoảng trắng | 0,7498 | -0,00048 |
| Bỏ bảo vệ token kỹ thuật | 0,7593 | 0,00907 |

Bỏ HTML tăng Macro F1 nội bộ lên 0,9163, riêng F1 LQ_EDIT đạt 0,9930. Kết quả
phù hợp với quan hệ wrapper/nhãn quan sát ở EDA và cho thấy nguy cơ dùng định
dạng nguồn làm dấu hiệu nhãn. Bỏ HTML còn đổi phân đoạn và cờ bảo vệ vùng code,
nên chưa thể quy mức tăng riêng cho việc giữ thẻ. Nhãn không được đưa trực tiếp
vào đặc trưng; điểm này chưa chứng minh mô hình học chất lượng nội dung.

Bỏ bảo vệ token kỹ thuật tăng Macro F1 khoảng 0,0091, nhưng vi phạm ví dụ kỹ
thuật bắt buộc nên không đủ điều kiện chọn theo quy tắc đã khóa. Bỏ URL tăng
0,0068; bỏ xử lý ký tự đặc biệt giảm 0,0319. Những chênh lệch có điều kiện trên
các bước còn lại và một split, chưa phải tác động độc lập hoặc điểm trên valid.
Ablation dùng giải thích; không đưa các hàng điểm cao trở lại chọn cấu hình.
Vì vậy E1 được chọn trong ba pipeline chính, không có tuyên bố nó tối ưu trong
mọi biến thể đã khảo sát.

### Đánh giá cuối trên valid.csv

Các mô hình dùng Title + Body, không dùng Tags hay CreationDate làm đặc trưng.
Sau khóa cấu hình trên train, fit lại trên 45.000 câu rồi chấm 15.000 câu valid.

| Pipeline | Đầu vào và biểu diễn | Macro F1 nội bộ | Macro F1 valid | Accuracy valid |
|---|---|---|---|---|
| E0 | N0 / S0 / M0 / Word / TF-IDF 1–2 | 0,6864 | 0,6897 | 0,6925 |
| E1 | N1 bảo toàn / S1 / M0 / Word / TF-IDF 1–2 | 0,7503 | 0,7525 | 0,7539 |
| E2 | N0 / tokenizer MiniLM / embedding 384 chiều | 0,6650 | 0,6819 | 0,6861 |

E1 đạt Macro F1 cao nhất trong ba pipeline chính đã khóa. So E0, mức tăng là
0,06284; F1 LQ_EDIT tăng 0,64294→0,75138, LQ_CLOSE tăng 0,60116→0,68132, còn
HQ gần như giữ nguyên (0,82487→0,82477). E0/E1 khác cả chuẩn hóa N0/N1 và stop
words S0/S1, nên chưa quy toàn bộ chênh lệch cho riêng chuẩn hóa. So E1/E2 còn
đổi tokenizer và biểu diễn. Điểm nội bộ E1 0,7503 dùng lựa chọn, OOF 0,7526 chấm
quy trình chọn cấu hình TF-IDF (không gồm chọn E0/E1/E2), còn valid 0,7525 là
điểm trên tập giữ lại đã từng được khảo sát.
Không dùng bảng valid để chọn lại cấu hình. Điểm 0,7606 của phiên bản trước
thuộc giao thức cũ, không phải kết quả hiện tại.

### OOV và chi phí sau khóa cấu hình

Từ vựng tokenizer được fit trên đủ train sau N1, trước stop words/hình thái.
Do đó đây không phải vocabulary TF-IDF min_df=2 của classifier E1.

| Tokenizer | Vocabulary fit | Token OOV / tổng token valid | OOV (%) |
|---|---|---|---|
| Word | 294.753 | 123.247 / 1.822.635 | 6,76202 |
| Sentence | 58.028 | 19.771 / 20.156 | 98,08990 |
| Character | 1.030 | 411 / 11.951.643 | 0,00344 |
| BPE | 7.999 | 411 / 2.976.759 | 0,01381 |

OOV cấp câu đo sự lặp lại nguyên dạng câu; Character/BPE dùng đơn vị nhỏ hơn.
Không xếp hạng chất lượng từ các phần trăm khác đơn vị đếm. Không có dòng valid
trùng train theo chuỗi token N0 hoặc N1 đã kiểm tra; chưa kiểm tra đầy đủ near
duplicate, nhóm tác giả hoặc chia tập theo thời gian.

| Pipeline | Số chiều | Ma trận train (MiB) | Fit + transform đặc trưng (giây) |
|---|---|---|---|
| E0 | 389.670 | 45,112 | 11,088 |
| E1 | 339.135 | 26,282 | 6,647 |
| E2 | 384 | 65,918 | Không đo: dùng embedding cache |

Bảng dùng [số đo của lượt build execute](../agent_runs/qa/codebook-execute-20261205T151419Z/text-measured-results.json)
hoàn tất lúc 15:50:59 UTC ngày 05/12/2026. Thời gian thay đổi giữa các lượt;
các số 10,098/7,704 giây trong bản MCP trước thuộc một lượt đo khác.

E1 có ma trận thưa nhỏ hơn E0; E2 ít chiều nhưng ma trận dense chiếm nhiều bộ
nhớ hơn. Thời gian trên chỉ là fit/transform đặc trưng trong lượt đo, chưa gồm
toàn bộ CV, classifier hoặc tổng runtime notebook. MiniLM dùng embedding cache,
nên chưa đo thời gian mã hóa từ đầu. Trạng thái cache tải checkpoint khác với
embedding cache; không dùng thời gian đọc cache làm tốc độ encode mới.


## Giới hạn và hướng kiểm tra tiếp

Các thí nghiệm dùng một snapshot đã hiệu chỉnh. Thay target theo prefix và bổ
sung outer CV giảm một số đường rò rỉ trong code nhưng không làm dữ liệu trở
thành chưa từng xem. Cần snapshot có lịch sử công bố để kiểm tra dự báo với
thông tin thực sự có sẵn từng ngày; cần một corpus mới cho Text để kiểm tra
khả năng suy rộng sau lịch sử đã khảo sát valid.

Ba mask MCAR, một đoạn thiếu và ba giai đoạn test chưa đại diện mọi kiểu thiếu
hoặc đổi chế độ. Dị thường thiếu nhãn chuẩn. Granger chưa có đặc tả qua chẩn
đoán và chỉ khảo sát hai biến. Với Text, giữ ký hiệu mơ hồ có thể giữ cả nhiễu;
OOV không đo độ đúng ranh giới câu. Silhouette mô tả hình học, t-SNE chỉ trực
quan hóa. Lượt rà ký hiệu thủ công trước đây vẫn do một tác nhân AI thực hiện,
chưa có đo đồng thuận độc lập. MiniLM có giới hạn độ dài và mức trùng dữ liệu
tiền huấn luyện với corpus này chưa được đo.

Hướng tiếp theo là đánh giá trên dữ liệu mới, đo nhãn dị thường/ràng buộc công
bố, và thiết kế đối chứng bổ sung trên train trước khi dùng tập đánh giá mới.
Chưa tự động xóa dữ liệu hoặc thêm biến theo một p-value đơn lẻ.

## Bằng chứng và tái lập

Hướng dẫn môi trường, snapshot, cache và đối chiếu nguồn nằm tại
[Tái lập hai notebook](reproducibility.md). [Manifest trước chạy](../agent_runs/qa/review-followup-run-20261205/pre-run-manifest.json)
và [đối chiếu sau chạy](../agent_runs/qa/review-followup-run-20261205/after-run-observation.json)
phân biệt hash code/module với hash toàn notebook sau lưu output. Hash khớp chưa tự chứng minh kernel sạch; bằng chứng thực thi ghi riêng.
Các thay đổi hình thức hoặc Markdown sau khi chạy không được coi như lần chạy
thí nghiệm mới.

[Biên nhận sửa sau review Astra medium](../agent_runs/qa/astra-seven-fixes-20261205/targeted-display-receipt.json)
ghi các lần chạy riêng setup/hình/bảng qua MCP. Bảng Text được trình bày lại từ
số đo CLI đã lưu; không huấn luyện lại mô hình. [Manifest sau sửa](../agent_runs/qa/astra-seven-fixes-20261205/presentation-manifest.json)
phân biệt source hiện tại với các biên nhận thực thi lịch sử.

[Bản sửa bổ sung](../agent_runs/qa/review-followup-20261205/review.md) ghi ba lỗi
và kiểm tra hồi quy; [biên bản chạy lại](../agent_runs/qa/review-followup-run-20261205/review.md)
ghi 58/58 cell Temporal và 66/66 cell Text thành công sau restart kernel. Các
manifest và biên nhận của lượt trước vẫn giữ nguyên để đối chiếu lịch sử.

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
