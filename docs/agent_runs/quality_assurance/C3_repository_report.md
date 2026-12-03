# C.3 Repository & Documentation

**Trạng thái cuối: PASS, 87/87 tiêu chí.** QA đã kiểm tra các lệnh trong README, trang README trên GitHub ở desktop, cây remote và handoff. C.2 cũng đạt 113/113; kết quả tái kiểm và bằng chứng theo từng dòng được ghi ở phần cuối báo cáo. Các phần iteration bên dưới giữ nguyên lịch sử của từng revision.

Phạm vi là C.3.1–C.3.9 của [Quality & Book](../../Quality%26Book.md), mục **Nộp bài** và rubric của [đề bài](../../preprocessing.md), và §11–12 của [hướng dẫn điều phối](../../instution.md). HEAD cục bộ `1b2305060734ac10bf1bb967f51bf4a99d80448d` trên `submission-staging`, cộng các sửa đổi worktree đã có. SHA-256 tại lượt tái kiểm dòng 457/458/460: README `dc68ea00f4a7f4ca54de80687bca3dfb58ca7b648f0604eb9e426264e34292c9`, Temporal `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6`, Text `d4df7b3194413241405c76b7c6fbf6e40dadfe0dab723fce17d040d35ec7a29a`, checklist `04c24bf8cb2f75c833bd7d2ee8714ac316c7bead6c223d0f30704d14186f7833`. Các lần kiểm index, duplicate và Context bên dưới ghi revision riêng.

Các iteration đầu chỉ đọc tệp, index và lịch sử Git cục bộ. Iteration mới nhất kiểm tra lệnh README, liên kết và trang GitHub theo phạm vi người dùng yêu cầu. Không chạy notebook, build, preview, push hay deploy. Mỗi kết luận chỉ áp dụng cho revision và phạm vi ghi tại iteration tương ứng.

## Findings và kiểm tra cục bộ

| Mức độ | Bằng chứng | Việc còn lại |
| --- | --- | --- |
| MAJOR | Text notebook mới, module `src/individualproject/data_restore.py`, `docs/preprocessing.md`, `scripts/preview.sh` và JSON audit Text có trên đĩa nhưng chưa được Git theo dõi. Các đường dẫn Text và đề bài cũ xuất hiện là hai tệp xóa. MyST, README và report đã dẫn sang các vị trí mới. | Sau C.2, xác định danh sách phát hành, đưa nguồn và bằng chứng được liên kết vào cây ứng viên hoặc sửa liên kết. Kiểm tra từ cây Git cục bộ đã chốt. |
| MAJOR đã xử lý trong ứng viên | Trước dọn, 597 tệp untracked không bị ignore, tổng 121.833.605 byte. 462 tệp trong profile QA Firefox chiếm 115.272.138 byte, có các tên `cookies.sqlite`, `key4.db`, `cert9.db`, `places.sqlite`; không xem nội dung. MAIN báo đã chuyển tám thư mục profile đóng ra ngoài repository. Sau dọn, còn 135 tệp untracked, 6.561.467 byte, 0 đường dẫn profile trong hai danh sách tracked/untracked. `git check-ignore` khớp quy tắc `/agent_runs/qa/**/profile-*/`. | Giữ screenshot/log cần thiết và phân loại tập staging có chủ đích. Profile bên ngoài không thuộc phạm vi rà. Kiểm tra staged set cuối trước khi kết luận an toàn và gọn. |
| MINOR đã xử lý | README dòng 119–123 có `docs/agent_runs/quality_assurance/` và mô tả đúng vai trò của báo cáo gate và Execution Requests. Thư mục và các tệp đang tồn tại cục bộ. | Kiểm lại cây nguồn khi chốt staging. |
| MINOR đã xử lý | README trước đây ghi hai loader đang chờ dù output đã có. README sau sửa dòng 18–23 xác nhận hai snapshot, không có cell error, và ghi đúng C.2 tải lạnh/C.6 cuối còn mở. Kiểm lại JSON thấy Temporal có 26/26 ô code có output, counts 1–26; Text 27/27, counts 2–28. README dòng 25–35 xác định G5 render-only là lịch sử. Biên bản được dẫn dùng Temporal `cc618cbe…` và Text `7381fbd1…`, khác revision hiện tại. | Dòng 457/458/460 có bằng chứng cục bộ trên đúng hash README. Tái kiểm trạng thái sau các lượt chạy mới. [Kiểm định runtime C.2](C2_reproducibility_report.md) |
| INFO | 52 liên kết local trong README, hai trang Book, hai notebook Markdown và bảy tài liệu đề bài/checklist/snapshot được lấy mẫu có đích tồn tại. Riêng README có 7 link local và 18 link ngoài. Bốn đích local của README còn untracked gồm đề bài, review README, biên bản G5 và log render postdocs. Report và Text notebook còn link JSON audit untracked. | Rà lại liên kết từ cây phát hành. Kiểm tra đích ngoài, render và tính sẵn có trên GitHub ở giai đoạn được cấp quyền. |
| INFO | Lượt tái kiểm có 24 tệp tracked hiện tồn tại, 3.868.170 byte, lớn nhất Temporal 3.141.685 byte. Có 136 tệp untracked không bị ignore, 6.584.250 byte tại thời điểm đo, gồm bản biên bản C.3 trước cập nhật. Cả hai danh sách đều có 0 đường dẫn profile. `git check-ignore -v` khớp dòng 46 cho đường dẫn probe lồng trong `agent_runs/qa/`. Các thư mục raw/interim/processed/output chỉ có placeholder trong index. Quét chữ ký ban đầu trong các tệp văn bản ngoài profile không có match. | Phạm vi quét chữ ký giới hạn. Duyệt index cuối và loại profile, cache hay CSV thô khỏi tập phát hành. |

## Tiêu chí nguyên văn và bằng chứng

## C.3.1. Repository Organization

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 371 | Khởi tạo repository cá nhân. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 372 | Khởi tạo thư mục book. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 373 | Tổ chức thư mục dữ liệu. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 374 | Khởi tạo .gitignore. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 375 | Khởi tạo GitHub Actions workflow. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 376 | Kiểm tra cấu trúc repository hiện tại. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 377 | Thống nhất tên file và thư mục. | CÓ BẰNG CHỨNG | Git root cục bộ, lịch sử, `book/`, dữ liệu, ignore, workflow và README. |
| 378 | Kiểm tra vị trí của hai notebook. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 379 | Kiểm tra vị trí của trang giới thiệu. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 380 | Kiểm tra vị trí của báo cáo tổng hợp. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 381 | Kiểm tra vị trí các module hỗ trợ nếu có. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 382 | Kiểm tra vị trí cấu hình MyST. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 383 | Kiểm tra vị trí các tài liệu hướng dẫn. | CÓ BẰNG CHỨNG | Mục lục MyST và cây README trỏ tới nguồn, module và tài liệu hiện hữu trên đĩa. |
| 384 | Sửa các liên kết tới `project_checklist.md` trong checklist Time Series và Text thành `master_checklist.md`. | CÓ BẰNG CHỨNG | Temporal checklist dòng 472 và Text checklist dòng 1158 trỏ `master_checklist.md`. |
| 385 | Kiểm tra vị trí cấu hình môi trường. | CÓ BẰNG CHỨNG | `.python-version`, `pyproject.toml` và `uv.lock` ở root, khớp README. |
| 386 | Kiểm tra các đường dẫn tương đối. | CÓ BẰNG CHỨNG | 52 link local có đích trên đĩa; cần kiểm lại cây phát hành. |
| 387 | Loại bỏ file tạm và artifact không cần thiết. | MỞ | Profile đã loại và ignore. Còn phân loại các hiện vật untracked khác trước staging. |
| 388 | Kiểm tra các file dung lượng lớn. | CÓ BẰNG CHỨNG | Đã thống kê kích thước tracked/untracked trước và sau dọn. |
| 389 | Kiểm tra không có thông tin xác thực trong repository. | MỞ | Quét chữ ký giới hạn không thấy match; chưa có index phát hành cố định để kiểm. |
| 390 | Đảm bảo repository chứa đầy đủ mã nguồn để dựng book. | MỞ | MAJOR. Text, restore module và tài liệu cần thiết chưa nằm trong cây Git. |

## C.3.2. README — Student Information

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 394 | Tên sinh viên. | CÓ BẰNG CHỨNG | README dòng 3–8 và intro dòng 3 ghi cùng tên/MSSV và môn học. |
| 395 | Bổ sung MSSV. | CÓ BẰNG CHỨNG | README dòng 3–8 và intro dòng 3 ghi cùng tên/MSSV và môn học. |
| 396 | Kiểm tra tính chính xác của thông tin sinh viên. | CÓ BẰNG CHỨNG | Người dùng xác nhận tên Nguyễn Võ Tấn Duy và MSSV 24127159. Đối chiếu khớp với README dòng 7–8 và trang giới thiệu Book dòng 3. |
| 397 | Ghi thông tin môn học và đồ án nếu phù hợp. | CÓ BẰNG CHỨNG | README dòng 3–8 và intro dòng 3 ghi cùng tên/MSSV và môn học. |

