# Sửa ba lỗi sau rà soát

Đã sửa code và hướng dẫn, thêm kiểm tra hồi quy; chưa chạy lại các cell thí
nghiệm sau bản sửa này. Bằng chứng của lượt MCP trước được giữ nguyên.

| Vấn đề | Cách sửa | Kiểm tra |
|---|---|---|
| Audit ghi đè biên nhận đang được dẫn | Script tạo file bằng chế độ độc quyền và từ chối đường dẫn đã tồn tại. Hướng dẫn ghi mỗi lần kiểm tra vào file mới trong `/tmp` | Test tái hiện ghi đè trước sửa; sau sửa giữ nguyên byte của file cũ. Khi ghi sang file mới, kết quả lệch hash vẫn được lưu và trả mã lỗi 1 |
| Ablation giữ đầu vào sau lần chạy bị ngắt | Tạo lại cả N1 đầy đủ, N0, legacy và mọi hàng bỏ bước khi vào cell. Chỉ giữ cache token theo chuỗi khớp hoàn toàn | Test chạy cell với các hàng cũ trong bộ nhớ và dữ liệu hiện tại khác chúng; sau sửa mọi hàng dùng đúng đầu vào hiện tại, kể cả khi lựa chọn chính là N0 |
| Đoạn che thiếu điểm biên vẫn qua Ljung–Box | Chỉ gọi Ljung–Box theo ngày khi `common.equals(series.index[mask])`; nếu thiếu ngày, ghi `incomplete masked interval` và để Q/p không xác định | Test che 82 ngày nhưng chỉ còn 81 ngày chung, lần lượt thiếu điểm đầu/cuối. Cả hai đều bỏ kiểm định; đối chứng đủ 82 ngày vẫn chạy |

[Log test](unittest.log) xác nhận 20 test đạt. Có log RED/GREEN riêng cho
[audit](audit-red.log), [ablation](ablation-red.log) và [Ljung–Box](lb-red.log).
Các test chạy bằng môi trường tạm cài offline đúng `uv.lock`; `.venv` của dự án
không bị thay. [Kiểm tra cuối](validation.json) ghi nbformat, AST, các cell chờ
chạy và xác nhận 17 file bằng chứng cũ không đổi.

## Trạng thái MCP và output

MCP đã kết nối đúng workspace. Hai notebook xuất hiện với kernel IndividualProject
ở trạng thái idle. Kiểm tra trực tiếp kernel Text xác nhận chưa có `train`,
`full_train`, `parsed_train`, `selected_config` hoặc `nested_result`, và NumPy
chưa được nạp. Cell kiểm tra tạm đã xóa. `.venv` hiện chỉ có nhóm dựng Book,
thiếu thư viện phân tích; kernel mới chưa thể chạy ngay cell ablation riêng lẻ.

Đã xóa output/count và metadata thực thi cũ của đúng bốn cell:

- Text cell 151 `normalization-controlled-ablation`, rồi cell export 161
  `c_e71faead756e4ffcaaa59380eda569b7`.
- Temporal cell 92 `temporal-imputation-sensitivity`, rồi cell export 176
  `c_654e1e427d1b4a1a81e2b3e59b4bc857`.

Các code cell khác giữ nguyên source, output và bộ đếm so với bản trước sửa.
Nếu kernel không còn biến, cần chuẩn bị môi trường và chạy các phần phụ thuộc
theo [hướng dẫn tái lập](../../../book/reproducibility.md). Bản sửa này chưa có
output MCP mới để nghiệm thu; [manifest bàn giao](handoff-manifest.json) ghi
source đang chờ chạy, không chứng minh đã thực thi.

Điểm ablation 0,9163 vẫn được giữ như kết quả của lượt trước; chưa có bằng chứng
rằng lỗi tái sử dụng đã làm sai lượt đó. Bảng nội suy đã lưu có đủ 82/82 ngày
chung cho cả năm phương pháp ở đoạn liên tục, nên trường hợp thiếu điểm biên
được tái hiện bằng test, không bị gán ngược cho kết quả cũ. README và báo cáo
ghi rõ phiên bản kết quả. Không build, commit, push hoặc ghi đè bằng chứng cũ.
