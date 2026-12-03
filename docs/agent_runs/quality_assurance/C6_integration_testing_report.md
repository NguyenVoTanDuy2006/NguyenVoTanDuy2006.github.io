# C.6 Integration Testing & Quality Validation

**Trạng thái: PASS, 151/151 tiêu chí.** QA kiểm định ứng viên đã chạy sạch, output đã lưu, báo cáo đã đối chiếu và Book đã được triển khai. Checklist chỉ được tick sau khi đối chiếu các bằng chứng dưới đây.

## Phạm vi và phiên bản

- Temporal: `book/time_series/temporal.ipynb`, SHA-256 `99f709b9716cf8c35231cbb7676f395c78b172b8703a62ab0871b55f26be468c`.
- Text: `book/text/text_preprocessing.ipynb`, SHA-256 `a115accd52ff58e4d6760fcd2983fc197e09ef15b22eea02f346e303aa74a37a`.
- Báo cáo: `book/report.md`, SHA-256 `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`.
- Nguồn được thực thi tại commit `74041adf718dee18bb4cfca67514437363178f8f`. Các commit sau chỉ cập nhật trạng thái, báo cáo QA và bằng chứng triển khai; không sửa code khoa học hoặc output notebook.

## Kết quả kiểm định

Người dùng đã cho phép chạy Book với `--execute`. Lệnh `uv run --locked jupyter book build --html --execute --execute-parallel 1 --strict` chạy hai notebook trong kernel mới và thoát 0 sau 1.001,06 giây. Temporal hoàn thành trong khoảng 34 giây; Text mất khoảng 15 phút. QA xác nhận output không có cell error, execution count theo thứ tự và nội dung khớp MyST execution cache. Mức `VmHWM` đo được là 329,9 MiB cho Temporal và 3.977,4 MiB cho Text.

Sau khi lưu output, `uv run --locked jupyter book build --html --strict` thoát 0 và dựng đủ bốn route. Không có notebook cell nào chạy trong lượt render này. Hash các route JSON khớp notebook đã lưu. Các số trong báo cáo vẫn khớp output; khác biệt duy nhất là hai thời gian đo trong Text, vốn không được báo cáo như kết quả cố định.

Năm ô EDA Text được thực thi cùng notebook trong Python kernel với dữ liệu local đã khôi phục. QA chấp nhận cách chạy tích hợp này cho mục 1155; không trích xuất cell để chạy riêng. Bằng chứng nằm trong [execute receipt](../../../agent_runs/qa/c6-execute-final-20261203/receipt.json), [saved output record](../../../agent_runs/qa/c6-execute-final-20261203/saved_outputs.json) và [đánh giá độc lập](C6_final_execute_audit_20261203.md).

QA mở 39 URL ngoài khác nhau trên bốn route đã render. 33 trang tải được; năm trang Ministry of Defence of Ukraine trả trang Cloudflare từ chối truy cập theo vùng; link ArmyInform gặp lỗi HTTP/2 ở Orca nhưng tải được bài viết trong một browser khác. Không URL nào dẫn tới trang 404. Kết quả từng URL nằm trong [browser audit](C6_external_link_browser_audit_20261203.json). Hạn chế truy cập năm trang được ghi ở [Human Review](human_review.md).

Commit `74041adf718dee18bb4cfca67514437363178f8f` chứa hai notebook với output đã lưu và báo cáo khớp số liệu. QA đối chiếu blob GitHub với notebook đã kiểm tra. Workflow Pages chạy thành công trên commit đó; các route trang chủ, Temporal, Text và báo cáo mở được công khai. Ảnh/chỉ số trang được ghi tại [production route audit](D3_public_routes_browser_audit_20261203.json). Trang README trên GitHub cũng đã qua kiểm tra desktop.

Lệnh `./scripts/preview.sh` được chạy trong worktree tạm. Nó đồng bộ môi trường theo lockfile, dựng bốn trang và khởi động preview tại cổng 3911; yêu cầu HTTP `HEAD` tới `http://localhost:3911/` trả 200. Tiến trình preview và worktree tạm được dọn sau kiểm tra. Xem [receipt](../../../agent_runs/qa/c3-preview-script-20261203/receipt.json) và [log](../../../agent_runs/qa/c3-preview-script-20261203/preview.log).

## Đánh giá cuối

QA không phát hiện lỗi Critical hoặc Major. Các hạn chế còn lại thuộc Human Review và không làm mất hiệu lực kết quả thực nghiệm hay build đã nghiệm thu. Người dùng yêu cầu bỏ qua kiểm tra mobile; QA đã kiểm tra desktop ở viewport 1440 × 1100.

**Kết luận:** PASS trên ứng viên tích hợp. Moodle chưa nộp và vẫn thuộc Part D.
