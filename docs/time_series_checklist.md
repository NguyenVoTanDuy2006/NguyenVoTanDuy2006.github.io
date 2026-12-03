# Checklist tiền xử lý chuỗi thời gian

[Notebook chuỗi thời gian](../book/time_series/temporal.ipynb) · [Đề bài và rubric](preprocessing.md) · [Báo cáo tổng hợp](../book/report.md)

## 0. Phạm vi và thiết kế thực nghiệm

- Bộ dữ liệu Russia–Ukraine War Equipment Losses.
- Giai đoạn phân tích từ 01/05/2022 đến 17/10/2026, gồm 1.631 ngày liên tục với tần suất ngày.
- Hai biến ứng viên là `vehicles and fuel tanks` và `field artillery`.
- Chuỗi nghiên cứu chính là sai phân theo ngày của `vehicles and fuel tanks`. `target_series` có 1.630 quan sát sau khi xử lý các khoản hiệu chỉnh.
- Biến đích là mức thay đổi của số xe quân sự và xe bồn nhiên liệu được báo cáo vào ngày kế tiếp (`t+1`).
- Mô hình dự báo dự kiến là Random Forest Regressor, đánh giá bằng MAE và RMSE.
- Seed dự kiến là 42.

Mục tiêu là so sánh các kỹ thuật tiền xử lý và đánh giá ảnh hưởng của chúng đến biểu diễn dữ liệu và dự báo.

## 1. Tìm hiểu dữ liệu và EDA

### 1.1. Tìm hiểu dữ liệu

- [x] Giới thiệu nguồn gốc, đặc điểm và phạm vi của dataset.
- [x] Mô tả ý nghĩa của các thuộc tính.
- [x] Xác định giai đoạn phân tích và tần suất quan sát.
- [x] Nạp dữ liệu thiết bị gốc.
- [x] Tạo bảng dữ liệu tương ứng với giai đoạn phân tích.
- [x] Kiểm tra kiểu dữ liệu, ngày bị thiếu, ngày trùng lặp và giá trị trống.
- [x] Phân loại các biến và xác định những biến đủ độ phủ.

### 1.2. Chuẩn bị dữ liệu

- [x] Chuyển dữ liệu lũy kế thành mức thay đổi theo ngày bằng sai phân bậc nhất.
- [x] Thống kê số lượng và vị trí các sai phân âm.
- [x] Đối chiếu các sai phân âm với dữ liệu lũy kế gốc.
- [x] Giải thích nguyên nhân đã xác minh hoặc nguyên nhân khả dĩ của các sai phân âm.
- [x] Xác định quy tắc giữ hoặc hiệu chỉnh các quan sát đã đối chiếu ở mục 1.10 của notebook.
- [x] Tách bảng gốc, bảng hiệu chỉnh và bảng phân tích thành các biến riêng trong notebook.
- [x] Lưu dữ liệu đã hiệu chỉnh và thông tin hiệu chỉnh ra tệp riêng nếu cần dùng ngoài notebook.
- [x] Kiểm tra tính nhất quán giữa chuỗi lũy kế và chuỗi ngày trên toàn bộ 12 biến sau khi xử lý.

### 1.3. EDA trên toàn bộ biến đủ điều kiện

#### Thống kê mô tả

- [x] Tính số quan sát hợp lệ và độ phủ dữ liệu.
- [x] Tính trung vị, phân vị 90 và giá trị lớn nhất.
- [x] Bổ sung trung bình, độ lệch chuẩn và phương sai cho từng chuỗi.
- [x] Bổ sung giá trị nhỏ nhất, các tứ phân vị và IQR.
- [x] Tính độ lệch phân phối (skewness) và hệ số biến thiên nếu phù hợp.
- [x] Tính tỷ lệ ngày bằng 0, tỷ lệ ngày có biến động và tỷ lệ sai phân âm.
- [x] Lập bảng thống kê mô tả các biến.
- [x] Nhận xét sự khác biệt giữa các chuỗi.

#### Biểu đồ theo thời gian