## C.3.3. README — Project Overview

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 401 | Giới thiệu đồ án Data Preprocessing. | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 402 | Trình bày mục tiêu nghiên cứu. | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 403 | Trình bày phạm vi đồ án. | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 404 | Ghi rõ lựa chọn Time Series cho phần (a). | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 405 | Ghi rõ lựa chọn Text cho phần (b). | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 406 | Giới thiệu phương pháp luận Decision-Driven Data Preprocessing. | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |
| 407 | Mô tả ngắn gọn sản phẩm cuối cùng. | CÓ BẰNG CHỨNG | README dòng 3–5 và 31–43 ghi phương pháp, bài toán, hai nhánh và sản phẩm. |

## C.3.4. README — Datasets

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 411 | Mô tả dataset Time Series. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 412 | Mô tả dataset Text. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 413 | Ghi liên kết nguồn dữ liệu. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 414 | Kiểm tra thông tin nguồn và giấy phép. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 415 | Ghi các file dữ liệu cần thiết. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 416 | Ghi phạm vi dữ liệu được sử dụng. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 417 | Ghi hướng dẫn tải dữ liệu. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 418 | Ghi cách cấu hình credentials nếu cần. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |
| 419 | Giải thích vì sao dữ liệu thô không được lưu trực tiếp trên repository. | CÓ BẰNG CHỨNG | README mục Dữ liệu, manifest snapshot và QA C.2 có mô tả, nguồn, giấy phép, phạm vi, cách khôi phục và xác thực. |

## C.3.5. README — Repository Structure

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 423 | Cập nhật cây thư mục theo cấu trúc thực tế. | CÓ BẰNG CHỨNG | README dòng 119–123 mô tả đúng thư mục `quality_assurance/` và các thư mục vai trò hiện có trong worktree. |
| 424 | Mô tả vai trò của các thư mục quan trọng. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 425 | Mô tả vai trò của các notebook. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 426 | Mô tả vai trò của các file cấu hình. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 427 | Mô tả vị trí báo cáo. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 428 | Sửa đường dẫn đề bài từ thư mục gốc sang docs/preprocessing.md nếu đây vẫn là vị trí hiện tại. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 429 | Sửa đường dẫn notebook Time Series theo tên file thực tế. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |
| 430 | Kiểm tra cây thư mục không chứa các file đã bị xóa hoặc đổi tên. | CÓ BẰNG CHỨNG | README mục Cấu trúc repository, TOC và link đề bài khớp các vị trí hiện hành trên đĩa. |

## C.3.6. README — Installation & Usage

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 434 | Có hướng dẫn cài đặt môi trường. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 435 | Kiểm tra phiên bản Python. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 436 | Ghi các công cụ cần cài đặt. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 437 | Ghi hướng dẫn sử dụng uv. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 438 | Ghi hướng dẫn cài dependencies. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 439 | Ghi hướng dẫn chuẩn bị dữ liệu. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 440 | Ghi hướng dẫn chuẩn bị tài nguyên NLP. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 441 | Ghi hướng dẫn chạy notebook. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 442 | Ghi hướng dẫn tái thực hiện thí nghiệm. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 443 | Ghi hướng dẫn xử lý các yêu cầu về credentials. | CÓ BẰNG CHỨNG | README mục Cài đặt và build local, bằng chứng môi trường sạch lịch sử và hồ sơ C.2. |
| 444 | Kiểm tra tất cả lệnh hướng dẫn có thể thực thi. | MỞ | Chưa có lượt execute sạch và preview đầy đủ đúng revision hiện tại. Chỉ xác nhận cú pháp preview. |

## C.3.7. README — Jupyter Book

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 448 | Có hướng dẫn build Jupyter Book. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |
| 449 | Kiểm tra lệnh build theo phiên bản công cụ hiện tại. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |
| 450 | Ghi hướng dẫn build ở chế độ execute. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |
| 451 | Ghi hướng dẫn xem bản book local. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |
| 452 | Ghi địa chỉ GitHub Pages dự kiến trong README để Part D xác nhận sau khi triển khai. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |
| 453 | Ghi các tài nguyên bên ngoài liên quan. | CÓ BẰNG CHỨNG | README mục Cài đặt, Xuất bản, Tài liệu tham khảo. Lệnh strict và render có chứng cứ lịch sử. URL Pages được ghi như đích dự kiến. |

## C.3.8. README Final Review

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 457 | Cập nhật trạng thái hoàn thành đồ án. | CÓ BẰNG CHỨNG | README dòng 14–23 và 33–35 tách hai loader đã có output khỏi lượt tải checkpoint lạnh và build execute cuối còn chờ. |
| 458 | Loại bỏ những thông tin đã lỗi thời. | CÓ BẰNG CHỨNG | Đã bỏ mô tả hai loader còn chờ. README dòng 14 và 25–35 giới hạn G4/G5 đã lưu vào revision lịch sử. |
| 459 | Kiểm tra tính nhất quán với trang giới thiệu. | CÓ BẰNG CHỨNG | README và intro thống nhất danh tính, nguồn, hai nhánh và sản phẩm Book. |
| 460 | Kiểm tra tính nhất quán với notebook. | CÓ BẰNG CHỨNG | Trạng thái hai loader và 27 ô Text khớp notebook. Cấu hình D4 được khóa trước OOV validation; Macro F1 E0/E1/E2 trên validation lần lượt 0,6893/0,7606/0,6819, khớp report. |
| 461 | Kiểm tra tất cả liên kết. | MỞ | Bảy đích README local có trên đĩa, bốn chưa tracked. 18 liên kết ngoài chưa duyệt. |
| 462 | Kiểm tra định dạng Markdown. | CÓ BẰNG CHỨNG | MarkdownIt CommonMark đọc được README và git diff --check thoát 0. |
| 463 | Kiểm tra khả năng đọc trên GitHub. | HOÃN | Không truy cập giao diện GitHub. |
| 464 | Đảm bảo README có đầy đủ nội dung bắt buộc của giảng viên. | CÓ BẰNG CHỨNG | README có nội dung giảng viên yêu cầu. Độ đầy đủ cây phát hành kiểm riêng. |

## C.3.9. Git & Version Control

| Dòng | Tiêu chí | Trạng thái | Bằng chứng hoặc việc còn mở |
| ---: | --- | --- | --- |

| 468 | Kiểm tra git status. | CÓ BẰNG CHỨNG | Đã rà git status, diff, index và ls-files. Hai đường dẫn cũ bị xóa, thay thế có trong worktree. |
| 469 | Rà soát các thay đổi chưa commit. | CÓ BẰNG CHỨNG | Đã rà git status, diff, index và ls-files. Hai đường dẫn cũ bị xóa, thay thế có trong worktree. |
| 470 | Kiểm tra các file mới. | CÓ BẰNG CHỨNG | Đã rà git status, diff, index và ls-files. Hai đường dẫn cũ bị xóa, thay thế có trong worktree. |
| 471 | Kiểm tra các file bị xóa hoặc đổi tên. | CÓ BẰNG CHỨNG | Đã rà git status, diff, index và ls-files. Hai đường dẫn cũ bị xóa, thay thế có trong worktree. |
| 472 | Kiểm tra các file được Git theo dõi. | CÓ BẰNG CHỨNG | Đã rà git status, diff, index và ls-files. Hai đường dẫn cũ bị xóa, thay thế có trong worktree. |
| 473 | Đảm bảo .gitignore phù hợp. | CÓ BẰNG CHỨNG | Ignore thông dụng giữ nguyên. Quy tắc profile mới đã kiểm bằng git check-ignore, 0 profile tracked/untracked. |
| 474 | Commit theo từng giai đoạn công việc có ý nghĩa. | CÓ BẰNG CHỨNG | Mốc cục bộ f554c73 (lock/restore), d62d8df (Temporal), 318669e (helper Text), 1b23050 (workflow), message khớp diff. Ứng viên hiện chưa commit. |
| 475 | Viết commit message phản ánh đúng nội dung thay đổi. | CÓ BẰNG CHỨNG | Mốc cục bộ f554c73 (lock/restore), d62d8df (Temporal), 318669e (helper Text), 1b23050 (workflow), message khớp diff. Ứng viên hiện chưa commit. |
| 476 | Không tạo lịch sử commit giả để mô phỏng quá trình thực hiện. | CÓ BẰNG CHỨNG | Không ghi lịch sử trong lượt audit. Các commit/diff quan sát được phù hợp các mốc thực tế đã ghi. |
| 477 | Kiểm tra lịch sử phát triển của repository. | CÓ BẰNG CHỨNG | Đã đọc tám commit gần nhất và đối chiếu tên tệp đã thay đổi. |
| 478 | Push các mốc công việc đã hoàn thành. | HOÃN | Theo người dùng, không push, không truy cập và không kết luận trạng thái remote. |
| 479 | Kiểm tra repository trên GitHub. | HOÃN | Theo người dùng, không push, không truy cập và không kết luận trạng thái remote. |
| 480 | Đảm bảo các thay đổi cần thiết không chỉ tồn tại trên máy local. | MỞ | MAJOR. Source cần thiết hiện có phần chỉ trong worktree. Duyệt cây release cục bộ và giữ bước remote hoãn. |
| 481 | Chuẩn bị phiên bản mã nguồn cuối cùng cho bước nghiệm thu. | MỞ | MAJOR. C.2 đang mở, index cuối chưa chốt, tích hợp đúng revision cần bằng chứng thực thi. |

