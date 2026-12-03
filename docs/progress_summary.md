# Tóm tắt tiến độ đồ án

**Cập nhật:** 03/12/2026  
**Hạn theo kế hoạch:** 23:59 ngày 05/12/2026; cần đối chiếu hạn chính thức trên Moodle.

## Trạng thái

Ứng viên local chưa sẵn sàng phát hành. C.5 đã được QA nghiệm thu 277/277 tiêu chí; C.4 đạt 102/103, còn thiết lập GitHub Pages. Hai notebook có output cho mọi cell tạo kết quả, không có output lỗi. Báo cáo đã được đối chiếu và dựng Book render-only thành công. C.6 vẫn chờ lượt chạy sạch hai notebook từ kernel mới và nghiệm thu tích hợp cuối. GitHub và Moodle tiếp tục được hoãn theo yêu cầu.

## Part A — Chuỗi thời gian

Notebook [Temporal](../book/time_series/temporal.ipynb) và kết quả được QA độc
lập xác nhận tại [G4 addendum](../agent_runs/qa/g4-temporal-addendum-20261202.md).
Phân tích gồm 1.631 ngày liên tục và 12 biến thiết bị đủ độ phủ.
Nội suy tuyến tính có MAE/RMSE 20,852/34,130 trên 82 ngày MCAR. Sai phân bậc hai
là lựa chọn duy nhất đạt đồng thuận ADF, KPSS và PP trong các biến đổi đã thử.
Tỷ lệ phương sai phần dư lần lượt là 4,99% cộng, 5,20% nhân và 5,95% STL robust.
Baseline giữ giá trị gần nhất (57,813/77,386 MAE/RMSE) tốt hơn hai Random Forest
trong 326 ngày test. Kết quả Granger chưa đủ bằng chứng vì phần dư VAR không
trắng. Xem [handoff](agent_runs/temporal/handoff.md) và
[QA](agent_runs/qa/temporal-g2-g3.md).

## Part B — Văn bản

Notebook [Text](../book/text/text_preprocessing.ipynb) có 43 code cell, 39 cell có output; bốn cell còn lại chỉ thiết lập, gán biến hoặc kiểm tra điều kiện. QA đã đối chiếu kết quả với báo cáo. SHA-256: `d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e`. Lượt chạy sạch cuối vẫn thuộc C.6.

## Part C — Báo cáo và Jupyter Book

- [Báo cáo](../book/report.md) được QA nghiệm thu C.5: 277/277. SHA-256 `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`. Bản render có 16 bảng và năm sơ đồ; xem [biên bản hiện tại](agent_runs/quality_assurance/C5_current_output_audit_20261203.md).
- C.3 đang ở mức 81/87. README có SHA-256 `8de21c83af13903b95e1b982601593d1b304fddd57a281120b385a3b72cd1433`; bảy liên kết cục bộ và 15 URL công khai đã được kiểm tra. Dòng 461 được tick sau khi QA xác nhận PASS. Dòng 444 chờ kiểm tra preview/build sau khi có output notebook mới; dòng 463 chờ README phiên bản hiện tại xuất hiện trên GitHub. Các mục 478–481 để ở giai đoạn phát hành cuối. C.3 vẫn chưa được nghiệm thu. Xem [C.3 repository review](agent_runs/quality_assurance/C3_repository_report.md) và [README recheck](agent_runs/quality_assurance/C3_readme_current_recheck_20261203.md).
- C.4 đạt 102/103; mục còn mở là kiểm tra cấu hình GitHub Pages. C.4.7, C.4.8 và C.4.9 đã qua kiểm tra desktop. Bảng rộng cuộn ngang được theo lựa chọn người dùng.
- C.6 đạt 133/151, C.7 đạt 34/45. Clean build render-only và khôi phục năm CSV vào thư mục trống đã qua QA; toàn bộ output hiện có khớp Book/báo cáo. Còn lượt chạy sạch hai notebook, thời gian/bộ nhớ và bàn giao repository. Xem [kiểm định C.6](agent_runs/quality_assurance/C6_current_evidence_audit_20261203.md).

## Part D — Phát hành và bàn giao

README đã có tên, MSSV 24127159, hướng dẫn cài đặt/tải dữ liệu/build. Worktree đang
ở nhánh `submission-staging` và còn nhiều thay đổi local chưa commit. Chưa có hành động
từ xa. Push, triển khai Pages và nộp Moodle vẫn để sau; hạn chính thức cần được xác minh.

## Tác vụ tiếp theo

1. Đóng tab Text cũ bằng **Don't Save**, mở lại file trên đĩa, chạy đủ 43 ô mã theo thứ tự rồi lưu.
2. QA kiểm tra output của Text và đối chiếu hai notebook hiện tại.
3. Dựng Book render-only không dùng `--execute` và rà bốn route.
4. Đối chiếu report với output và hoàn tất các mục checklist còn lại trước C.6. Push, deploy Pages và nộp Moodle để tới giai đoạn phát hành.


## Checkpoint C.6 trước khi pause

C.6 đạt 146/151. Clean build có thực thi đã chạy thành công hai notebook từ kernel mới; output được lưu lại và Book render-only sau đó cũng đạt exit0. Tổng lượt chạy1.001 giây; peak quan sát khoảng330MiB Temporal và3.977MiB Text. Còn kiểm tra liên kết ngoài và bàn giao commit; yêu cầu chạy EDA riêng bằng Python đã được thay bằng flow hiện tại. Goal được pause theo yêu cầu người dùng.