- [x] Trực quan hóa chuỗi lũy kế.
- [x] Trực quan hóa chuỗi thay đổi theo ngày.
- [x] Kiểm tra phạm vi biểu đồ đã bao phủ toàn bộ 12 biến đủ điều kiện.
- [x] Mô tả cụ thể các giai đoạn đổi xu hướng từ biểu đồ theo thời gian.
- [x] Đối chiếu dấu hiệu mùa vụ trên biểu đồ thời gian với kết quả ACF/PACF.
- [x] Nhận xét mức độ nhiễu và các biến động bất thường trên biểu đồ theo thời gian.

#### Phân phối và mức độ biến động

- [x] Vẽ histogram hoặc biểu đồ tần số cho cả 12 biến.
- [x] Vẽ box plot nếu cần xem thêm phân tán và các điểm cực đoan.
- [x] Phân tích hình dạng và độ lệch của phân phối.
- [x] Phân tích mức độ phân tán và các giá trị cực đoan.
- [x] So sánh mức độ biến động giữa các chuỗi.

#### Tương quan

- [x] Tính ma trận tương quan Spearman giữa các biến trên chuỗi thay đổi theo ngày.
- [x] Trực quan hóa ma trận tương quan bằng heatmap.
- [x] Nhận xét các cặp biến có tương quan đáng chú ý.
- [x] Thảo luận giới hạn của tương quan đồng thời đối với khả năng dự báo và quan hệ nhân quả.

### 1.4. Lựa chọn biến ứng viên

#### Sàng lọc

- [x] Kiểm tra độ phủ đạt 100% trong phạm vi sàng lọc, bỏ giá trị thiếu đầu tiên do sai phân.
- [x] Kiểm tra tính liên tục của chuỗi.
- [x] Sàng lọc các chuỗi hằng số bằng điều kiện có ít nhất hai giá trị sai phân khác nhau.

#### Xếp hạng

- [x] Tính tỷ lệ ngày có sai phân khác 0 trên chuỗi dùng cho EDA.
- [x] Tính tỷ lệ sai phân âm trên chuỗi theo ngày trước khi tách các khoản `correction`.
- [x] Xếp các biến theo tỷ lệ ngày có biến động giảm dần.
- [x] Dùng tỷ lệ sai phân âm tăng dần để phân biệt các biến có cùng tỷ lệ ngày biến động.
- [x] Lập bảng kết quả sàng lọc và xếp hạng.
- [x] Xác nhận hai biến đứng đầu là `vehicles and fuel tanks` và `field artillery`.
- [x] Giải thích cách áp dụng quy tắc để chọn hai biến từ 12 biến đủ điều kiện.

### 1.5. Phân tích sâu cấu trúc thời gian

Tính thống kê trượt và ACF/PACF trên cả 12 biến. So sánh hai ứng viên khi chốt biến đích.

#### Thống kê trượt

- [x] Tính trung bình trượt ở các cửa sổ 7, 30 và 90 ngày cho cả 12 biến.
- [x] Tính độ lệch chuẩn trượt ở các cửa sổ 7, 30 và 90 ngày cho cả 12 biến.
- [x] Trực quan hóa hai loại thống kê trượt.
- [x] So sánh sự thay đổi trung bình theo thời gian của hai ứng viên.
- [x] So sánh sự thay đổi mức dao động theo thời gian của hai ứng viên.
- [x] Nhận xét sơ bộ về tính dừng. Kiểm định chính thức nằm ở mục 3.

#### Tự tương quan

- [x] Xác định độ trễ tối đa dựa trên số quan sát.
- [x] Vẽ ACF và PACF cho cả 12 biến.
- [x] Nhận diện các độ trễ có tương quan đáng chú ý.
- [x] Nhận xét cấu trúc suy giảm của ACF.
- [x] Phân tích tương quan riêng phần của hai ứng viên từ PACF.
- [x] Ghi nhận dấu hiệu cần xem xét ở độ trễ 7 ngày. Chu kỳ mùa vụ vẫn cần kiểm tra thêm.
- [x] Xem xét ảnh hưởng của xu hướng lên tự tương quan.
- [x] So sánh cấu trúc thời gian giữa hai ứng viên.

