# Kiểm định độc lập Part A

## G2–G3 trên ứng viên ban đầu

- Revision nguồn kiểm tra là `book/time_series/temporal.ipynb` SHA-256 `ff5de2c3f3e89001854dba663f390dfb253c13280241e5b12200618da4245a65`, trên commit nền `9dfdbc45d196d879b465b14392d139e2dff93160` và thay đổi đang thực hiện. Ảnh chụp riêng có 85 cell. Cell được đánh số từ 0 trong bản ghi.
- Lệnh `MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python /tmp/preprocessing-qa.ndQMPr/check-temporal.py` chạy tất cả cell code trong namespace mới và thoát 0. Log `/tmp/preprocessing-qa.ndQMPr/temporal-g2.log`. Qua lượt này xác nhận code thực nghiệm chạy, chưa xác nhận notebook đã qua G4 hay bản HTML cuối.
- G2 **NEEDS_FIX** và G3 **NEEDS_FIX** đối với bản chụp này. Kết quả đã chạy thật. Chỗ giữ nội dung trong cell 68, 72, 75, 77, 81, 84 cần được thay bằng phân tích dựa trên bảng số. Đặc biệt cần nêu giả định Granger không đạt trong phần kết luận.

| Mục | Cell | Bằng chứng kiểm định |
| --- | --- | --- |
| A.1 | 0–64 | Khớp sai phân và cộng dồn trên cả 12 chuỗi, 1.630 quan sát của target, kiểm tra count/min/max và rà vị trí hiệu chỉnh. |
| A.2 | 65–68 | Một MCAR mask, 82/1.630 điểm, tất cả năm phương pháp điền được cả 82 điểm. Tính lại từng MAE/RMSE trực tiếp từ chuỗi khôi phục và ground truth khớp bảng. Linear có MAE 20,851626, RMSE 34,130335, Ljung–Box lag 10 trên thứ tự điểm che p=0,953572. |
| A.3 | 69–72 | ADF, KPSS, PP đều có kết quả. Sai phân bậc hai là phương án duy nhất trong bảng ba kiểm định đồng thuận; lambda Box–Cox 0,04542. So sánh biến động và ACF(1) cùng hạn chế p-value KPSS. |
| A.4 | 73–77 | Phần dư trên cùng 1.624 thời điểm và cùng thang đo, tỷ lệ cộng 0,0499, nhân 0,0520, STL robust 0,0595. Z-score 39 cờ, Isolation Forest 33, STL–MAD 285. Cần giải thích vai trò khác nhau của mô hình cộng theo tỷ lệ phần dư và STL robust để phát hiện điểm lệch. |
| A.5 | 78–81 | Test bắt đầu 26/11/2025, 326 ngày, lag PACF 14. Dùng 3 fixture đổi nhãn hiện tại và các quan sát sau ngày đích, các hàng đặc trưng giữ nguyên. Tính lại từ dự báo căn theo chỉ số nhãn cho E0 (MAE 57,812883; RMSE 77,385756), E1 (147,440731; 197,322632), E2 (154,789505; 206,103333). Hạn chế chọn target dựa trên EDA toàn kỳ và dữ liệu hồi cứu đã có trong thiết kế. |
| A.6 | 82–84 | Hai chuỗi ngày cần sai phân, lag VAR BIC bằng 6, có hướng kiểm định và đồ thị khớp bảng. VAR ổn định nhưng sai số còn tự tương quan (kiểm định whiteness p=4,689×10⁻¹⁵). Hai p-value BH 0,000878 và 0,000258 chỉ có ý nghĩa danh nghĩa trong đặc tả này. |

### Findings

- **MAJOR** A.6, cell 84. Phần nhận xét phải nói rõ phần dư chưa trắng, cạnh danh nghĩa là kết quả thăm dò và bằng chứng chưa đủ để xác nhận quan hệ dự báo hai chiều. Giữ tiêu chí lag BIC ban đầu, mô tả thêm độ nhạy nếu có.
- **MINOR** A.2/A.5, cell 67/80. Matplotlib báo đổi converter khi trộn các lệnh vẽ của pandas và matplotlib trên một trục thời gian. Cần xem hình thực tế trong HTML.
- **MINOR** A.3/A.5, cell 70/79. API ADF dạng tuple và `DatetimeIndex.dayofweek` phát cảnh báo thay đổi API trong tương lai. Đã báo worker.

## G2–G4 trên ứng viên nhánh đã sửa

**PASS** cho Part A trên notebook `book/time_series/temporal.ipynb` SHA-256 `fa7f145efc0cd86597326ebc6491ff8d17105b0e11e378af4729a278e627f854`.

- Đọc lại các cell kết quả 68, 72, 75, 77, 81, 84. Kết quả chính khớp phép tính độc lập. Phần A.6 ghi rõ giả định phần dư trắng không đạt, đánh dấu **INSUFFICIENT_EVIDENCE** cho kết luận xác nhận và chỉ trình bày cạnh danh nghĩa. Luận giải A.3 phân biệt chưa bác bỏ nghiệm đơn vị với bác bỏ tính dừng. Vai trò mô tả của additive và chẩn đoán của STL được nêu rõ.
- Kiểm tra độc lập bằng `nbformat.validate` đối với notebook nhánh và ảnh chụp chạy. Kiểm tra ID, kiểu cell, source, output và execution count của từng cell code khớp chính xác giữa hai tệp. Có 26 cell code thực thi liên tiếp, 0 lỗi cell, 0 stderr cell, 15 hình PNG, 32 output HTML. Hai khác biệt chỉ là Markdown tại cell 4 và 72.
- Bằng chứng kernel sạch do TEMPORAL thực hiện ở `/tmp/individualproject-temporal/execute.log`, notebook thực thi `/tmp/individualproject-temporal/executed.ipynb` SHA-256 `e0911ff2c16092572c1777c6986755002182e91424cd936738497689da1ce9bb`. Lượt QA độc lập không mở kernel qua IPC trong sandbox được, nên đối chiếu mã/đầu ra với ảnh chụp kernel sạch và dùng lần chạy Python độc lập ở trên để tái tính chỉ số. Khởi động kernel và tích hợp hai notebook còn được kiểm ở G5.
- Kiểm tra trực quan các hình MCAR, dự báo và Granger từ output PNG đã lưu. Trục ngày, chú giải, đường dự báo, nhãn chiều của ma trận và hai cạnh hiển thị đầy đủ. Kiểm tra lại trên bản HTML tích hợp ở G5.
- SHA-256 của các CSV chuỗi thời gian vẫn khớp baseline. Snapshot Kaggle hiện có đã được dùng để xác nhận tính tái lập; lịch sử sửa dữ liệu upstream và thời điểm thực sự quan sát được các phiên bản công bố chưa xác minh.