## Sau khi C.2 được nghiệm thu

Chốt danh sách tệp phát hành cục bộ và kiểm đường dẫn từ cây mã nguồn đã chốt. Sau lượt thực thi của người dùng, đối chiếu log đúng revision và cập nhật trạng thái tài liệu nếu cần. GitHub và Moodle nằm ngoài phạm vi biên bản này.

## Kiểm định index ứng viên tạm thời — 02/12/2026

**PREPARATORY / NOT ACCEPTED.** Đối chiếu blob stage 0 bằng `GIT_INDEX_FILE=/tmp/individualproject-candidate-20261202-23185.index` và `git ls-files --stage -z`, sau đó đọc đúng blob Git. SHA-256 index ở đầu và cuối lượt kiểm tra đều là `f5a6aab1ad1b5384ba66bec573d97e022333aaad39f79d4c1d7b37aa521efd24`. `git diff --cached --quiet` với index thật thoát 0. Không stage, commit, chạy notebook/build/preview hay truy cập mạng.

| Tiêu chí | Bằng chứng trực tiếp trên index ứng viên | Phạm vi còn lại |
| --- | --- | --- |
| C.3.1, dòng 386 và 390. C.3.8, dòng 461 | Index có README, bốn nguồn trong TOC, hai notebook, report, đề bài ở vị trí mới, manifest dữ liệu, lockfile, module khôi phục và module Text, workflow và script preview ở mode `100755`. Có JSON audit được notebook và report dẫn. CommonMark kiểm 112 lần liên kết hoặc ảnh local ở các Markdown/blob notebook, gồm 17 ở README/intro/hai notebook/report và 95 ở tài liệu hỗ trợ. Tất cả có target trong index. Liên kết cục bộ của README là 7, intro 4, report 4, mỗi notebook 1. | Chỉ kiểm target trong cây nguồn. Không kiểm MyST render, hành vi trình duyệt hoặc 98 URL ngoài. Dùng lại kiểm tra ở cây cuối. |
| C.3.1, dòng 387–388. C.3.9, dòng 470/472/473 | Có 129 blob, tổng 10.209.587 byte chưa nén, 128 tệp mode `100644` và một mode `100755`. Tệp lớn nhất là Temporal 3.141.685 byte, Text 1.572.723 và lockfile 637.463. Hai thư mục bằng chứng có tổng 91 tệp, 4.432.038 byte. Chúng gồm 22 log, 19 PNG, 43 Markdown, 4 JSON và 3 manifest SHA-256. Không có raw CSV, dữ liệu sinh, cache, thư mục build/venv, profile Firefox, kho cookie/khóa trình duyệt, file credential theo tên phổ biến hay đường dẫn `.agents/`, `.codex/`, `.specify/`. Ba thư mục cấu hình công cụ được giữ nguyên tại local và chủ ý nằm ngoài ứng viên. Chỉ có placeholder ở các thư mục dữ liệu và output. | Cần quyết định phạm vi bằng chứng lịch sử. Có năm nhóm artifact giống byte, gồm manifest và hai log khôi phục trùng nội dung. Giữ bản đã tham chiếu hoặc gom lại khi có thể cập nhật mọi liên kết tương ứng. |
| C.3.1, dòng 389 | Quét 110 blob UTF-8 theo mẫu URL token Jupyter, AWS key, GitHub/Hugging Face/Kaggle token, biến credential gán chuỗi literal và header khóa riêng. Không có hit; 19 PNG nằm ngoài lượt quét ký tự. JSON audit ghi không lưu trích đoạn nguyên văn. Blob Text trong index lịch sử có lưu cột ngữ cảnh của ô `56ce34a6`. | Chỉ là quét mẫu. Worktree Text đã sửa phần hiển thị và xóa output cũ của ô này. Index lịch sử chứa output cũ và không dùng làm ứng viên công bố. Rà screenshot/log chọn giữ và index cuối theo nguồn/ghi công và nội dung cá nhân. |
| C.3.9, dòng 469/477/480/481 | Tại lúc đối chiếu, mọi blob index khớp byte với tệp worktree tương ứng. `git diff --cached --check` trên index tạm thoát 2 và báo 29 vị trí, gồm hard break CommonMark trong tài liệu và dòng trống cuối log. Hai manifest nguồn G5 giống nhau, mỗi tệp có 9/53 hash lệch trên ứng viên hiện tại, gồm README, hai notebook, report và các tài liệu đã cập nhật. Manifest raw data ghi lại 5 file ngoài index theo chủ đích. | Giữ manifest G5 như chứng cứ lịch sử có ghi rõ revision, và tạo manifest mới sau khi chốt. Rà cảnh báo whitespace mà không làm mất ngắt dòng Markdown hay sửa log lịch sử tùy tiện. Index này mang bản C.3 trước addendum và không tự cập nhật. Thực thi từ kernel sạch, xác minh render, chốt nguồn và mọi thao tác remote vẫn còn mở. |

## Rà soát giới hạn cột Context trước khi sửa notebook Text

Đọc output HTML đã lưu của ô `56ce34a6` trong notebook Text ở worktree SHA-256 `4b3f4870df551ef5e6dd348344a0794471ea820da917fe90ff1de5ae427e5985`. Đối chiếu bảng trích từ blob notebook `ddeefd69…` trong index tạm ở trên. 45 hàng và toàn bộ giá trị Context khớp giữa hai bản. Có 2.199 ký tự hiển thị, dài nhất 49 ký tự, cả 45 đoạn đều kết thúc bằng dấu rút gọn. Không có liên kết trực tiếp trong cột Context. Không chép lại nội dung đoạn trích trong biên bản này.

| Mức độ | Kết quả | Hành động trước phát hành |
| --- | --- | --- |
| INFO, không phát hiện vấn đề trong phạm vi | Rà từng đoạn hiển thị và kiểm mẫu email, URL/tên miền, IP, số điện thoại, UUID, đường dẫn thư mục người dùng và credential dạng literal. Không có mẫu khớp và không thấy tên người, liên hệ trực tiếp hoặc thông tin xác thực thực trong 45 đoạn. Những định danh quan sát được có vai trò cú pháp hoặc tên trong ví dụ lập trình. ID bài đăng là một cột riêng, hữu ích cho đối chiếu nguồn. Kết quả chỉ áp dụng cho phần Context rút gọn đã lưu. | Giữ giới hạn của phép rà. Không suy rộng sang phần bị cắt, các ô khác hoặc ảnh chụp. |
| MỞ, ghi công từng trích đoạn | README dòng 51–60 và intro dòng 46–69 xác định bộ dữ liệu, nơi tải Kaggle v13, dự án nguồn và phân biệt giấy phép đóng gói với giấy phép nội dung Stack Overflow. `docs/dataset_snapshot.md:30–50` ghim snapshot và mô tả ID. Báo cáo và JSON audit xác định mẫu train cùng thiết kế lấy mẫu. Các tài liệu này đủ để truy vết nguồn ở cấp dataset/mẫu, nhưng không ghi tác giả và liên kết đến từng bài tương ứng với đoạn trích trong bảng. | Nếu công bố Context nguyên văn, xác nhận cách ghi công ở cấp bài đăng trước khi chốt. Phương án bỏ cột Context khỏi output công bố hoặc thay bằng ví dụ tổng hợp vẫn giữ được số đếm, phân loại và JSON audit. Cập nhật notebook/output theo quyền được cấp rồi kiểm lại đúng revision. |

C.3 vẫn **PREPARATORY / NOT ACCEPTED**. Dãy 45 giá trị Context đã rà có SHA-256 `dbe37363c38b684b45da1c10f2a2cd5c3c633c96c3f0800997462704e4ad597e`. Dãy này thuộc bản lưu trước sửa. Theo phương án người dùng duyệt, ô `56ce34a6` hiện chỉ hiển thị năm cột kết quả và không còn output cũ. Kiểm định sửa đổi ở cuối biên bản.