### 1.6. Lựa chọn biến đích

- [x] So sánh hai ứng viên về sự phụ thuộc thời gian.
- [x] So sánh xu hướng và dấu hiệu mùa vụ.
- [x] So sánh độ ổn định của phương sai.
- [x] Đối chiếu lại chất lượng dữ liệu và mức độ hoạt động.
- [x] Lập bảng tổng hợp tiêu chí lựa chọn biến đích.
- [x] Biện luận lựa chọn `vehicles and fuel tanks` trên toàn bộ giai đoạn EDA.
- [x] Định nghĩa biến đích tại `t+1`.
- [x] Tổng hợp các vấn đề phát hiện từ EDA.
- [x] Xác định định hướng cho các kỹ thuật tiền xử lý tiếp theo.

**Đầu ra**

- Bảng dữ liệu đã kiểm tra, bảng thống kê và các biểu đồ EDA.
- Bảng sàng lọc, xếp hạng và so sánh hai ứng viên.
- Biện luận chọn biến đích và danh sách vấn đề cần xử lý.

## 2. Giá trị thiếu và nội suy

### 2.1. Thiết kế thực nghiệm

- [x] Xác định `target_series` là chuỗi đầy đủ dùng làm giá trị tham chiếu.
- [x] Giải thích cơ chế Missing Completely At Random (MCAR).
- [x] Tạo nhân tạo 5% giá trị thiếu trên chuỗi.
- [x] Sử dụng random seed cố định.
- [x] Lưu vị trí các quan sát bị che và giá trị thực tương ứng.
- [x] Sử dụng cùng MCAR mask cho mọi phương pháp.
- [x] Xác định quy tắc xử lý các điểm thiếu tại biên chuỗi.

### 2.2. Phương pháp điền khuyết

- [x] Forward fill.
- [x] Nội suy tuyến tính.
- [x] Nội suy đa thức bậc 2.
- [x] Nội suy đa thức bậc 3.
- [x] Nội suy spline bậc ba.
- [x] Lưu riêng chuỗi kết quả của từng phương pháp.
- [x] Đếm số giá trị còn thiếu sau khi điền.

### 2.3. Đánh giá định lượng

- [x] Tính MAE tại những vị trí bị che.
- [x] Tính RMSE tại những vị trí bị che.
- [x] Đánh giá các phương pháp trên cùng tập vị trí và báo cáo riêng những điểm không điền được.
- [x] Xây dựng chuỗi sai số điền khuyết.
- [x] Xác định độ trễ và mức ý nghĩa của kiểm định Ljung–Box.
- [x] Chạy Ljung–Box với sai số của từng phương pháp.
- [x] Giải thích khoảng cách không đều giữa các điểm bị che và ý nghĩa của độ trễ khi kiểm định.
- [x] Báo cáo thống kê kiểm định và p-value.
- [x] Lập bảng so sánh kết quả.

### 2.4. Trực quan hóa và nhận xét

- [x] Vẽ chuỗi đầy đủ, chuỗi bị che và chuỗi khôi phục.
- [x] Minh họa một số đoạn nội suy tiêu biểu.
- [x] So sánh sai số giữa các phương pháp.
- [x] Phân tích khả năng bảo toàn cấu trúc thời gian.
- [x] Giải thích ưu điểm và hạn chế của từng phương pháp.
- [x] Chọn phương pháp dựa trên kết quả thực nghiệm.
- [x] Thảo luận giới hạn khi áp dụng kết quả MCAR cho dữ liệu thiếu thực tế.
- [x] Quay lại chuỗi đầy đủ sau khi kết thúc thí nghiệm.

**Đầu ra**

- Vị trí bị che, giá trị tham chiếu và năm chuỗi khôi phục.
- Bảng MAE, RMSE và Ljung–Box, biểu đồ và kết luận chọn phương pháp.

