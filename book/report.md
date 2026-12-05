# Báo cáo tổng hợp

Đồ án áp dụng Decision-Driven Data Preprocessing để lựa chọn cách tiền xử lý
cho dữ liệu chuỗi thời gian và văn bản. Mỗi quyết định xuất phát từ một vấn đề
quan sát được trong dữ liệu, có tiêu chí so sánh xác định trước và được đánh
giá bằng các phương án đối chứng trên cùng mẫu.

Trong phạm vi phân tích, dữ liệu Ukraine gồm 1.631 ngày ghi nhận số lũy kế,
từ đó tính được 1.630 giá trị thay đổi theo ngày. Bộ Stack Overflow gồm 45.000
câu hỏi trong tập train và 15.000 câu trong tập valid, với ba nhãn HQ, LQ_CLOSE
và LQ_EDIT. Ukraine dùng dữ liệu tại một commit cố định, còn Stack Overflow
dùng phiên bản 13. Mã thí nghiệm và kết quả đã lưu trong [Temporal](time_series/temporal.ipynb) và
[Text](text/text_preprocessing.ipynb).

## Giao thức và ranh giới đánh giá

Với chuỗi thời gian, danh sách 12 loại thiết bị được cố định theo schema.
Việc chọn hai biến ứng viên và biến đích chỉ sử dụng 60% số ngày đầu; EDA trên
toàn kỳ dùng để mô tả diễn biến. Khi đánh giá dự báo trên các cửa sổ mở rộng,
đặc trưng chỉ lấy thông tin trước ngày cần dự báo. Tuy nhiên, snapshot chứa
các hiệu chỉnh hồi cứu và quy tắc chọn biến đã được sửa sau khi khảo sát dữ
liệu. Vì vậy, thiết kế này chưa đáp ứng điều kiện đăng ký trước khi xem dữ liệu.

Với văn bản, giao thức chính và từng outer fold dùng chung một hàm chọn cấu
hình TF-IDF. Trong phần dữ liệu train được phép sử dụng, hàm chia inner_fit
và inner_eval theo tỷ lệ 80/20. Kiểm định chéo hình thái gồm 5 fold, chỉ thực
hiện trong inner_fit. Outer CV gồm 3 fold, bảo đảm mỗi Id trong train được
chấm đúng một lần khi nằm ngoài phần dữ liệu chọn cấu hình.

EDA đã dùng valid để kiểm tra chất lượng, phân bố lớp và trùng lặp. Các quyết
định cấu hình đều dựa trên train; sau khi cố định cấu hình mới tính điểm mô
hình và OOV trên valid. Do valid từng được khảo sát trong giao thức cũ, điểm
trên tập này không được diễn giải như kết quả trên một tập test độc lập.
Nested CV cũng chịu ảnh hưởng của việc EDA và thiết kế đã xem corpus. Phép thử này chỉ đánh
giá nhánh TF-IDF, chưa lặp lại bước chọn giữa E0/E1/E2 trong từng outer fold.

## Chuỗi thời gian: phân tích và dự báo APC

### Chọn chuỗi nghiên cứu

Việc chọn chuỗi nghiên cứu xét độ đầy đủ của dữ liệu, tỷ lệ ngày có biến động
và mức tự tương quan ở lag 7 sau khi loại mức nền. Đoạn sàng lọc gồm 978 ngày
đầu, từ 02/05/2022 đến 03/01/2025. Xe/xe bồn và APC có tỷ lệ ngày biến động cao
nhất, lần lượt là 99,284% và 99,182%. Sau khi trừ trung bình của 30 ngày trước,
ACF(7) của hai chuỗi lần lượt là 0,0050 và 0,1500. Theo quy tắc đã cố định,
APC được chọn làm biến đích, thay cho chuỗi xe trong phiên bản trước.

Khi thay toàn bộ 40% dữ liệu cuối bằng NaN, hằng số hoặc cực trị, schema, hai
ứng viên và biến đích vẫn giữ nguyên. Kết quả xác nhận bước lựa chọn hiện tại
không phụ thuộc các giá trị ở cuối kỳ. Giới hạn do từng khảo sát toàn kỳ vẫn
còn. Kết quả dự báo và Granger của cặp xe/pháo binh ở phiên bản trước được giữ
riêng, tránh gán cho APC hoặc cặp biến hiện tại.

### Hiệu chỉnh dữ liệu nguồn

