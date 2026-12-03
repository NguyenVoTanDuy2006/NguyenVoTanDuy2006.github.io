# Part B — Silhouette theo lớp

**ID:** B-OPEN-854  
**Trạng thái:** PENDING thực thi tuần tự và QA độc lập. Notebook đã có hai ô bổ sung. Checklist chưa đổi.

**Câu hỏi.** Một silhouette trung bình gần 0 có che khuất lớp có độ chồng lấn khác nhau trong không gian đặc trưng truyền thống không?

| Phương án | Tiêu chí và bằng chứng |
|---|---|
| Tính theo lớp từ ma trận đánh giá đã dùng | Giữ chung 600 mẫu, cùng nhãn, metric cosine và đặc trưng gốc. Ô `d692f770` ở chỉ số 53 báo 200 mẫu mỗi lớp, không có hàng 0 ở tập nội bộ và lưu mean silhouette cho 5 biểu diễn. |
| Dùng mean đã lưu, tọa độ t-SNE hoặc cache MiniLM | Mean tổng hợp không xác định mean từng lớp. Tọa độ t-SNE và vector MiniLM thuộc các không gian khác với 5 biểu diễn truyền thống. |
| Tính lại các biểu diễn trước lượt chạy tích hợp | Lặp lại bước fit/transform, kể cả Word2Vec. Điều này nằm ngoài ngân sách của lượt rà soát hiện tại. |

**Quyết định.** Dùng lại ma trận đánh giá khi có trong kernel của lượt chạy tuần tự. Lượt rà trước đó dùng Jupyter MCP `list_variables` và không tìm thấy `eval_matrices` hay `probe_labels` trong kernel khi ấy. Không tìm thấy cache ma trận truyền thống trong `data/interim` hoặc `outputs`. Vì vậy chưa có số liệu theo lớp để báo cáo.

**Triển khai.** Thêm hai ô ngay sau `d692f770` trong mục biểu diễn truyền thống:

- `text-silhouette-per-label-notes` (Markdown, chỉ số 54) giải thích cách đọc trung bình theo nhãn thật.
- `text-silhouette-per-label` (mã, chỉ số 55) dùng năm ma trận trong `eval_matrices`, lọc đúng `probe_positions`, chuẩn L2 như cũ và gọi `silhouette_samples(..., probe_labels, metric="cosine")` trên đặc trưng gốc. Ô tính trung bình theo nhãn và đối chiếu trung bình có trọng số số mẫu với `space_summary["Silhouette nhãn"]` ở `rtol=1e-6`, `atol=1e-8`. Phần bổ sung tính khoảng cách cho năm biểu diễn trên mẫu chung tối đa 600 dòng và không fit lại mô hình.

**Bước tiếp theo.** Chạy ô bổ sung trong lượt Jupyter MCP tuần tự đã phối hợp, sau khi ô `d692f770` tạo các ma trận. QA độc lập cần kiểm tra đúng mẫu, bảng năm biểu diễn và điều kiện kiểm tra trung bình có trọng số trước khi MAIN đánh dấu dòng 854. Log `agent_runs/qa/mcp-clean-rerun-text-20261201.log` ghi 104,2 giây cho ô tiền nhiệm trong lượt trước, chưa tính các bước chuẩn bị.

**Giới hạn và downstream.** Bảng theo lớp mô tả nhóm 200 mẫu trên mỗi nhãn và khoảng cách cosine. Không dùng kết quả này để chọn pipeline, thay đổi giao thức hoặc suy ra hiệu năng trên valid.

**Xác minh tĩnh.** `nbformat.validate`, kiểm tra AST và `git diff --check` đạt. So sánh JSON khi thêm ô xác nhận các ô cũ và metadata được giữ nguyên. Có 24/25 ô mã có kết quả đã lưu. Ô `text-silhouette-per-label` có execution count `None` và 0 output.

| Nội dung | SHA-256 |
|---|---|
| Notebook hiện tại | `0665e87699ce06a9e1f44b48eab33bba3fe3e5c7627ec843d03931892b5ca9fb` |
| Mã nguồn các ô mã theo thứ tự | `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| Markdown `text-silhouette-per-label-notes` | `d17b5d614327a7b795b76bb4d2d7d82ac640f2939fbb466203fce1ec22f0585a` |
| Mã `text-silhouette-per-label` | `4f6cf53a45790805c9f4f45098d6da5309ec82009fa64f893e2a70be1c5fee68` |
