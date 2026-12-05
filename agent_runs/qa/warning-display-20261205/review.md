# Ẩn cảnh báo trong hai notebook

Theo yêu cầu, đã thêm cấu hình ẩn warning Python ở đầu cả hai notebook. Nhánh
Text đặt `HF_HUB_VERBOSITY=error` trước khi import Hugging Face và đặt mức logger
tương ứng để không hiện cảnh báo thiếu token. Lỗi thực thi vẫn được giữ.

Output trên đĩa đã bỏ 20 lượt cảnh báo tại bốn cell: Text 139 có hai lượt;
Temporal 92 và 164 mỗi cell một lượt; Temporal 166 có 16 lượt. Dòng tiến độ tải
trọng số được giữ. Không đổi số liệu, hình, bảng, bộ đếm hoặc code tính toán.
Bản sao notebook/output gốc nằm trong docs không đưa lên Git; các biên nhận
MCP và manifest trước đó vẫn giữ nguyên.

[Đối chiếu hiển thị](display-edit.json) xác nhận rằng bỏ phần cấu hình mới thì
hash code khớp trước sửa, còn output ngoài cảnh báo không đổi. Các phép kiểm
tra nhỏ xác nhận warning bị ẩn, logger ERROR vẫn hiện và các đoạn chủ động thu
warning nội bộ vẫn thu được. Cấu hình đã được áp dụng qua cell tạm trong hai
kernel MCP; các cell tạm sau đó đã xóa. Không chạy lại các phân tích.

[Manifest hiện tại](presentation-manifest.json) nhận diện bản sau chỉnh hiển
thị. Nó không phải biên nhận chạy toàn bộ notebook. Source khác bản MCP đã
nghiệm thu ở đúng phần cấu hình hiển thị; số liệu vẫn thuộc lượt chạy đó.

Trước chỉnh, tab Text có hai output lỗi mới từ thao tác thực thi sau lượt
nghiệm thu; snapshot trước sửa giữ lại cả hai. Khi thay source cell chuẩn bị,
VS Code đã xóa output cũ của riêng cell đó. Cell `text-lengths` vẫn có lỗi
`NameError: name 'plt' is not defined`; bộ lọc không xử lý output loại error.
Các tab đang mở còn giữ output trong bộ nhớ, có thể chưa phản ánh phần cảnh
báo đã dọn trên đĩa. Không phục hồi toàn bộ tab để tránh mất thay đổi output
chưa lưu của người dùng.
