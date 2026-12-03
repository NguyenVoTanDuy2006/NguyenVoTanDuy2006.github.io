# Handoff TEMPORAL – Part A

Baseline HEAD `9dfdbc45d196d879b465b14392d139e2dff93160`, notebook dirty sẵn. Chỉnh sửa trong `book/time_series/temporal.ipynb`. Giữ dữ liệu thô, EDA và target đã thống nhất. Kế hoạch trước khi chạy ở [design.md](design.md). Checklist chính thức do MAIN cập nhật sau QA.

## Bằng chứng theo nhóm

| Nhóm | Kết quả chính và quyết định |
| --- | --- |
| A.1, notebook mục 1 | Đủ 12 biến × 1.630 sai phân, cân bằng với bảng lũy kế đã hiệu chỉnh qua cả sai phân và cộng dồn. Bổ sung thống kê mô tả. Giữ biến mục tiêu `vehicles and fuel tanks` theo EDA đã thống nhất. |
| A.2, notebook mục 2 | Cùng 82/1.630 ngày MCAR, không có điểm thiếu sau điền trong thí nghiệm này. MAE/RMSE lần lượt là 20,852/34,130 (linear), 23,683/39,178 (ffill), 24,013/39,960 (poly2), 24,614/41,084 (poly3), 24,640/41,150 (spline3). Ljung–Box p lần lượt 0,954, 0,823, 0,636, 0,516, 0,507 trên sai số của các điểm che theo thứ tự xuất hiện. Chọn tuyến tính cho khoảng trống hồi cứu tương tự. |
| A.3, notebook mục 3 | Box–Cox λ = 0,045419 trên lũy kế đã hiệu chỉnh. Sai phân bậc hai mới có ba kiểm định đồng thuận (ADF/PP p rất nhỏ, KPSS p > 0,10). ACF(1) giảm từ 0,948 còn −0,354 và độ lệch chuẩn giữa hai cửa sổ 90 ngày đầu/cuối tăng 9,63 → 109,69. Tính dừng quanh mức là mô tả có điều kiện, với dấu hiệu phương sai đổi rõ. |
| A.4, notebook mục 4 | ACF sau bỏ mức nền tại lag 7 là 0,173; tín hiệu tuần chưa nhất quán với phổ. Tỷ lệ phương sai phần dư cùng thang đo và 1.624 ngày chung là 4,99% (cộng), 5,20% (nhân, đầu vào +1), 5,95% (STL robust). Cộng đứng đầu theo tỷ lệ, dùng STL để khảo sát phần dư và đặc trưng lịch sử ở mục 5. Z-score 39 cờ, Isolation Forest 33, STL–MAD 285. Hợp có 303 ngày trên tập chung. Không trùng ngày sai phân CSV âm hoặc correction tại biến đích, giữ cả cờ và quan sát. |
| A.5, notebook mục 5 | Cùng 326 ngày test từ 26/11/2025 đến 17/10/2026, 1.214 ngày huấn luyện, 38 đặc trưng với 14 lag. E0 57,813/77,386, E1 147,441/197,323, E2 154,790/206,103 (MAE/RMSE). Sai số E2 cao hơn E1 4,98%/4,45%. Train max 312, test max 727. E0 phù hợp nhất trên khoảng đánh giá. Kiểm tra prefix ở mốc chia và sau ngày correction; giới hạn là snapshot hồi cứu thiếu vintage cùng việc chọn biến trên EDA toàn mẫu. |
| A.6, notebook mục 6 | VAR(6) chọn qua BIC trên sai phân mức theo ngày, 1.629 quan sát. BH p = 0,000878 xe → pháo và 0,000258 pháo → xe, với whiteness p = 4,689e−15. Ma trận và cạnh danh nghĩa, không đủ bằng chứng xác nhận quan hệ dự báo. Không dùng pháo binh làm đặc trưng RF từ kết quả này. |

## Chạy và kiểm tra

- Python 3.12 qua `.venv`. Dữ liệu Ukraine theo [manifest dự án](../../dataset_snapshot.md).
- Lần đầu `NotebookClient` dùng kernel Python 3 mới trên TCP, hoàn thành 26 ô code. Chỉnh các call tạo cảnh báo của pandas, statsmodels và Matplotlib, diễn giải Granger theo QA, kiểm tra đủ hai tệp dữ liệu trước khi chạy.
- Sandbox mặc định không cho ZMQ bind TCP hoặc IPC. Chạy worker đã được cho phép ngoài sandbox.
- G2/G3 có phản hồi của Independent QA. G4 chờ Independent QA xác nhận snapshot mới. Clean build và đối chiếu báo cáo thuộc G5, do MAIN điều phối.

### Snapshot chuyển QA

- SHA-256 notebook: `fa7f145efc0cd86597326ebc6491ff8d17105b0e11e378af4729a278e627f854`.
- Lần xác minh cuối dùng `nbclient.NotebookClient`, kernel `python3` mới qua IPC, cwd `book/time_series`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, timeout 180 giây mỗi cell. Tiến trình trả mã 0. Đủ 26 ô code chạy theo thứ tự 1–26, không có output lỗi hoặc stderr từ cell. Có cảnh báo IPC khi tiến trình cha đã kết thúc và kernel con tự đóng.
- Bảng số trong hai lần chạy với kernel mới giống nhau. Báo cáo máy tạm ở `/tmp/individualproject-temporal/execute.log` và `/tmp/individualproject-temporal/metrics.json` (SHA-256 `4170c2172cf04d2aa0d4145cddb5c72f7c295a246205fda881d52a5dc9baca12`).
- Với môi trường có quyền bind socket nội bộ, có thể chạy `uv run --locked jupyter execute book/time_series/temporal.ipynb --kernel_name=python3 --timeout=180` từ thư mục gốc. Lần xác minh này dùng API của cùng công cụ `nbclient` để lưu và so riêng số liệu giữa hai lần chạy.
- Sau khi chèn output, tôi chỉ sửa diễn giải ADF và ghi chú đối chiếu cặp snapshot trong Markdown. Kiểm tra Markdown không làm thay đổi mã đã thực thi.