| Ngày báo cáo | `field artillery` trong CSV | Bản tin Bộ Quốc phòng Ukraine | Nguồn |
|---|---:|---:|---|
| 03/03/2026 | 37.842 | 37.842 | [Bản tin ngày 3/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku) |
| 04/03/2026 | 37.832 | 37.874 | [Bản tin ngày 4/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku) |
| 05/03/2026 | 37.915 | 37.915 | [Bản tin ngày 5/3](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku) |

Theo bản tin được dẫn trong bảng, giá trị `field artillery` ngày 04/03/2026
được sửa thành 37.874. Sai phân của ngày đó đổi từ −10 thành +32; sai phân ngày
kế tiếp đổi từ +83 thành +41. Hai khoản hiệu chỉnh khác chưa khớp với bản tin
vẫn giữ nguyên theo CSV. Việc sửa này dựa trên nguồn đối chiếu hồi cứu và
không được dùng để tạo nhãn dị thường.

### Nội suy: quyết định phụ thuộc kiểu thiếu

Trong mỗi lượt, năm phương pháp nội suy dùng chung một mặt nạ che dữ liệu và
được xếp hạng trên cùng tập ngày điền được. Mỗi mặt nạ MCAR che 82 ngày.
Notebook ghi riêng số ngày từng phương pháp điền được và số ngày chung để
người đọc kiểm tra mẫu dùng tính sai số.

Ở đoạn thiếu liên tục, cả năm phương pháp đều có đủ 82/82 ngày chung sau khi
chạy lại bản sửa. Kiểm định Ljung-Box theo ngày chỉ thực hiện khi tập ngày
này khớp toàn bộ đoạn che. Nếu thiếu cả một điểm ở đầu hoặc cuối đoạn, phép
kiểm định cũng được bỏ qua.

| Thiết kế | Seed | Thấp nhất theo MAE | MAE | RMSE |
|---|---|---|---|---|
| MCAR | 42 | Linear | 8,157 | 13,722 |
| MCAR | 43 | Linear | 8,530 | 11,583 |
| MCAR | 44 | Linear | 6,256 | 9,530 |
| Contiguous | đoạn cố định | Forward fill | 7,232 | 8,927 |

Nội suy tuyến tính có MAE thấp nhất trên cả ba mặt nạ MCAR, còn forward fill
đứng đầu ở đoạn thiếu liên tục 82 ngày đã xác định trước. Vì vậy, lựa chọn
tuyến tính chỉ áp dụng cho các trường hợp MCAR đã thử; phương án phù hợp có
thể đổi khi hình dạng khoảng thiếu thay đổi.

Trong đoạn liên tục từ 14/06 đến 03/09/2024, hai sai số kế tiếp cách nhau đúng
một ngày. Với forward fill, kiểm định Ljung-Box ở lag 10 cho p=0,5312, chưa
phát hiện tự tương quan theo phép thử này. Trên mẫu MCAR, lag chỉ là khoảng
cách theo vị trí các điểm bị che, nên không thể đọc thành số ngày lịch.
Các phương pháp dùng quan sát ở cả hai phía khoảng thiếu chỉ phục vụ khôi
phục hồi cứu, không được đưa trực tiếp vào bước tạo đặc trưng dự báo.

### Tính dừng và phân rã

Các kiểm định chưa thống nhất về tính dừng của sai phân ngày APC: ADF cho
p=0,0191, p của PP dưới miền xấp xỉ, trong khi KPSS cho p≤0,01. Sai phân bậc
hai là biến đổi duy nhất đạt quy tắc đồng thuận, với ADF p≈1,02×10⁻²⁶, p của
PP dưới miền xấp xỉ và KPSS p≥0,10. Biến đổi Box-Cox với λ=0,75989 chưa đạt
đồng thuận này.

Dù vậy, ACF(1)=−0,4391 của sai phân bậc hai cho thấy nguy cơ sai phân quá mức.
Độ lệch chuẩn ở hai cửa sổ 90 ngày là 10,061 và 5,834, cũng chưa đủ để kết luận
phương sai không đổi. Vì thế, sai phân bậc hai được dùng trong nhánh kiểm định
tính dừng; biến đích dự báo vẫn là mức thay đổi thiết bị/ngày.

