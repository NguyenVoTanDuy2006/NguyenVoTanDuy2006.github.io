# Human Review

QA chỉ còn một mục nhỏ cần người dùng đánh giá. Các gate C.1–C.6 đã qua kiểm định.

## HR-C6-01 — Khả năng truy cập một số nguồn MoD

- **Gate và tiêu chí:** C.6, dòng 1271 trong [Quality & Book](../../Quality%26Book.md).
- **Vị trí:** các liên kết `mod.gov.ua` trong notebook Temporal và trang báo cáo.
- **Bằng chứng:** QA đã mở 39 URL ngoài bằng browser. Năm trang MoD trả nội dung Cloudflare báo IP hiện tại bị chặn theo vùng; URL không trả trang 404. Kết quả được lưu trong [browser audit](C6_external_link_browser_audit_20261203.json).
- **Lịch sử kiểm tra:** Orca browser đã mở từng URL; QA thử thêm một browser khác nhưng các trang MoD vẫn không truy cập được. Những liên kết còn lại hiển thị nội dung. Link ArmyInform được xác nhận bằng browser khác sau lỗi HTTP/2 ở Orca.
- **Mức độ ảnh hưởng:** Minor. Người đọc từ một số vùng có thể không mở được nội dung của năm bài viết. Điều này không thay đổi snapshot dữ liệu, phép tính hoặc kết quả được báo cáo.
- **Lý do chuyển sang Human Review:** nội dung bị giới hạn bởi chính sách vùng của website nguồn. QA không thể xác nhận khả năng truy cập của người đọc ở mọi nơi.
- **Phương án đề xuất:** mở năm link từ browser thông thường. Giữ nguyên nếu đọc được; nếu không, chọn bản lưu trữ hoặc nguồn chính thức khác có thể truy cập ổn định.
- **Quyết định của người dùng:** _Chưa có._
- **Ghi chú hoặc yêu cầu sửa:** _Để trống cho người dùng._
