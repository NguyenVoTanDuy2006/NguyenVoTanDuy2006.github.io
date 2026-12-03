# Part A – Thiết kế thực nghiệm trước khi chạy

Baseline HEAD `9dfdbc45d196d879b465b14392d139e2dff93160`, giữ EDA chưa commit tại thời điểm điều phối. TEMPORAL sở hữu notebook và bằng chứng Part A. MAIN sở hữu cấu hình, báo cáo và checklist.

| ID | Câu hỏi và đối chứng | Tiêu chí và giới hạn |
| --- | --- | --- |
| A.2 | Độ chính xác khi ẩn 5% quan sát theo MCAR, so sánh ffill, linear, poly2, poly3, spline3 | Cùng ngày, seed 42, không ngoại suy nội suy. Xếp theo MAE rồi RMSE, báo coverage và Ljung–Box ở lag 10 trên sai số theo thứ tự điểm bị che. Chỉ mô tả lợi ích nội suy hồi cứu. |
| A.3 | ADF/KPSS/PP trên lũy kế, sai phân bậc 1/2, log và Box–Cox lũy kế dương | α=0,05, dùng đặc tả hằng số chính để kiểm tra dừng quanh mức. ADF AIC, KPSS tự chọn lag, PP bandwidth mặc định. Chọn sai phân ít bậc nhất nếu ba kiểm định đồng thuận. |
| A.4 | So sánh phân rã cộng, nhân, STL và ba bộ gắn cờ | Chu kỳ 7 ngày vì nhịp báo cáo theo tuần, đánh giá bằng ACF sau bỏ mức nền và phổ. Tỷ lệ phương sai phần dư sau dựng lại trên thang gốc và ngày chung. Z-score 3, Isolation Forest (cửa sổ 7 ngày và contamination 0,02), ngưỡng MAD chuẩn hóa 3,5. Giữ dữ liệu khi thiếu căn cứ sửa. |
| A.5 | RF bổ sung lịch, rolling và STL có giảm lỗi so với RF lag-only và dự báo giữ giá trị gần nhất? | 80:20 theo ngày nhãn; tập train chọn p theo PACF trong tối đa 14 ngày. Ngày nhãn dùng thông tin lịch chu kỳ, lịch Ukraine và ngày kỷ niệm 24/02. Mỗi cửa sổ 7/30/90 ngày và STL 90 ngày kết thúc trước ngày nhãn. Dùng protocol one-step với giá trị thực có đến ngày trước. Cùng ngày so sánh, MAE/RMSE, siêu tham số cố định. Đích dùng snapshot hiệu chỉnh hồi cứu như checklist, thiếu vintage lịch sử, target ban đầu được chọn sau EDA toàn mẫu. |
| A.6 | Xe và pháo binh có chứa tín hiệu dự báo trễ hai chiều? | Áp dụng cùng phép biến đổi đầu tiên đạt ba kiểm định cho cả hai biến trong thứ tự sai phân ngày, log1p sai phân ngày, sai phân của mức theo ngày, sai phân của log1p mức theo ngày. VAR BIC đến 14 lags, tối thiểu 1 để chuyển sang kiểm định hướng, Benjamini–Hochberg hai hướng. Quan hệ dự báo tuyến tính có điều kiện. |

QA phản hồi G1 chấp nhận giao thức tổng quát, yêu cầu kiểm tra prefix và ghi rõ tính hồi cứu của nguồn.