Phân rã dùng Period=7 theo giả định nhịp báo cáo hàng tuần. Sau khi trừ mức
nền, ACF(7)=0,1110; công suất gần chu kỳ 14 ngày là 252,09, cao hơn mức 63,37
ở chu kỳ 7 ngày. Những kết quả này chưa xác nhận mùa vụ tuần mạnh. Ba cách
phân rã được so sánh trên cùng tập ngày và cùng thang đo gốc, bằng tỷ lệ
phương sai sai lệch tái tạo so với phương sai chuỗi đầu vào:

| Phân rã | Ngày chung | Var(sai lệch)/Var(y) |
|---|---|---|
| Nhân | 1624 | 43,384% |
| Cộng | 1624 | 43,508% |
| STL | 1624 | 45,343% |

Phân rã dạng nhân có tỷ lệ thấp nhất, chỉ thấp hơn dạng cộng 0,124 điểm phần
trăm. Chưa có bằng chứng cho thấy chênh lệch này ổn định. Tỷ lệ phương sai sai
lệch mô tả mức tái tạo chuỗi, không biểu thị phần trăm phương sai được giải
thích hoặc khả năng dự báo ngoài mẫu.

STL được dùng để mô tả các thành phần cục bộ. Sau khi bỏ xu hướng, chuỗi có
ACF(7)=0,0578; phần dư có ACF(7)=−0,0453. Notebook tách riêng chuỗi bỏ xu hướng,
chuỗi bỏ mùa vụ và phần dư để đối chiếu từng tác động.

### Dị thường: ngân sách rà soát và độ nhạy

Ở cấu hình gốc, Z-score gắn cờ 26/1.630 ngày, IF gắn cờ 33/1.624 ngày và STL
kết hợp MAD gắn cờ 251/1.630 ngày (15,399%). Số ngày được gắn cờ phụ thuộc rõ
vào ngưỡng: tăng ngưỡng Z-score từ 2,5 lên 3,5 làm số cờ giảm từ 43 xuống 13;
tăng ngưỡng MAD từ 3 lên 4,5 làm số cờ giảm từ 267 xuống 202.

Với IF, contamination=0,02 cho 33 cờ ở cả ba seed. Tuy nhiên, cùng số lượng
chưa bảo đảm các seed chọn cùng ngày. Notebook dùng một bảng Jaccard để kiểm
tra độ ổn định giữa các cấu hình của cùng phương pháp và một bảng riêng để
đo mức đồng thuận giữa các phương pháp.

Jaccard giữa MAD và IF ở cấu hình gốc là 0,0441 trên 1.624 ngày chung. Do chưa
có nhãn chuẩn, các cờ chỉ dùng để chọn ngày cần rà soát, chưa thể chấm đúng/sai
hay làm căn cứ tự động xóa, sửa dữ liệu. Khi cả hai tập cờ đều rỗng, Jaccard
được để không xác định, thay vì diễn giải là khả năng phát hiện tốt.

### Dự báo: thêm đặc trưng có giảm sai số không?

Trong mỗi cửa sổ dự báo, PACF trên train chọn 9 lag. Ma trận đầy đủ có 33 cột,
gồm 9 đặc trưng lag, 15 thống kê trượt, 6 đặc trưng lịch và 3 thành phần STL.
Thống kê trượt được dịch một ngày; STL chỉ được fit trên 90 ngày trước ngày
đích. Các mô hình trong cùng cửa sổ được đánh giá trên cùng những ngày test.
Kết quả của cửa sổ 80/20 chỉ tính một lần, sau đó dùng cho bảng chính, thí
nghiệm bỏ nhóm đặc trưng và phân tích MAE theo tháng của E2.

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

Ở cửa sổ 80/20, RF đầy đủ giảm MAE khoảng 9,58% so với RF chỉ dùng lag. Lợi
ích này không lặp lại ở hai cửa sổ sớm hơn. Khi xét toàn bộ các hàng ablation,
MAE thấp nhất thuộc về RF lag+lịch ở 60/10 (8,571), persistence ở 70/10 (4,761)
và RF lag+rolling ở 80/20 (3,235). Ngay trong cửa sổ 80/20, RF đầy đủ bỏ STL
có RMSE=4,557, thấp hơn RMSE=4,577 của RF lag+rolling.

Do thứ hạng thay đổi theo giai đoạn và thước đo, bài giữ persistence làm đối
chứng bắt buộc và chưa chọn một mô hình dùng cho mọi kỳ. Những phép thử trên
mới tách tác động của từng nhóm đặc trưng; đóng góp của từng cột và tương tác
giữa tất cả các nhóm trên nhiều snapshot độc lập chưa được đánh giá.