## 3. Kiểm định tính dừng và biến đổi

### 3.1. Kiểm định trên chuỗi ban đầu

- [x] Giải thích khái niệm tính dừng.
- [x] Xác định chuỗi lũy kế gốc và chuỗi hiệu chỉnh dùng để kiểm định.
- [x] Chọn mức ý nghĩa thống kê α = 0,05.
- [x] Chạy Augmented Dickey–Fuller (ADF).
- [x] Chạy KPSS.
- [x] Chạy Phillips–Perron (PP).
- [x] Trình bày giả thuyết gốc và giả thuyết đối của từng kiểm định.
- [x] Ghi rõ đặc tả hằng số, xu hướng, độ trễ hoặc bandwidth.
- [x] Báo cáo thống kê kiểm định, p-value và kết luận.
- [x] Đối chiếu kết quả giữa ba kiểm định.

### 3.2. Sai phân

- [x] Tạo sai phân bậc nhất từ chuỗi lũy kế.
- [x] Kiểm định tính dừng của chuỗi sai phân bậc nhất.
- [x] Tạo sai phân bậc hai.
- [x] Kiểm định tính dừng của chuỗi sai phân bậc hai.
- [x] Vẽ chuỗi lũy kế và chuỗi sai phân bậc nhất.
- [x] Bổ sung biểu đồ sai phân bậc hai để so sánh.
- [x] Phân tích ảnh hưởng của sai phân đến xu hướng và tự tương quan.
- [x] Kiểm tra nguy cơ sai phân quá mức.

### 3.3. Biến đổi log

- [x] Kiểm tra điều kiện áp dụng và chọn chuỗi đầu vào.
- [x] Thực hiện biến đổi log trên chuỗi phù hợp.
- [x] Kiểm định lại bằng ADF, KPSS và PP.
- [x] Phân tích thay đổi về phân phối, phương sai và tính dừng.
- [x] Giải thích cách xử lý số 0, số âm hoặc lý do phép biến đổi chưa áp dụng được.

### 3.4. Biến đổi Box–Cox

- [x] Kiểm tra điều kiện dữ liệu dương và chọn chuỗi đầu vào.
- [x] Thực hiện Box–Cox và lưu tham số λ.
- [x] Kiểm định lại bằng ADF, KPSS và PP.
- [x] Phân tích thay đổi về phân phối, phương sai và tính dừng.
- [x] Giải thích nếu Box–Cox không áp dụng trực tiếp được.

### 3.5. So sánh và lựa chọn

- [x] Lập bảng trước và sau mỗi phép biến đổi, kèm p-value của ba kiểm định.
- [x] Phân tích các trường hợp kết luận giữa các kiểm định khác nhau.
- [x] Chọn phép biến đổi ít phức tạp nhất đáp ứng mục tiêu phân tích tính dừng.
- [x] Ghi nhận hạn chế nếu chuỗi chưa đạt tính dừng hoặc các kiểm định thiếu nhất quán.
- [x] Xác định chuỗi dừng cho kiểm định Granger và nêu vai trò của chuỗi đã biến đổi ở các bước sau.

**Đầu ra**

- Chuỗi biến đổi, biểu đồ, bảng ADF/KPSS/PP và kết luận chọn phép biến đổi.

## 4. Phân rã chuỗi thời gian và phát hiện dị thường

### 4.1. Lựa chọn chu kỳ mùa vụ

- [x] Xem xét chu kỳ 7 ngày từ ACF và ghi nhận mức tự tương quan suy giảm sau khi loại mức nền.
- [x] Kiểm tra các chu kỳ ứng viên dựa trên biểu đồ, ACF và tần suất lấy mẫu.
- [x] Chọn và giải thích chu kỳ dùng để phân rã.
- [x] Ghi nhận nếu kết quả chưa đủ để xác nhận mùa vụ.

### 4.2. Phân rã cộng