## Phân loại bằng chứng trùng và cảnh báo whitespace

Phân nhóm theo Git blob ID trong index ứng viên `f5a6aab1…`. Năm tệp `.gitkeep` trong `data/{raw,interim,processed}/` và `outputs/{figures,tables}/` dùng chung một blob. Đây là các placeholder được giữ có chủ đích. Năm nhóm còn lại là cặp bằng chứng trùng byte. Bảng phân biệt đích link, đường dẫn kiểm chứng và ghi chú lịch sử về bản sao.

| Cặp bằng chứng trùng | Đường dẫn cần giữ | Bản sao và điều kiện loại |
| --- | --- | --- |
| `g5-clean-book-env-20261202.json` tại `agent_runs/qa/` và `docs/agent_runs/qa/` | Bản `agent_runs/qa/` được ghi tại hai manifest dòng 13, audit README dòng 28 và checkpoint tại mục môi trường sạch. | Bản `docs/` không là đích link hay mục manifest. Addendum môi trường sạch dòng 9 và checkpoint chỉ ghi nhận việc lưu bản sao. Có thể để ngoài bản phát hành nếu vẫn giữ bản gốc và hiểu ghi chú này theo thời điểm. |
| `g5-clean-book-env-20261202.log` tại hai thư mục trên | Bản `agent_runs/qa/` là đường dẫn log của checkpoint và được ghi tại hai manifest dòng 14. | Bản `docs/` không là đích link hay mục manifest. Addendum dòng 9 và checkpoint chỉ ghi nhận bản sao lịch sử. |
| `g5-render-only-build-20261202-final.log` tại hai thư mục trên | Bản `agent_runs/qa/` được dẫn trực tiếp từ G5 final-hash addendum dòng 9 và `docs/agent_runs/qa/g5-final.md:5`, là đầu mối bằng chứng của checklist. Hai manifest dòng 27 ghi cùng đường dẫn. | Bản `docs/` không là đích link hay mục manifest. Checkpoint ghi sự tồn tại của bản sao tại thời điểm kiểm chứng. |
| `g5-source-hashes.sha256` tại hai thư mục trên | Giữ cả hai. `docs/finalization_checklist.md:103` dẫn trực tiếp bản `docs/agent_runs/qa/`. Bản `agent_runs/qa/` được nêu bằng đường dẫn trong lệnh kiểm chứng của `g5-integrated-checklist-receipt-20261202.md:7` và `g5-license-visual-successor-20261202.md:21`. | Không có bản dư nếu checklist và báo cáo lịch sử giữ nguyên. Hai bản đều là manifest của revision lịch sử. |
| `main-c2.3-existing-schema-check-20261202.log` và `main-c2.3-existing-snapshot-20261202.log` cùng tại `agent_runs/qa/` | Giữ cả hai nếu hai manifest lịch sử giữ nguyên. Mục 29–30 kiểm cả hai đường dẫn, dù nội dung giống byte. Biên bản schema dòng 10 gọi đích danh cả hai; checkpoint dùng tên schema-check làm log chính. | `existing-snapshot` không có hyperlink riêng, nhưng là đường dẫn trong manifest và báo cáo bằng chứng. Không phân loại là bản không được tham chiếu. |

`git diff --cached --check` trên index tạm thoát 2 với 29 vị trí:

- **17 hard break Markdown trong checklist.** `docs/text_checklist.md:1232–1248` dùng đúng hai dấu cách cuối dòng để giữ từng bước của luồng triển khai trên dòng riêng. Giữ nguyên. Để lệnh mặc định hết báo ở đây phải đổi byte nguồn checklist, kể cả khi dùng cú pháp khác mà không đổi câu chữ. Lượt rà này không sửa checklist hoặc tiêu chuẩn chấp nhận.
- **8 hard break Markdown ngoài checklist.** Hai vị trí trong `c1.1-c1.2-code-quality-review-20261202.md`; mỗi tệp `g4-text-addendum-20261201.md`, `g4-text-audit-addendum-20261201.md` và `part-b-open-854.md` có một; `docs/preprocessing_plan.md` hai; `docs/progress_summary.md` một. Cả tám dùng đúng hai dấu cách. Có thể giữ nguyên cách trình bày hiện tại. Sửa cú pháp sẽ thay đổi hash các tài liệu có biên bản đối chiếu.
- **4 dòng trống cuối log.** Mỗi bản `g5-clean-book-env-20261202.log` có một, cộng với `docs/agent_runs/qa/g5-execute-redacted.log` và `docs/agent_runs/qa/g5-static-build.log`. Đây là định dạng output ghi log, không phải lỗi mã hoặc checklist. Giữ byte ở log bằng chứng. Nếu loại bản sao log không phải đích kiểm chứng, rà lại số cảnh báo trên index tiếp theo.

Không phát hiện loại cảnh báo whitespace nào khác trong index này. Việc ghi nhận ngoại lệ định dạng không thay đổi trạng thái **PREPARATORY / NOT ACCEPTED**.

## Việc C.3 có thể chuẩn bị trong lúc C.2 còn mở

| Mục | Việc xử lý cục bộ | Điều kiện kiểm tra lại |
| --- | --- | --- |
| C.3.8 dòng 457, 458, 460 | Đã cập nhật README theo output đã lưu của hai loader. G4/G5 đang dẫn là mốc lịch sử. C.2 còn kiểm tải checkpoint từ cache trống và C.6 chưa có execute build cuối. | QA đối chiếu README SHA-256 `dc68ea00…` với các notebook và biên bản C.2 hiện tại. Marker checklist giữ nguyên. |
| C.3.1 dòng 387, 389, 390 và C.3.8 dòng 461 | Lập danh sách tệp cho index tạm tiếp theo từ các nguồn đã xác định. Có thể bỏ ba bản sao không phải đích link/manifest đã phân loại ở trên, giữ các bản nguồn và liên kết bất biến. Index trước vẫn là bằng chứng lịch sử. | Tái kiểm source/links và quét mẫu trên blob đã chọn. Chỉ chốt SHA-256 manifest mới sau khi source và output cuối ổn định. Các liên kết ngoài vẫn hoãn. |
| C.3.1 dòng 389, C.3.4 dòng 414 và C.3.9 dòng 481 | Nguồn cấp dataset/mẫu đã có. STATIC PASS cho phương án người dùng duyệt: lệnh `display` cuối ô Text `56ce34a6` chọn năm cột kết quả, bỏ `Context` và `First candidate`. Nguồn phân tích và JSON audit giữ nguyên. Output và count cũ chỉ được xóa ở ô đã sửa. | Chờ người dùng chạy đúng revision. Kiểm cả MIME `text/plain` và `text/html`, bảng tổng hợp, trật tự hàng và trang Text đã dựng. Tách vấn đề ghi công cho trích đoạn khỏi mục 414 về nguồn/giấy phép dataset. |

### Phạm vi đề xuất cập nhật Execution Request

- Cập nhật **ER-C2-C6-01** hiện có, không tạo thêm một lượt chạy toàn đồ án. Phần C.2 của request cần bỏ mô tả hai loader còn rỗng và cache cohort chưa được kiểm. Dòng 345 đã có bằng chứng runtime. Dòng 281 còn cần checkpoint đúng revision được nạp từ cache Hugging Face mới. Dòng 267 tiếp tục hoãn, không nằm trong request.
- Thay đổi hiển thị đã qua kiểm tĩnh trên diff một cell. `ER-C2-C6-01` đã ghi ID `56ce34a6` cùng năm cột cần giữ và hai cột cần bỏ. Chốt SHA-256 Text trước chạy. Lượt người dùng chạy tuần tự từ kernel mới sẽ tái tạo bảng. Chạy riêng cell này cần trạng thái của các cell đã nạp dữ liệu, thư viện, parser, quy tắc và mẫu trước đó. Không yêu cầu một lượt riêng nếu đã có lượt chạy tích hợp.
- Điều kiện cho tải lạnh vẫn là khóa môi trường, giữ CSV/NLTK và embedding cache, xác nhận thư mục checkpoint mới trống trước khi khởi động và không bị `HF_HUB_CACHE` hoặc chế độ offline ghi đè. Bằng chứng là đúng checkpoint và thư mục mới được ghi sau lượt người dùng chạy. Nếu cần đóng C.2 trước duyệt chính thức các mục C.3, tách riêng bước xác nhận tải checkpoint do người dùng thực hiện với cùng cấu hình model, rồi giữ bước execute toàn Book trong ER tích hợp.
- Sau khi chốt source, refresh hash của hai notebook, README, report, intro, MyST, lockfile và module liên quan. Người dùng lưu output rồi chạy strict execute build đã có trong request. QA đối chiếu bảng audit giữ nguyên kết quả, kiểm không còn trích đoạn trong cả notebook và trang Text đã dựng, rồi kiểm C.6 trên đúng revision. Không có push, deploy, Moodle hoặc thay marker trong biên bản.