### Granger: kết quả 32 kiểm định và điều kiện diễn giải

Phân tích Granger xét cặp xe/xe bồn và APC. Lưới đặc tả được cố định theo tổ
hợp mức ngày hoặc sai phân ngày, trend c hoặc ct, và lag 6/14/21/28. Các mô
hình dùng cùng tập ngày hiệu dụng để tính likelihood; BIC chỉ được so sánh
trong cùng phép biến đổi và trend. Khi trend=ct, kiểm định tính dừng cũng
bao gồm thành phần xu hướng.

Hiệu chỉnh BH được tính một lần trên đủ 32 hướng kiểm định. Đặc tả fit lỗi
vẫn được giữ trong bảng, với p dùng cho BH=1, để không thu hẹp tập kiểm định
sau khi xem kết quả.

Ở cả hai hướng, có 0/16 đặc tả đạt đầy đủ chẩn đoán và 0/16 đạt đồng thời chẩn
đoán cùng điều kiện BH. Với từng phép biến đổi, số đạt đều là 0/8. Nhánh sai
phân đạt điều kiện dừng và ổn định, nhưng p cao nhất của kiểm định adjusted
whiteness chỉ khoảng 0,000128, dưới ngưỡng 0,05. Vì vậy, lưới đã thử chưa cung
cấp đủ bằng chứng xác nhận quan hệ dự báo Granger.

Bảng 32 dòng là kết quả chính; đồ thị không có cạnh vì không hướng nào đủ điều
kiện diễn giải. Số đặc tả đạt không phải số lần xác nhận độc lập. Kết quả cũng
chưa loại trừ khả năng tồn tại quan hệ dưới một đặc tả khác.

## Văn bản: chọn cấu hình và kiểm tra ngoài fold

### EDA định hướng phép thử

EDA khảo sát chất lượng dữ liệu, độ dài và từ vựng, đồng thời so sánh các nhóm
nhãn. Các phép so sánh độ dài dùng kiểm định Mann-Whitney U và hiệu chỉnh
Holm. P-value được đọc cùng kích thước hiệu ứng, vì với nhiều mẫu, một chênh
lệch nhỏ cũng có thể đạt ý nghĩa thống kê mà chưa giúp ích cho phân loại.
TTR cần được đọc theo độ dài tài liệu. Phân bố Zipf, các từ xuất hiện nhiều
nhất và word cloud dùng mô tả từ vựng; nhãn valid không được dùng để chọn
pipeline từ các khảo sát này.

Toàn bộ Body thuộc HQ và LQ_CLOSE có wrapper HTML, trong khi tỷ lệ này ở
LQ_EDIT chỉ khoảng 0,24% (hai nhóm đầu đều đạt 100%). Định dạng nguồn vì thế
có thể trở thành dấu hiệu nhận biết nhãn. Parser chỉ tách được vùng code khi
có wrapper và thẻ phù hợp; trong Body thô, ký hiệu @/# của cú pháp lập trình
dễ bị nhận nhầm thành mention hoặc hashtag.

Lượt rà 410 dấu trong 105 tài liệu chưa xác nhận trường hợp mention xã hội
hoặc hashtag chủ đề nào. Do mẫu không có ca dương, chưa thể ước lượng recall.
Việc rà do một tác nhân AI thực hiện và chưa có đánh giá đồng thuận độc lập.

### Chuẩn hóa có điều kiện bảo toàn kỹ thuật

Ba chính sách chuẩn hóa được so sánh bằng cùng Word tokenizer mới và TF-IDF
unigram trên split nội bộ. Macro F1 của N0, N1 legacy và N1 bảo toàn lần lượt
là 0,6712; 0,7451; 0,7455. N1 bảo toàn được chọn vì vượt N0 ít nhất 0,005 và
vượt qua các ví dụ kỹ thuật bắt buộc.

So với legacy, mức tăng chỉ khoảng 0,0004, chưa đủ để kết luận riêng bước bảo
toàn token cải thiện hiệu năng ổn định. Hàng legacy trong phép thử này cũng
dùng tokenizer mới, nên không đồng nhất với điểm của pipeline lịch sử.