- [x] Xác định chuỗi đầu vào và giải thích mô hình phân rã cộng.
- [x] Chạy phân rã cộng bằng `statsmodels`.
- [x] Trích xuất và vẽ xu hướng, mùa vụ và phần dư.
- [x] Tính tỷ lệ phương sai phần dư và phân tích kết quả.

### 4.3. Phân rã nhân

- [x] Giải thích mô hình phân rã nhân và kiểm tra điều kiện dữ liệu dương.
- [x] Giải thích cách xử lý số 0 hoặc số âm nếu cần.
- [x] Chạy phân rã nhân bằng `statsmodels`.
- [x] Trích xuất và vẽ xu hướng, mùa vụ và phần dư.
- [x] Đưa sai số về thang đo tương thích và tính tỷ lệ phương sai phần dư.
- [x] Phân tích kết quả và các giới hạn của phương pháp.

### 4.4. Phân rã STL

- [x] Giải thích nguyên lý phân rã xu hướng và mùa vụ bằng LOESS.
- [x] Xác định chu kỳ và tham số STL.
- [x] Chạy STL, trích xuất và vẽ xu hướng, mùa vụ và phần dư.
- [x] Tính tỷ lệ phương sai phần dư.
- [x] Phân tích khả năng tách xu hướng, mùa vụ và nhiễu.

### 4.5. So sánh phương pháp phân rã

- [x] So sánh trên cùng đối tượng, phạm vi thời gian và thang đo tương thích.
- [x] Lập bảng tỷ lệ phương sai phần dư của cả ba phương pháp.
- [x] So sánh các thành phần phân rã và nêu giới hạn của chỉ số.
- [x] Chọn phương pháp phân rã phù hợp.
- [x] Tạo và lưu chuỗi đã loại mùa vụ, chuỗi đã loại xu hướng và chuỗi phần dư.
- [x] Xác định vai trò của từng chuỗi trong các bước tiếp theo.

### 4.6. Phát hiện dị thường bằng Z-score

- [x] Giải thích công thức Z-score.
- [x] Dùng chuỗi đã loại mùa vụ làm đầu vào.
- [x] Chọn và giải thích ngưỡng phát hiện.
- [x] Tính Z-score, gắn cờ và lưu các ngày dị thường.
- [x] Báo cáo số lượng, tỷ lệ dị thường và đánh dấu trên biểu đồ thời gian.

### 4.7. Phát hiện dị thường bằng Isolation Forest

- [x] Giải thích nguyên lý Isolation Forest.
- [x] Chọn kích thước cửa sổ trượt và tạo đặc trưng cho các cửa sổ.
- [x] Chọn contamination, tham số mô hình và cố định seed.
- [x] Huấn luyện Isolation Forest, lưu điểm và nhãn dị thường.
- [x] Căn chỉnh kết quả với ngày quan sát.
- [x] Báo cáo số lượng, tỷ lệ dị thường và đánh dấu trên biểu đồ thời gian.

### 4.8. Phát hiện dị thường bằng ngưỡng phần dư STL

- [x] Giải thích nguyên lý phát hiện dị thường từ phần dư.
- [x] Dùng phần dư phân rã STL làm đầu vào.
- [x] Chọn và giải thích ngưỡng phát hiện.
- [x] Gắn cờ và lưu các ngày dị thường.
- [x] Báo cáo số lượng, tỷ lệ dị thường và đánh dấu trên biểu đồ thời gian.

### 4.9. So sánh kết quả phát hiện dị thường

- [x] Lập bảng so sánh số lượng, tỷ lệ và mức độ trùng giữa ba phương pháp.
- [x] Vẽ biểu đồ tổng hợp những ngày được gắn cờ.
- [x] Đối chiếu dị thường với sai phân âm và thông tin hiệu chỉnh.
- [x] Thảo luận nguyên nhân khả dĩ và căn cứ để phân biệt biến động thực tế với lỗi dữ liệu.
- [x] Nêu ưu điểm và hạn chế của từng phương pháp.
- [x] Quyết định giữ nguyên, gắn cờ hoặc hiệu chỉnh dựa trên bằng chứng.

