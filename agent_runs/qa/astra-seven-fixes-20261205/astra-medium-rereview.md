# Astra medium — tái kiểm tra bảy phát hiện trước phát hành

**Đã đóng 4/4 P2 và 3/3 P3. Có thể phát hành trong phạm vi đã review.** Reviewer độc lập đã đối chiếu mã và tài liệu hiện tại, các output đã lưu và HTML render lại trên Orca Browser ở 1440 × 900. Đã mở bốn trang bị ảnh hưởng gồm Temporal, Text, báo cáo và tái lập.

| Phát hiện | Trạng thái | Bằng chứng sau sửa |
|---|---|---|
| P2 · Chọn target | Đóng | Temporal §1.11.5–6 và §5.1 cùng ghi 978 ngày đầu, xe/xe bồn 99,2843%, APC 99,1820%, pháo 98,5685%. APC là target. Rolling mô tả toàn kỳ. Lịch sử từng xem toàn kỳ đã được ghi riêng. |
| P2 · Cấu hình forecast và VAR | Đóng | Cell đầu Temporal và trang tái lập dẫn về hàm thực thi. RF dùng 300 cây, leaf 5, một luồng. Lưới VAR có lag 6/14/21/28 và adjusted whiteness ở lag 33. Các biến cấu hình lỗi thời đã được bỏ. |
| P2 · Phạm vi OOF | Đóng | Text, báo cáo, README và trang tái lập giới hạn 0,752577 cho lựa chọn cấu hình TF-IDF. Việc so E0/E1/E2 được mô tả riêng vì outer CV chỉ chạy nhánh TF-IDF. |
| P2 · Cache MyST | Đóng | README chỉ cách cất riêng thư mục execute cache đang có với tên mới trước khi build. Có bước xác nhận lượt thực thi từ log và metadata. Hướng dẫn giữ lại checkpoint và embedding cache. |
| P3 · F1 theo nhãn | Đóng | HTML Text hiện cả F1 E0/E1/E2 và hai cột delta. So E1 với E0, bảng hiển thị HQ −0,0001, LQ_CLOSE +0,0802 và LQ_EDIT +0,1084, khớp diễn giải sau làm tròn. |
| P3 · Chi phí | Đóng | HTML Text hiện E0 11,088 giây, E1 6,647 giây và E2 dùng cache. Phần chữ hướng người đọc đến bảng. Báo cáo ghi rõ lượt CLI làm nguồn cho hai số này. |
| P3 · Hình EDA và bảng Granger | Đóng | Chromium tải và giải mã cả hai liên kết PNG ở kích thước 2117 × 1217. Bảng chính có đủ 32 dòng dữ liệu. Sáu cột Cause, Effect, p_BH, interpret, diagnostics_pass, spec vừa khung 702 px. Bảng chi tiết theo sau. |

Năm cell thiết lập và trình bày được thực thi có mục tiêu. Bảng Text dùng lại dữ liệu đo từ CLI. Thay đổi trong lượt này liên quan đến trình bày, xuất ảnh và tài liệu. Bằng chứng huấn luyện và thực thi toàn bộ mô hình thuộc lượt CLI trước. Phạm vi trình duyệt của lần tái kiểm tra là desktop và các trang bị ảnh hưởng. Việc xác nhận GitHub Pages sau deploy thuộc một bước riêng.

[Review ban đầu](../codebook-execute-20261205T151419Z/astra-medium-review.md) · [Biên nhận năm cell](targeted-display-receipt.json) · [Bảng Granger](screenshots/granger-primary.png) · [Bảng F1 và diễn giải](screenshots/text-heldout-f1.png)
