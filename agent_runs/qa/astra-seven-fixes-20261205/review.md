# Sửa bảy phát hiện của Astra medium

Đã sửa cả 4 P2 và 3 P3. [Astra medium tái kiểm tra](astra-medium-rereview.md)
xác nhận bảy mục đã đóng và không còn lỗi chặn phát hành trong phạm vi review.

Các sửa đổi làm rõ cách chọn APC trên 60% ngày đầu, bỏ tám biến cấu hình không
được dùng và giới hạn OOF cho quy trình chọn cấu hình TF-IDF. README phân biệt
render-only, execute có cache và thực thi mới sau khi cất cache cũ. Bảng F1 có
E0/E1/E2 cùng hai chênh lệch; thời gian trong báo cáo được gắn với lượt đo CLI.
Hai hình EDA có liên kết bản lớn; bảng Granger chính giữ 32 dòng và đưa kết luận
về cạnh cặp biến, trước bảng chi tiết.

## Kiểm tra

- [20 kiểm tra hồi quy và kiểm tra tĩnh](validation.json) đều đạt. Source của
  module tính toán, lockfile và dữ liệu thô khớp với lượt execute đã nghiệm thu.
- [Năm cell setup/hình/bảng](targeted-display-receipt.json) chạy riêng qua MCP.
  Text dùng số đo CLI đã lưu để trình bày lại; không huấn luyện lại mô hình.
  Bộ đếm là bộ đếm thực tế của các lần chạy riêng, không phải một lượt toàn bộ mới.
- Build render-only với `--strict` trả mã 0; không tạo execute cache mới.
  [Log](render.log) còn thông báo từ template/Node, không có lỗi notebook hoặc
  citation chưa giải quyết. Ký hiệu `@Override` trong Markdown đã được đặt trong
  code span để MyST không đọc thành citation.
- [Kiểm tra HTTP](html-check.json) xác nhận năm route và hai PNG trả 200.
  [Review desktop độc lập](browser-evidence.json) kiểm tra các trang bị ảnh hưởng,
  hai hình lớn và hai bảng chính. Phạm vi không bao gồm mobile hay mọi URL ngoài.
- [Manifest sau sửa](presentation-manifest.json) nhận diện source hiện tại.
  Các manifest và biên nhận thực thi lịch sử được giữ nguyên.

Việc commit, push và xác nhận deploy được thực hiện sau biên bản này; không
suy ra trạng thái GitHub Pages từ kết quả build local.