Trong nhóm Body thô, N1 bảo toàn giữ được dấu kỹ thuật ở cả 450 câu có
`@Override` và 7 câu có `#import`; legacy làm mất toàn bộ các dấu này. Khi đối
chiếu từng lần xuất hiện theo regex với token còn nguyên vẹn, tỷ lệ giữ lại
là 93,73% cho C++, 99,06% cho C#, 99,30% cho nhóm .NET/ASP.NET, 95,69% cho tên
hàm không đối số và 64,47% cho mã lỗi/exception.

Hàng `.NET` trong output gộp cả .NET và ASP.NET, nên không diễn giải thành
phép đo riêng cho `.net` đứng độc lập. Các tỷ lệ còn phụ thuộc regex và parser;
nhiều dạng mã lỗi vẫn bị tách, chưa giữ được nguyên token.

### Tokenization và đối chứng Punkt

Word tokenizer được dùng cho TF-IDF, xử lý stop words, biến đổi hình thái và
Word2Vec. MiniLM dùng tokenizer đi kèm checkpoint. Sentence tokenizer xem mỗi
câu nguyên dạng là một mục từ, còn Character và BPE chia văn bản thành các
đơn vị nhỏ hơn. Vì vậy, OOV của bốn cách cần được diễn giải theo đơn vị đếm
riêng, thay vì so trực tiếp như cùng một thước đo.

Đối chứng Punkt giữ hai đầu vào giống nhau cho đến ngay trước bước xử lý dấu
`.?!`. Trên 9.000 tài liệu inner_eval, nhánh giữ dấu tạo 43.608 lượt câu, còn
nhánh bỏ dấu tạo 11.871 lượt. Có 8.100/9.000 tài liệu đổi số câu, tương đương
90%; mẫu số của tỷ lệ này là số tài liệu được so sánh.

OOV cấp câu được tính riêng theo tổng lượt câu của từng nhánh: 40.667/43.608
(93,26%) khi giữ dấu và 11.722/11.871 (98,74%) khi bỏ dấu. Một câu OOV xuất
hiện nhiều lần được tính theo từng lượt. Kết quả cho thấy việc bỏ dấu câu làm
thay đổi đáng kể cách phân đoạn. Độ chính xác tách câu chưa được đánh giá vì
không có nhãn ranh giới chuẩn.

### Stop words, hình thái và n-gram

Naive Bayes đạt Macro F1 nội bộ 0,6947 với S0 và 0,7000 với S1. Mức tăng khoảng
0,0052 đạt ngưỡng 0,005, nên chọn S1 theo quy tắc đã đặt; điều kiện này không
đòi hỏi thêm mức giảm từ vựng 5%. Thực tế, từ vựng của inner_fit chỉ giảm
khoảng 0,0571%.

Tác động lên từng lớp khác nhau: F1 của LQ_EDIT tăng từ 0,6709 lên 0,6930,
trong khi LQ_CLOSE giảm từ 0,6513 xuống 0,6442. MI đơn biến tính trên toàn train
chỉ dùng mô tả mối liên hệ với nhãn. Quyết định trong mỗi fold vẫn dựa trên
phép so sánh riêng của fold đó.

Kiểm định chéo hình thái chỉ sử dụng inner_fit; TF-IDF được học lại trong phần
train của từng fold. Macro F1 trung bình ± độ lệch chuẩn của M0, Porter,
Snowball và WordNet lần lượt là 0,7467 ± 0,0059; 0,7459 ± 0,0028;
0,7457 ± 0,0041; 0,7444 ± 0,0044. Không phép biến đổi nào cải thiện ít nhất
0,005 so với đối chứng, nên giữ M0. WordNet ở đây chỉ dùng POS danh từ.
Collision rate cho biết mức gộp các dạng từ, chưa xác nhận nghĩa kỹ thuật
còn được giữ sau khi gộp.

Sau các bước chọn trên, TF-IDF với miền n-gram 1-1, 1-2 và 1-3 đạt Macro F1
nội bộ lần lượt 0,7391; 0,7503; 0,7488. Quy tắc ưu tiên miền n-gram ngắn nhất
nằm trong biên 0,005 so với điểm cao nhất chọn miền 1-2. Cấu hình chính vì thế
là N1 bảo toàn/S1/M0/Word/TF-IDF 1-2, dùng Linear SVM với C=1. Các điểm nội bộ này phục vụ chọn cấu hình;
đánh giá khả năng khái quát được trình bày riêng.

### Biểu diễn từ vựng và MiniLM