**Đầu ra**

- Ba kết quả phân rã, bảng tỷ lệ phương sai phần dư và các chuỗi thành phần.
- Bảng và biểu đồ so sánh dị thường, kèm quyết định xử lý.

## 5. Đặc trưng thời gian và dự báo

### 5.1. Định nghĩa bài toán

- [x] Định nghĩa biến đích là mức thay đổi theo ngày của chuỗi nghiên cứu chính.
- [x] Xác định tầm dự báo là một ngày.
- [x] Xác định thông tin có sẵn tại ngày `t` và căn chỉnh đầu vào với nhãn ngày `t+1`.
- [x] Định nghĩa giao thức đánh giá dự báo một bước.
- [x] Chọn mốc chia tập huấn luyện và tập kiểm tra theo thời gian.
- [x] Ghi rõ phạm vi đã quan sát trong EDA và ảnh hưởng đến tính độc lập của tập kiểm tra.
- [x] Giới hạn việc chọn tham số tiền xử lý dùng cho mô hình trong dữ liệu huấn luyện.

### 5.2. Đặc trưng lịch

- [x] Trích xuất thứ trong tuần và tháng trong năm.
- [x] Mã hóa hai đặc trưng theo chu kỳ bằng sin/cos.
- [x] Thêm ngày lễ bằng `holidays` và giải thích lịch quốc gia sử dụng.
- [x] Xây dựng đặc trưng sự kiện đặc biệt có căn cứ và có thể biết tại ngày dự báo.
- [x] Giải thích ý nghĩa của từng đặc trưng.

### 5.3. Đặc trưng độ trễ

- [x] Tính PACF trên tập huấn luyện và giải thích cách chọn số độ trễ `p`.
- [x] Tạo các đặc trưng từ lag 1 đến lag `p`.
- [x] Kiểm tra ngày của từng giá trị trễ so với ngày của nhãn.

### 5.4. Đặc trưng cửa sổ trượt

- [x] Chọn các kích thước cửa sổ trượt.
- [x] Tạo rolling mean, std, min, max và skewness.
- [x] Kiểm tra mọi cửa sổ chỉ chứa dữ liệu có sẵn tại `t` hoặc trước đó.
- [x] Kiểm tra giá trị thiếu và giá trị vô hạn phát sinh.
- [x] Giải thích ý nghĩa của từng nhóm đặc trưng.

### 5.5. Đặc trưng phân rã

- [x] Chọn các thành phần phân rã dùng làm đặc trưng.
- [x] Tạo đặc trưng xu hướng, mùa vụ và phần dư hoặc chuỗi đã loại mùa vụ phù hợp.
- [x] Tính đặc trưng phân rã từ lịch sử có sẵn tại từng ngày dự báo.
- [x] Kiểm tra thời điểm có thể quan sát dữ liệu dùng để tính các đặc trưng.

### 5.6. Xây dựng ma trận đặc trưng

- [x] Kết hợp đặc trưng độ trễ, lịch, cửa sổ trượt và phân rã.
- [x] Tạo nhãn theo ngày `t+1` và căn chỉnh chỉ mục giữa X và y.
- [x] Xử lý các dòng thiếu do lag và cửa sổ trượt. Kiểm tra lại NaN và giá trị vô hạn.
- [x] Kiểm tra rò rỉ dữ liệu qua các đặc trưng và các khoản hiệu chỉnh số liệu.
- [x] Báo cáo kích thước, lập bảng ý nghĩa các đặc trưng và lưu ma trận cuối.

### 5.7. Chia tập theo thời gian

- [x] Áp dụng mốc chia để tạo X_train, y_train, X_test và y_test.
- [x] Kiểm tra thứ tự và phạm vi hai tập theo ngày của nhãn.
- [x] Dùng lịch sử đã có trước mốc chia để tạo đặc trưng cho những ngày đầu tập kiểm tra.
- [x] Báo cáo kích thước và phạm vi ngày của từng tập.

### 5.8. Các mốc so sánh bổ sung