### Kiểm định QA độc lập sau sửa ô `56ce34a6`

**STATIC PASS · PENDING_USER_EXECUTION.** QA đối chiếu Text hiện tại SHA-256 `f17f65c0760e3de665ff60c68fe74bf58009fc5e761821b0a3f224e4c3718f89` với bản người dùng đã lưu trước sửa SHA-256 `d4df7b3194413241405c76b7c6fbf6e40dadfe0dab723fce17d040d35ec7a29a` tại `.superpowers/sdd/2026-12-02-text-audit-display/baseline.ipynb`, cùng thiết kế và kế hoạch đã duyệt.

- Chỉ cell `56ce34a6` khác giữa hai JSON notebook. Mọi byte trước và sau object JSON của cell đó giữ nguyên; cell khác, thứ tự, source, metadata, output, execution count và payload MIME của chúng không đổi.
- Source trước lệnh hiển thị cuối, các phép tính, bảng tổng hợp, lấy mẫu, nhãn thủ công và khoảng Wilson giữ nguyên. Lệnh cuối giữ thứ tự `Candidate type`, `Y`, `Id`, rồi chiếu đúng năm cột `Candidate type`, `Y`, `Id`, `Candidates in document`, `Manual context label`; không chọn `First candidate` hoặc `Context`.
- Chỉ output và execution count của cell đích được xóa. QA trích 45 giá trị Context từ output cũ và xác nhận không còn giá trị nào trong notebook đã sửa. `nbformat.validate` và AST parse của mọi code cell đạt.
- `ER-C2-C6-01` yêu cầu output người dùng lưu phải có đủ năm cột đã duyệt và không có hai cột trích đoạn. Output runtime mới chưa tồn tại; cần người dùng chạy trên revision đã chốt rồi QA kiểm MIME `text/plain`, `text/html` và trang Text được dựng.

Không chạy notebook/cell hoặc build trong lượt kiểm định này. C.3 vẫn **PREPARATORY / NOT ACCEPTED**; kiểm định này chỉ xác nhận thay đổi source tĩnh, không nghiệm thu runtime hay gate.

## Kiểm định cây ứng viên C.3 tạm thời — sau sửa cell Context

**PREPARATORY / NOT ACCEPTED.** QA rà cây từ index tạm `/tmp/individualproject-candidate-20261202-post-c3-display.index` tại index SHA-256 `b795497653013af88aaf736fb4892b9bc4a393af676ae776664ca85c232f09c0`, tree `44a82b27f4728a3ad5963aaa1a31accf8293c975`. Đây là cây ứng viên cục bộ chưa commit, không phải xác nhận phát hành/remote. Việc ghi addendum này làm bản C.3 trong worktree mới hơn blob report đã kiểm trong index; tạo lại index cuối sau khi chốt tài liệu.

| Phạm vi | Kết quả tạm thời | Giới hạn / việc còn mở |
| --- | --- | --- |
| Quy mô và độ khớp worktree | 129 entry stage 0, tổng 11.498.742 byte. Cả 129 đường dẫn đều có trong worktree. 128 blob khớp chính xác; một lệch là `docs/execution_state.md` (blob ứng viên `828b142eb45722ab579b8a8473fefbb02efb849f`, worktree `ca8428dda1a0ab01b312bbb07bb0e89f1190805f`). Danh sách 31 đường dẫn nguồn/config/tài liệu cốt lõi được QA xác định đều có; không thiếu notebook, các module dùng bởi Book, file cấu hình, lockfile, workflow deploy hoặc tài liệu hướng dẫn chính. | Ứng viên giữ bản `execution_state.md` trước cập nhật worktree. Đồng bộ lại blob này và refresh toàn index sau khi QA report/state cuối ổn định. Checklist đã được đồng bộ vào index tạm trước audit; không thay câu chữ checklist. Git index thật vẫn clean tại lúc kiểm tra. |
| Dữ liệu, cache, profile và cấu hình công cụ | Không có đường dẫn raw CSV, dữ liệu sinh, cache, môi trường ảo, profile trình duyệt, cookie/key store hoặc credential filename. `data/raw`, `data/interim`, `data/processed`, `outputs/figures` và `outputs/tables` chỉ có `.gitkeep`. Không có `.agents/`, `.codex/`, `.specify/`. Quét chữ ký credential/token trên 110 blob UTF-8 không có hit; 19 blob nhị phân, gồm ảnh PNG, không được quét như văn bản. | Quét chỉ bao phủ mẫu và đường dẫn nêu trên; không thay cho rà trực quan mọi screenshot. Kiểm tra này không truy cập GitHub/Moodle hoặc URL bên ngoài. |
| Độ đầy đủ liên kết nội bộ | Kiểm 117 tham chiếu CommonMark/MyST/HTML trong Markdown, nguồn Markdown của notebook và TOC `myst.yml`; cả bốn mục TOC đều có file đích, không có target local hỏng trong ứng viên. | Không kiểm tra URL ngoài, fragment khi render, giao diện trang, hay build MyST; các bước đó vẫn chờ gate thích hợp và quyền đã thống nhất. |
| Kích thước và file backup | Ba blob từ 1 MB trở lên: Temporal 3.103.275 byte, ảnh `agent_runs/qa/g5-visual-20261202/text-silhouette-narrow.png` 1.523.576 byte, Text 1.468.835 byte. Các tệp lớn kế tiếp là `uv.lock` 637.463 byte và ảnh `book-home-desktop-full.png` 514.839 byte. | Kích thước notebook và ảnh QA được ghi nhận, chưa phải lý do tự động loại. `.github/workflow-backup/pages-uv.yml` còn trong ứng viên nhưng không nằm trong TOC/README tree; xác định có giữ bản backup này trong cây phát hành cuối hay không. |
| Whitespace trên ứng viên | `git diff --cached --check` với index tạm thoát 2 và ghi 29 vị trí: 17 hard break trong `docs/text_checklist.md`, 8 hard break Markdown có chủ ý ngoài checklist và 4 dòng trắng cuối log. | Giữ nội dung và bytes checklist theo yêu cầu; rà lại trên index cuối. Không sửa log lịch sử hoặc hard break trong lượt audit. |

Blob notebook Text trong ứng viên khớp worktree SHA-256 `f17f65c0760e3de665ff60c68fe74bf58009fc5e761821b0a3f224e4c3718f89`; cell `56ce34a6` có projection năm cột và output/count rỗng theo trạng thái **PENDING_USER_EXECUTION**. Không chạy notebook, build, preview, hoặc lệnh truy cập remote. Các kết quả này chỉ áp dụng cho tree `44a82b27…`; chưa nghiệm thu C.3 và không thay checklist marker.

## Kiểm tra trực quan PNG trong index ứng viên — 02/12/2026

**PREPARATORY / NOT ACCEPTED.** Rà trực quan 19 PNG trong index ứng viên cố định SHA-256 `b795497653013af88aaf736fb4892b9bc4a393af676ae776664ca85c232f09c0`, tree `44a82b27f4728a3ad5963aaa1a31accf8293c975`. Cả 19 blob PNG khớp chính xác file worktree tại thời điểm rà (`git hash-object --no-filters`); không có mismatch. Mở ảnh trực tiếp để xem, không OCR, notebook, build hay preview.

Không thấy credential, token, cookie/profile trình duyệt, dữ liệu trình duyệt hoặc PII riêng tư hiển thị. Tên sinh viên và MSSV xuất hiện trên một số ảnh Book/license, là danh tính đồ án đã được chủ đích công khai trong README và trang mở đầu nên nằm ngoài phạm vi PII cần loại ở lượt này. Mã nguồn, sơ đồ, thống kê/mô hình và thông tin nguồn dữ liệu là nội dung dự án dự kiến. Không ảnh nào cần loại hoặc che dựa trên nội dung nhìn thấy.

Danh sách đã rà:

1. `agent_runs/qa/g5-current-report-mermaid-1.png`
2. `agent_runs/qa/g5-current-report-mermaid-2.png`
3. `agent_runs/qa/g5-current-report-mermaid-3.png`
4. `agent_runs/qa/g5-current-report-mobile.png`
5. `agent_runs/qa/g5-license-update-visual-20261202/book-home-desktop-full.png`
6. `agent_runs/qa/g5-license-update-visual-20261202/book-home-desktop.png`
7. `agent_runs/qa/g5-license-update-visual-20261202/book-home-narrow-full.png`
8. `agent_runs/qa/g5-license-update-visual-20261202/license-desktop.png`
9. `agent_runs/qa/g5-license-update-visual-20261202/license-section-desktop.png`
10. `agent_runs/qa/g5-visual-20261202/book-home-desktop.png`
11. `agent_runs/qa/g5-visual-20261202/report-mermaid-1-desktop.png`
12. `agent_runs/qa/g5-visual-20261202/report-mermaid-1-narrow-full.png`
13. `agent_runs/qa/g5-visual-20261202/report-mermaid-1-narrow.png`
14. `agent_runs/qa/g5-visual-20261202/report-mermaid-2-desktop.png`
15. `agent_runs/qa/g5-visual-20261202/report-mermaid-3-desktop.png`
16. `agent_runs/qa/g5-visual-20261202/temporal-desktop.png`
17. `agent_runs/qa/g5-visual-20261202/temporal-narrow.png`
18. `agent_runs/qa/g5-visual-20261202/text-silhouette-desktop.png`
19. `agent_runs/qa/g5-visual-20261202/text-silhouette-narrow.png`