Hình học của BoW, ba miền TF-IDF và Word2Vec được khảo sát qua cosine,
silhouette theo nhãn và t-SNE. Word2Vec dùng skip-gram với 100 chiều, cửa sổ 5,
min_count=3, 5 epoch và một worker. Vector tài liệu là trung bình các vector
từ; những hàng không có vector được kiểm tra trước khi lấy mẫu chung.

Với mỗi seed lấy mẫu 42/43/44, trước hết lấy giao các hàng có vector khác 0 ở
mọi biểu diễn, sau đó chọn đúng 600 câu theo phân tầng và lưu Id. K-Means và
bước lấy cặp cosine giữ seed 42. Trong cùng một lượt, mọi biểu diễn dùng chung
các Id và cặp tài liệu.

Ba mẫu có thể trùng một số câu. Mức dao động giữa chúng được đọc là độ nhạy
với việc lấy mẫu khi cấu hình thuật toán giữ cố định. t-SNE chỉ được vẽ cho
mẫu seed 42 và không tham gia chọn mô hình.

Với cùng đầu vào N0, silhouette theo nhãn của MiniLM qua ba mẫu dao động từ
0,00898 đến 0,00958, cao hơn TF-IDF N0, từ 0,00030 đến 0,00064. Silhouette theo
cụm K-Means tương ứng nằm trong khoảng từ 0,02553 đến 0,02891 và từ 0,00063 đến
0,00105. Silhouette theo nhãn đo mức tách các lớp đã biết, còn silhouette cụm
đánh giá các nhóm do K-Means tạo ra; cả hai đều không thay thế Macro F1 phân loại.

Word2Vec trên đầu vào N1/S1 có silhouette theo nhãn từ 0,01562 đến 0,01642.
Do đầu vào khác nhau, phép so này chưa tách riêng được tác động của embedding.

MiniLM dùng revision đã ghim, chạy trên CPU với batch 64 và tạo vector 384
chiều được chuẩn hóa L2. Đầu vào ghép Title trước Body, giữ tối đa 256
WordPiece kể cả token đánh dấu; phần vượt giới hạn ở cuối bị cắt. Trong train,
29,34% câu hỏi vượt giới hạn này. Chưa có đối chứng với đầu vào dài hơn để đo
riêng ảnh hưởng của việc cắt lên F1.

Trong phép so cùng đầu vào N0, E2 có silhouette cao hơn nhưng Macro F1 nội bộ
không vượt E0. Mức tách cụm tốt hơn vì thế chưa đi kèm lợi ích phân loại trong
cấu hình đã thử.

### Nested CV: đánh giá quy trình chọn cấu hình TF-IDF

Trong mỗi outer fold, việc chọn cấu hình chỉ sử dụng 30.000 câu outer_train,
chia thành 24.000 câu inner_fit và 6.000 câu inner_eval. CV hình thái gồm 5
fold chỉ dùng inner_fit. Sau khi cố định cấu hình, mô hình được fit lại trên
outer_train rồi chấm 15.000 câu outer_eval. Kiểm tra chỉ số xác nhận outer_eval
không tham gia chọn cấu hình, CV hình thái hay học từ vựng trong fold đó.

| Outer fold | Stop words | N-gram | Macro F1 ngoài fold |
|---|---|---|---|
| 1 | S0 | 1–3 | 0,7500 |
| 2 | S0 | 1–2 | 0,7479 |
| 3 | S0 | 1–2 | 0,7598 |

Cả ba fold đều chọn N1 bảo toàn và M0. Tổng cộng có 45.000 dự đoán OOF, mỗi
Id/vị trí dòng xuất hiện đúng một lần và nhãn thật khớp từng dòng với train.
Macro F1 gộp đạt 0,752577; trung bình theo fold là 0,752565, với độ lệch chuẩn
mẫu 0,006359.

Điểm OOF đánh giá quy trình chọn chuẩn hóa, stop words, hình thái và n-gram
của nhánh TF-IDF. Bước chọn giữa E0/E1/E2 chưa được lặp trong outer fold. Cả
ba outer fold chọn S0, trong khi giao thức chính chọn S1, nên điểm này cũng
không phải phép đánh giá riêng cấu hình S1 cuối. Khác biệt đó cho thấy lựa
chọn stop words còn phụ thuộc tập train và cách chia. Giới hạn do thiết kế
đã xem corpus vẫn áp dụng cho OOF.

### Ablation: giải thích thay đổi, không chọn lại cấu hình

