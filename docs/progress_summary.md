# Tóm tắt tiến độ đồ án

**Cập nhật:** 03/12/2026  
**Hạn theo kế hoạch:** 23:59 ngày 05/12/2026; cần đối chiếu hạn chính thức trên Moodle.

## Trạng thái hiện tại

QA đã hoàn tất C.1–C.6 trên ứng viên tích hợp. Các gate đạt: C.1 96/96, C.2 113/113, C.3 87/87, C.4 103/103, C.5 277/277 và C.6 151/151. Quality & Book có 880/880 checkbox được tick bằng chứng. Trạng thái bàn giao là `QA_COMPLETED_WITH_PENDING_HUMAN_REVIEW`; chỉ còn ghi chú nhỏ về năm trang nguồn MoD bị Cloudflare chặn theo vùng trong browser kiểm định.

Hai notebook đã chạy trong kernel mới theo lượt build `--execute` được người dùng cho phép. Output đã lưu và QA đối chiếu với report. Book được dựng lại render-only, push lên GitHub Pages và kiểm tra đủ bốn route trên desktop. Không cần chạy notebook thêm cho các thay đổi hiện tại.

## Part A — Chuỗi thời gian

Notebook [Temporal](../book/time_series/temporal.ipynb) và kết quả được QA độc lập xác nhận tại [G4 addendum](../agent_runs/qa/g4-temporal-addendum-20261202.md). Phân tích gồm 1.631 ngày liên tục và 12 biến thiết bị đủ độ phủ. Nội suy tuyến tính có MAE/RMSE 20,852/34,130 trên 82 ngày MCAR. Sai phân bậc hai là lựa chọn duy nhất đạt đồng thuận ADF, KPSS và PP trong các biến đổi đã thử. Tỷ lệ phương sai phần dư lần lượt là 4,99% cộng, 5,20% nhân và 5,95% STL robust. Baseline giữ giá trị gần nhất (57,813/77,386 MAE/RMSE) tốt hơn hai Random Forest trong 326 ngày test. Kết quả Granger chưa đủ bằng chứng vì phần dư VAR không trắng. Xem [handoff](agent_runs/temporal/handoff.md) và [QA](agent_runs/qa/temporal-g2-g3.md).

## Part B — Văn bản

Notebook [Text](../book/text/text_preprocessing.ipynb) có 43 ô mã, trong đó 39 ô lưu output. Bốn ô còn lại chỉ thiết lập, gán biến hoặc kiểm tra điều kiện. SHA-256 là `a115accd52ff58e4d6760fcd2983fc197e09ef15b22eea02f346e303aa74a37a`. QA đã kiểm tra output và đối chiếu kết quả với báo cáo.

## Part C — Báo cáo và Jupyter Book

- [Báo cáo](../book/report.md) đạt C.5 với 277/277 tiêu chí. SHA-256: `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`. Bản render có 16 bảng và năm sơ đồ; xem [biên bản hiện tại](agent_runs/quality_assurance/C5_current_output_audit_20261203.md).
- C.3 đạt 87/87. QA kiểm tra các lệnh README, GitHub README trên desktop, các commit đã push và cây nguồn trên remote. Báo cáo: [C.3 repository review](agent_runs/quality_assurance/C3_repository_report.md).
- C.4 đạt 103/103. Cấu hình Pages dùng GitHub Actions; bốn route công khai và 29 ảnh notebook đã qua kiểm tra desktop. Xem [C.4 report](agent_runs/quality_assurance/C4_jupyter_book_report.md) và [route audit](agent_runs/quality_assurance/D3_public_routes_browser_audit_20261203.json).
- C.6 đạt 151/151. Lượt execute build hoàn tất sau 1.001,06 giây; mức `VmHWM` quan sát là 329,9 MiB ở Temporal và 3.977,4 MiB ở Text. Xem [C.6 integration report](agent_runs/quality_assurance/C6_integration_testing_report.md).

## Part D — Phát hành và bàn giao

Các commit nguồn đã được push. GitHub Actions deploy thành công trên commit `74041adf718dee18bb4cfca67514437363178f8f`, run [47091931526](https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io/actions/runs/47091931526). Book công khai tại <https://nguyenvotanduy2006.github.io/>. Moodle chưa nộp; phần xác nhận hạn chính thức và chuẩn bị vấn đáp vẫn để lại cho sinh viên.

## Việc còn lại

1. Người dùng xem [Human Review](agent_runs/quality_assurance/human_review.md) và quyết định có giữ năm link MoD hiện tại hay thay nguồn.
2. Xác nhận hạn trên Moodle và nộp duy nhất link Jupyter Book theo yêu cầu môn học.
3. Chuẩn bị vấn đáp theo Part D.

Không có Execution Request notebook nào còn chờ. Mobile được bỏ qua theo lựa chọn của người dùng.