Giới hạn: đây là rà nội dung hiển thị bằng mắt, không kiểm metadata/EXIF, dữ liệu ẩn hoặc nội dung ngoài khung hình. Kết hợp lượt quét mẫu trên 110 blob UTF-8 đã ghi ở trên, việc rà này bao phủ 129 blob của đúng index cố định (110 văn bản, 19 PNG); kết quả chỉ áp dụng cho cây ứng viên đó. Sau khi snapshot này được tạo, worktree có thay đổi dọn bằng chứng trùng lặp và cập nhật `docs/execution_state.md` theo thông tin lượt rà khác; thay đổi report này cũng làm snapshot cũ hơn nữa. Vì vậy chưa dùng kết quả này để đóng dòng 389 cho cây cuối: cần refresh index và xác nhận lại trên snapshot cuối. Không sửa checklist marker trong lượt này.

## QA độc lập việc dọn ba bản sao log — 02/12/2026

Kiểm tra lại worktree hiện tại trên nhánh `submission-staging`. Ba đường dẫn bản sao dưới `docs/agent_runs/qa/` đều không còn; ba file canonical dưới `agent_runs/qa/` vẫn tồn tại. SHA-256 hiện tại của các file canonical lần lượt là `2a1c2bb1114572614c43c1bfd6d4fef73a9b93d1de4c818a07e6d43e0cc77bc0` (metadata JSON), `b6bebb1413b21c80f5cf0a2b69933c7a00019af6c871d022da2f9c36ab8a96f1` (clean-build log), và `1a42a0f6a65095d113f6e2ee53e8bb4d7ed5849eac1154ab70fb90da80322d86` (render-only build log). Cả ba khớp checksum trong hai manifest `g5-source-hashes.sha256` còn lại.

Tìm kiếm toàn repository không thấy manifest, hyperlink hoặc lệnh hiện hành nào trỏ tới ba đường dẫn bản sao đã xóa. Các tham chiếu hiện hành tới log/metadata trỏ đường dẫn canonical `agent_runs/qa/`; những chỗ còn nhắc thư mục `docs/agent_runs/qa/` là ghi nhận lịch sử trong checkpoint hoặc biên bản kiểm định. `docs/execution_state.md` dòng 112–113 phản ánh đúng tình trạng này. Bằng chứng `cmp -s` ngay trước khi xóa được Main ghi nhận thoát `0` cho cả ba cặp; do bản sao đã bị xóa, lượt QA này xác minh kết quả dọn, canonical và manifest, không thể so sánh lại byte với bản sao cũ.

Việc dọn này giảm ba artifact trùng, nhưng chưa đủ để đóng các tiêu chí final repository. Các dòng C.3.1 387, 389, 390 và trạng thái gate vẫn **MỞ / PREPARATORY / NOT ACCEPTED** cho đến khi cây ứng viên cuối được dựng, rà lại và C.2 đạt điều kiện trước đó. Không sửa checklist, notebook, hoặc nội dung sản phẩm trong lượt này.

## QA kiểm tra xóa workflow backup — 02/12/2026

Trong worktree hiện tại, `.github/workflow-backup/pages-uv.yml` không còn tồn tại. Workflow được theo dõi hiện tại là `.github/workflows/deploy.yml`; cấu hình này chạy khi push vào `main` và thực hiện render-only build. Rà README, tài liệu hiện hành, cấu hình MyST, `.gitignore` và workflow cho thấy không có tham chiếu hiện hành nào tới file backup. Tham chiếu duy nhất còn lại là ghi chú trong phần audit index ứng viên cũ của biên bản này, mô tả chính xác trạng thái tại snapshot trước khi xóa.

Lịch sử Git cục bộ vẫn giữ file tại commit `9dfdbc4` (`ci: deploy Pages with MyST workflow`); `origin/main:.github/workflow-backup/pages-uv.yml` có thể đọc được từ object database hiện có. Không truy cập mạng hoặc kết luận workflow/deployment trên remote còn hoạt động. Bằng chứng chỉ xác nhận file đã bỏ khỏi worktree hiện tại, có workflow thay thế trong cấu hình cục bộ và file cũ còn trong lịch sử Git.

Đây là một bước dọn artifact nhưng chưa đóng C.3.1 dòng 387: cần rà cây ứng viên cuối sau khi nguồn ổn định. Không sửa checklist, notebook hoặc cấu hình sản phẩm trong lượt kiểm định này.

## Kiểm định C.3 trên candidate hiện tại — 03/12/2026

**Kết luận: C.3 chưa nghiệm thu.** QA rà đủ 87 tiêu chí trên candidate local và đối chiếu README, hai notebook, mục lục MyST, danh sách file, output đã lưu, báo cáo C.2 và lịch sử Git cục bộ. Không chạy notebook/cell, không build, không truy cập URL ngoài, GitHub hoặc Moodle. Checklist không được sửa trong lượt này.

### Candidate và bằng chứng

Snapshot được QA kiểm tra trước khi thêm phần báo cáo này có tree `70c05731454f0e848c6a5c94a996afbc61f6a7be`, temporary index SHA-256 `19bbe73a05edea63c7a1aab29becc9e62ae3c038e8f7c20fc43ec201a077e7f2`, 131 đường dẫn và 11.682.290 byte. Danh sách nguồn gồm README, bốn file trong TOC, hai notebook, report, cấu hình và lockfile, module khôi phục dữ liệu, module Text, script, workflow cùng tài liệu được README dẫn. `myst.yml` trỏ tới đủ bốn file có trong candidate. Các thư mục cấu hình agent, `.env`, môi trường ảo, cache, dữ liệu thô, kết quả sinh và `_build` không nằm trong candidate; các thư mục dữ liệu/output chỉ giữ placeholder `.gitkeep`.

README hiện tại SHA-256 `c4b7d99a0eecd76b8a96d1823d23f0a68b682726ebf1693f9a027922f143b04b`. Phần trạng thái khớp C.2 report mới: 112/113 tiêu chí đã kiểm chứng, checkpoint MiniLM tải từ `HF_HOME` tách biệt, dòng 267 về GitHub còn hoãn và C.6 đang chờ lượt chạy cuối. G5 được ghi rõ là build lịch sử trên revision trước. Tên và MSSV khớp trang mở đầu theo xác nhận của người dùng.

| Phạm vi | Kết quả kiểm tra hiện tại |
| --- | --- |
| Mục lục và đường dẫn nội bộ | Markdown, HTML và notebook Markdown có 250 tham chiếu; thêm 4 mục TOC thành 254 tham chiếu. Có 127 đích local, không có đích hỏng; 127 URL ngoài chưa được mở. |
| Notebook và bảng audit Text | Temporal `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6`: 26/26 ô mã có output, count 1–26, không có lỗi. Text `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17`: 27/27 ô có output, count 2–28, không có lỗi. Ô `56ce34a6` có output count 12 ở cả `text/plain` và `text/html`, giữ đủ năm cột đã duyệt và không có `First candidate` hoặc `Context`. |
| Credentials và ảnh QA | Quét các blob UTF-8 trong candidate theo mẫu private key, GitHub/Hugging Face/Kaggle/AWS token, Slack token và credential assignment: không có hit. 19 PNG trùng nội dung với bộ ảnh đã được rà trực quan trong iteration trước. Lượt cũ không thấy credential hoặc PII riêng tư hiển thị. |
| Artifact và kích thước | Candidate có 131 đường dẫn, 125 blob nội dung khác nhau. Các nhóm trùng là hai manifest G5 được dẫn trong checklist/báo cáo, hai log C.2.3 được ghi trong manifest, và năm placeholder `.gitkeep`. Không thấy profile, cache hoặc file tạm trong candidate. Ba blob lớn hơn 1 MB: Temporal 3.103.275 byte, Text 1.564.634 byte và ảnh `text-silhouette-narrow.png` 1.523.576 byte. |
| Lệnh README | Cả năm khối lệnh `bash` phân tích được bằng `bash -n`; `scripts/preview.sh` qua `sh -n`. QA không chạy lệnh tải dữ liệu/tài nguyên, notebook, preview hoặc build, nên kiểm tra cú pháp chưa chứng minh mọi lệnh chạy thành công. |
| Git và whitespace | Nhánh `submission-staging`, HEAD `1b2305060734ac10bf1bb967f51bf4a99d80448d`. Candidate index là tạm thời; Git index thật không được stage hoặc commit trong lượt này. `git diff --cached --check` trên candidate ghi 29 vị trí đã phân loại ở phần trước: 25 hard break Markdown có chủ ý và 4 dòng trắng cuối log. |