Đầu vào của mọi hàng ablation được tạo mới mỗi lần chạy cell, kể cả sau khi
một lượt chạy bị ngắt. Khi chạy lại toàn bộ, hàng bỏ xử lý HTML vẫn đạt Macro
F1 0,9163, khớp kết quả trước đó; chưa thấy bằng chứng số đo này bị sai do tái
sử dụng đầu vào cũ.

Thí nghiệm giữ cố định S1/M0, Word tokenizer mới, TF-IDF 1-2,
split và Linear SVM; mỗi hàng được fit lại trên inner_fit. N1 bảo toàn đầy đủ
là mốc so sánh, và mỗi biến thể bỏ đúng một thao tác từ mốc này. N0 và legacy
được giữ làm hai đối chứng riêng. Hàng N0 trong ablation dùng S1, còn E0 trong
phép so pipeline dùng S0.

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

Bỏ xử lý HTML làm Macro F1 nội bộ tăng lên 0,9163, trong đó F1 của LQ_EDIT đạt
0,9930. Mức tăng phù hợp với khác biệt về wrapper giữa các nhãn quan sát ở
EDA, cho thấy mô hình có thể dựa vào định dạng nguồn. Đồng thời, bỏ bước HTML
cũng thay đổi cách phân đoạn và cờ bảo vệ vùng code, nên chưa thể quy toàn bộ
mức tăng cho riêng việc giữ thẻ. Dù nhãn không được đưa trực tiếp vào đặc
trưng, điểm cao này chưa chứng minh mô hình nhận biết tốt hơn chất lượng
nội dung câu hỏi.

Bỏ bảo vệ token kỹ thuật làm Macro F1 tăng khoảng 0,0091, nhưng không đạt các
ví dụ kỹ thuật bắt buộc nên bị loại theo quy tắc lựa chọn. Bỏ xử lý URL tăng
0,0068, còn bỏ xử lý ký tự đặc biệt giảm 0,0319. Các chênh lệch được đo trên
một split, khi những bước còn lại giữ nguyên; chúng chưa phải tác động độc
lập của từng bước hay điểm trên valid.

Ablation phục vụ giải thích các lựa chọn. Những hàng điểm cao không được đưa
trở lại vòng chọn cấu hình. E1 được chọn trong ba pipeline chính, với phạm vi
kết luận giới hạn ở phép so đó; bài chưa xác nhận E1 tối ưu trong mọi biến thể
đã khảo sát.

### Đánh giá cuối trên valid.csv

Đầu vào của các mô hình là Title + Body; Tags và CreationDate không được dùng
làm đặc trưng. Sau khi chọn xong cấu hình trên train, mô hình được fit lại
trên 45.000 câu và đánh giá trên 15.000 câu valid.

| Pipeline | Đầu vào và biểu diễn | Macro F1 nội bộ | Macro F1 valid | Accuracy valid |
|---|---|---|---|---|
| E0 | N0 / S0 / M0 / Word / TF-IDF 1–2 | 0,6864 | 0,6897 | 0,6925 |
| E1 | N1 bảo toàn / S1 / M0 / Word / TF-IDF 1–2 | 0,7503 | 0,7525 | 0,7539 |
| E2 | N0 / tokenizer MiniLM / embedding 384 chiều | 0,6650 | 0,6819 | 0,6861 |

E1 có Macro F1 cao nhất trong ba pipeline chính đã cố định, tăng 0,06284 so
với E0. F1 của LQ_EDIT tăng từ 0,64294 lên 0,75138, LQ_CLOSE tăng từ 0,60116
lên 0,68132, còn HQ gần như giữ nguyên, từ 0,82487 xuống 0,82477. E0 và E1
khác cả chuẩn hóa N0/N1 lẫn stop words S0/S1, vì thế chưa thể tách toàn bộ mức
tăng thành tác động của chuẩn hóa. So sánh E1 với E2 còn thay đổi tokenizer
và cách biểu diễn.

Ba điểm có vai trò khác nhau: điểm nội bộ E1 0,7503 được dùng chọn cấu hình;
OOF 0,7526 đánh giá quy trình chọn cấu hình TF-IDF, chưa gồm bước chọn E0/E1/E2;
còn valid 0,7525 là kết quả trên tập giữ lại đã từng được khảo sát. Bảng valid
không được dùng để chọn lại cấu hình. Điểm 0,7606 của phiên bản trước thuộc
giao thức cũ và được tách khỏi kết quả hiện tại.

