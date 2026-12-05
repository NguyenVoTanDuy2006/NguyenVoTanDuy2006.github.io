# Kiểm định sau sửa thí nghiệm ngày 05/12/2026

Hai notebook đã có output MCP theo giao thức mới. Lượt tiếp tục chỉ sửa phần
nhận xét, báo cáo và bằng chứng, không chạy lại thí nghiệm. Có 66 code cell Text
và 58 code cell Temporal; tất cả có trạng thái thành công trong snapshot cuối,
không có output loại error. Một số cảnh báo hiển thị/thư viện còn nguyên; chỉ
tiền tố đường dẫn máy và kernel được ẩn.

## Đối chiếu tám nhận xét

| Nhận xét | Xử lý và bằng chứng | Giới hạn còn lại |
|---|---|---|
| Valid từng tham gia khảo sát tokenizer | Hàm lựa chọn chỉ dùng train; OOF đủ 45.000 Id, mỗi câu một dự đoán; kiểm tra outer/inner/morphology rời nhau | Valid đã từng được khảo sát; không gọi là test độc lập. OOF cũng chưa xóa lịch sử thiết kế đã xem corpus |
| Temporal chọn target bằng toàn kỳ | Khóa 12 biến theo schema và chọn trên 978 ngày đầu; hai ứng viên là xe/xe bồn và APC, target APC; thay 40% cuối giữ nguyên lựa chọn | Quy tắc sửa sau khi đã biết dữ liệu; snapshot vẫn hiệu chỉnh hồi cứu |
| Ljung–Box không có lag ngày trên mask MCAR | Tách ba mask MCAR và đoạn liên tục 82 ngày có neo; kiểm tra lịch liên tục trước phép thử theo ngày | Kết quả đoạn thiếu chỉ áp dụng cho đoạn đã thử, không đại diện mọi khoảng trống |
| N1 làm mất cú pháp kỹ thuật | Thêm bảo vệ token, kiểm tra ví dụ bắt buộc và ablation; giữ @Override ở 450/450 câu và #import ở 7/7 câu được rà | Retention mã lỗi/exception chỉ 64,47%; regex/parser chưa giữ mọi cú pháp. Bỏ bảo vệ tăng F1 nhưng vi phạm điều kiện kỹ thuật |
| Punkt chịu tác động của việc bỏ dấu câu | Đối chứng cùng chuẩn hóa, chỉ khác dấu kết câu; 8.100/9.000 tài liệu đổi số câu; OOV đếm từng lượt câu với mẫu số riêng | Chưa có nhãn ranh giới để đo độ chính xác phân đoạn |
| Granger chưa qua chẩn đoán | Giữ đủ 32 hướng cho 16 đặc tả, likelihood cùng ngày, BH cả family và gate dừng/ổn định/phần dư | Cả hai hướng có 0/16 đặc tả đủ điều kiện, nên chưa xác nhận quan hệ Granger |
| Thiếu độ nhạy và đối chứng từng nhóm | Có ba seed MCAR, ba cửa sổ dự báo với persistence, tám RF, nhiều ngưỡng/seed detector, 12 hàng chuẩn hóa, ba mẫu hình học | Một snapshot và số phép thử hữu hạn; chưa kiểm tra mọi tương tác hoặc có nhãn chuẩn cho dị thường |
| README/receipt/source lệch phiên bản | README, trang tái lập và report dùng trạng thái/kết quả mới; lưu snapshot, hash nguồn và đối chiếu riêng; giữ biên nhận 03/12 làm lịch sử | Không dùng bộ đếm hoặc hash khớp để khẳng định một lượt kernel sạch liên tục |

## Kết quả cần đọc cùng giao thức

Text chọn N1 bảo toàn/S1/M0/TF-IDF 1–2. Macro F1 nội bộ E1 là 0,7503, ngoài fold
gộp là 0,752577 và valid là 0,752493. Ba outer fold đều chọn S0, nên OOF đánh
giá quy trình lựa chọn, không phải riêng cấu hình S1 cuối. E0/E1 khác cả chuẩn
hóa và stop words. Điểm valid cũ 0,7606 không thuộc pipeline hiện tại.

Ablation bỏ HTML đạt Macro F1 nội bộ 0,9163, riêng LQ_EDIT 0,9930. Wrapper HTML
gắn chặt với nhãn trong EDA; bỏ HTML còn đổi parsing/cờ code. Báo cáo không quy
toàn bộ mức tăng cho thẻ HTML hoặc đưa hàng này trở lại chọn cấu hình sau khóa.
E1 chỉ được gọi là cấu hình được chọn trong ba pipeline chính.

Temporal: tuyến tính đứng đầu ba mask MCAR, forward fill đứng đầu đoạn liên tục.
RF đầy đủ giảm MAE so với RF lag ở 80/20 nhưng không ở hai cửa sổ trước. Trong
ablation 80/20, RF lag+rolling có MAE thấp nhất; không có mô hình thắng mọi kỳ.

## Bằng chứng

- [Quan sát thực thi](execution-observations.json): metadata từng cell từ snapshot
  MCP thật; ghi riêng lượt Text bị ngắt và lượt chạy tiếp.
- [Kiểm tra OOF](text-oof-validation.json) và [ranh giới fold](text-fold-boundaries-validation.json):
  đối chiếu dự đoán, Id, nhãn và chỉ số đã xuất.
- [Mẫu hình học](text-geometry-validation.json): ba mẫu đủ 600 Id, 200 mỗi lớp;
  500 cặp trong lớp và 500 cặp khác lớp cho mỗi seed.
- [Kết quả Text](text-results.json), [Temporal](temporal-results.json): sao chép
  từ JSON do cell export MCP ghi, không tự điền số thí nghiệm.
- [Kiểm tra cuối](validation.json), [log 15 test](unittest.log): nbformat/AST,
  kiểm tra biên bổ sung, đối chứng hash sai và `git diff --check`.
- [Manifest cuối](handoff-manifest.json), [đối chiếu](after-run-observation.json):
  code, module và dữ liệu khớp. Manifest cuối được lập sau debug, không phải
  bằng chứng đăng ký trước; [manifest đầu](handoff-manifest-v1.json) được giữ riêng.

Snapshot đầy đủ có ảnh được giữ trong vùng docs không đưa lên Git; notebook vẫn
chứa ảnh gốc. Snapshot công khai thay payload ảnh bằng hash, giữ metadata thực
thi và ghi rõ phép ẩn đường dẫn. Lượt tiếp tục chưa dựng Book, commit hoặc push.