### Kết quả theo checklist

Checklist `docs/Quality&Book.md` có 77/87 marker C.3 đang checked, 10 marker đang mở; SHA-256 hiện tại `60664035ff6dc29df1d2daa015e38014e27d0ac49cfb425f3db45e5e02ddc1d5`. QA xác nhận bằng chứng đủ để Main đồng bộ marker cho ba mục đang mở: 387, 389 và 390. Nếu chỉ cập nhật ba marker này, C.3 sẽ là 80/87, còn bảy mục mở. QA không thay marker trong lượt này.

| Tiêu chí | Kết quả QA | Ghi chú |
| --- | --- | --- |
| 371–386, 388 | PASS | Cấu trúc, vị trí file, cấu hình môi trường và các đường dẫn nội bộ khớp candidate. Có 127 đích local hợp lệ. Kích thước file lớn đã được ghi nhận. |
| 387 | PASS | Candidate không chứa cache, profile, môi trường ảo, dữ liệu raw hoặc build output. Các bản trùng còn lại được dẫn trong manifest/checklist/báo cáo hoặc là placeholder có chủ đích. |
| 389 | PASS | Quét mẫu không có hit; 19 PNG không đổi so với bộ đã rà trực quan. Phạm vi không bao gồm metadata ẩn/EXIF hoặc URL ngoài. |
| 390 | PASS cho source tree candidate | Candidate có đủ bốn route Book, module được notebook dùng, lockfile, script và cấu hình. Đây là xác nhận độ đầy đủ của candidate tạm, không xác nhận rằng các file đã được commit hoặc có trên remote. |
| 394–397, 401–407, 411–419, 423–443 | PASS | README có danh tính, mục tiêu/phạm vi, dữ liệu, cấu trúc và hướng dẫn. Các ghi chú nguồn, license và cấu hình khớp với hồ sơ C.2 hiện hành. |
| 444 | PENDING_USER_EXECUTION | Cú pháp lệnh đã qua kiểm tra tĩnh. QA chưa chạy các lệnh hướng dẫn; các lệnh notebook, tải tài nguyên và build phải theo quyền thực thi của người dùng hoặc bước render-only đã thống nhất. |
| 448–453, 457–460, 462, 464 | PASS | README ghi đúng lệnh/route và trạng thái hiện tại. Finding cũ về câu cold-cache đã được sửa trước snapshot này. Nội dung README phù hợp output đã lưu. |
| 461 | OPEN | 127 đích nội bộ hoạt động trong candidate; 127 URL ngoài chưa kiểm tra. QA không truy cập URL theo phạm vi lượt này. |
| 463, 478–479 | DEFERRED_BY_USER | Kiểm tra GitHub trực tiếp và push vẫn để sau theo yêu cầu người dùng. |
| 468–477 | PASS | QA rà trạng thái, file mới/xóa/đổi tên, ignore và lịch sử commit cục bộ. Không truy cập remote. |
| 480 | OPEN · MAJOR | Các thay đổi trong candidate chưa được đưa lên remote. Yêu cầu GitHub này đang hoãn theo người dùng. |
| 481 | OPEN · MAJOR | Chưa chốt source revision cuối sau C.4/C.6. C.6 vẫn cần lượt chạy notebook và build execute do người dùng thực hiện. |

C.3 chưa thể nhận PASS hoặc CONDITIONAL_PASS: còn mục 444 cần kiểm tra lệnh, 461 cần rà URL, các mục GitHub đang hoãn, và hai mục Major 480/481 chưa được giải quyết. C.2 hiện là 112/113; row 267 về GitHub vẫn `DEFERRED_BY_USER`.

## Kiểm định lại ba mục README được chọn — 03/12/2026

QA đối chiếu README hiện tại (SHA-256 `8de21c83af13903b95e1b982601593d1b304fddd57a281120b385a3b72cd1433`) với checklist hiện tại (SHA-256 `3de1080b910bb6d22383d93ac80d9d3f42d4244da73a4d3ad064b20b3ddcc538`). Ba checkbox ở dòng 444, 461 và 463 vẫn mở; phần này chỉ ghi kết quả kiểm định, không đổi checklist.

| Dòng | Tiêu chí | Kết luận | Bằng chứng và việc còn lại |
| ---: | --- | --- | --- |
| 444 | Kiểm tra tất cả lệnh hướng dẫn có thể thực thi | OPEN | Năm khối bash trong README qua `bash -n`; `scripts/preview.sh` qua `sh -n`. Các lệnh khôi phục dữ liệu, kiểm tra checksum năm CSV và tải NLTK đã chạy thành công; checksum khớp dữ liệu đã ghim và NLTK báo các gói đã sẵn sàng. `uv sync --locked --only-group book` cùng hướng dẫn khôi phục môi trường đầy đủ `uv sync --locked` đều chạy thành công; lệnh đầu thay 70 package và lệnh sau phục hồi chúng, đúng với cảnh báo mới trong README. `jupyter book build --help` và `jupyter book start --help` xác nhận các tùy chọn được hướng dẫn tồn tại. Chưa chạy preview hoặc build; theo flow đã thống nhất, sẽ chạy render-only sau khi người dùng lưu output notebook mới. Vì vậy chưa có bằng chứng thực thi cho toàn bộ hướng dẫn. Không chạy notebook hay `--execute`. |
| 461 | Kiểm tra tất cả liên kết | PASS | Cả 7 đường dẫn cục bộ đều tồn tại. 15 URL công khai đã được mở/xác minh và truy cập được; đa số trả HTTP 200/206. Python GET tới trang cấp phép Stack Overflow trả 403, nhưng trang cấp phép mở được trong trình duyệt. `http://localhost:3000/` là địa chỉ preview cục bộ được README nêu đúng vai trò; chưa kiểm tra live vì preview chưa chạy. Bằng chứng hiện tại đủ cho tính hợp lệ của các liên kết trong README; không bao gồm việc kiểm tra các route được tạo bởi preview. |
| 463 | Kiểm tra khả năng đọc trên GitHub | OPEN | Remote `submission-staging` vẫn hiển thị README phiên bản cũ tại revision `1b230506`; bản đó còn placeholder MSSV, trạng thái notebook cũ và đường dẫn cũ. README hiện tại chưa có trên remote nên chưa thể kiểm tra cách GitHub render đúng phiên bản này. Để mở mục, cần xem bản remote sau khi source cuối được đưa lên theo work order. |

README hiện nêu đúng flow: người dùng chạy riêng notebook, lưu output, sau đó QA dùng render-only build; lệnh `--execute` được trình bày như lựa chọn chạy lại toàn bộ notebook. README cũng cảnh báo nhóm `book` thay thế các package nghiên cứu trong `.venv` và hướng dẫn `uv sync --locked` để khôi phục môi trường đầy đủ. Các thử nghiệm nêu trên xác nhận hành vi đó. Chưa có build hoặc preview trong đợt này.

Kết luận cho ba mục: **461 PASS; 444 và 463 OPEN**. Marker vẫn để mở cho đến khi checklist được cập nhật theo quy trình của dự án. Kết luận này không nghiệm thu toàn bộ C.3; các mục 478–481 vẫn chờ giai đoạn cuối theo work order của người dùng.

### Findings cần đồng bộ

| Finding | Mức độ | Bằng chứng | Hành động |
| --- | --- | --- | --- |
| C3-20261203-01: tóm tắt C.3 cũ | MINOR | Phần mở đầu report và các đoạn C.2 trước đó còn ghi 111/113, cold MiniLM `PENDING_USER_EXECUTION` và README hash cũ. C.2 report hiện ghi 112/113, cold retrieval PASS, row 267 deferred; README hiện tại đã cập nhật. | Thêm summary hiện hành ở đầu hoặc cuối report, giữ các iteration cũ như lịch sử. |
| C3-20261203-02: execution state cũ | MINOR | `docs/execution_state.md` còn dẫn candidate 129 entry/tree `44a82b27…`, Text SHA `f17f65…` và output cell `56ce34a6` rỗng. Candidate hiện là 131 entry/tree nêu trên; Text SHA `92f00a8b…`, cell đã có output. | Main cập nhật execution state theo snapshot QA này và giữ dấu vết các checkpoint trước. |
| C3-20261203-03: marker C.8 lệch | MINOR | Trong `docs/Quality&Book.md`, dòng 1359 và `docs/master_checklist.md` dòng 39 đều để C.3 chưa hoàn thành, nhưng C.8 Execution Order dòng 1416 vẫn `[x]`. C.3 hiện chưa được nghiệm thu. | Bỏ marker checked tại dòng 1416, chỉ đổi trạng thái checkbox; giữ nguyên câu chữ. |