### OOV và chi phí sau khóa cấu hình

Từ vựng dùng tính OOV được học trên toàn bộ train sau N1, trước khi xử lý stop
words và hình thái. Cần phân biệt từ vựng này với từ vựng TF-IDF min_df=2 dùng
trong bộ phân loại E1.

| Tokenizer | Vocabulary fit | Token OOV / tổng token valid | OOV (%) |
|---|---|---|---|
| Word | 294.753 | 123.247 / 1.822.635 | 6,76202 |
| Sentence | 58.028 | 19.771 / 20.156 | 98,08990 |
| Character | 1.030 | 411 / 11.951.643 | 0,00344 |
| BPE | 7.999 | 411 / 2.976.759 | 0,01381 |

OOV cấp câu phản ánh việc câu nguyên dạng có xuất hiện trong từ vựng hay
không; Character và BPE xét các đơn vị nhỏ hơn. Vì đơn vị đếm khác nhau, các
tỷ lệ này không đủ để xếp hạng chất lượng tokenizer. Kiểm tra chuỗi token
sau N0 hoặc N1 chưa phát hiện dòng valid trùng train. Bài chưa kiểm tra đầy
đủ các trường hợp gần trùng lặp, quan hệ theo tác giả hoặc cách chia theo
thời gian.

| Pipeline | Số chiều | Ma trận train (MiB) | Fit + transform đặc trưng (giây) |
|---|---|---|---|
| E0 | 389.670 | 45,112 | 11,088 |
| E1 | 339.135 | 26,282 | 6,647 |
| E2 | 384 | 65,918 | Không đo: dùng embedding cache |

Số đo chi phí thuộc lượt build có thực thi hoàn tất lúc 15:50:59 UTC ngày
05/12/2026, cùng lượt đo trong notebook Text. Thời gian fit/transform có thể
thay đổi giữa các lần chạy.

Ma trận thưa của E1 chiếm ít bộ nhớ hơn E0. E2 có ít chiều hơn cả hai, nhưng
ma trận dense lại dùng nhiều bộ nhớ hơn. Thời gian được ghi chỉ bao gồm
fit/transform đặc trưng trong lượt đo, chưa tính toàn bộ CV, huấn luyện bộ
phân loại hoặc tổng thời gian notebook.

MiniLM dùng lại embedding cache, nên lượt này chưa đo thời gian mã hóa từ
đầu. Cache checkpoint và embedding cache có vai trò khác nhau; thời gian đọc
vector đã lưu không được diễn giải thành tốc độ tạo embedding mới.

## Giới hạn và hướng kiểm tra tiếp

Các thí nghiệm dựa trên một snapshot đã hiệu chỉnh. Chọn biến đích trên đoạn
đầu và bổ sung outer CV đã hạn chế một số đường rò rỉ trong mã, song dữ liệu
vẫn từng được khảo sát. Đánh giá dự báo theo thông tin thực sự có sẵn từng
ngày cần một snapshot kèm lịch sử công bố. Với Text, cần một corpus mới để
kiểm tra khả năng suy rộng sau khi valid đã được xem trong quá trình nghiên cứu.

Ba mặt nạ MCAR, một đoạn thiếu liên tục và ba giai đoạn test chưa bao quát
mọi dạng thiếu hoặc thay đổi chế độ của chuỗi. Các phương pháp phát hiện dị
thường chưa có nhãn chuẩn để đánh giá. Granger mới khảo sát hai biến và chưa
có đặc tả nào vượt qua đầy đủ chẩn đoán.

Với Text, giữ ký hiệu mơ hồ có thể giữ lại cả nhiễu. OOV không đo độ đúng của
ranh giới câu; silhouette mô tả hình học biểu diễn, còn t-SNE phục vụ trực
quan hóa. Kết quả rà ký hiệu thủ công do một tác nhân AI thực hiện và chưa
có đánh giá đồng thuận độc lập. MiniLM bị giới hạn độ dài đầu vào; mức trùng
giữa dữ liệu tiền huấn luyện và corpus này cũng chưa được đo.

Các kiểm tra tiếp theo cần ưu tiên dữ liệu mới, nhãn dị thường và thông tin
về thời điểm công bố. Những đối chứng bổ sung nên được thiết kế trên train
trước khi mở tập đánh giá mới. Các kết quả hiện tại chưa được dùng để tự động
xóa dữ liệu hoặc thêm biến chỉ dựa vào một p-value.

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