#### E0 — Dự báo bằng quan sát gần nhất

- [x] Dùng giá trị quan sát gần nhất để dự báo ngày tiếp theo.
- [x] Tính MAE, RMSE và lưu kết quả dự báo.

#### E1 — Random Forest với đặc trưng độ trễ

- [x] Tạo ma trận chỉ gồm đặc trưng độ trễ.
- [x] Xác định cấu hình Random Forest và cố định seed.
- [x] Huấn luyện trên tập huấn luyện và dự báo trên tập kiểm tra.
- [x] Tính MAE, RMSE và lưu kết quả dự báo.

### 5.9. Dự báo bằng ma trận đầy đủ

#### E2 — Random Forest với toàn bộ đặc trưng

- [x] Xác định cấu hình, cố định seed và huấn luyện Random Forest trên ma trận đặc trưng đầy đủ.
- [x] Dùng cùng cấu hình với E1 nếu thực hiện so sánh.
- [x] Dự báo trên tập kiểm tra, tính MAE và RMSE, rồi lưu kết quả.
- [x] Kiểm tra các giá trị dự báo bất hợp lý nếu có.

### 5.10. Đánh giá dự báo

- [x] Lập bảng MAE và RMSE trên cùng các ngày kiểm tra cho các mô hình đã chạy.
- [x] Nếu chạy E1, tính mức thay đổi sai số khi bổ sung các đặc trưng của E2.
- [x] Vẽ giá trị thực tế, dự báo và sai số theo thời gian.
- [x] Phân tích những giai đoạn sai số cao hoặc thấp.
- [x] Đánh giá tác động của tiền xử lý dựa trên kết quả định lượng.
- [x] Giải thích nếu thêm đặc trưng mà sai số không giảm.
- [x] Ghi nhận giới hạn của mô hình, dữ liệu và giao thức đánh giá.

**Đầu ra**

- Ma trận đặc trưng, tập huấn luyện và tập kiểm tra.
- Random Forest với toàn bộ đặc trưng, bảng MAE/RMSE, biểu đồ và phân tích sai số.
- Kết quả E0 và E1 nếu thực hiện các đối chứng bổ sung.

## 6. Kiểm định Granger và hoàn thiện

Đề bài gọi Granger là phần nâng cao. Rubric chấm Granger cùng Random Forest trong nhóm 10% của phần chuỗi thời gian.

### 6.1. Chuẩn bị dữ liệu cho Granger

- [x] Giải thích khái niệm Granger causality.
- [x] Chọn các biến đủ độ phủ và liên tục.
- [x] Kiểm định tính dừng của từng chuỗi.
- [x] Biến đổi những chuỗi cần xử lý và kiểm định lại.
- [x] Căn chỉnh các chuỗi về cùng phạm vi ngày.
- [x] Kiểm tra giá trị thiếu và số lượng quan sát hợp lệ.

### 6.2. Thực hiện kiểm định Granger

- [x] Trình bày giả thuyết gốc, giả thuyết đối và mức ý nghĩa.
- [x] Xác định và giải thích cách chọn độ trễ.
- [x] Kiểm định theo hai chiều X → Y và Y → X cho các cặp được chọn.
- [x] Lưu thống kê kiểm định, độ trễ và p-value.
- [x] Ghi rõ quy tắc kết luận khi kiểm định nhiều độ trễ.
- [x] Nếu kiểm định nhiều cặp hoặc độ trễ, cân nhắc hiệu chỉnh nhiều kiểm định bằng Benjamini–Hochberg và lưu kết quả trước, sau hiệu chỉnh.

### 6.3. Trực quan hóa và diễn giải kết quả Granger

- [x] Lập ma trận Granger và vẽ heatmap nếu cần minh họa thêm.
- [x] Xác định quy tắc tạo cạnh và vẽ đồ thị có hướng.
- [x] Phân tích các quan hệ dự báo có ý nghĩa thống kê, gồm quan hệ một chiều và hai chiều.
- [x] Thảo luận khả năng dùng biến bổ trợ trong dự báo đa biến.
- [x] Giải thích giới hạn của kiểm định và diễn giải kết quả trong phạm vi quan hệ dự báo theo độ trễ.

