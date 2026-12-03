# Text — Lượt chạy tuần tự hoàn tất

Ngày 02/12/2026 theo giờ Việt Nam. Đã chạy 25/25 ô mã của [notebook Text](../../book/text/text_preprocessing.ipynb) qua Jupyter MCP từ kernel `.venv` mới. Toàn bộ ô được chạy theo thứ tự, mỗi yêu cầu gửi đúng một cell ID và dùng dấu vân tay của ô. Đối chiếu 67/67 dấu vân tay của mã và Markdown giữa editor và đĩa trước khi chạy và khi tiếp tục. Dấu thời gian MCP cho thấy từng ô kết thúc trước khi ô sau bắt đầu.

## Nhận dạng và kiểm tra

- Notebook trước chạy SHA-256 `0665e87699ce06a9e1f44b48eab33bba3fe3e5c7627ec843d03931892b5ca9fb`. Notebook sau lưu SHA-256 `24c763a94512ef1aa507d8d16e34a6ae3810a294d6d191ff7495779d167436c5`.
- Mã nguồn các ô theo thứ tự SHA-256 `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a`, tính trên JSON UTF-8 gọn của các cặp [ID, mã nguồn], giữ nguyên trước và sau khi lưu. Kiểm tra giữ nguyên toàn bộ trường ngoài `outputs` và `execution_count` của ô mã.
- Bản chụp MCP đầy đủ SHA-256 `a2d2625c98b659af60436e5b7c0b495003f034a1aeca57adcfe33f3d525fca36`. Từ 195 mục MIME đã lưu 113 output theo định dạng notebook, gồm 14 PNG có chữ ký và dữ liệu base64 hợp lệ. `nbformat.validate` thành công, 25 execution count liên tiếp từ 1 đến 25, mọi ô mã có output, không có error hoặc mục MIME bị cắt hoặc lược bỏ.
- Kernel PID `307788`, generation `2`, bridge session `ff0c9820-fcad-4bf8-a2b9-43aaa5163337`. Cell 25 kết thúc thành công và kernel idle trước khi lưu. Ô đầu bắt đầu 01:30:57.711, ô cuối kết thúc 01:54:37.152. Tổng thời gian chạy trong kernel là 665,50 giây, không tính thời gian tạm dừng và điều phối.
- Có một mục stderr tại ô MiniLM `55e88ab5` với cảnh báo từ tqdm về IProgress và thông báo nạp thành công 103 trọng số. Cell 22 hoàn thành sau 36,74 giây. Khi lần chờ idle đầu tiên vượt 8 giây, đã dùng lại handle hiện tại để quan sát đến khi xác nhận idle, có dấu thời gian kết thúc và output đầy đủ. Không gửi lại ô 22.

## Silhouette theo nhãn

Cell `text-silhouette-per-label`, execution count 21, tính trên đúng mẫu kiểm tra nội bộ 600 câu hỏi, 200 mỗi nhãn, dùng khoảng cách cosine trong không gian đặc trưng gốc. Kiểm tra trung bình có trọng số của từng biểu diễn khớp với silhouette toàn mẫu ở ô 20 thành công. Sai số đặt trước là `rtol=1e-6`, `atol=1e-8`.

| Biểu diễn | HQ | LQ_CLOSE | LQ_EDIT | Toàn mẫu có trọng số |
|---|---:|---:|---:|---:|
| BoW | 0.0284 | −0.0169 | −0.0385 | −0.0090 |
| TF-IDF 1 | 0.0026 | 0.0014 | −0.0002 | 0.0012 |
| TF-IDF 2 | 0.0021 | −0.0000 | −0.0000 | 0.0007 |
| TF-IDF 3 | 0.0018 | −0.0002 | 0.0001 | 0.0005 |
| Word2Vec | 0.1358 | −0.0407 | −0.1289 | −0.0113 |

Ô kiểm toán dấu `56ce34a6` lưu đúng dấu vân tay mẫu `12f32917ff1a80b7610055226386af3d162cf005deb3b937de3ceaf2525d2216`, 900 tài liệu train, 0 ứng viên mơ hồ, 0 mention và hashtag được xác nhận. Cell 24 lưu Macro F1 nội bộ 0,6863 / 0,7521 / 0,6650 và holdout 0,6893 / 0,7606 / 0,6819, theo thứ tự E0 / E1 / E2.

## Lệnh và nhật ký

Các đường dẫn sau nằm trong thư mục runtime `[user runtime]/text-final-sequential-20261202` và có thể mất khi đăng xuất. Đã gọi MCP `restart_kernel` một lần trước khi dùng `run_mcp.py` gửi từng ô qua `execute_cells_async`. Sau [checkpoint lượt chạy 17/25](mcp-final-sequential-pause-20261202.md), `resume_mcp.py` nối tiếp cùng kernel đến ô 22. Các script `resume_mcp_23.py`, `resume_mcp_24.py` và `resume_mcp_25.py` chỉ gửi từng ô tương ứng sau khi xác nhận trạng thái thực thi các ô trước và kiểm tra bộ nhớ.

```bash
run_dir="/run/user/$(id -u)/text-final-sequential-20261202"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/run_mcp.py" "$run_dir"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/resume_mcp.py" "$run_dir"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/resume_mcp_23.py" "$run_dir"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/resume_mcp_24.py" "$run_dir"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/resume_mcp_25.py" "$run_dir"
TMPDIR="$run_dir" .venv/bin/python "$run_dir/persist_mcp_final_25.py" "$run_dir"
```

Các lệnh này ghi lại từng lần gọi đã thực hiện và phụ thuộc vào đúng kernel, phiên bridge và dấu vân tay checkpoint tại thời điểm đó. Script lưu kiểm tra toàn bộ capture rồi thay riêng execution count và output vào notebook. Nhật ký gồm `progress.log`, `progress-23.log`, `progress-24.log`, `progress-25.log` và `persist-final-25.log`. Capture `captured-final-25.json` giữ dữ liệu MIME gốc đã kiểm tra. Không chạy build trong lượt này. Chờ QA độc lập đối chiếu SHA notebook mới trước khi xác nhận checklist.