**Regression và giới hạn:** README stale status đã được sửa trước candidate hiện tại; hash README trên báo cáo là revision đã QA. QA không chỉnh source, checklist hoặc execution state. Report này được nối sau khi candidate tree `70c05731…` được kiểm; việc thêm iteration làm blob report thay đổi, vì vậy Main cần dựng lại temporary index sau khi cập nhật report, execution state và các marker đã được QA xác nhận. Không push, deploy, chạy notebook hoặc build trong iteration này.

## Addendum theo work order: hoãn các mục cần thao tác cuối — 03/12/2026

Theo chỉ đạo của người dùng, các mục C.3 cần thao tác cuối hoặc liên quan tới GitHub có thể để lại cho lượt nghiệm thu cuối. QA chưa cần kiểm định các mục này trong đợt hiện tại. Giữ nguyên trạng thái mở của các checkbox:

| Dòng | Mục | Trạng thái trong đợt này |
| ---: | --- | --- |
| 444 | Kiểm tra tất cả lệnh hướng dẫn có thể thực thi | Hoãn tới lượt cuối. |
| 461 | Kiểm tra tất cả liên kết | Hoãn tới lượt cuối, gồm kiểm tra URL ngoài. |
| 463 | Kiểm tra khả năng đọc trên GitHub | Hoãn tới lượt cuối. |
| 478 | Push các mốc công việc đã hoàn thành | Hoãn tới lượt cuối theo work order. |
| 479 | Kiểm tra repository trên GitHub | Hoãn tới lượt cuối theo work order. |
| 480 | Đảm bảo các thay đổi cần thiết không chỉ tồn tại trên máy local | Hoãn tới lượt cuối; cần xử lý phần GitHub. |
| 481 | Chuẩn bị phiên bản mã nguồn cuối cùng cho bước nghiệm thu | Hoãn tới lượt cuối sau khi tích hợp và kiểm định C.4/C.6. |

Các mục trên vẫn bắt buộc trước khi nghiệm thu đầy đủ C.3. QA không đánh dấu chúng là PASS, miễn trừ hoặc CONDITIONAL_PASS. C.3 chưa PASS cho đến khi các mục này được xử lý và có bằng chứng ở lượt cuối.

Trên candidate tree `70c05731454f0e848c6a5c94a996afbc61f6a7be`, QA giữ kết luận độc lập PASS cho các mục 387, 389 và 390 như đã ghi ở iteration hiện tại. Đây là kết quả kiểm tra tĩnh của cây ứng viên local tại snapshot đó. Kết quả này đủ để chuyển sang **chuẩn bị C.4** theo work order của người dùng; nó không nghiệm thu toàn bộ gate C.3. Nếu source trong ba mục này thay đổi, cần rà lại bằng chứng trên candidate mới. Addendum này chỉ ghi nhận thứ tự công việc, không sửa checklist, execution state hoặc source.

Sau iteration QA, Main đã đồng bộ ba marker 387, 389, 390 và bỏ marker C.3 ở C.8 dòng 1416. Checklist hiện là 80/87 cho C.3, SHA-256 `fe92c7cd582c42a8a9c07b74d10a1011131849e636e00f0627dd7e740323847b`; bảy dòng 444, 461, 463, 478–481 còn mở. Marker C.3 trong master checklist và marker hoàn thành tại dòng 1359 vẫn mở. Việc này xử lý finding `C3-20261203-03` mà không đổi nội dung checklist.

## Tái phân loại bảy mục C.3 còn mở — 03/12/2026

QA đối chiếu checklist SHA-256 `abb28ce48a2b108721c702ba66289aa6868462f7f6d2fec1762ea42fa91de5a2`, README SHA-256 `f6896037d1d8c169898f54743ebbc9275ab8922636cdc57717136c4dd98e75e8` và [biên bản tái kiểm README](C3_readme_current_recheck_20261203.md), SHA-256 `b23267fbde42f4e49c44dc26573a664cd74e5883c907a32968cb030082c1328c`. C.3 vẫn 80/87. QA không sửa checklist, không chạy lệnh hướng dẫn, không mở GitHub và không thay đổi remote.

| Dòng | Việc còn mở | Bằng chứng hiện có | Điều kiện xử lý |
| ---: | --- | --- | --- |
| 444 | Chạy thử tất cả lệnh trong hướng dẫn | Năm khối bash qua `bash -n`; bước này chỉ xác nhận cú pháp. | Chạy các lệnh phù hợp trong lượt cuối. Lệnh tải dữ liệu/tài nguyên, preview và build cần môi trường hoặc output đúng revision. |
| 461 | Xác minh tất cả liên kết | 21 liên kết Markdown và 4 autolink đã rà; các đích tương đối đều tồn tại. Trong 15 URL ngoài được probe, 11 trả 200, 1 trả 403 và 3 trả 404. Các mã này chưa đủ để kết luận URL 403/404 bị hỏng. | Đối chiếu các URL chưa rõ trạng thái trong lượt kiểm tra liên kết cuối. |
| 463 | Xem khả năng đọc README trên GitHub | Chưa có bằng chứng từ giao diện GitHub. | Kiểm tra sau khi bản remote cần nghiệm thu đã sẵn sàng. |
| 478 | Push các mốc công việc | Chưa push trong đợt QA này. | Để giai đoạn phát hành cuối theo yêu cầu của người dùng. |
| 479 | Xem repository trên GitHub | Chưa kiểm tra repository từ giao diện hoặc nội dung remote. | Kiểm tra cùng lượt với việc push và đối chiếu source. |
| 480 | Xác nhận thay đổi cần thiết có trên remote | Worktree còn thay đổi chưa commit. Trạng thái remote-tracking cục bộ không xác nhận remote mới nhất. | Đối chiếu remote sau khi bản nguồn cuối được đưa lên. |
| 481 | Chốt source để nghiệm thu | Candidate 131 đường dẫn `70c05731…` đã cũ; worktree hiện khác snapshot đó. | Dựng lại và rà source candidate sau khi C.4/C.6 hoàn tất. |

Cả bảy mục được giữ mở và để đến lượt cuối theo work order. Đây là trì hoãn thứ tự xử lý, không miễn trừ kiểm định C.3. Gate chưa thể PASS cho đến khi có đủ bằng chứng tương ứng. Không có notebook, kernel hay build nào được chạy.

## Main integration — cập nhật marker C.3 — 03/12/2026

Main ticked duy nhất marker dòng 461 sau khi QA kết luận **PASS**. README có bảy liên kết cục bộ hợp lệ và 15 URL công khai được kiểm tra; kết quả của Stack Overflow được mở trực tiếp trong trình duyệt sau khi client HTTP trả 403. Dòng 444 vẫn mở vì preview/build chưa chạy sau khi người dùng lưu output mới. Dòng 463 vẫn mở vì README hiện trên GitHub là phiên bản cũ; các dòng 478–481 tiếp tục chờ giai đoạn phát hành cuối.

C.3 hiện có 81/87 mục đã tick và sáu mục còn mở: 444, 463, 478–481. Quality & Book có 584/880 marker đã tick, SHA-256 `1441e1de83eaec14ee06135cfc226c78968269032719ebdab12f7ea86617650c`; normalized content hash giữ nguyên `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`. Chỉ marker dòng 461 đổi; nội dung checklist không đổi.

## Kiểm định cuối — 03/12/2026

QA kiểm tra lại C.3 trên ứng viên đã push. Sáu tiêu chí từng mở đều đạt:

- **444:** các lệnh README có bằng chứng runtime hoặc helper check. QA chạy chính xác `./scripts/preview.sh` trong worktree tạm; môi trường cài từ lockfile, bốn route được dựng và preview trả HTTP 200. [Receipt](../../../agent_runs/qa/c3-preview-script-20261203/receipt.json) và [log](../../../agent_runs/qa/c3-preview-script-20261203/preview.log).
- **463:** README hiển thị được và dễ đọc trong GitHub Preview ở desktop 1440 px. QA mở nội dung thực tế từ repository công khai, không chỉ đọc file local.
- **478–481:** năm commit có ý nghĩa đã được push; remote `main` và nhánh mặc định `master` chứa cùng cây nguồn. QA kiểm tra repository, các file cần thiết, lịch sử và notebook/report trong commit.

Remote tree không chứa dữ liệu thô. GitHub Pages dùng `main:/`, trạng thái `built`, và workflow triển khai đã thành công. Phần trạng thái README được cập nhật cùng báo cáo QA trong đợt handoff; thay đổi này không sửa code khoa học hoặc notebook output. C.3 được nghiệm thu **PASS, 87/87**.
