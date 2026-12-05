# Chạy lại hai notebook sau ba sửa lỗi

Temporal hoàn tất **58/58 code cell**, Text hoàn tất **66/66**, không có output
loại error. Cả hai chạy qua MCP sau yêu cầu restart kernel và xác nhận ready ở
generation 2. Bộ đếm thực tế là 1–58 và 1–66; không sửa bộ đếm để tạo bằng chứng.
Output, hình và metadata thực thi đã lưu vào notebook.

| Notebook | Execution Id | Thời gian lượt MCP | Kết quả |
|---|---|---:|---|
| Temporal | `239ef26c-0269-49c4-9ba8-524a3398d8ca` | 96,862 giây | 58/58 thành công |
| Text | `6c0ad409-34a4-45f1-b6a5-01034cd3f6f2` | 1.718,282 giây | 66/66 thành công |

Đây là thời gian toàn lượt do MCP ghi, gồm các phân tích và phép thử. Nó khác
thời gian fit/transform đặc trưng trong bảng chi phí của báo cáo. MiniLM dùng
lại embedding cache hợp lệ; không có thời gian encode mới để báo như một phép
đo từ cache trống.

## Đối chiếu kết quả sau sửa

- Temporal: JSON kết quả khớp hoàn toàn lượt trước. Cả năm phương pháp ở đoạn
  liên tục có đủ 82/82 ngày chung và được kiểm định Ljung–Box. Kiểm tra hồi quy
  riêng xác nhận thiếu điểm đầu/cuối thì bỏ kiểm định, giữ Q/p không xác định.
- Text: cả 12 hàng ablation khớp lượt trước dù đầu vào được tạo lại toàn bộ.
  Hàng bỏ HTML đạt Macro F1 0,916281; không có căn cứ từ lỗi tái sử dụng đầu vào
  để bác bỏ số đã báo cáo. Giới hạn về wrapper/nhãn và thay đổi parser vẫn được
  nêu trong báo cáo, và ablation không được dùng chọn lại cấu hình.
- OOF: 45.000 Id/vị trí duy nhất, nhãn thật khớp train, mỗi fold 15.000 câu;
  Macro F1 gộp 0,752577. Các chỉ số outer/inner/morphology đã được đối chiếu.
- Valid: Macro F1 E0/E1/E2 lần lượt là 0,689656/0,752493/0,681866. Các kết quả
  khoa học không đổi; chỉ thời gian trích xuất đặc trưng thay đổi: E0 10,098
  giây, E1 7,704 giây. Notebook và báo cáo đã cập nhật hai thời gian này.

## Bằng chứng

- Biên nhận MCP [Temporal](temporal-execution.receipt.json) và
  [Text](text-execution.receipt.json), cùng [quan sát kernel](kernel-observations.json).
- Snapshot [Temporal](temporal-mcp-snapshot.json)/[Text](text-mcp-snapshot.json):
  giữ source, metadata và output; riêng payload ảnh trong bản rút gọn thay bằng
  SHA-256 và số byte. Snapshot đầy đủ giữ riêng trong docs không đưa lên Git;
  notebook vẫn có hình gốc. Chỉ tiền tố đường dẫn máy/kernel trong cảnh báo
  được ẩn, nội dung cảnh báo và số đo giữ nguyên.
- [Manifest trước chạy](pre-run-manifest.json) và
  [đối chiếu sau chạy](after-run-observation.json): code, module, lockfile và dữ
  liệu khớp. Hash toàn notebook nhận diện bản sau lưu output; hash khớp và bộ
  đếm liên tục tự chúng chưa chứng minh kernel sạch.
- [OOF](text-oof-validation.json), [ranh giới fold](text-fold-boundaries-validation.json),
  [mẫu hình học](text-geometry-validation.json), [kiểm tra cuối](final-validation.json).
- [20 test hồi quy trước chạy](../review-followup-20261205/validation.json):
  source thí nghiệm không đổi sau đó, ngoài nhận xét Markdown. Mọi file bằng
  chứng cũ được giữ nguyên; quan sát mới ghi sang thư mục này.

README, trang tái lập và báo cáo đã đồng bộ với lượt chạy mới. Không còn cell
sửa hoặc export chờ chạy. Chưa build Book, commit hoặc push trong lượt này.
