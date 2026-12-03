# Final QA report — Part C

**Kết luận: QA_COMPLETED_WITH_PENDING_HUMAN_REVIEW.** QA hoàn tất C.1–C.6 trên ứng viên tích hợp, không còn Execution Request cần chạy. Còn một ghi chú nhỏ về khả năng mở năm trang nguồn MoD từ một số vùng; người dùng có thể xem trong [Human Review](human_review.md).

## Kết quả từng gate

| Gate | Kết quả | Báo cáo và bằng chứng chính |
|---|---:|---|
| C.1 — Code Quality | PASS, 96/96 | [C.1 report](C1_code_quality_report.md) |
| C.2 — Reproducibility | PASS, 113/113 | [C.2 report](C2_reproducibility_report.md); dữ liệu thô không có trên GitHub |
| C.3 — Repository & Documentation | PASS, 87/87 | [C.3 report](C3_repository_report.md); lệnh preview, README GitHub và repository đã kiểm tra |
| C.4 — Jupyter Book | PASS, 103/103 | [C.4 report](C4_jupyter_book_report.md) và [reconciliation](C4_current_reconciliation_20261203.md) |
| C.5 — Project Report | PASS, 277/277 | [C.5 output audit](C5_current_output_audit_20261203.md) |
| C.6 — Integration | PASS, 151/151 | [C.6 report](C6_integration_testing_report.md) |

Quality & Book có 880/880 mục đã tick. Từ ngữ và thứ tự checklist được giữ nguyên; chỉ trạng thái checkbox thay đổi theo bằng chứng. Text, Temporal và Master checklist cũng được cập nhật ở các mục xuất bản đã kiểm tra.

## Tích hợp và kết quả thực thi

Người dùng đã cho phép agent chạy `uv run --locked jupyter book build --html --execute --execute-parallel 1 --strict`. Lượt chạy sạch tạo kernel mới cho hai notebook, hoàn tất với exit code 0 sau 1.001,06 giây và lưu output vào notebook. Temporal có 31 ô mã, 30 ô tạo output; Text có 43 ô mã, 39 ô tạo output. Không có cell error. QA đối chiếu output với MyST execution cache và report. Mức `VmHWM` quan sát được là 329,9 MiB cho Temporal và 3.977,4 MiB cho Text.

Build render-only tiếp theo cũng thoát 0 và tạo bốn route. QA kiểm tra trang chủ, hai notebook và report trên GitHub Pages ở desktop 1440 × 1100. Trang không tràn ngang, 29 ảnh trong hai notebook route tải đầy đủ. Mobile được bỏ qua theo yêu cầu người dùng.

Notebook Temporal được kiểm định ở SHA-256 `99f709b9716cf8c35231cbb7676f395c78b172b8703a62ab0871b55f26be468c`; Text ở `a115accd52ff58e4d6760fcd2983fc197e09ef15b22eea02f346e303aa74a37a`; report ở `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`. Commit `74041adf718dee18bb4cfca67514437363178f8f` chứa đúng các notebook có output và report đã kiểm định. Các thay đổi handoff sau đó chỉ cập nhật tài liệu và checklist.

## Repository và phát hành

Các commit theo phần đã được push lên GitHub. Nhánh `main` phục vụ Pages; nhánh mặc định `master` có cùng cây nguồn. GitHub Pages báo `built`, dùng GitHub Actions từ `main:/`, bật HTTPS. Workflow run [47091931526](https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io/actions/runs/47091931526) thành công trên commit `74041adf718dee18bb4cfca67514437363178f8f`. Public route review được lưu trong [D3 audit](D3_public_routes_browser_audit_20261203.json).

QA mở 39 link ngoài trong browser. 33 trang hiển thị được, năm link MoD trả trang Cloudflare chặn IP theo vùng, và link ArmyInform được mở qua browser khác sau lỗi HTTP/2 ở Orca. Không có URL nào dẫn tới trang 404. Mỗi URL và kết quả được lưu trong [C.6 link audit](C6_external_link_browser_audit_20261203.json); ghi chú vùng truy cập nằm trong [Human Review](human_review.md).

Lệnh `./scripts/preview.sh` chạy trong worktree tạm: môi trường đồng bộ theo lockfile, bốn route được dựng, server trả HTTP 200. Bằng chứng là [preview receipt](../../../agent_runs/qa/c3-preview-script-20261203/receipt.json) và [log](../../../agent_runs/qa/c3-preview-script-20261203/preview.log).

## Còn lại

Part C đã sẵn sàng bàn giao sang Part D. Người dùng chưa nộp Moodle; QA không đánh dấu các mục nộp bài hoặc vấn đáp là hoàn tất. Human Review HR-C6-01 chờ người dùng đánh giá khả năng truy cập năm trang MoD.