### 6.4. Kết quả và thảo luận

- [x] Tổng hợp kết quả EDA và lý do chọn biến đích trong notebook.
- [x] Tổng hợp kết quả nội suy và kiểm định tính dừng.
- [x] Tổng hợp kết quả phân rã và phát hiện dị thường.
- [x] Tổng hợp kết quả trích đặc trưng và dự báo Random Forest.
- [x] Tổng hợp kết quả Granger.
- [x] Phân tích sự đánh đổi giữa các kỹ thuật và giải thích các kết quả khác dự kiến.
- [x] Đề xuất quy trình tiền xử lý cho bộ dữ liệu và trình bày giới hạn.
- [x] Hoàn thiện phần chuỗi thời gian trong `book/report.md`.

### 6.5. Rà soát notebook

- [x] Kiểm tra thứ tự các phần, tên biến, import và dependencies.
- [x] Dọn các ô thử nghiệm và code dư thừa.
- [x] Kiểm tra chú thích code, cấu hình thí nghiệm và khả năng tái lập.
- [x] Đảm bảo mỗi kỹ thuật có lý thuyết, công thức khi phù hợp và code triển khai.
- [x] Lưu kết quả số trong biến Python và hiển thị các kết quả cần đọc.
- [x] Viết nhận xét kết quả của từng kỹ thuật bằng Markdown.
- [x] Kiểm tra tiêu đề, đơn vị, nhãn trục và chú thích biểu đồ.
- [x] Đối chiếu kết quả notebook với báo cáo.
- [x] Kiểm tra đường dẫn dữ liệu và hướng dẫn chạy.

### 6.6. Chạy lại và kiểm tra Jupyter Book

Xem [checklist tổng thể của đồ án](master_checklist.md) để theo dõi các bước hoàn thiện báo cáo, kiểm tra khả năng tái lập và nộp bài cho cả hai chương.

- [x] Khởi động lại kernel và chạy notebook từ đầu.
- [x] Kiểm tra lỗi, giải thích warning có ảnh hưởng và lưu đủ output.
- [x] Cập nhật dependencies và phiên bản môi trường.
- [x] Kiểm tra README có tên, MSSV, mô tả dữ liệu, nguồn tải và hướng dẫn cài đặt, build book.
- [x] Kiểm tra notebook có thể chuẩn bị dữ liệu từ nguồn tải công khai theo hướng dẫn.
- [x] Build Jupyter Book ở chế độ execute.
- [x] Kiểm tra nội dung chương chuỗi thời gian trong artifact local, gồm kết quả, bảng, hình và liên kết.
- [ ] Commit và push các thay đổi cần nộp.
- [ ] Kiểm tra bản Jupyter Book công khai trên GitHub Pages sau khi triển khai.
- [ ] Nộp liên kết Jupyter Book công khai trên Moodle.

**Đầu ra**

- Ma trận Granger và đồ thị có hướng.
- Notebook, báo cáo và Jupyter Book có thể chạy lại và kiểm tra.

## Điều kiện hoàn thành

- [x] Đủ các kỹ thuật EDA và tiền xử lý trong đề bài, kèm so sánh định lượng.
- [x] Hoàn thành kiểm định tính dừng và phân rã STL.
- [x] Hoàn thành phát hiện dị thường và ma trận đặc trưng.
- [x] Hoàn thành Random Forest và Granger, kiểm tra rò rỉ dữ liệu trong dự báo.
- [x] Hoàn thiện lý thuyết, công thức, code, kết quả và nhận xét cho từng kỹ thuật.
- [x] Hoàn thiện báo cáo so sánh, thảo luận và hạn chế.
- [x] Notebook chạy lại từ đầu và book build local có đủ kết quả.
- [ ] Kiểm tra phiên bản công khai trên GitHub Pages sau khi được phép triển khai.
