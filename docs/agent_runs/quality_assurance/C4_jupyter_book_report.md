# C.4 Jupyter Book Organization & Presentation

**Kết quả Iteration 15 (03/12/2026): PREPARATORY / NOT ACCEPTED.** Khi kết thúc lượt đó, C.4 có 81/103 mục đã tick. Iteration 15 xác nhận tĩnh mục tránh code cell quá dài sau khi tách sáu cell theo các bước phân tích. Text có 43 ô mã, trong đó 28 chưa có output; Temporal có 31 ô mã, trong đó 13 chưa có output. C.4.2 vẫn PASS trên source.

**Trạng thái hiện tại sau Iteration 42 (03/12/2026): PREPARATORY / NOT ACCEPTED.** C.4 có 102/103 mục đã tick; mục còn mở là kiểm tra cấu hình GitHub Pages. C.4.7, C.4.8 và C.4.9 đã qua kiểm tra desktop sau khi QA xác nhận bảng rộng cuộn được, hình tải đầy đủ và công thức không lỗi. Quality & Book có 603/880 mục đã tick. Cả hai notebook vẫn cần một lượt chạy sạch từ kernel mới và build tích hợp cuối theo ER-C2-C6-01. QA bỏ kiểm tra mobile theo yêu cầu người dùng.

## Lượt rà soát ban đầu (lịch sử)

Đã đối chiếu checklist C.4.1 đến C.4.9 trong [Quality & Book](../../Quality%26Book.md), cấu hình MyST, trang đầu Book, báo cáo, cấu trúc Markdown/output của hai notebook và metadata render còn trong `_build/html`. QA rà độc lập 24 yêu cầu C.4.2 trên source và xác nhận từng mục đạt. Không chạy notebook, build hay preview.

| Nguồn | SHA-256 hiện tại |
|---|---|
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e` |
| `book/report.md` | `32f3292b520b905ecd626ef76033ab86a63dda49c467e7b6a0f0ade3a8157b20` |
| `book/time_series/temporal.ipynb` | `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6` |
| `book/text/text_preprocessing.ipynb` | `f17f65c0760e3de665ff60c68fe74bf58009fc5e761821b0a3f224e4c3718f89` |

Checklist C.4 có 103 tiêu chí. Hiện 27 mục đã được tick và 76 mục còn mở. C.4.1 có 3/9 mục đã tick, còn 6 mục mở; QA xác nhận cả 24/24 tiêu chí nội dung của C.4.2. C.4.3 đến C.4.9 còn 70 mục mở.

## Kết quả rà theo tiểu mục

| Tiểu mục | Bằng chứng tĩnh | Trạng thái / việc còn lại |
|---|---|---|
| C.4.1: Book Structure | `myst.yml` khai báo một book với bốn route theo thứ tự: trang đầu, Temporal, Text, báo cáo. `book/report.md` trình bày kết quả, thảo luận, hạn chế, kết luận và mục “Nguồn dữ liệu và mô hình”. | 14 tài liệu tham khảo có trong source; Iteration 17 xác nhận link và metadata nguồn. Cấu trúc đã qua rà tĩnh; bốn route vẫn cần xác nhận trên bản render cuối. |
| C.4.2: Introduction Page | `book/index.md` hash `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e`. Trang ghi thông tin sinh viên/môn học, giới thiệu vai trò và phạm vi của tiền xử lý, mục tiêu, hai nhánh dữ liệu, vai trò đánh giá của mô hình downstream và cách EDA dẫn đến so sánh, bằng chứng, quyết định. | **PASS nội dung, 24/24 tiêu chí.** QA đối chiếu từng yêu cầu với đề bài, README, hai notebook và report; xác nhận liên kết, giấy phép và hướng dẫn khôi phục còn nguyên. Bản render của revision này vẫn cần được kiểm tra trong lần tích hợp cuối. |
| C.4.3: Book Configuration | MyST có title, description, GitHub URL, theme và bốn đường dẫn TOC chính xác. `jupyter book build --html --strict` render cả bốn route; help xác nhận `--execute` mặc định false và lệnh build không truyền cờ này. | Cấu hình và route đã qua kiểm tra tĩnh/render. Thiết lập Pages từ xa vẫn chờ kiểm tra trên GitHub. |
| C.4.4: Navigation & Cross-references | Cả bốn route đều có trong TOC. QA kiểm tra 14 lần xuất hiện của liên kết nội bộ, tương ứng 13 cặp nguồn/đích; mọi đích đều tồn tại. 32 URL ngoài xuất hiện 59 lần, và link review hoàn tất ở Iteration 17. | **PASS_STATIC** cho liên kết nội bộ và ngoài. Anchor/route trong HTML vẫn cần kiểm tra trên render cuối. |
| C.4.5: Language & Terminology | Tiếng Việt là ngôn ngữ chính. Các thuật ngữ được định nghĩa tại lần dùng đầu trong index, report và Markdown của Text notebook. | **PASS_STATIC** ở Iteration 17 cho cách dùng và giải thích thuật ngữ trong source. Các ô checklist C.4.5 đã được tick. |
| C.4.6: Mathematical Presentation | QA tìm thấy 115 công thức inline trong HTML; markup KaTeX và annotation khớp source, không có dấu hiệu parse error. Markdown có công thức Zipf, định nghĩa `n` và `df_t` cho TF-IDF, cùng phần giải thích ký hiệu trong Temporal. | Hai marker công thức inline và lỗi render đã được tick. QA chưa kiểm tra stylesheet bên ngoài trên browser. |
| C.4.7: Table Presentation | QA đối chiếu các bảng với số liệu báo cáo; marker đối chiếu kết quả đã được tick. Hai bảng Text lưu p-value đúng. QA phát hiện số 0 do thư viện trả về trong các bảng stationarity Temporal. Main sửa hai bảng để ghi `Dưới miền xấp xỉ` và gắn dấu biên KPSS vào p-value; dữ liệu số gốc không đổi. | QA đã duyệt tĩnh cách sửa. Output của `cf1f4ad8` và `d5acb821` đang trống; marker p-value chờ người dùng chạy và QA kiểm tra. Độ rộng và khả năng đọc bảng chờ kiểm tra trên trang render hiện hành. |
| C.4.8: Figure Presentation | QA rà 29 PNG đã lưu và phát hiện ba vấn đề: nhãn ngày chồng nhau ở `c1bad3e2`, legend che điểm ở `97a21168`, và E1/E2 khó phân biệt ở `1f24e9e5`. Main sửa locator, vị trí legend và kiểu nét; QA xác nhận tĩnh. | Output của ba cell đã xóa. Cần người dùng chạy lại, QA xem PNG mới rồi kiểm tra khả năng đọc trong Book ở chiều rộng trang thực tế. |
| C.4.9: Notebook Readability | Temporal có 31 code cell; Text có 43. QA trước đó đã xác nhận các bảng và 29 ảnh trong bản render cũ. Output của năm cell Temporal đổi nguồn đã bị xóa. | Marker về sự hiện diện đủ bảng/hình vẫn mở tới khi người dùng lưu output mới. Độ tiện đọc trong Book cần kiểm tra trên build cuối. |

## Tính áp dụng của bằng chứng render

Metadata `_build/html` ghi hash index cũ là `dbf3e39f…`; source hiện tại có hash `4eb94884…`. Vì vậy trang index và ảnh home ở desktop/500px không đại diện cho phần giới thiệu mới. Các kết quả đó chỉ ghi nhận bố cục của bản cũ.

Metadata render của Temporal (`829284b1…`), Text (`0aa91f6b…`) và report (`009cc044…`) khác hash nguồn hiện tại của các trang đó (`936f6452…`, `d9d9d241…`, `0166020f…`). Cả bốn trang trong `_build/html` đều chưa xác nhận source hiện tại. Bảng audit Text đã có output trên đĩa, nhưng chưa được đưa vào bản render theo source cuối.

## Findings và hành động tiếp theo

| Finding | Owner / vị trí / mức độ | Vấn đề và bằng chứng | Kết quả mong đợi và tiêu chí đóng | Kiểm chứng / thực thi / trạng thái |
|---|---|---|---|---|
| C4-INTRO | Main + QA · C.4.2, `book/index.md` · MAJOR · **CLOSED FOR SOURCE CONTENT** | Trang đã có các phần về bối cảnh/động lực, mục tiêu, phạm vi và phương pháp luận. QA xác nhận 24/24 yêu cầu trên source hash `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e`; dữ liệu, giấy phép, hướng dẫn khôi phục và liên kết vẫn còn. | Nội dung C.4.2 đầy đủ, nhất quán với nguồn và các liên kết cục bộ hợp lệ. Phần kiểm tra hiển thị thuộc finding C4-RENDER. | QA review độc lập đạt 24/24; coverage check đạt 4 phần và 21 dấu hiệu; whitespace check sạch; 4/4 liên kết cục bộ tồn tại. Checklist chỉ được tick sau khi QA xác nhận. Đã đóng cho source; render vẫn chờ lần tích hợp cuối. |
| C4-RENDER | Main + QA + User · bốn route Book · thiếu bằng chứng | Metadata của bản render hiện có khác nguồn notebook và report hiện hành. Text cell `56ce34a6` đã có bảng audit trên đĩa, nhưng build hiện tại chưa phản ánh source mới nhất. | Sau khi người dùng lưu output cuối, dựng đủ bốn route ở chế độ render-only. QA kiểm tra công thức, bảng, hình, điều hướng và bảng audit trên đúng revision. | Người dùng chạy tuần tự hai notebook; QA xác nhận output rồi dựng Book không dùng `--execute` theo [ER-C2-C6-01](execution_requests.md#er-c2-c6-01). PENDING_USER_EXECUTION_AFTER_SOURCE_FREEZE. |
| C4-REFERENCES | Main + QA · C.4.1/C.5.10 · `book/report.md:18–22,117–123` · MINOR | Tại snapshot đầu, sáu trích dẫn phương pháp chưa có mục bibliography đầy đủ. Iteration 10/11 xác nhận các trích dẫn đó đã có mục tương ứng trong bản report hiện hành; kiểm tra nguồn mới nhất xác nhận danh mục có 14 mục. | Mỗi trích dẫn trong thân bài phải có đúng một mục tài liệu tham khảo đã xác minh, gồm tác giả, năm, tiêu đề, venue/publication hoặc source/version, cùng DOI/URL ổn định. Dùng một định dạng thống nhất. Đảm bảo mọi mục trong danh mục được trích dẫn trong nội dung. Kiểm tra liên kết và xác nhận mục References hiển thị trong trang report của build cuối. | Phần thiếu mục trong source đã **CLOSED**. URL tham khảo và cách hiển thị mục References vẫn **OPEN** đến khi được xác minh và kiểm tra trên build cuối. Không cần chạy notebook riêng cho finding này. |
| C4-EDITORIAL | QA · hai notebook và các trang Book · chưa phân loại | QA chưa đọc toàn bộ nội dung để kiểm tra ngôn ngữ, cách định nghĩa thuật ngữ, đánh số, câu lặp và khả năng đọc. | Rà các tiêu chí C.4.5 và C.4.9 trên nguồn cuối; chỉ mở finding khi có vấn đề cụ thể. | Kiểm tra tĩnh trên revision đã chốt và đối chiếu khả năng đọc trên trang render. PENDING_REVIEW. |

C.4 vẫn ở giai đoạn chuẩn bị vì C.3 chưa được nghiệm thu. C.4 còn bảy tiêu chí mở: một mục về Pages, ba mục về bảng, một mục về biểu đồ và hai mục về khả năng đọc notebook. Xem [C.3 repository report](C3_repository_report.md) và [Execution Request ER-C2-C6-01](execution_requests.md#er-c2-c6-01) để xem trạng thái nguồn và các bước chạy cuối.

## Iteration 2 — rà source hiện tại, 03/12/2026

Trạng thái: **PREPARATORY / NOT ACCEPTED**. Đây là candidate chuẩn bị cho C.4, chưa phải source freeze. QA không chạy notebook, không build và không truy cập GitHub, Moodle hay URL ngoài. Không sửa checklist hoặc execution state.

### Ứng viên và bằng chứng

Candidate index tạm có 131 đường dẫn. Git tree là `85630e6dbf06c5591d2e136faf78da733adbf4aa`; index SHA-256 là `eb79d7417b8c045ff58a675b69492e3d2168aa23c2e20fdb8c03260d2227b637`. Các blob trong index khớp các hash source dưới đây.

| Nguồn | SHA-256 |
|---|---|
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e` |
| `book/report.md` | `24eb2485c0419996e4a50bf1f0c2617c9d21f91d8ca074fdec0396b74837d78a` |
| `book/time_series/temporal.ipynb` | `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6` |
| `book/text/text_preprocessing.ipynb` | `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17` |
| `README.md` | `c4b7d99a0eecd76b8a96d1823d23f0a68b682726ebf1693f9a027922f143b04b` |
| `docs/Quality&Book.md` | `fe92c7cd582c42a8a9c07b74d10a1011131849e636e00f0627dd7e740323847b` |
| `docs/master_checklist.md` | `fc2acf29af12d9eb641689806414e5cd348a3cb2aec7489ba04a4d2182c9d31f` |

Checklist vẫn có 27/103 mục đã đánh dấu và 76 mục còn mở: C.4.1 có 3/9, C.4.2 có 24/24, C.4.3 có 0/11, C.4.4 có 0/9, C.4.5 có 0/11, C.4.6 có 0/7, C.4.7 có 0/10, C.4.8 có 0/13 và C.4.9 có 0/9. QA giữ nguyên mọi marker.

C.2 hiện có 112/113 mục được xác minh. Tải MiniLM bằng cache lạnh đã PASS; row 267, kiểm tra dữ liệu thô trên GitHub, được người dùng hoãn. Với C.3, QA giữ PASS độc lập cho các row 387/389/390 trên snapshot đã kiểm, nhưng chưa tuyên bố nghiệm thu toàn phần: người dùng hoãn row 444, 461, 463 và 478–481 đến lượt cuối.

### Rà theo tiểu mục C.4

| Tiểu mục | Kết quả rà source | Còn cần kiểm tra |
|---|---|---|
| C.4.1 — Book Structure | **PASS tĩnh có điều kiện.** TOC có trang mở đầu, hai notebook và báo cáo; báo cáo có phần kết quả, thảo luận, hạn chế, kết luận và tài liệu tham khảo. Danh sách tham khảo hiện có 14 mục; các trích dẫn phương pháp trong báo cáo có mục tương ứng. Finding C4-REFERENCES ở lượt đầu đã stale và được đóng cho source hiện tại. | Kiểm tra bốn route trong render cuối. QA chưa mở URL tài liệu tham khảo ngoài. |
| C.4.2 — Introduction Page | **PASS, 24/24.** Source giữ thông tin sinh viên/môn học, bối cảnh, mục tiêu, phạm vi, phương pháp, giấy phép, liên kết và hướng dẫn khôi phục. | Kiểm tra trang mở đầu trên render được tạo từ source đã chốt. |
| C.4.3 — Book Configuration | **PASS tĩnh một phần.** `myst.yml` đặt title, description, theme và đúng bốn route theo thứ tự. Workflow Pages dùng lockfile và lệnh render-only, không có `--execute`. | Xác nhận route sau build. Cấu hình Pages trong tài khoản chưa được kiểm tra; phần xuất bản thuộc lượt sau. |
| C.4.4 — Navigation & Cross-references | **PASS tĩnh một phần.** Bốn route xuất hiện trong TOC. Có 10 liên kết Markdown cục bộ trong bốn nguồn Book và tất cả đích đều tồn tại. Cấp heading trong hai notebook không có bước nhảy cấp. | Kiểm tra anchor, điều hướng và liên kết sau render. Không truy cập URL ngoài trong lượt này. |
| C.4.5 — Language & Terminology | **PENDING editorial review.** Tiếng Việt là ngôn ngữ chính; cách đánh số Text từ mục 0 và Temporal từ mục 1 khớp cấu trúc từng notebook. Trong báo cáo, “phân rã additive”/“additive decomposition” và “phân rã cộng” được dùng cho cùng phương pháp. | Chọn một cách gọi chính và rà toàn văn về thuật ngữ, cách giải thích, chính tả, độ rõ và lặp ý. |
| C.4.6 — Mathematical Presentation | **PENDING render.** Source có công thức về sai phân, Zipf và TF-IDF cùng lời giải thích ký hiệu ở phần liên quan. Notebook Text ghi rõ p-value hiện bằng 0 có thể nằm dưới giới hạn biểu diễn. | Kiểm tra MathJax/LaTeX, chỉ số dưới và công thức inline/block trên bốn trang sau build. |
| C.4.7 — Table Presentation | **PENDING render.** Hai notebook có output cho toàn bộ cell mã và không có output lỗi. Text cell `56ce34a6` có execution count 12; bảng aggregate và bảng rà mẫu có output HTML/plain-text. Bảng rà mẫu giữ năm trường phân loại/đếm, không còn cột trích đoạn `First candidate` hoặc `Context`; `Manual context label` là nhãn, không phải trích đoạn. Text giải thích p-value hiển thị 0. | Đối chiếu bảng quan trọng với báo cáo và kiểm tra caption/mô tả, chiều rộng, số thập phân, p-value trên render. |
| C.4.8 — Figure Presentation | **PENDING visual review.** Output hiện có 15 PNG ở Temporal và 14 ở Text; báo cáo có 5 khối Mermaid. | Rà tiêu đề, trục, đơn vị, legend, màu, phạm vi dữ liệu, caption và khả năng đọc trong HTML của đúng source này. |
| C.4.9 — Notebook Readability | **PASS tĩnh có điều kiện.** Temporal có 59 Markdown và 26 code cell; Text có 44 Markdown và 27 code cell. Tất cả code cell đều có output; execution counts liền nhau (Temporal 1–26, Text 2–28), không có output lỗi. Các output lớn nhất là PNG; QA không thấy cell in toàn bộ dataset hay ma trận lớn. | Rà khả năng đọc sau render. Một số code cell dài, gồm Text `56ce34a6` (268 dòng), Text 214/177/163 dòng và Temporal 209/161/136 dòng; quyết định tách nếu việc đó giúp người đọc theo dõi hơn. |

### Findings và thứ tự xử lý

| Finding | Mức độ / bằng chứng | Cách đóng |
|---|---|---|
| C4-RENDER | **BLOCKING ACCEPTANCE.** `_build/html` vẫn mang hash cũ: index `dbf3e39f…`, Temporal `829284b1…`, Text `0aa91f6b…`, report `009cc044…`. Không trang nào xác nhận bốn source hash hiện tại. | Sau khi source freeze và người dùng lưu output cuối, chạy render-only theo README; QA kiểm tra đủ bốn route, anchor, bảng, hình, công thức và điều hướng. Lượt này không build. |
| C4-TERMINOLOGY | **MINOR.** Báo cáo luân phiên “phân rã additive”/“additive decomposition” và “phân rã cộng” cho cùng phương pháp. | Thống nhất cách gọi trong report và đối chiếu với nhãn trong notebook. |
| C4-NOTEBOOK-CELL-LENGTH | **MINOR / REVIEW.** Các cell mã nêu tại C.4.9 dài hơn 130 dòng; cell audit Text dài 268 dòng. | Rà từng cell sau khi đã ổn định source; chỉ tách khi ranh giới mới làm rõ bước phân tích và không làm đứt mạch output. Không chạy notebook trong vòng QA này. |
| C4-SUMMARY-MARKERS | **MAJOR / INCONSISTENT.** Master checklist dòng 40, `Quality&Book.md` dòng 1369 và dòng 1422 đánh dấu C.4 hoàn tất; report hiện vẫn PREPARATORY, C.4 mới có 27/103 marker, và render của bốn source hiện tại chưa được xác nhận. | Đề nghị mở lại ba marker tóm tắt cho đến khi C.4 được nghiệm thu trên source đã chốt và render cuối. QA không sửa checklist. |

### Kết luận

Đợt này đủ để chuyển C.4 sang giai đoạn chuẩn bị tiếp theo. C.4.2 và cấu trúc/source chính của Book đã được kiểm tĩnh; citation finding cũ đã được giải quyết. C.4 chưa được nghiệm thu vì 76 mục còn mở, hình thức render của source hiện tại chưa có bằng chứng, và các mục C.3 do người dùng hoãn vẫn chưa xử lý. Lượt cuối cần hoàn tất C.3, chốt notebook outputs, chạy render-only rồi QA kiểm tra artifact; execute build sạch vẫn là bước tích hợp cuối theo kế hoạch.

## Iteration 3 — kiểm định render-only sau clean, 03/12/2026

Trạng thái C.4: **PREPARATORY / NOT ACCEPTED**. QA chỉ đọc log và artifact sau build; không chạy notebook/cell, build hoặc mở URL ngoài. Checklist vẫn có 27/103 mục đã đánh dấu; lượt này không sửa marker.

### Source và build

Lệnh được rà là `uv run --locked --only-group book jupyter book build --html --strict`; lệnh không có `--execute`. `myst.yml` không bật execute, và workflow Pages cũng dùng lệnh render-only. Log ghi đủ bốn trang; server trả HTTP 200 cho từng route và JSON metadata. Execution count của hai notebook không đổi: Temporal 1–26, Text 2–28. Cả 26 cell mã Temporal và 27 cell mã Text đều có output, không có output lỗi.

| Nguồn | SHA-256; khớp hash trong metadata route |
|---|---|
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e` |
| `book/time_series/temporal.ipynb` | `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6` |
| `book/text/text_preprocessing.ipynb` | `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17` |
| `book/report.md` | `24eb2485c0419996e4a50bf1f0c2617c9d21f91d8ca074fdec0396b74837d78a` |
| `.github/workflows/deploy.yml` | `11836dd0461b9d6c90bef0eb8b7af0e6c2e64c88cb682db1158d5c5e7d677209` |

Build log: [lượt render đầu](../../../agent_runs/qa/c4-render-only-build-20261203.log), [lượt render sau clean](../../../agent_runs/qa/c4-clean-render-only-build-20261203.log) và [lượt build site sau clean](../../../agent_runs/qa/c4-clean-site-render-only-build-20261203.log).

### Render checks

- Hash trong metadata của cả bốn route khớp source. Các route `index`, `temporal`, `text-preprocessing` và `report` cùng JSON metadata đều trả HTTP 200 trong log build.
- Mười liên kết cục bộ trong Book trỏ tới route hoặc file tồn tại. Cả 15 ảnh của Temporal và 14 ảnh của Text đều có asset. ID của các heading không trùng nhau trong từng route. Không có fragment nội bộ bị hỏng; bốn URL có fragment dẫn tới GitHub/Kaggle và chưa được mở.
- Metadata có 71 nút công thức ở Temporal, 31 ở Text; build chứa bundle KaTeX. Có 6 bảng ở Temporal, 4 ở Text và 13 ở report. Output cell Text `56ce34a6` có bảng tổng hợp và bảng rà mẫu; không còn cột trích đoạn `First candidate` hoặc `Context`. Report có năm khối Mermaid được parser nhận diện và build chứa asset Mermaid.
- Ảnh chụp cho thấy phần đầu của bốn route desktop và trang mở đầu ở độ rộng 500 px. Chúng không bao phủ bảng, công thức, hình hoặc các phần phía dưới. Chưa có ảnh ở độ rộng hẹp hơn hay ảnh toàn trang, nên QA chưa xác nhận cách trình bày các phần đó.

### Artifact cleanup

Lượt build tăng dần đầu tiên để lại `_build/html/build/text_preprocessing-2c940cb6623fe30c16f44b50371bf719.ipynb` (SHA-256 `bde9f761728d7fc8bada7b4ca4811e93ac73be3281aae70232c0383c15601a5a`). Route Text hiện tại không dùng file này, nhưng `public.json` của lượt đó có liệt kê. Output cell cũ vẫn chứa hai cột trích đoạn `First candidate` và `Context`. Workflow Pages tải lên toàn bộ `_build/html`, nên file cũ có thể bị đưa vào artifact dù không có trang nào liên kết tới.

Sau khi clean site và build lại, file cũ đã biến mất. `public.json` chỉ còn export Text `text_preprocessing-80b100b628e3abd0609582906a9f93a9.ipynb`, có SHA-256 trùng notebook hiện tại. Vấn đề artifact cũ đã được đóng cho lượt build sạch này; lượt build tăng dần có thể giữ file cũ, nên cần clean output trước khi tạo artifact cuối.

### Kết luận

Lượt build render-only sau clean đạt kiểm tra hash source, route, liên kết cục bộ, bảng, công thức và asset hình. C.4 vẫn **PREPARATORY / NOT ACCEPTED**: còn 76 mục checklist mở, phần nhìn của bảng/công thức/hình chưa được rà đầy đủ, và người dùng vẫn hoãn C.3 các dòng 444, 461, 463, 478–481. Sau khi chốt source, cần rà các phần render còn thiếu và xử lý các mục C.3 đã hoãn. QA không thay đổi checkbox.

## Iteration 4 — thuật ngữ và build sạch mới, 03/12/2026

Trạng thái C.4 vẫn **PREPARATORY / NOT ACCEPTED**. QA chỉ đối chiếu source và artifact đã build; không chạy notebook/cell, build hay truy cập URL ngoài.

Report hiện có SHA-256 `492edabd7dafb8c0060a731a8ef06fea12f083ef83d9cd8ba1036b2bd5b653c2`. Hai notebook giữ hash từ lượt trước: Temporal `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6`, Text `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17`.

### Cách gọi phương pháp phân rã

Trong phần văn xuôi của report, cách gọi cũ “phân rã additive” và “additive decomposition” đã được thay bằng “phân rã cộng”, thống nhất với phần giải thích trong notebook Temporal. Hai tên tiếng Anh `Additive` và `multiplicative` còn lại trong bảng là nhãn phương pháp của thí nghiệm. Chúng không còn xen vào lời giải thích tiếng Việt.

Metadata render của `report.json` khớp SHA-256 report hiện tại và cũng không còn hai cụm cũ. Finding C4-TERMINOLOGY được đóng cho cách gọi này; rà soát ngôn ngữ và thuật ngữ tổng thể của C.4.5 vẫn còn mở.

### Build và output

Log [clean render mới](../../../agent_runs/qa/c4-terminology-clean-render-only-build-20261203.log), SHA-256 `e62248b387c899c611805c4a9eea9bb33bc60fd7b6d5a412d2aa41e4a7c6c72c`, ghi nhận đủ bốn trang được build và route cùng JSON metadata trả HTTP 200. Lượt này theo sau `jupyter book clean --site --html --yes`; build tiếp tục dùng render-only, không có `--execute`.

Hash trong metadata của cả bốn route khớp source: trang mở đầu, Temporal, Text và report. Các tệp export ở `_build/html/build/` cũng có hash khớp source tương ứng. `public.json` hiện có 36 mục, trong đó Text chỉ có export `text_preprocessing-80b100b628e3abd0609582906a9f93a9.ipynb`, cùng SHA-256 với notebook hiện tại. Artifact cũ chứa chuỗi `503` đã bị clean xóa; không còn tệp tương tự trong `_build/html/build/`.

Không có thay đổi notebook nên output đã lưu và execution count không đổi. C.4 vẫn chưa được nghiệm thu: 76 mục checklist còn mở, ảnh chụp chưa bao phủ bảng/công thức/hình và các mục C.3 người dùng hoãn vẫn cần xử lý. Không sửa checkbox hoặc execution state.

## Iteration 5: rà soát biên tập C.4.5 và C.4.9, 03/12/2026

Trạng thái C.4: **PREPARATORY / NOT ACCEPTED**. QA rà tĩnh toàn bộ văn xuôi Markdown trong hai notebook và `book/report.md`, cùng thứ tự cell, độ dài code và output đã lưu. Không chạy notebook/cell, build hay mở URL. Không sửa source, checklist hoặc execution state.

### Source đã rà

| Tệp | SHA-256 |
|---|---|
| `book/report.md` | `492edabd7dafb8c0060a731a8ef06fea12f083ef83d9cd8ba1036b2bd5b653c2` |
| `book/time_series/temporal.ipynb` | `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6` |
| `book/text/text_preprocessing.ipynb` | `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17` |

### C.4.5: Ngôn ngữ và thuật ngữ

Tiếng Việt là ngôn ngữ chính ở cả ba nguồn. Tên mô hình, dataset, cột và nhãn được giữ ổn định; ví dụ `all-MiniLM-L6-v2`, `Word2Vec`, `Linear SVM`, `HQ`, `LQ_CLOSE`, `LQ_EDIT` và `vehicles and fuel tanks`. Các công thức Zipf, TF-IDF, sai phân, silhouette và phân rã có giải thích ký hiệu gần chỗ dùng. Text đánh số phần 0 đến 9, Temporal đánh số 1 đến 6; số thứ tự bên trong mỗi notebook liên tục và không có cấp heading bị nhảy. Không phát hiện lỗi chính tả rõ ràng trong phần văn xuôi đã đọc.

C.4.5 còn **OPEN, MINOR** vì một số chữ viết tắt chưa được giải thích khi người đọc gặp lần đầu. Trong Text, OOV xuất hiện ở cell 4 trước khi được gọi là “token ngoài từ vựng” ở cell 43; BPE xuất hiện ở cell 4 và được mô tả bằng thao tác gộp cặp ký hiệu ở cell 43, nhưng chưa ghi tên đầy đủ; TTR có trong tiêu đề cell 17 nhưng chưa được định nghĩa; EDA xuất hiện ở cell 23 sau phần “phân tích khám phá” mà chưa nối hai cách gọi; MI chỉ xuất hiện như tên viết tắt ở phần quyết định D5, cell 48, sau công thức thông tin tương hỗ ở cell 46.

Trong Temporal, EDA xuất hiện ở heading cell 2. MCAR, MAE/RMSE và ADF/PP/KPSS đã có trong câu hỏi nghiên cứu ở cell 1 trước phần giải thích chi tiết tại các cell 65 và 69. PP có tên đầy đủ ở cell 69; ACF/PACF ở cell 56, CV/IQR ở cell 45, LOESS ở cell 73, AIC/BIC và VAR ở các cell 69/82 chưa được khai triển đầy đủ. Nên ghi tên đầy đủ hoặc nghĩa tiếng Việt ở lần đầu, rồi dùng dạng viết tắt thống nhất.

Cách gọi tiếng Anh trong phần giải thích cũng thay đổi theo đoạn. Report dùng “downstream”, “Rolling mean”, “rolling SD”, “Reference vocabulary”, “Tokenization”, “stratified 5-fold”, “collision” và “baseline” xen với phần tiếng Việt. Có thể giữ tên kỹ thuật, nhưng nên dịch hoặc giải thích ở lần đầu và chọn một cách gọi cho phần còn lại. Với `valid.csv`, notebook/report dùng cả “validation”, “tập giữ lại” và “holdout”; nên thống nhất tên là “tập giữ lại (`valid.csv`)” và ghi rõ lịch sử tập này đã được xem trong giao thức cũ.

Report nhắc lại việc validation từng được xem ở phần mở đầu (dòng 9), bảng quyết định (155, 186, 191), phần thảo luận (254) và hạn chế (262). Đây là giới hạn quan trọng nên được giữ, nhưng có thể rút các lần nhắc lại và để phần mở đầu, hạn chế cùng một dòng quyết định mang nội dung chi tiết. Không thấy lỗi đặt tên thuật toán hoặc dataset cần sửa. Các số mục hiện tại không gây nhầm lẫn; cấu trúc số 0 của Text dành cho phần thiết kế trước các thí nghiệm.

### C.4.9: Cách đọc notebook và độ dài cell

Temporal có 59 Markdown cell, 26 code cell; Text có 44 Markdown cell, 27 code cell. Tất cả 53 code cell đều có output đã lưu, execution count liền nhau trong từng notebook, không có output lỗi. Có 15 hình PNG ở Temporal và 14 ở Text. Các output là bảng tổng hợp, ví dụ lấy mẫu và biểu đồ; QA không thấy cell hiển thị toàn bộ corpus hoặc ma trận đặc trưng lớn. Mỗi phần thực nghiệm thường có phần dẫn và nhận xét, nhưng có những đoạn code liên tiếp thiếu lời dẫn giữa các bước.

Text có hai cụm dài nhất, mỗi cụm gồm năm code cell liên tiếp:

| Vị trí | Cell và độ dài | Gợi ý tổ chức |
|---|---|---|
| Sau phần EDA, cells 25 đến 29 | `b545e9a7` (163 dòng), `e295809d` (34), `3f4825d9` (65), `837672c3` (24), `1c72788e` (62). | Thêm Markdown sau `b545e9a7` để giới thiệu các bộ đếm candidate; thêm đoạn dẫn trước `1c72788e` để giải thích mẫu rà tay 24 candidate. Trong `b545e9a7`, có ranh giới tại dòng 98: dòng 1 đến 98 kiểm tra dữ liệu và phân bố; dòng 99 đến 163 lập các thống kê cấu trúc/từ vựng. Có thể tách tại đó nếu output riêng giúp theo dõi. |
| Chuẩn hóa, cells 36 đến 40 | `2614d600` (214 dòng), `e470f1c5` (25), `80149d79` (49), `09a97195` (44), `0791b596` (32). | Thêm Markdown sau `2614d600` để chuyển từ điểm N0/N1 sang kiểm tra mức giữ token; thêm lời dẫn trước `80149d79`/`09a97195` để nêu đây là phân tích riêng cho token `.NET`; giới thiệu `0791b596` như kiểm tra mất dấu code trong Body thô. Cell `2614d600` có thể tách sau dòng 107 (chuẩn hóa/ví dụ kỹ thuật) và sau dòng 175 (kiểm tra trùng), trước phần chọn N1 ở dòng 178 đến 214. |

Cell `56ce34a6` dài 268 dòng và gom cả lấy mẫu, gán nhãn thủ công, kiểm tra tính đầy đủ và tính khoảng Wilson. Có ranh giới rõ sau dòng 58 (khung mẫu và hash ID), sau dòng 181 (đối chiếu nhãn), rồi đến dòng 184 đến 268 (tóm tắt và bảng kết quả). Tách thành các cell theo ba bước này, kèm một đoạn Markdown ngắn giữa chúng, sẽ giúp người đọc kiểm tra audit mà không phải cuộn qua một cell dài.

Một số cell dài khác có điểm tách hợp lý nhưng vẫn tạo thành cùng một thí nghiệm. `55e88ab5` (154 dòng) có thể kết thúc phần cache/embedding và đo cắt ngắn tại dòng 90, rồi bắt đầu so sánh hình học ở dòng 94. `5c67f9bf` (130 dòng) có ranh giới quan trọng sau dòng 48: phần đầu khóa cấu hình nội bộ, dòng 49 trở đi đọc tập giữ lại. Nên đặt Markdown nêu rõ cấu hình đã khóa trước khi chạy holdout. `d692f770` (177 dòng) ghép fit biểu diễn với phép đo hình học trên cùng mẫu; có thể để nguyên vì các bước dùng chung dữ liệu và kết quả. `3a214e6a` (134 dòng) cũng là một phép so sánh hình thái thống nhất; chưa cần tách.

Temporal không có cụm quá hai code cell liên tiếp. Ba cell dài đáng cân nhắc là:

| Cell và độ dài | Ranh giới có thể dùng |
|---|---|
| `temporal-correction-validation` (209 dòng), ngay sau `temporal-correction-audit-code` (50 dòng) | Cell hiện tại có dữ liệu bản tin ở dòng 1 đến 185 và đối chiếu ở dòng 188 đến 209. Có thể tách sau dòng 185, thêm Markdown ngắn nêu quy tắc ghép bản tin với ngày áp dụng trước khi hiển thị bảng khớp/lệch. Một đoạn Markdown giữa hai cell hiện tại cũng sẽ nối kết quả kiểm toán ban đầu với bước xác minh. |
| `628d0f2a` (161 dòng), theo sau là cell fit mô hình `1f24e9e5` | Phần tạo đặc trưng và bảng dữ liệu kết thúc khoảng dòng 90; dòng 92 đến 161 kiểm tra tiền tố thời gian, schema và chia train/test. Có thể đặt Markdown ở ranh giới đó để nêu các kiểm tra leakage trước cell fit mô hình. |
| `d5acb821` (136 dòng) | Dòng 1 đến 41 chọn phép biến đổi dừng; dòng 42 đến 89 chọn VAR và kiểm định hai hướng; dòng 91 đến 136 dựng ma trận/đồ thị. Có thể tách tại 41/42 và 89/91, kèm lời dẫn ngắn cho kiểm định và phần trực quan hóa. |

Các cell dài không tự động cần chia nhỏ. Việc thêm Markdown không làm mất output code nhưng vẫn cần build render-only lại. Nếu tách hoặc đổi code cell, output của cell bị sửa và các cell phụ thuộc phía sau cần được tạo lại; hãy đưa thay đổi vào lượt chạy tuần tự cuối từ kernel mới theo C.6. Sau đó cần render lại và kiểm tra bốn route. QA không thực hiện các bước này trong lượt hiện tại.

### Kết luận vòng rà

C.4.5 đạt về ngôn ngữ chính, cách ghi tên thuật toán/bộ dữ liệu và thứ tự mục; còn việc khai triển thuật ngữ, biên tập các cụm tiếng Anh, thống nhất cách gọi `valid.csv` và rút phần lặp. C.4.9 đạt về output đã lưu và không hiển thị toàn bộ dữ liệu; cần cải thiện lời dẫn giữa hai cụm Text năm cell và cân nhắc các ranh giới tách đã nêu. Đây là các đề xuất tĩnh, chưa sửa source. C.4 vẫn PREPARATORY: mọi thay đổi code cần output mới từ lượt chạy cuối của người dùng, rồi build/render sạch và QA kiểm tra lại.

## Addendum Iteration 6: rà lại candidate C.4.5 và C.4.9, 03/12/2026

Trạng thái C.4 vẫn **PREPARATORY / NOT ACCEPTED**. QA chỉ đọc source, metadata cell, AST và output đã lưu. Không chạy notebook/cell, khởi động kernel, build hoặc sửa source/checklist/execution state.

### Source đã rà

| Tệp | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `8cd6311b7e0e90dea4f180a6b3cc5ed0585fdf2e4b29e6ceffe95e034b3160c8` |
| `book/time_series/temporal.ipynb` | `bd4759af50b649fb50c275339eadc2d8070a3176fc5d20854fe87dbca205cf55` |
| `book/report.md` | `1c989ba6590a150d5935ff5c6fab58fdec5ae345b01583bf13a592eb07effe7c` |

### C.4.5: kết quả rà lại

**PASS:** Tiếng Việt là ngôn ngữ chính; `valid.csv` được gọi nhất quán là “tập giữ lại” trong notebook và report, đồng thời nói rõ lịch sử tập này đã được xem. Các định nghĩa mới cho TTR, OOV, BPE, EDA, MI, MCAR, MAE/RMSE, ADF/PP/KPSS, ACF/PACF, IQR/CV, AIC/BIC, VAR và LOESS đã có ở lần dùng đầu hoặc trước phần giải thích chính. Tên nhãn, dataset và thuật toán chính ổn định. Đánh số mục không bị đứt đoạn; ký hiệu công thức chính có giải thích gần nơi dùng. QA không thấy lỗi chính tả rõ ràng.

**OPEN, MINOR:** Text vẫn dùng IDF và TF-IDF ở phần đầu mà chưa khai triển tên đầy đủ; BoW được mô tả bằng cách đếm từ nhưng chưa giải thích tên. Temporal chưa khai triển STL và UAV/RPA ở lần đầu. Report còn dùng `SD` và `P90/P10` mà chưa ghi “độ lệch chuẩn” và “phân vị 90/10” ngay tại bảng/đoạn đầu. Text cell 59 viết “gộp từ rate”, chưa thống nhất với cách gọi “tỷ lệ gộp từ” ở các cell sau. Report dùng `Additive`/`multiplicative` tại dòng 51 và dòng 179, trong khi phần giải thích dùng “phân rã cộng/nhân”. Nên thêm cách gọi tiếng Việt bên cạnh nhãn phương pháp ở các bảng.

Caveat về việc `valid.csv` từng được xem xuất hiện ở report dòng 9, 155, 186, 262 và 266. Nội dung nhất quán, nhưng dòng 155 và 186 cùng nhắc lại lịch sử chọn tokenizer; dòng 262 và 266 cùng nêu giới hạn tập đã xem. Có thể giữ caveat ở phần tóm tắt và hạn chế, rồi rút các lần trùng trong bảng quyết định. Các chỉnh sửa văn bản này không cần chạy notebook; cần render lại để kiểm tra trang.

### C.4.9: cấu trúc cell và output

Các ranh giới mới nhìn chung hợp lý. Text tách audit thành lấy mẫu, gán nhãn và tổng hợp (`c4-text-audit-sample`, `c4-text-audit-labels`, `56ce34a6`); chuẩn hóa thành phép biến đổi, kiểm tra trùng và lựa chọn; embedding khỏi so sánh hình học; khóa pipeline khỏi đánh giá tập giữ lại. Temporal tách dữ liệu bản tin khỏi bảng đối chiếu, tạo đặc trưng khỏi kiểm tra rò rỉ, và chọn cấu hình Granger khỏi chẩn đoán/đồ thị. AST parse thành công cho mọi cell mã.

Hai đoạn Text vẫn có năm code cell liên tiếp mà không có Markdown ở giữa: cells 27–31 (`c4-text-eda-structure`, `e295809d`, `3f4825d9`, `837672c3`, `1c72788e`) và cells 46–50 (`c4-text-normalization-selection`, `e470f1c5`, `80149d79`, `09a97195`, `0791b596`). Nên thêm lời dẫn trước `1c72788e` cho mẫu candidate 12+12, và một đoạn ngắn trong chuỗi chuẩn hóa để nối điểm N0/N1 với kiểm tra giữ token, `.NET` và mất dấu code trong Body thô. Temporal không có quá hai code cell liên tiếp; thêm một câu trước cell fit `1f24e9e5` sẽ làm rõ bước chuyển từ kiểm tra thời gian sang huấn luyện mô hình.

Hiện có 34 code cell Text và 30 Temporal. Source đang có 19 code cell không output: 12 ở Text và 7 ở Temporal. Tất cả đều có `execution_count=null` và `outputs` rỗng. Ghi chú của work order nêu 12 cell split chờ C.6, nên cần đối chiếu phạm vi đó với 19 cell đang trống trong candidate. 22 cell Text cùng 23 cell Temporal còn lại giữ output; QA không thấy output lỗi. Các output đã lưu có 10 hình PNG Text và 14 hình Temporal. Không thấy output hiển thị toàn corpus hoặc ma trận đặc trưng lớn. QA chưa xác nhận các bảng/hình mà 19 cell trống sẽ tạo ra. Câu ở report dòng 80 nói các bảng khớp với output đã lưu cần được kiểm lại sau lượt chạy C.6.

**Cần chạy notebook:** người dùng chạy tuần tự từ kernel mới theo C.6 để tạo output cho các cell đang trống và kiểm tra trạng thái phụ thuộc. Sau đó cần render-only build sạch và QA kiểm tra lại các bảng, hình, route cùng metadata nguồn. Chỉ thêm Markdown không đòi chạy lại notebook, nhưng vẫn cần build lại để rà hiển thị.

### Kết luận

C.4.5 và C.4.9 đều có phần đạt tĩnh nhưng vẫn còn finding mở; revision này chưa được build/render kiểm chứng. C.3 còn các mục người dùng hoãn tại rows 444, 461, 463 và 478–481. C.4 vì vậy chưa đủ điều kiện nghiệm thu. QA không tick checklist.

## Clarifier to Iteration 6

Execution Request ER-C2-C6-01 specifies 12 outputless split cells in Text and 7 in Temporal. The 12-cell reference is Text-specific; the expected total is 19 across both notebooks. The counts recorded in Iteration 6 match the request, so there is no scope mismatch.

## Iteration 7: rà remediation C.4.5 và C.4.9, 03/12/2026

Đợt này kiểm tra source tĩnh, metadata cell, output đã lưu và cú pháp AST. Không chạy cell, khởi động kernel hay build.

| Tệp | SHA-256 đã rà |
|---|---|
| `book/text/text_preprocessing.ipynb` | `f383b6affee50ea8fa70bba405d901318123eb8d9581eba05f14456688a3fa0f` |
| `book/time_series/temporal.ipynb` | `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4` |
| `book/report.md` | `d3447d567bb1b0f494fb5550b49d3dc4e9c0c93b30bb64f997bb66bd747250d0` |

### C.4.5: thuật ngữ và caveat

**PASS cho phần lớn remediation đã rà.** Text khai triển IDF, BPE và OOV tại cell `text-section-0-2`; TF-IDF và EDA tại `text-eda-notes-description`; BoW tại `b9795395`; MI tại `50bb8b58`. Temporal khai triển MCAR, MAE, RMSE, ADF, PP và KPSS ở phần mở đầu; cell `d70106a1` giải nghĩa STL và LOESS. Report dùng tiếng Việt cho additive/multiplicative ở các dòng 51 và 179. Dòng 15 giải thích P90/P10 là tỷ số giữa phân vị 90 và phân vị 10; dòng 129 và 178 viết đầy đủ “độ lệch chuẩn (SD)”. Trong Temporal, phần giới thiệu thống kê trượt cũng viết đầy đủ “độ lệch chuẩn”.

Caveat về lịch sử xem `valid.csv` xuất hiện ở report dòng 9, dòng 186 trong hàng D4 và dòng 262 phần giới hạn. Ba chỗ lần lượt nêu giao thức hiện tại, hệ quả với quyết định tokenizer và giới hạn đánh giá. Phần lặp hiện tại có mục đích riêng ở mỗi chỗ; chưa thấy cần rút thêm câu.

**OPEN, nhỏ:** Report dòng 34 viết “5,20% cho nhân”, thiếu từ “phân rã” để khớp với tên phương pháp ở các dòng khác. Đổi thành “5,20% cho phân rã nhân”. Dòng 51 còn dùng “period 7” trong đoạn tiếng Việt; đổi thành “chu kỳ 7 ngày” để đồng nhất thuật ngữ. Các sửa đổi này chỉ cần render lại.

### C.4.9: chuyển tiếp giữa Markdown và code

**PASS về cấu trúc chuyển tiếp đã rà.** Text có phần dẫn trước code ở cell 26 và đoạn chuyển sang mẫu rà tay ở cell 31 quanh cụm code 27–30. Cụm chuẩn hóa 49–52 có lời dẫn ở cell 48 và phần diễn giải ở cell 53. Audit mẫu, gán nhãn và tổng hợp được ngăn bằng các cell Markdown 35 và 37. Temporal có đoạn dẫn trước mô hình ở cell `c4-temporal-model-fit-transition` sau kiểm tra rò rỉ; nhánh Granger có tiêu đề riêng trước chẩn đoán ở cell `c4-temporal-var-intro` và trước đồ thị ở cell `c4-temporal-granger-plot-intro`.

**OPEN, nhỏ:** Cell `text-heldout-f1-comparison` (index 79) hiển thị chênh lệch F1 theo nhãn giữa E2 và E0, rồi chuyển thẳng sang mục OOV ở Markdown cell `text-heldout-oov-notes` (index 80). Report diễn giải bảng này ở dòng 169; notebook chưa có phần nhận xét ngay sau output. Nên thêm một đoạn Markdown ngắn sau cell 79 để nêu cách đọc chênh lệch E2–E0 và nhắc rằng kết quả tập giữ lại chỉ dùng để báo cáo, không để chọn lại pipeline. Đây là sửa Markdown; output notebook không cần chạy lại, nhưng cần build render-only để kiểm tra.

AST parse thành công toàn bộ code cell. Text có 34 code cell, trong đó 12 cell không có output (`execution_count=null`); Temporal có 30 code cell, trong đó 7 không có output. Tổng 19 cell đang chờ chạy C.6; các cell còn lại giữ output. Rà tĩnh không xác nhận kết quả của 19 cell trống hay metadata sau lượt chạy mới. Cần người dùng chạy notebook tuần tự theo C.6, sau đó build/render sạch và kiểm tra lại output cùng các route.

### Kết luận

Các remediation thuật ngữ chính đã đạt; report còn hai chỉnh sửa nhỏ ở dòng 34 và 51. Cấu trúc chuyển tiếp mới trong hai notebook đạt ở các cụm đã rà; phần diễn giải ngay sau bảng F1 E2–E0 còn thiếu. C.4 vẫn **PREPARATORY / NOT ACCEPTED** cho đến khi xử lý các điểm mở, hoàn thành lượt chạy C.6 và render-only QA. Các mục C.3 được hoãn theo work order tại rows 444, 461, 463 và 478–481 cũng vẫn cần được xử lý trước nghiệm thu cuối.

## Iteration 8: kiểm tra prose fixes C.4.5/C.4.9, 03/12/2026

Rà soát tĩnh trên source hiện tại. Không chạy cell, khởi động kernel, build, sửa source, checklist hoặc execution state.

| Tệp | SHA-256 đã rà |
|---|---|
| `book/report.md` | `5995775333f3d76727f1c7ff403154e0bef6818765e97d569ded21a0c4dd6d6d` |
| `book/text/text_preprocessing.ipynb` | `645955d5baef4a70d1bc7291b4529ea8e32d15fd022f06f594674a3689a350df` |
| `book/time_series/temporal.ipynb` | `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4` |

### C.4.5

**PASS:** Report dòng 34 nay ghi đầy đủ “phân rã nhân”; dòng 51 thay “period 7” bằng “7 ngày”. Các định nghĩa IDF/BPE/OOV, TF-IDF/EDA, BoW, MI, MCAR, MAE/RMSE, ADF/PP/KPSS, STL/LOESS vẫn còn. P90/P10 tiếp tục được giải thích bằng phân vị 90 và phân vị 10; SD được viết là “độ lệch chuẩn (SD)”. Các cách gọi phân rã cộng/nhân trong report đã thống nhất bằng tiếng Việt. Caveat về lịch sử xem `valid.csv` vẫn nằm ở phần giao thức, hàng D4 và giới hạn, với vai trò riêng ở từng chỗ.

**OPEN, nhỏ:** Report còn hai cách ghi `period`: dòng 57 nói STL được tính lại “với period 7”, còn dòng 179 ghi “Dùng period tuần”. Đổi thành “chu kỳ 7 ngày” và “chu kỳ tuần” để hoàn tất phần thuật ngữ. Đây là sửa prose, cần render lại.

### C.4.9

**PASS:** Text thêm cell Markdown `c4-text-heldout-f1-interpretation` (index 80) ngay sau bảng F1 E2–E0 ở cell 79 và trước mục OOV ở cell 81. Câu mới nói chênh lệch F1 theo lớp bổ sung cho điểm tổng hợp; cell trước đó đã khóa cấu hình trước khi đọc nhãn `valid.csv`, và phần chuyển tiếp giữ rõ rằng OOV không làm đổi lựa chọn tokenizer. Các chuyển tiếp đã rà trước đây quanh cụm chuẩn hóa, audit Text, kiểm tra rò rỉ Temporal và nhánh Granger vẫn còn. AST parse thành công mọi code cell.

Text vẫn có 12 code cell không output và Temporal có 7, tổng 19 cell đang chờ C.6. Đây là giới hạn xác nhận runtime/render, không phải lỗi của đoạn Markdown mới. Người dùng vẫn cần chạy notebook tuần tự, sau đó build/render sạch để kiểm tra output và các route.

### Kết luận

C.4.9 đạt cho chuyển tiếp F1–OOV và các cụm đã rà. C.4.5 đạt ở các sửa đổi dòng 34 và 51, còn `period` tại report dòng 57 và 179 cần thống nhất. C.4 vẫn **PREPARATORY / NOT ACCEPTED** cho đến khi xử lý điểm prose còn mở, hoàn tất C.6 và render-only QA. Các mục C.3 được hoãn theo work order tại rows 444, 461, 463 và 478–481 vẫn chưa nghiệm thu.

## Iteration 9: xác minh cuối prose fixes C.4.5/C.4.9, 03/12/2026

Rà soát tĩnh, không chạy cell hoặc build. Hash của ba source khớp work order.

| Tệp | SHA-256 đã rà |
|---|---|
| `book/report.md` | `b5a54899f765aa3911f05911b23731e74ded12709fff2429d99f393dc1fbb174` |
| `book/text/text_preprocessing.ipynb` | `645955d5baef4a70d1bc7291b4529ea8e32d15fd022f06f594674a3689a350df` |
| `book/time_series/temporal.ipynb` | `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4` |

**C.4.5 PASS, static prose scope.** Report dòng 34 dùng “phân rã nhân”; dòng 51 dùng “7 ngày”; các cách ghi “period 7” và “period tuần” đã được thay ở dòng 57 và 179 bằng “chu kỳ 7 ngày” và “chu kỳ tuần”. Không còn `period`, `Additive` hay `multiplicative` trong phần văn bản của report. Các định nghĩa IDF/BPE/OOV, TF-IDF/EDA, BoW, MI, MCAR, MAE/RMSE, ADF/PP/KPSS, STL/LOESS, P90/P10 và SD vẫn còn. Caveat lịch sử xem `valid.csv` vẫn có ở phần giao thức, hàng D4 và giới hạn; các chỗ này giữ đúng vai trò đã ghi ở iteration trước.

**C.4.9 PASS, static transition scope.** Markdown cell `c4-text-heldout-f1-interpretation` (index 80) nằm ngay sau output F1 ở cell 79 và trước phần OOV tại cell 81. Câu mới nêu chênh lệch F1 theo lớp bổ sung cho điểm tổng hợp; cell 77 khóa cấu hình trước khi đọc nhãn tập giữ lại. Các chuyển tiếp quanh audit/chuẩn hóa Text và kiểm tra leakage/fit/Granger Temporal vẫn liền mạch. AST parse thành công toàn bộ code cell.

Không chạy notebook nên số cell outputless vẫn là 12 ở Text và 7 ở Temporal, tổng 19 chờ C.6. Cần lượt chạy tuần tự của người dùng và build/render sạch để xác nhận output, metadata và route.

### Kết luận

Các prose fixes đã kiểm tra đều đạt. C.4 tổng thể vẫn **PREPARATORY / NOT ACCEPTED** đến khi hoàn tất C.6 và render-only QA; C.3 còn các mục đã hoãn theo work order tại rows 444, 461, 463 và 478–481.

## Iteration 10: rà source tĩnh C.4.1/3/4/6/7/8, 03/12/2026

Đối chiếu các tiêu chí tương ứng trong `docs/Quality&Book.md` theo source hiện tại. Chỉ đọc cấu hình, Markdown, notebook JSON và output đã lưu; không truy cập mạng, chạy cell, khởi động kernel, build hoặc sửa source/checklist/execution state.

| Tệp | SHA-256 đã rà |
|---|---|
| `docs/Quality&Book.md` | `422034647f62c6273210a405624ce6e1289000e5c4701442786c2bd4ffe4812a` |
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e` |
| `book/report.md` | `b5a54899f765aa3911f05911b23731e74ded12709fff2429d99f393dc1fbb174` |
| `book/text/text_preprocessing.ipynb` | `60e055873f218ceb5e9515c0014e5da2e1c497239c540d7d7473f40251eae1a3` |
| `book/time_series/temporal.ipynb` | `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4` |
| `README.md` | `c4b7d99a0eecd76b8a96d1823d23f0a68b682726ebf1693f9a027922f143b04b` |

### Kết quả theo tiêu chí

| Tiêu chí | Source đã xác nhận | Còn mở |
|---|---|---|
| C.4.1 Book Structure | **PASS tĩnh.** MyST TOC có trang mở đầu, Temporal, Text và report theo thứ tự. Trang đầu giới thiệu hai nhánh. Report có phần kết quả, thảo luận, hạn chế, kết luận và 14 mục tài liệu tham khảo; các trích dẫn phương pháp trong thân bài có mục tương ứng. Cấu trúc phù hợp với một book gồm hai notebook và một báo cáo. | Kiểm tra bốn route sau build cuối; URL tham khảo ngoài chưa được mở. |
| C.4.3 Book Configuration | **PASS tĩnh.** Tên, mô tả, GitHub URL, theme, TOC và đường dẫn notebook/report trong `myst.yml` khớp file hiện có. `.github/workflows/deploy.yml` và lệnh build thường trong README dùng lockfile, `--strict`, không có `--execute`; không có cấu hình execute đang bật trong MyST. ER-C2-C6-01 và phần C.6 của README yêu cầu execute-build cuối. Đây là build cuối sau khi người dùng chạy sạch cả hai notebook; không mâu thuẫn với render-only cho build giữa kỳ và Pages. | Xác nhận build cuối. Thiết lập Pages trong tài khoản/repository chưa kiểm tra. Hai dòng favicon/logo trong `myst.yml` là comment mẫu, không phải đường dẫn đang dùng. |
| C.4.4 Navigation & Cross-references | **PASS một phần.** Bốn route có trong TOC; trang index liên kết trực tiếp tới cả hai notebook và report. Rà 10 liên kết Markdown cục bộ trong bốn nguồn Book; tất cả đích tồn tại. Không có fragment cục bộ trong các liên kết này. Cấp heading không nhảy ở index, report và Temporal. Trong Text, hai bước nhảy cũ đã được sửa: cell `c4-text-normalization-duplicates-intro` (`###`) nằm dưới cell cha `07673bd5` / “2. Chuẩn hóa và chính sách bảo toàn thuật ngữ”; cell `c4-text-semantic-geometry-intro` (`###`) nằm dưới cell cha `387ab416` / “7. Sentence Transformer và biểu diễn ngữ nghĩa”. Quét lại source mới không còn bước nhảy heading. | Chưa có liên kết trực tiếp giữa report và hai notebook; hiện người đọc đi qua index/TOC. Cân nhắc thêm cross-reference ở các phần kết quả để đáp ứng tiêu chí kiểm tra liên kết notebook–report. Anchor, điều hướng sau render và URL ngoài vẫn cần kiểm tra cuối. |
| C.4.6 Mathematical Presentation | **PASS một phần.** Tìm được 102 span LaTeX inline: 71 ở Temporal, 31 ở Text. Delimiter cân bằng; không có công thức block trong nguồn. Nhiều ký hiệu được giải thích sát công thức, gồm công thức Zipf, TF-IDF, Ljung–Box, sai phân, phân rã, Z-score, MAD và đặc trưng lịch. | Text còn thiếu định nghĩa rõ cho `U`, `n_a`, `n_b` trong công thức rank-biserial tại cell `273d5970`; ý nghĩa `V_t`, `V_{t-1}` và chỉ số giai đoạn `t` tại `07673bd5`; cùng phép ánh xạ `f` trong công thức tỷ lệ gộp từ tại `74626cef`. Bổ sung giải thích ngắn. Hiển thị chỉ số dưới, ký hiệu và công thức inline chỉ xác nhận được sau render. |
| C.4.7 Table Presentation | **PASS về cấu trúc Markdown.** Có 13 bảng trong report, 6 trong Temporal và 4 trong Text; mọi hàng mỗi bảng có cùng số cột. Report dùng nhãn cột và các đơn vị/số thập phân trong ngữ cảnh; p-value được ghi bằng ngưỡng hoặc số dương. Text giải thích p-value hiển thị 0 có thể nằm dưới giới hạn biểu diễn. Các output đã lưu có 26 bảng HTML Temporal và 41 bảng HTML Text; bảng lớn nhất có 51 hàng. | Cell Text `56ce34a6` không có output hiện tại nên bảng audit đã duyệt chưa được xác nhận trong Book. Output `temporal-sort-raw` có 20 cột dữ liệu, cần xem chiều rộng; các bảng HTML lớn nhất có 21 cột ở Temporal và 11 cột ở Text. Caption/mô tả, p-value và khả năng đọc trên trang cần render-check. |
| C.4.8 Figure Presentation | **PASS một phần ở source.** Notebook còn 14 output PNG ở Temporal và 10 ở Text; report có 5 khối Mermaid. Phần lớn mã biểu đồ đặt tiêu đề, nhãn đơn vị, legend hoặc thang đo. Các cell tạo hình nhưng chưa có output là Text `c4-text-eda-structure`, `2614d600`, `c4-text-semantic-geometry` và Temporal `c4-temporal-granger-plot`. | Text cell `text-lengths` dùng mặc định `char_count`/`word_count` làm nhãn trục X và không đặt nhãn Y cho `stat="density"`; nên thay bằng nhãn tiếng Việt có đơn vị/mật độ. Mã biểu đồ ở `f4313ed7` cũng chưa đặt tiêu đề rõ cho biểu đồ từ vựng. Cần xem màu, legend, phạm vi, chữ bị cắt, kích thước và khả năng đọc bốn route sau lượt chạy C.6 và build. |

### Phân biệt render, runtime và cài đặt bên ngoài

Các đường dẫn, cấu trúc TOC, cú pháp bảng Markdown, nguồn LaTeX, nhãn biểu đồ và sự hiện diện của liên kết đã được kiểm tra tĩnh. URL ngoài chưa được truy cập. Mọi kết luận về HTML, anchor, MathJax, độ rộng bảng, caption, Mermaid, tương phản màu, kích thước hình và route cần build cuối. Notebook vẫn có 12 cell Text và 7 cell Temporal không output; bảng audit Text và một số figure mới chỉ có thể xác nhận sau khi người dùng chạy C.6. Cấu hình Pages trong tài khoản cũng cần người dùng xác nhận khi xuất bản.

### Kết luận

C.4.1 và phần cấu hình C.4.3 đạt source review. C.4.4 đạt route/link cơ bản; direct cross-reference notebook–report còn thiếu. C.4.6, C.4.7 và C.4.8 có source đạt một phần cùng các mục mở ở trên. C.4 vẫn **PREPARATORY / NOT ACCEPTED** đến khi hoàn tất các sửa văn bản cần thiết, chạy C.6, build execute sạch theo work order và kiểm tra render cuối. Checklist không được sửa.

## Iteration 11: recheck cross-links, formula definitions, and figure labels, 03/12/2026

QA rà source tĩnh theo các hash dưới đây. Không chạy cell, khởi động kernel, build, truy cập mạng, hoặc sửa source, checklist hay execution state.

| Tệp | SHA-256 |
|---|---|
| `docs/Quality&Book.md` | `422034647f62c6273210a405624ce6e1289000e5c4701442786c2bd4ffe4812a` |
| `book/report.md` | `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` |
| `book/text/text_preprocessing.ipynb` | `12892198c70e5889db05805a7df54d734810efb0a405678c9ab32f09d197f1e0` |
| `book/time_series/temporal.ipynb` | `e8bc695137dbaac0a5d556099d661c672d0759a69befe7d919e7f9eab8273997` |

### C.4.4: liên kết nội bộ

**PASS tĩnh cho liên kết trực tiếp.** `book/report.md` liên kết tới notebook Temporal ở dòng 15 và notebook Text ở dòng 82. Mỗi notebook có liên kết trở lại báo cáo trong cell mở đầu. QA kiểm tra 14 liên kết cục bộ trong index, report và hai notebook; tất cả đích đều tồn tại. Anchor và điều hướng HTML vẫn cần kiểm tra sau build.

### C.4.6: định nghĩa ký hiệu

**PASS tĩnh cho các ký hiệu từng còn thiếu.** Cell `273d5970` định nghĩa `U`, `n_a` và `n_b` trong công thức rank-biserial. Cell `07673bd5` giải thích `V_t`, `V_{t-1}`, chỉ số bước `t` và hiệu đối xứng. Cell `74626cef` định nghĩa ánh xạ `f` trong tỷ lệ gộp từ. Hiển thị LaTeX và các chỉ số trong HTML vẫn chờ render QA.

### C.4.8: nhãn và mục đích biểu đồ

Ba sửa đổi vừa rà có trong source hiện tại:

- Text cell `c4-text-eda-structure` đặt tiêu đề biểu đồ `structure_rates`, nhãn trục đặc trưng và nhãn trung bình phần trăm.
- Text cell `2614d600` đặt tiêu đề kích thước từ vựng cùng nhãn giai đoạn và số mục từ.
- Temporal cell `c4-temporal-granger-plot` đặt nhãn cho colorbar p-value đã hiệu chỉnh BH.

Các nhãn đã bổ sung ở Text cell `text-lengths` và `f4313ed7` cũng còn trong source: hai biểu đồ độ dài có nhãn tiếng Việt cho trục và mật độ; biểu đồ từ vựng có tiêu đề, cấu hình và số mục từ. Các hình đã rà có tiêu đề hoặc nhãn theo biến/nhóm và gắn với phần phân tích liền kề.

**Còn mở ở source:** một số biểu đồ vẫn dựa vào nhãn mặc định của Matplotlib. Cần ghi nhãn trục rõ hơn cho biểu đồ tần suất từ ở cell `text-word-frequency` (trục số lần và từ), boxplot độ tương đồng cosine trong cell `d692f770` (trục giá trị cosine), và histogram độ dài token ở cell `0a10f5b4` (trục số câu hỏi). Những nhãn này thuộc tiêu chí C.4.8 về nhãn trục/đơn vị.

**Còn chờ hình sau lượt chạy cuối:** Text có 14 code cell không output; Temporal có 7, tổng 21. Trong đó các cell tạo biểu đồ còn trống gồm Text `c4-text-eda-structure`, `2614d600`, `c4-text-semantic-geometry` và Temporal `c4-temporal-granger-plot`. QA chưa thể xem hình mới, màu, kích thước, chữ bị cắt, legend, caption hoặc khả năng đọc trong Jupyter Book. Cần kiểm tra sau khi người dùng chạy C.6 và build/render cuối.

### Trạng thái

C.4.4 đạt kiểm tra liên kết cục bộ ở source; các định nghĩa ký hiệu còn thiếu của C.4.6 đã có; C.4.8 đạt một phần ở source, với ba điểm nhãn trục còn mở và kiểm tra hình render đang chờ. C.4 vẫn **PREPARATORY / NOT ACCEPTED**. Các mục C.3 được hoãn theo work order, 21 cell outputless và kiểm tra render cuối chưa hoàn tất. QA không tick checklist.

## Iteration 12: recheck C.4.4, C.4.6 và toàn bộ source C.4.8, 03/12/2026

Đợt này rà candidate mới nhất theo các hash dưới đây. QA chỉ đọc source, notebook JSON, cấu hình và checklist; không chạy cell, khởi động kernel, build hay truy cập mạng. Iteration 11 ghi nhận candidate trước đó; kết quả dưới đây thay cho trạng thái của các biểu đồ đã sửa sau vòng đó.

| Tệp | SHA-256 |
|---|---|
| `docs/Quality&Book.md` | `422034647f62c6273210a405624ce6e1289000e5c4701442786c2bd4ffe4812a` |
| `book/report.md` | `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` |
| `book/text/text_preprocessing.ipynb` | `4ba01774f494a1d950cbd4449f647bb618d77b480766338e5ceaeb889c913e2a` |
| `book/time_series/temporal.ipynb` | `2b0a62b276778001533055605990ac27bbc14b0f399276fd208a5bc226c3a517` |

### C.4.4: điều hướng và liên kết chéo

**PASS tĩnh cho liên kết cục bộ.** Report liên kết trực tiếp tới Temporal ở dòng 15 và Text ở dòng 82. Mỗi notebook liên kết trở lại report ở cell mở đầu. QA kiểm tra 14 liên kết cục bộ trong index, report và hai notebook; mọi đích đều tồn tại. Anchor và điều hướng trong HTML vẫn cần kiểm tra sau build.

### C.4.6: ký hiệu toán học

**PASS tĩnh cho các định nghĩa đã bổ sung.** Text cell `273d5970` giải thích `U`, `n_a` và `n_b`; cell `07673bd5` định nghĩa `V_t`, `V_{t-1}`, chỉ số bước `t` và hiệu đối xứng; cell `74626cef` định nghĩa ánh xạ `f`. Cách hiển thị LaTeX, chỉ số và ký hiệu trong HTML vẫn chờ render QA.

### C.4.8: trình bày hình

| Tiêu chí trong checklist | Kết quả source review | Bằng chứng và phần còn lại |
|---|---|---|
| Thống nhất phong cách biểu đồ ở mức phù hợp | **Chờ kiểm tra hình.** | Các notebook dùng Matplotlib/Seaborn; màu và mặc định đồ họa cần được so sánh trên hình sau chạy cuối. |
| Thống nhất kích thước biểu đồ | **Chờ kiểm tra hình.** | `figsize` thay đổi theo số panel và loại hình. Chưa xác nhận chữ, legend và bố cục có cùng mức đọc được trong trang Book. |
| Kiểm tra tiêu đề biểu đồ | **PASS tĩnh.** | Các nhóm biểu đồ có tiêu đề chung hoặc tiêu đề theo biến/nhóm. Temporal cell `1f24e9e5` hiện đặt tiêu đề riêng cho panel sai số dự báo. |
| Kiểm tra nhãn trục | **PASS tĩnh.** | Các điểm vừa rà đã được sửa: Text `c4-text-eda-structure`, `2614d600`, `text-word-frequency`, `0a10f5b4` và `d692f770`; Temporal `temporal-eda-rolling`, `temporal-eda-acf`, `97a21168`, `1f24e9e5` và `c4-temporal-granger-plot`. Hình word cloud và bản đồ embedding ẩn trục có chủ đích; nhóm, cấu hình và legend được ghi trên hình. |
| Kiểm tra đơn vị đo | **PASS tĩnh.** | Source ghi phần trăm, số mục từ, số token/câu hỏi, số câu hỏi, độ tương tự cosine, ngày và mức thay đổi ở các biểu đồ liên quan. |
| Kiểm tra legend | **PASS tĩnh.** | Legend được đặt cho chuỗi nhiều cửa sổ, nhãn lớp, detector, mô hình và bản đồ embedding; heatmap có colorbar với nhãn. |
| Kiểm tra thang đo tuyến tính hoặc log | **PASS tĩnh.** | Zipf và độ dài token dùng log ở trục phù hợp; biểu đồ khác dùng thang tuyến tính mặc định. |
| Kiểm tra chú thích về phạm vi dữ liệu | **PASS tĩnh một phần.** | Tiêu đề và lời dẫn ghi rõ các hình dùng train, đánh giá nội bộ hoặc chuỗi ngày. Phạm vi hiển thị thực tế cần đối chiếu với output mới. |
| Kiểm tra màu sắc có thể phân biệt được | **Chờ kiểm tra hình.** | Source đặt màu hoặc dùng palette mặc định; độ tương phản và khả năng phân biệt cần xem trên output. |
| Bổ sung caption cho những hình quan trọng | **PASS tĩnh.** | Các hình phân tích chính có đoạn Markdown gần kề nêu mục đích hoặc cách diễn giải. Hình Text ở cell `d692f770` lặp lại số liệu trong bảng ngay trước đó và không phải hình nghiên cứu chính. |
| Đảm bảo biểu đồ có mục đích phân tích rõ ràng | **PASS tĩnh.** | Các hình gắn với câu hỏi EDA, so sánh biểu diễn, phân rã, dị thường hoặc dự báo trong phần liền kề. |
| Loại bỏ các biểu đồ không còn giá trị phân tích | **PASS tĩnh.** | QA không thấy biểu đồ trang trí hoặc biểu đồ lặp lại mà không bổ sung góc nhìn. |
| Kiểm tra biểu đồ có thể đọc được trong Jupyter Book | **Chờ build cuối.** | Chưa kiểm tra kích thước, chữ, legend, màu và phần cắt trên route HTML được tạo từ source cuối. |

### Output và điều kiện nghiệm thu

Text có 34 code cell, trong đó 17 cell chưa có output. Temporal có 30 code cell, trong đó 11 cell chưa có output. Tổng cộng 28 cell đang chờ lượt chạy C.6. Những thay đổi nhãn/tiêu đề trong các cell có hình đã xóa output cũ; QA không xác nhận kết quả tính hoặc hình mới.

C.4.4 đạt kiểm tra liên kết cục bộ và C.4.6 đạt kiểm tra định nghĩa ký hiệu ở source. Các tiêu chí tiêu đề, nhãn, đơn vị, legend, thang đo và mục đích biểu đồ của C.4.8 đạt kiểm tra source. C.4.8 vẫn chờ kiểm tra phong cách, kích thước, màu, caption và khả năng đọc trên Book sau khi người dùng chạy C.6 và hoàn tất build cuối. Các cell chưa output cần được chạy tuần tự trước khi QA xem lại hình.

C.4 vẫn **PREPARATORY / NOT ACCEPTED**. Các mục C.3 được hoãn theo work order chưa được nghiệm thu, 28 cell đang chờ C.6 và render cuối chưa được kiểm tra. QA không sửa checklist.

## Iteration 17: hoàn tất rà thuật ngữ và liên kết, 03/12/2026

QA rà lại prose trên source hiện tại và đối chiếu toàn bộ link Markdown của Book. Không chạy notebook, kernel hoặc build.

| Tệp | SHA-256 |
|---|---|
| `docs/Quality&Book.md` sau khi cập nhật marker | `3de1080b910bb6d22383d93ac80d9d3f42d4244da73a4d3ad064b20b3ddcc538` |
| `book/index.md` | `ad8a605ae7c7ef88357eae888fc3b714d2a029f95a97fe752f2e5fe9259b16fc` |
| `book/report.md` | `5b6bda0b7eba85d08174e74a6b852ffecc6c3dd34cdcd2adeb0d8f11bc731a7b` |
| Text notebook | `bf945daf974518dd10bb25babe638e8a289471483d04e03cab42f1f4c02b6cbc` |
| Temporal notebook | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191` |

### C.4.4: link nguồn và tài nguyên

**PASS_STATIC cho cả ba tiêu chí link còn mở.** QA dùng parser nhận đủ cặp ngoặc trong đích URL và tìm được 32 đích duy nhất, xuất hiện 59 lần trong `book/index.md`, `book/report.md` và Markdown của hai notebook. Kiểm tra GET trả 200 cho 19 đích, 403 cho 11 đích; một đích ArmyInform bị reset kết nối và một PDF Statistics Sweden lỗi phân giải DNS. Các lỗi truy cập này không được xem là link hỏng khi metadata hoặc trang thay thế xác nhận đích.

Crossref xác nhận 5 DOI và thông tin bài báo tương ứng. Tra cứu chính thức của Statistics Sweden xác nhận bài STL và bản PDF được trích dẫn. Kaggle API xác nhận bộ Stack Overflow ở phiên bản 13 và trang dữ liệu Ukraine của piterfm. Trang Bộ Quốc phòng Ukraine xác nhận các bản tin ngày 3, 4 và 5 tháng 3 năm 2026, bài ngày 13 tháng 3 năm 2024 và trang tiếng Anh ngày 3 tháng 5 năm 2026. Tên bài và nội dung cũng được đối chiếu cho nguồn ArmyInform, KMU, Ukrinform, Pravda và ZSU. Các trang GitHub, commit cố định, anchor, giấy phép, hướng dẫn Kaggle CLI và revision Hugging Face khớp với nhãn link trong Book. Những đích bị giới hạn truy cập được xác nhận bằng metadata hoặc trang kết quả tìm kiếm của chính nhà xuất bản.

Các marker “Kiểm tra liên kết đến nguồn dữ liệu”, “Kiểm tra liên kết tài liệu tham khảo” và “Kiểm tra các tài nguyên ngoài” đã được tick sau khi QA hoàn tất đối chiếu. Cả ba đều có đích xác nhận được; không chỉ dựa vào mã trạng thái HTTP.

### C.4.5: ngôn ngữ và thuật ngữ

**PASS_STATIC.** Trang đầu giải thích EDA tại lần dùng đầu. Report giải thích TF-IDF, t-SNE, phân vị 95, BPE, BoW và SVD trước các lần dùng tiếp theo; các mục đã rà khác như STL, BH, MI, Macro F1 và POS cũng có diễn giải. Text giải thích BPE, POS và CSR trong Markdown. Cách diễn đạt ở các vị trí đã rà rõ, phù hợp với phần còn lại của báo cáo. QA không tìm thấy lỗi thuật ngữ nghiêm trọng khác trong phạm vi này.

Các thay đổi của lượt này nằm trong Markdown của `book/index.md`, `book/report.md` và ba Markdown cell của Text. Text hiện có 43 code cell, 15 cell có output và 28 cell chưa có output; Temporal có 31 code cell, 18 cell có output và 13 cell chưa có output. Không có cell, output hay execution count nào được chạy hoặc làm mới trong lượt này.

### Trạng thái C.4 sau Iteration 17

Quality & Book có 583/880 marker đã tick. C.4 có 83/103 marker đã tick, còn 20 marker mở: C.4.3 còn 3, C.4.6 còn 4, C.4.7 còn 5, C.4.8 còn 5 và C.4.9 còn 3. C.4.4 và C.4.5 đã hoàn tất theo bằng chứng source.

Hai notebook vẫn còn 41 code cell chưa có output. Các mục liên quan đến công thức và bảng cần render; bảng, hình và nhận xét kết quả cần output cuối; GitHub Pages cần xác nhận ở repository. Vì vậy C.4 tiếp tục ở trạng thái **PREPARATORY / NOT ACCEPTED**. Việc hoàn tất các kiểm tra source nhanh trước không thay thế lượt chạy notebook và render cuối của người dùng.

## Addendum Iteration 13: mapping từng checkbox C.4, 03/12/2026

Mapping này đối chiếu đúng source hash dưới đây. `PASS_STATIC` chỉ xác nhận nội dung có thể kiểm tra từ source; các mục cần output, render, URL ngoài hoặc thao tác GitHub được giữ mở. QA không sửa checklist.

| Tệp | SHA-256 |
|---|---|
| `docs/Quality&Book.md` | `422034647f62c6273210a405624ce6e1289000e5c4701442786c2bd4ffe4812a` |
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `4eb948849ca6789d316b8bb3baccf1fb263542e5ee2106d97fe40641675acb2e` |
| `book/report.md` | `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` |
| `book/text/text_preprocessing.ipynb` | `4ba01774f494a1d950cbd4449f647bb618d77b480766338e5ceaeb889c913e2a` |
| `book/time_series/temporal.ipynb` | `2b0a62b276778001533055605990ac27bbc14b0f399276fd208a5bc226c3a517` |
| `README.md` | `c4b7d99a0eecd76b8a96d1823d23f0a68b682726ebf1693f9a027922f143b04b` |

### C.4.1 — Book Structure

**PASS_STATIC:** “Khởi tạo cấu trúc Jupyter Book/MyST”; “Khởi tạo trang giới thiệu”; “Khai báo hai notebook trong mục lục”; “Kiểm tra các chương hiện có”; “Xác định cấu trúc nội dung cuối cùng”; “Đảm bảo hai phần nghiên cứu thuộc cùng một book”; “Bổ sung hoặc hoàn thiện chương báo cáo tổng hợp”; “Bổ sung tài liệu tham khảo”; “Đảm bảo cấu trúc book phù hợp với đề bài”. TOC có bốn route theo thứ tự Introduction, Temporal, Text, report; report có kết quả, thảo luận, hạn chế, kết luận và 14 mục tham khảo. Ba checkbox đầu đã được tick trước đợt mapping này.

### C.4.3 — Book Configuration

**PASS_STATIC:** “Kiểm tra cấu hình MyST”; “Kiểm tra tên và mô tả của book”; “Kiểm tra mục lục”; “Kiểm tra thứ tự các chương”; “Kiểm tra đường dẫn notebook Text”; “Kiểm tra đường dẫn báo cáo”; “Kiểm tra các cấu hình thực thi notebook”; “Loại bỏ cấu hình không còn sử dụng”. Source đặt đúng title, description, theme và bốn route; các tệp tồn tại. Workflow và lệnh render-only không bật `--execute`; favicon/logo còn lại chỉ là comment mẫu.

**PENDING_RENDER:** “Sửa đường dẫn chương Time Series trong `myst.yml` và `book/index.md` theo tên file `temporal.ipynb`, rồi xác nhận chương mở được từ mục lục”; đường dẫn đã sửa nhưng route của source cuối chưa được build. “Kiểm tra đường dẫn hình ảnh và tài nguyên”; liên kết cục bộ tồn tại, nhưng 28 cell chưa có output nên chưa xác nhận asset sau export.

**PENDING_USER_ACTION:** “Kiểm tra các thiết lập cần thiết cho GitHub Pages”; workflow đã rà tĩnh, còn Settings → Pages của repository chưa được xác nhận.

### C.4.4 — Navigation & Cross-references

**PASS_STATIC:** “Đảm bảo tất cả chương xuất hiện trong mục lục”; “Kiểm tra các mục con trong từng chương”; “Kiểm tra cấp độ heading”; “Kiểm tra các liên kết nội bộ”; “Kiểm tra liên kết giữa notebook và báo cáo”; “Đảm bảo người đọc dễ dàng tìm thấy các kết quả thực nghiệm”. TOC có bốn route, heading không nhảy cấp, 14/14 liên kết cục bộ có đích. Report liên kết trực tiếp tới hai notebook; mỗi notebook liên kết trở lại report.

**PENDING_EXTERNAL_REVIEW:** “Kiểm tra liên kết đến nguồn dữ liệu”; “Kiểm tra liên kết tài liệu tham khảo”; “Kiểm tra các tài nguyên ngoài”. URL có trong source nhưng QA không mở URL ngoài ở đợt này.

### C.4.5 — Language & Terminology

**PASS_STATIC:** “Thống nhất ngôn ngữ trình bày chính”; “Thống nhất cách sử dụng thuật ngữ tiếng Anh”; “Thống nhất cách giải thích thuật ngữ chuyên ngành”; “Thống nhất cách viết tên các thuật toán”; “Thống nhất cách viết tên dataset và biến”; “Thống nhất cách viết tên các chỉ số thống kê”; “Thống nhất cách đánh số các mục”; “Thống nhất cách sử dụng ký hiệu toán học”; “Rà soát lỗi chính tả”; “Rà soát câu văn thiếu rõ ràng hoặc khó hiểu”; “Loại bỏ nội dung lặp lại không cần thiết”. Review prose trước đó không còn finding mở; thay đổi ở hai notebook sau review chỉ nằm trong code/nhãn hình.

### C.4.6 — Mathematical Presentation

**PASS_STATIC:** “Kiểm tra tất cả công thức LaTeX”; “Kiểm tra ký hiệu và chỉ số dưới”; “Kiểm tra cách hiển thị công thức block” (source không có công thức block); “Giải thích các ký hiệu khi xuất hiện lần đầu”; “Thống nhất ký hiệu giữa lý thuyết và code”. QA rà công thức trong 14 cell Markdown Temporal và 7 cell Markdown Text, xác nhận dấu phân cách cân bằng, công thức khớp code, và các ký hiệu `U`, `n_a`, `n_b`, `V_t`, `V_{t-1}`, `t`, hiệu đối xứng, ánh xạ `f` được giải thích.

**PENDING_RENDER:** “Kiểm tra cách hiển thị công thức inline”; “Kiểm tra không có công thức bị lỗi render”. Hai mục này cần bản build cuối để kiểm tra MathJax.

### C.4.7 — Table Presentation

**PASS_STATIC:** “Thống nhất cách trình bày bảng”; “Đặt tên cột rõ ràng”; “Ghi đơn vị nếu cần”; “Thống nhất số chữ số thập phân phù hợp”; “Hiển thị p-value đúng cách”; “Không diễn giải giá trị p-value bị làm tròn về 0 thành xác suất thực sự bằng 0”. Source có nhãn cột, đơn vị và làm tròn theo bảng; Text nói rõ p-value hiển thị 0 nằm dưới giới hạn biểu diễn.

**PENDING_RENDER:** “Bổ sung caption hoặc mô tả cho bảng quan trọng”; “Kiểm tra các bảng có thể đọc được trên trang web”; “Kiểm tra không có bảng quá rộng hoặc bị cắt”. Temporal có bảng nguồn 20 cột và output HTML trước đây tới 21 cột; Text tới 11 cột. Cần xem bố cục build cuối.

**PENDING_RUNTIME:** “Đảm bảo các bảng có thể đối chiếu với kết quả thực nghiệm”. Có 17 code cell Text và 11 Temporal chưa output; bảng audit Text `56ce34a6` nằm trong nhóm này.

### C.4.8 — Figure Presentation

**PASS_STATIC:** “Kiểm tra tiêu đề biểu đồ”; “Kiểm tra nhãn trục”; “Kiểm tra đơn vị đo”; “Kiểm tra legend”; “Kiểm tra thang đo tuyến tính hoặc log”; “Kiểm tra chú thích về phạm vi dữ liệu”; “Bổ sung caption cho những hình quan trọng”; “Đảm bảo biểu đồ có mục đích phân tích rõ ràng”; “Loại bỏ các biểu đồ không còn giá trị phân tích”. Các sửa nhãn/tiêu đề cuối đã được rà trên Text `c4-text-eda-structure`, `2614d600`, `text-word-frequency`, `0a10f5b4`, `d692f770` và Temporal `temporal-eda-rolling`, `temporal-eda-acf`, `97a21168`, `1f24e9e5`, `c4-temporal-granger-plot`. QA cũng xác nhận các hình chính có đoạn Markdown liền kề nêu mục đích hoặc cách diễn giải.

**PENDING_RENDER:** “Thống nhất phong cách biểu đồ ở mức phù hợp”; “Thống nhất kích thước biểu đồ”; “Kiểm tra màu sắc có thể phân biệt được”; “Kiểm tra biểu đồ có thể đọc được trong Jupyter Book”. Output mới chưa được tạo; cách đọc trên trang chưa được đối chiếu.

### C.4.9 — Notebook Readability

**PASS_STATIC:** “Kiểm tra cách xen kẽ Markdown và code”; “Đảm bảo mỗi phần thực nghiệm có giới thiệu ngắn gọn”; “Tránh hiển thị output không cần thiết”; “Tránh in toàn bộ dataset hoặc ma trận lớn”; “Đảm bảo người đọc có thể theo dõi quá trình ra quyết định”. Text có tối đa bốn code cell liên tiếp, Temporal tối đa hai; source không in toàn bộ dataset hoặc ma trận lớn.

**OPEN_FINDING:** “Tránh các code cell quá dài khi có thể tổ chức hợp lý hơn”. Các cell trên 100 dòng còn lại: Text `d692f770` (178), `3a214e6a` (134), `c4-text-audit-labels` (123), `2614d600` (113), `text-load` (110); Temporal `temporal-correction-validation` (185) và `9745e057` (102). Ranh giới tách đã ghi ở iteration editorial trước.

**PENDING_RUNTIME:** “Đảm bảo các kết quả có nhận xét đi kèm”; “Đảm bảo các bảng và biểu đồ quan trọng được hiển thị”. Output của 28 cell chưa được tạo để đối chiếu với phần nhận xét.

**PENDING_RENDER:** “Đảm bảo các công thức và kết quả có thể đọc thuận tiện”.

Các mục `PASS_STATIC` có thể được tick dựa trên source đã hash ở trên. Các mục pending hoặc có finding tiếp tục để mở. C.4 tổng thể vẫn PREPARATORY / NOT ACCEPTED; C.6, render cuối và các mục C.3 đã hoãn chưa hoàn tất.

## Iteration 14: rà riêng finding code cell dài C.4.9, 03/12/2026

QA đọc toàn bộ bảy cell được nêu trong Iteration 13 và Markdown kề trước/sau. Chỉ kiểm tra cấu trúc source; không chạy cell, build hay sửa notebook, checklist hoặc source. Hash candidate:

| Tệp | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `4ba01774f494a1d950cbd4449f647bb618d77b480766338e5ceaeb889c913e2a` |
| `book/time_series/temporal.ipynb` | `2b0a62b276778001533055605990ac27bbc14b0f399276fd208a5bc226c3a517` |

| Cell | Dài | Đánh giá và ranh giới đề xuất |
|---|---:|---|
| Text `text-load` | 110 dòng | **Tách thành ba phần.** Source gộp import/cấu hình/hàm kiểm tra ở dòng 1–71, nạp và kiểm tra dữ liệu ở dòng 73–104, rồi in vị trí `HF_HOME` ở dòng 105–110. Đặt ranh giới sau dòng 71 và 104; thêm Markdown ngắn trước phần nạp dữ liệu và phần xác nhận cache. Output cache là bằng chứng riêng cho C.2.5, nên đặt ở cell riêng giúp tìm lại dễ hơn. |
| Text `c4-text-audit-labels` | 123 dòng | **Tách sau dòng 61.** Phần đầu là registry phân loại thủ công theo ID; phần sau duyệt candidate đã lấy mẫu, tạo bảng và kiểm tra coverage. Thêm một câu Markdown trước bước áp nhãn để phân biệt nguồn phân loại với phép tổng hợp. Ranh giới giữ nguyên dictionary đầy đủ ở một chỗ. |
| Text `2614d600` | 113 dòng | **Tách sau dòng 75 và 94.** Dòng 1–75 tạo các giai đoạn, thống kê và bảng chuẩn hóa; dòng 76–94 vẽ ba biểu đồ; dòng 96–113 kiểm tra ví dụ giữ token kỹ thuật. Đây là ba đầu ra khác nhau. Một câu dẫn trước hình và trước ví dụ giúp người đọc thấy vì sao có phần kiểm tra sau bảng. |
| Text `3a214e6a` | 134 dòng | **Tách sau dòng 57 và 110.** Dòng 1–57 tính mức giảm từ vựng và collision; dòng 59–110 chạy cross-validation và chọn chính sách; dòng 112–134 áp chính sách lên train/valid. Các bước tạo bằng chứng, quyết định và áp dụng hiện nằm trong cùng cell. Chèn Markdown chuyển giữa ba bước. |
| Text `d692f770` | 178 dòng | **Tách sau dòng 59 và 136.** Dòng 1–59 fit BoW/TF-IDF/Word2Vec và báo cáo kích thước; dòng 62–136 chọn mẫu chung, định nghĩa các phép đo và tính tọa độ; dòng 139–178 vẽ bản đồ/boxplot và chọn thứ tự TF-IDF theo Macro F1. Ba phần giữ được phụ thuộc biến trong kernel nhưng cho người đọc ranh giới rõ giữa tạo biểu diễn, đo hình học và quyết định. |
| Temporal `temporal-correction-validation` | 185 dòng | **Giữ nguyên.** Phần lớn độ dài là registry các ngày, số liệu bản tin và URL gốc; cuối cell chuyển toàn bộ registry thành một bảng tham chiếu. Markdown liền trước đã giải thích giả định ngày hiệu lực, cell sau giới thiệu phép đối chiếu. Tách dictionary theo năm sẽ chia nhỏ bằng chứng cùng một nguồn dữ liệu và tạo nhiều cell chỉ để nối lại mapping; tách riêng phần dựng DataFrame chỉ tạo một cell ngắn mà không làm registry dễ đọc hơn. Đây là ngoại lệ có lý do, không phải bước phân tích bị dồn chung. |
| Temporal `9745e057` | 102 dòng | **Tách sau dòng 40.** Dòng 1–40 khảo sát chu kỳ bằng ACF/periodogram; dòng 42–102 thực hiện ba phép phân rã và so sánh trên ngày chung. Hai phần trả lời hai câu hỏi khác nhau. Đưa đoạn Markdown `4.2. Phân rã cộng, nhân và STL` hiện nằm trước cell xuống giữa hai cell để thứ tự đọc khớp với thứ tự thực nghiệm. |

### Kết luận C.4.9

Sáu cell nên tách theo các ranh giới trên; `temporal-correction-validation` nên giữ nguyên như một registry dữ liệu có nguồn. Finding “Tránh các code cell quá dài khi có thể tổ chức hợp lý hơn” vẫn **OPEN** cho đến khi các split được áp dụng và người đọc rà lại. Việc tách cell hoặc chuyển Markdown làm thay đổi notebook source; người dùng cần chạy lại tuần tự cả hai notebook ở C.6 để tạo output cuối. QA không chạy notebook hoặc build trong vòng này.

## Iteration 15: kiểm tra độc lập các cell đã tách C.4.9, 03/12/2026

QA so sánh notebook hiện tại với snapshot trước khi tách, kiểm tra thứ tự cell/Markdown và metadata output. Không chạy notebook, khởi động kernel hay build.

| Tệp | SHA-256 |
|---|---|
| Text hiện tại | `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753` |
| Temporal hiện tại | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191` |
| Text snapshot trước khi tách | `4ba01774f494a1d950cbd4449f647bb618d77b480766338e5ceaeb889c913e2a` |
| Temporal snapshot trước khi tách | `2b0a62b276778001533055605990ac27bbc14b0f399276fd208a5bc226c3a517` |

### Kết quả rà source và cell order

Các cell mới khớp sáu ranh giới đã đề xuất:

- Text setup/configuration nằm trước mục EDA; sau đó đến nạp dữ liệu và cell riêng in `HF_HOME`.
- Phần gán nhãn candidate tách registry nhãn thủ công khỏi bước áp nhãn và kiểm tra coverage.
- Chuẩn hóa Text đi theo thứ tự tính bảng, biểu đồ, ví dụ giữ token kỹ thuật.
- Hình thái từ đi từ collision statistics sang cross-validation/chọn chính sách, rồi áp chính sách lên train và validation.
- Biểu diễn Text tách bước fit/kích thước, tạo mẫu chung và hàm đo, rồi kết quả hình học cùng lựa chọn n-gram.
- Temporal trình bày ACF/periodogram trước; Markdown mục 4.2 và code phân rã nằm ngay sau đó.

Các đoạn Markdown mới xuất hiện đúng giữa những bước này. Preamble Text hiện ở trước heading “1. Tìm hiểu dữ liệu và phân tích khám phá”, như phần thiết lập notebook chung. Heading 4.2 Temporal không còn đi trước code khảo sát mùa vụ.

Text có 43 code cell, tăng từ 34; Temporal có 31, tăng từ 30. So sánh tuần tự toàn bộ source code cho thấy các dòng không rỗng giữ nguyên so với hai snapshot. Sai khác chỉ là 11 dòng trống bị bỏ ở các ranh giới Text và một dòng trống ở Temporal. AST parse thành công 14 code cell mới/tách của Text và hai code cell Temporal.

### Output và execution count

Các segment tạo ra từ sáu cell được tách đều có `execution_count=null` và `outputs=[]`. Trước khi tách, Text `text-load` có một output và `3a214e6a` có năm; Temporal `9745e057` có bốn. Các output này đã được xóa. Cell code registry `temporal-correction-validation` vẫn không có output.

Current Text có 15/43 code cell giữ output, Temporal 18/31. Output và execution count của các cell không đổi vẫn còn từ lượt trước; số đếm còn có khoảng trống quanh các cell vừa tách. Vì vậy snapshot hiện tại chưa phải một lượt chạy tuần tự hoàn chỉnh. Người dùng cần chạy lại hai notebook theo C.6 để tạo output và count cuối.

### Cell registry Temporal dài

`temporal-correction-validation` còn một cell gồm 185 dòng theo `source` JSON và `splitlines()` (work order trước gọi 186 dòng). Cell chứa các ngày, số liệu thay đổi theo bản tin, URL nguồn và bước tạo một DataFrame tra cứu. Markdown trước cell giải thích giả định về ngày hiệu lực; Markdown sau cell dẫn vào so sánh các khoản đã hiệu chỉnh. Tách registry theo nhiều cell sẽ phân tán mapping ngày–số liệu–nguồn mà không làm ngắn phần dữ liệu. Giữ cell này nguyên vẹn là ngoại lệ có căn cứ.

### Kết luận C.4.9

**PASS_STATIC cho tiêu chí “Tránh các code cell quá dài khi có thể tổ chức hợp lý hơn”.** Sáu cell nhiều pha đã được tách theo ranh giới phân tích; cell registry nguồn Temporal được giữ nguyên vì cần tra cứu như một khối. Output và execution count cuối vẫn chờ C.6; QA không xác nhận runtime hay render trong vòng này. QA không sửa checklist.

## Iteration 16 — đối chiếu tài liệu tham khảo và nhãn trục Text, 03/12/2026

Rà tĩnh trên `book/report.md` SHA-256 `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` và Text notebook SHA-256 `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753`. Không sửa notebook, report hay checklist; không chạy cell, kernel hoặc build.

**C.4.1, tài liệu tham khảo: PASS cho source.** Phần “Tài liệu tham khảo” có 14 mục. Sáu phương pháp được trích dẫn trong phần chuỗi thời gian—Dickey–Fuller, KPSS, Phillips–Perron, Box–Cox, STL và Granger—đều có mục tương ứng. Finding C4-REFERENCES từ lượt rà ban đầu đã stale và được đóng cho nội dung source ở Iteration 10/11. Việc truy cập URL tài liệu tham khảo vẫn nằm trong các mục liên kết chưa xác minh.

**C.4.8, nhãn trục: PASS cho source của ba biểu đồ đã rà.** Cell `text-word-frequency` đặt trục X là “Số lần xuất hiện” và trục Y là “Từ”. Cell `0a10f5b4` đặt trục biểu đồ độ dài token là “Số token mỗi câu hỏi” và “Số câu hỏi”. Biểu đồ cosine hiện nằm ở cell `c_981a7b27732f4d3d8b6aa42136cb2e6e`; các boxplot dùng chung trục Y có nhãn “Độ tương tự cosine”. Cell `d692f770` trong source hiện tại là bước tổng hợp biểu diễn, không phải cell boxplot cosine được nêu trong Iteration 11.

**C.4.6, định nghĩa ký hiệu: PASS cho source Text.** Cell `273d5970` định nghĩa `U`, `n_a` và `n_b`; cell `07673bd5` giải thích `V_t`, `V_{t-1}`, chỉ số bước `t` và hiệu đối xứng; cell `74626cef` định nghĩa ánh xạ `f`. Report SHA-256 `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` liên kết trực tiếp tới cả hai notebook nghiên cứu. Việc hiển thị công thức, chỉ số dưới và liên kết trong trang vẫn cần kiểm tra sau render.

Các hàng checklist về nhãn trục và công thức đã tick trước đó và không đổi. Màu, kích thước, caption, khả năng đọc trong Book và các output của cell chưa chạy vẫn cần kiểm tra sau khi người dùng lưu output và build source đã chốt. C.4 còn 23 mục mở; QA chưa nghiệm thu gate.

## Iteration 18 — rà đường dẫn hình ảnh và tài nguyên C.4.3, 03/12/2026

QA kiểm tra tĩnh `myst.yml`, trang đầu, báo cáo và Markdown trong hai notebook theo các hash hiện hành. Không chạy cell, khởi động kernel hoặc build.

| Tệp | SHA-256 |
|---|---|
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `book/index.md` | `ad8a605ae7c7ef88357eae888fc3b714d2a029f95a97fe752f2e5fe9259b16fc` |
| `book/report.md` | `0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749` |
| `book/time_series/temporal.ipynb` | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191` |
| `book/text/text_preprocessing.ipynb` | `bf945daf974518dd10bb25babe638e8a289471483d04e03cab42f1f4c02b6cbc` |

**C.4.3, đường dẫn hình ảnh và tài nguyên: PASS_STATIC.** Cả bốn đường dẫn trong TOC đều trỏ tới source hiện có. QA kiểm tra 14 liên kết Markdown cục bộ trên bốn nguồn; mọi đích đều tồn tại. Source không có chỉ thị ảnh Markdown, file ảnh được liên kết hoặc thao tác ghi hình ra file. Các hình đã lưu nằm trực tiếp trong output PNG của notebook: sáu output ở Temporal và hai ở Text. Điều này xác nhận đường dẫn source hiện tại; phần hiển thị hình vẫn cần được rà sau khi có output cuối và build.

Checklist đã tick tiêu chí đường dẫn ảnh/tài nguyên dựa trên kiểm tra này. C.4.3 còn hai tiêu chí mở: xác nhận chương Time Series mở từ TOC trên bản render cuối và xác nhận cài đặt GitHub Pages ở lượt xuất bản. C.4 có 84/103 mục đã tick, còn 19 mục mở; QA chưa nghiệm thu gate.

## Iteration 19 — rà mô tả cho bảng quan trọng C.4.7, 03/12/2026

QA đọc source của report và hai notebook theo các hash hiện hành. Không chạy cell, khởi động kernel hoặc build.

| Tệp | SHA-256 |
|---|---|
| `docs/Quality&Book.md` | `e51ce340e05f2fdcc822b4da998f05213a4fe3974099e615f9ed34b7c02f5b70` |
| `book/report.md` | `0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749` |
| `book/time_series/temporal.ipynb` | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191` |
| `book/text/text_preprocessing.ipynb` | `bf945daf974518dd10bb25babe638e8a289471483d04e03cab42f1f4c02b6cbc` |

**C.4.7, caption hoặc mô tả cho bảng quan trọng: PASS_STATIC.** QA rà các bảng chính trong report và hai notebook. Bảng so sánh candidate, đối chiếu hiệu chỉnh, kiểm định tính dừng và điểm trên tập giữ lại đều có phần dẫn hoặc nhận xét kề bên. Bảng tóm tắt quyết định có tiêu đề cột và nhãn hàng đủ rõ để tự mô tả nội dung. Các bảng notebook quan trọng cũng có phần giải thích gần output, gồm `temporal-eda-target`, `af93e9da`, `cf1f4ad8`, `1351da1c`, `text-label-audit`, `text-zipf`, `text-heldout-oov` và `a51c4a3e`; các bảng chuẩn hóa được giới thiệu và giải thích quanh cell `c4-text-normalization-audit-transition`.

QA tick tiêu chí mô tả bảng trong checklist. Kết quả này chỉ xác nhận phần dẫn và nhãn trong source. P-value thực tế, độ rộng, khả năng đọc trên trang và sự khớp với output cuối vẫn cần kiểm tra sau khi người dùng chạy notebook và dựng Book.

## Iteration 20 — kiểm tra output Temporal và công thức C.4.6, 03/12/2026

QA đọc output đã lưu trong Temporal. Artifact trước khi sửa source có SHA-256 97b873f8bf6ffd2cf0d811f72b66bd398226c13f6b648695e9339d1cd776f710. Cả 31 code cell có execution count tuần tự từ 17 đến 47; không có output lỗi hoặc cảnh báo. Có 30 cell tạo output hiển thị. Cell temporal-correction-validation chạy ở count 24 và chỉ tạo bảng tra cứu bulletin_reference, nên không có output hiển thị. Các bảng trong cell kế tiếp dùng bảng tra cứu này.

Các kết quả chính khớp với nhận xét notebook và book/report.md: phân rã cộng/nhân/STL có tỷ lệ phương sai phần dư 4,99%/5,20%/5,95%; dự báo E0 có MAE/RMSE 57,813/77,386; hai giá trị p sau BH là 0,000878 và 0,000258; kiểm định phần dư VAR cho p = 4,689 × 10⁻¹⁵. Bảng kiểm định dừng chọn sai phân mức theo ngày với 1.629 ngày hợp lệ.

QA xem 15 ảnh PNG đã lưu. Hai hình rolling có chú giải chồng lên nhãn trục thời gian vì cả hai dùng vùng lề dưới của constrained_layout. Source cell temporal-eda-rolling đã chuyển chú giải sang cạnh phải. Ảnh đã lưu vẫn phản ánh bố cục cũ; cần tạo lại sau lượt chạy mới. Execution count bắt đầu ở 17, nên artifact này chưa chứng minh lượt chạy trên kernel mới.

QA độc lập rà 14 cell Markdown có công thức ở Temporal và 7 ở Text. Dấu phân cách LaTeX cân bằng, các công thức khớp với cell code tương ứng. QA phát hiện cách gọi T_tS_t-1 là giá trị dựng lại chưa nói rõ phần dư được bỏ qua. Cell c_f0300e9af510466ca6c7664d1c5e0686 đã nêu rõ \hat y_t là ước lượng từ xu hướng và mùa vụ trên thang gốc, không gồm phần dư. Hai tiêu chí C.4.6 về kiểm tra công thức và ký hiệu đã được tick. Kiểm tra công thức inline và lỗi render vẫn chờ build.

Notebook hiện có SHA-256 186299c32594d6d714f95ae95ce069a6023c494b75e7ae7f8e02705896102f8a. Patch đổi bố cục chú giải và làm rõ diễn giải toán học; không sửa số liệu hay pipeline. Chưa có lượt chạy từ kernel mới hoặc build trên hash này.


## Iteration 21 — caption cho hình quan trọng C.4.8, 03/12/2026

QA rà source của hai notebook trên các hash đã ghi ở đối chiếu trạng thái hiện tại. Các hình phân tích chính có đoạn Markdown gần kề nêu mục đích hoặc cách diễn giải, gồm chuỗi thời gian, phân rã, rolling, dự báo, Zipf, chuẩn hóa và hình học embedding. Cell Text `d692f770` vẽ kích thước biểu diễn và bộ nhớ; ngay trước đó là bảng chứa cùng số liệu, nên đây là hình hỗ trợ lặp lại, không phải hình nghiên cứu chính. QA xác nhận PASS_STATIC cho tiêu chí caption. Kết quả này chưa xác minh khả năng đọc của hình trong bản render.

QA tick đúng một marker caption ở C.4.8. C.4 hiện có 88/103 mục đã tick, còn 15 mục mở. Chưa chạy notebook, kernel hoặc build.

## Iteration 22 — kiểm tra output và lời nhận xét C.4.9, sửa biểu đồ C.4.8, 03/12/2026

Người dùng đã chạy và lưu cả hai notebook trên kernel mới. QA đối chiếu kết quả trên các tệp trước khi sửa hình: Text `c40e33db80240dce8758454257a9e19eb04c313a8929e893c0eba9d5ecda360b`; Temporal `45c4e4db9b86fe006c65e085b561d3c37aa53300461f58c3b969abb27d449d93`. Không có lỗi ô mã. Kết quả chính của hai notebook khớp với các nhận xét và số liệu hiện có trong báo cáo.

**Text — output và nhận xét: PASS_STATIC.** Có 43 ô mã với execution count 1–43; 39 ô tạo 119 output items, gồm 14 ảnh PNG. Bốn ô không có output là ô thiết lập hoặc gán biến phụ trợ. MiniLM tải đúng revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`; các shard embedding được báo cache hit. Output có hai cảnh báo thư viện: `IProgress not found` và Hub chạy chưa xác thực. Chúng không làm gián đoạn lượt chạy.

QA xác nhận lời nhận xét mới cạnh nhóm bảng độ dài/cấu trúc khớp output về phân vị Body, tỷ lệ HTML wrapper, block code, candidate mention/hashtag và ví dụ `@Override`/`#import`. Lời nhận xét F1 theo lớp cũng khớp output: E2 giảm 0,0041 ở HQ và 0,0199 ở LQ_EDIT, tăng 0,0018 ở LQ_CLOSE; Macro F1 giảm từ 0,6893 xuống 0,6819 so với E0. Cấu hình tokenizer được khóa trước khi đo OOV trên tập giữ lại. Không có số liệu hoặc kết luận thực nghiệm nào bị thay đổi. Tiêu chí C.4.9 về nhận xét kết quả đã được QA xác nhận và tick.

**Temporal — sửa bố cục hình; runtime đang chờ.** QA đã xem 15 ảnh PNG từ lượt chạy của người dùng. Biểu đồ quanh các điểm MCAR có nhãn ngày dày, còn hình phân rã vẽ thành phần mùa vụ trên toàn bộ dải ngày nên khó đọc. Cell `97a21168` hiện dùng `AutoDateLocator` và `ConciseDateFormatter`. Cell `c_f3573ab95c444d5a945ed976f557d229` biểu diễn mùa vụ theo pha của chu kỳ 7 ngày, vẽ từng chu kỳ mờ và đường trung bình theo pha; xu hướng và phần dư vẫn dùng trục ngày báo cáo. QA phát hiện và Main đã sửa một nhãn 365 ngày cùng tick thưa trong bản nháp đầu, vì `PERIOD=7`. Kiểm tra tĩnh cuối cùng đạt; hình mới vẫn cần output của người dùng để xác nhận độ rõ.

Sau sửa, Temporal có 31 ô mã; hai ô hình đã xóa output và execution count cũ. 29 ô còn lại giữ output của lượt chạy gần nhất. Text chỉ thay Markdown, nên output và execution count vẫn hợp lệ. Hash hiện tại: Temporal `a5b2aedeec2107c5c2db89de7d19a7cf6c6a520d2ae3cbc6fc9d9918833371db`; Text `78f820207b12dfc40d28071c08c28a9e43fd7c6be6c9f4793d3ef416278c88d1`.

Quality & Book hiện có 590/880 mục đã tick; C.4 có 89/103. Checklist chỉ đổi marker nhận xét kết quả, không đổi văn bản tiêu chí; normalized content hash vẫn `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`. Không chạy notebook hoặc build. Execution Request ER-C2-C6-01 hiện chờ người dùng tạo lại hai output Temporal. Sau đó QA kiểm tra hình và dựng Book render-only.

## Iteration 23 — rà hai biểu đồ Temporal sau khi chạy, 03/12/2026

MCP xác nhận notebook Temporal đang mở với kernel IndividualProject (3.12.x), generation 2, trạng thái idle. Buffer đang dirty. Hai cell có source fingerprint khớp mã hiện tại và đều chạy thành công: 97a21168 (execution order 20) và c_f3573ab95c444d5a945ed976f557d229 (execution order 24). Không có output lỗi.

Main xem hai hình trực tiếp qua MCP. Biểu đồ MCAR (97a21168, 1200 × 1100) hiện dùng ngày trục X dạng gọn; các nhãn không chồng lấn. Biểu đồ phân rã (c_f3573ab95c444d5a945ed976f557d229, 1400 × 800) hiện có pha 1–7, đường trung bình màu đỏ và các chu kỳ mờ. Mùa vụ không còn kéo thành dải trên toàn trục thời gian. Bảng trong cùng cell vẫn cho 1.624 ngày chung và tỷ lệ phương sai phần dư 0,0499, 0,0520, 0,0595. Đây là rà trực quan sơ bộ của Main; QA độc lập chưa xác nhận.

Notebook trên đĩa chưa nhận output mới: SHA vẫn a5b2aedeec2107c5c2db89de7d19a7cf6c6a520d2ae3cbc6fc9d9918833371db, và hai cell vẫn không có execution count/output trong bản lưu. Vì buffer còn dirty, chưa tick thêm checklist marker. Người dùng chỉ cần lưu notebook, không cần chạy lại. Sau khi lưu, QA sẽ đọc artifact trên đĩa, xác nhận source/output và hoàn thiện rà C.4.8 trước render-only build.

## Iteration 24 — rà lại phạm vi C.4.8, 03/12/2026

Main xem contact sheet của 15 hình Temporal (13 hình đã lưu và 2 hình mới từ kernel) cùng 14 hình Text. Các biểu đồ dùng nền sáng và phong cách Matplotlib tương đối đồng nhất; màu được thêm khi cần phân biệt nhóm, chuỗi hoặc giá trị. Kích thước ảnh thay đổi theo bố cục và loại biểu đồ. Hai hình Temporal mới đều rõ ở kích thước notebook: nhãn ngày không chồng nhau; đường trung bình theo pha 7 ngày tách được khỏi các chu kỳ nền. Việc đọc hình sau khi thu về chiều rộng trang Book vẫn cần bản render hiện tại.

MCP xác nhận source của hai cell live trùng source trên đĩa, và cả hai lần chạy thành công (execution order 20 và 24), không có lỗi. Tuy vậy, editor vẫn dirty; trên đĩa file Temporal có SHA-256 `f15f38fd333ca36995c307839faabd88dd255d9770b14262667ac41ab13a31db`, còn hai cell chưa có execution count hoặc output. Người dùng chỉ cần lưu notebook, không cần chạy lại.

C.4.8 còn bốn tiêu chí mở: mức thống nhất phong cách, kích thước, khả năng phân biệt màu và khả năng đọc trong Book. Chưa tick thêm checklist marker; cần kiểm tra bản render sau khi output được lưu.

## Iteration 25 — rà p-value trong output Text, 03/12/2026

Trong output đã lưu của Text, các bảng ở `text-lengths` và `c4-text-eda-structure` có một số giá trị `p_value` hoặc `p_holm` hiển thị là `0.000000e+00`. Cell Markdown `273d5970` giải thích rằng số 0 có thể do giới hạn biểu diễn, nhưng phần giải thích nằm xa các bảng này. Vì vậy, Main giữ tiêu chí “Hiển thị p-value đúng cách” ở trạng thái mở cho đến khi cách trình bày đủ rõ tại bảng và được kiểm tra trên trang render. Không sửa notebook hay checklist trong lượt này.

## Iteration 26 — nghiệm thu phong cách và màu biểu đồ, 03/12/2026

QA độc lập rà 29 hình trong hai contact sheet và xác nhận phong cách biểu đồ nhất quán ở mức phù hợp, đồng thời các màu dùng để phân biệt nhóm và chuỗi đều nhận ra được. Khác biệt giữa word cloud, heatmap, chuỗi thời gian và scatter phù hợp với loại biểu đồ. Main tick đúng hai tiêu chí C.4.8 tương ứng; không đổi nội dung checklist.

C.4 hiện có 91/103 mục đã tick; còn 12 mục mở. Quality & Book có 592/880 mục đã tick. C.4.8 còn hai mục mở: kích thước biểu đồ và khả năng đọc trong Book. Việc xác nhận hai mục này vẫn cần output Temporal đã lưu và bản render hiện tại.

Sau hai marker mới, checklist có SHA-256 `4f8c17d6a3f5197dd6bb23483f1478db4579232ba0569675a5af8dcbf9c86d27`; hash sau khi chuẩn hóa trạng thái checkbox về `[ ]` vẫn là `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`.

## Iteration 27 — sửa source hiển thị p-value, 03/12/2026

Main giao Agent A chỉnh hai cell `text-lengths` và `c4-text-eda-structure`. Formatter tạo bản sao bảng để hiển thị, viết p-value dương bằng ký pháp khoa học và biểu diễn giá trị float64 bị underflow thành `<5e-324`. Hai ô Markdown ngay trước bảng giải thích ký hiệu này. Bảng số dùng cho phân tích vẫn giữ dạng số; phép kiểm định và kết quả không đổi.

QA độc lập xác nhận PASS cho source. Cả hai output và execution count cũ đã được xóa; các code cell khác giữ output. Vì vậy, tiêu chí “Hiển thị p-value đúng cách” chưa được tick và chờ người dùng chạy lại notebook, lưu output mới để QA đối chiếu. C.4 hiện vẫn có 91/103 mục đã tick; không sửa checklist trong lượt này.

## Iteration 28 — phát hiện Text buffer cũ, 03/12/2026

MCP phát hiện một tab Text không hoạt động nhưng còn dirty. So sánh toàn bộ 107 cell cho thấy source khác file trên đĩa ở đúng bốn cell đã sửa trong Iteration 27: hai code cell p-value và hai Markdown note. Tab cũ vẫn giữ output `0.000000e+00`; file trên đĩa có hash `42dc1b4697c9213e97ff4820269ce3b5f511d6f815e2ce5902741f6966de361b` và hai bảng đang chờ output mới. Người dùng cần đóng tab cũ bằng **Don't Save**, mở lại notebook từ Explorer, rồi mới chạy. Không lưu buffer cũ lên source hiện tại.

## Iteration 29 — đối chiếu lượt chạy Temporal và kích thước hình, 03/12/2026

MCP xác nhận Temporal đã chạy đủ 31 ô mã theo thứ tự 1–31, không có cell lỗi; 30 ô có output. Source fingerprint của cả 96 cell trong buffer trùng với file trên đĩa. Hai hình mới cũng có output: PNG của cell `97a21168` là 1211 × 1111 px, còn `c_f3573ab95c444d5a945ed976f557d229` là 1411 × 811 px. Buffer vẫn dirty, nên output chưa có trong notebook đã lưu. Chỉ cần lưu Temporal nếu buffer chưa đổi; không cần chạy lại.

MCP cũng xác nhận Text có lượt chạy 43 ô theo thứ tự 1–43, nhưng buffer đó còn source cũ ở bốn cell đã nêu tại Iteration 28. Hai bảng vẫn có giá trị `0.000000e+00`, vì vậy lượt chạy này không xác nhận formatter mới. Đóng tab cũ bằng **Don't Save**, mở lại file trên đĩa, rồi chạy và lưu Text theo yêu cầu trong Execution Request.

Rà kích thước trên file đã lưu thấy 11 ảnh Text (630–1590 × 290–887 px) và 13 ảnh Temporal (964–1411 × 411–811 px). Hai ảnh Temporal mới có kích thước khác nhau do bố cục lần lượt gồm ba panel theo hàng và lưới 3 × 3. Cell Text `f4313ed7` là điểm nhỏ nhất trong các hình đã lưu (630 × 470 px); source không đặt `figsize`, nên Matplotlib dùng kích thước mặc định. Các biểu đồ đơn panel 8 inch khác rộng khoảng 790 px. Hình `f4313ed7` chỉ có hai cột so sánh S0/S1, nên cần xem ở trang Book trước khi quyết định có tăng kích thước hay không. Chênh lệch kích thước pixel chưa đủ để kết luận hình hiển thị không thống nhất; cần xem các ảnh trên bốn trang Book render từ output hiện tại. C.4.8 vẫn còn mở hai tiêu chí về kích thước và khả năng đọc trong Book. Không thay đổi checklist.

Main xem output MCP của cell `f4313ed7`: tiêu đề, nhãn trục và hai cột S0/S1 đọc rõ ở kích thước 630 × 470 px. Source cell này khớp file trên đĩa; hình không có legend. Đây là bằng chứng ở mức notebook, chưa xác nhận cách hiển thị trên trang Book. Đánh giá độc lập về độ thống nhất kích thước được ghi ở Iteration 30.

## Iteration 30 — QA rà độc lập kích thước biểu đồ, 03/12/2026

QA so sánh kích thước PNG đã lưu với số panel và `figsize` trong source. Hình `f4313ed7` rộng 630 px, hẹp nhất trong nhóm Text, nhưng là biểu đồ cột hai cấu hình S0/S1. Diện tích 296.100 px gần với hình `text-label-audit` 790 × 390 px (308.100 px); tiêu đề và nhãn vẫn rõ. Các kích thước Temporal cũng phù hợp bố cục: nhóm biểu đồ 3 × 4 thường rộng khoảng 1411 × 811 px; correlation là 964 × 811 px; hai hình mới trong buffer là 1211 × 1111 px và 1411 × 811 px. QA kết luận không cần sửa source chỉ để ép mọi hình về cùng pixel dimensions.

Kết quả này đủ để chấp nhận tiêu chí thống nhất kích thước sau khi người dùng lưu output Temporal hiện tại, vì QA đã đối chiếu cả các hình đã lưu và hai hình mới khớp source. Mục kiểm tra khả năng đọc trên Book vẫn chờ render mới. Checklist chưa đổi trong lượt rà này.

## Iteration 31 — nghiệm thu output Temporal và kích thước hình, 03/12/2026

Người dùng đã chạy và lưu Temporal. QA xác nhận SHA-256 `1e4f5659809d31e2d7075eda26f7c1afabad9aab9995d9e10df06270e81b7555`, đủ 31 ô mã có execution count tuần tự 1–31, 30 ô có output và không có output lỗi. MCP báo editor sạch, kernel idle; fingerprint source của cả 96 cell trùng file trên đĩa.

QA kiểm tra hai hình đã lưu. Cell `97a21168` có PNG 1211 × 1111 px với ba trục; nhãn ngày gọn, không chồng lấn. Cell `c_f3573ab95c444d5a945ed976f557d229` có PNG 1411 × 811 px với chín trục; thành phần mùa vụ theo pha 1–7 cùng đường trung bình đọc rõ. Bảng kèm theo vẫn ghi 1.624 ngày và tỷ lệ phương sai phần dư 0,0499, 0,0520, 0,0595. Các giá trị này khớp nhận xét đã có trong notebook và báo cáo.

QA độc lập xác nhận kích thước hình phù hợp bố cục. Main tick đúng marker “Thống nhất kích thước biểu đồ”; không sửa nội dung checklist. C.4 hiện có 92/103 marker đã tick, còn 11 mục mở. C.4.8 chỉ còn mục kiểm tra khả năng đọc trong Jupyter Book, chờ render trên source hiện tại.

## Iteration 32 — rà nhanh C.4.6–C.4.8, 03/12/2026

QA đối chiếu checklist, source hiện tại và output đã lưu. C.4.6 có hai mục mở: kiểm tra cách hiển thị công thức inline và xác nhận không có lỗi render công thức. Các định nghĩa ký hiệu và kiểm tra công thức ở source đã được rà trước đó; hai mục này vẫn cần render Book hiện hành.

C.4.7 còn bốn mục mở: hiển thị p-value, độ đọc bảng trên web, độ rộng/cắt bảng và đối chiếu bảng với kết quả thực nghiệm. Source Text có formatter cùng ghi chú `<5e-324`, nhưng file trên đĩa SHA `42dc1b4697c9213e97ff4820269ce3b5f511d6f815e2ce5902741f6966de361b` chưa có output hoặc execution count ở `text-lengths` và `c4-text-eda-structure`. MCP vẫn giữ một buffer dirty với output cũ hiển thị `0.000000e+00`; QA không dùng buffer đó làm bằng chứng cho source trên đĩa.

C.4.8 còn một mục mở: kiểm tra độ đọc trong Jupyter Book. Phong cách, màu và kích thước đã qua kiểm tra; hai hình Temporal hiện tại đã lưu trong notebook SHA `1e4f5659809d31e2d7075eda26f7c1afabad9aab9995d9e10df06270e81b7555`. Chưa có render mới để đánh giá hình trên trang. QA không đề xuất tick thêm marker trong lượt này. Checklist vẫn 92/103, nội dung tiêu chí không đổi.

## Iteration 33 — kiểm tra lại output Text, 03/12/2026

File Text vẫn có SHA-256 `42dc1b4697c9213e97ff4820269ce3b5f511d6f815e2ce5902741f6966de361b`. Trong 43 ô code, 37 ô có output và không có output lỗi. Hai ô cần xác nhận cách hiển thị p-value chưa có `execution_count` hoặc output: ô code thứ 5 `text-lengths` và ô code thứ 9 `c4-text-eda-structure`. MCP hiện báo editor sạch, kernel idle; không còn báo buffer dirty như lần kiểm tra trước. Chưa đủ bằng chứng để nghiệm thu C.4.7 hoặc build Book. Checklist giữ nguyên 92/103; không tick thêm mục nào.

## Iteration 34 — kiểm tra output p-value và render-only build, 03/12/2026

Text đã lưu tại SHA-256 `e0d2f38dcadee9d9993403b3899502ff95ab723aefd775b50426e32438b9889b`. QA độc lập đối chiếu cell source và output tại hai ô code: ô thứ 5 `text-lengths` (execution count 5; source fingerprint ghép `324a26bc3bcf57f9903b55908edd2ded5a801b38a19d9cb944a8dd1068e4f5c5`) và ô thứ 9 `c4-text-eda-structure` (execution count 9; fingerprint `0be411c81343ce92c7b7252940428d7eec01212b1a9e7217d9cb9e15b433df74`). Mỗi bảng sáu hàng có 8 giá trị p dương ở dạng khoa học và 4 giá trị dưới ngưỡng float64 hiển thị là `<5e-324`. Kết quả khớp ở HTML và plain text; không có `0.000000e+00` hoặc output lỗi. QA kết luận PASS cho tiêu chí “Hiển thị p-value đúng cách”. Main tick đúng marker đó; câu chữ checklist không đổi.

Sau `uv run --locked jupyter book clean --all --yes` (exit 0), lệnh `uv run --locked jupyter book build --html --strict` kết thúc với exit 0 và tạo bốn trang: `index.html`, `temporal/index.html`, `text-preprocessing/index.html`, `report/index.html`. Không truyền `--execute`; `jupyter book build --help` xác nhận mặc định `--execute` là false. SHA notebook giữ nguyên sau build. Build ghi các cảnh báo: khóa `multiple` trong template bị bỏ qua; Node báo `localStorage` chưa được cấu hình và `url.parse()` đã deprecated. Build strict vẫn exit 0. Browser bridge không có sẵn trong phiên này, nên QA chưa xác nhận trực quan chiều rộng bảng, công thức inline, độ đọc biểu đồ hoặc bố cục trang.

Text hiện có 39/43 ô code kèm output, không có output lỗi. Bốn ô không có output gồm ô thiết lập thứ nhất và các ô phụ trợ 14–16; cả 43 ô đều có execution count nhưng chuỗi count không phải 1–43 (`2, 3, 3, 4, ... 43`). Vì vậy, lần kiểm tra này nghiệm thu output p-value cho C.4.7; nó chưa thay thế yêu cầu chạy sạch toàn bộ Text ở C.6. C.4 có 93/103 mục; 10 marker còn mở, không tick thêm marker nào trong lượt này.

## Iteration 35 — rà HTML build và đối chiếu bảng, 03/12/2026

QA độc lập kiểm tra bốn trang build. Route `/temporal/` trả HTTP 200 và mở đúng chương. QA tìm thấy 115 công thức inline trong hai notebook; markup KaTeX và annotation khớp source, không có `.katex-error` hay parse error. QA đối chiếu 102 bảng DataFrame với dữ liệu notebook/MyST và các số liệu trong report về nội suy, phân rã, Granger, dự báo và phân loại; các giá trị khớp ở độ chính xác đã công bố. 15 ảnh Temporal và 14 ảnh Text đều resolve được. Main tick các marker route, công thức và đối chiếu bảng tương ứng.

## Iteration 36 — sửa cách hiển thị p-value ở Temporal, 03/12/2026

QA phát hiện cell `cf1f4ad8` hiển thị `0.0` cho p-value ADF và PP của sai phân bậc hai, trong khi report ghi `<0,001`. `unit_root_diagnostics` trả p-value số vào `stationarity_metrics`; lệnh `display(stationarity_metrics)` để pandas chọn cách in mặc định. Đây là lỗi định dạng output; các phép kiểm định và lựa chọn sai phân không thay đổi.

Main sửa cell để tạo `stationarity_display` từ bản sao của `stationarity_metrics`, định dạng các cột ADF/KPSS/PP theo cùng quy tắc với Text, rồi chỉ display bản sao. Markdown ngay trước cell giải thích `<5e-324`. Kiểm tra JSON và AST đạt; output cùng execution count cũ của cell đã được xóa. Marker C.4.7 về p-value toàn Book đang mở lại, vì output Temporal mới chưa được người dùng tạo. Marker C.4.9 về sự hiện diện đủ các bảng/hình cũng được mở vì cell này chứa bảng kiểm định và bảng mô tả. C.4 hiện có 96/103 mục đã tick; bảy marker còn mở.

QA đã xác nhận marker C.4.7 về đối chiếu bảng với kết quả. Giá trị của các bảng report đã kiểm tra khớp output lưu ở độ chính xác công bố. Bản HTML từ Iteration 35 có Temporal hash cũ; cần build lại sau khi người dùng lưu output mới. Không chạy notebook trong Iteration 36.

## Iteration 37 — rà và sửa C.4.7/C.4.8, 03/12/2026

QA quét lại các bảng p-value trong hai notebook và báo cáo. Hai bảng Text `text-lengths` và `c4-text-eda-structure` hiển thị p-value dương bằng ký pháp khoa học và giá trị underflow theo quy ước `<5e-324`. Không còn số 0 trong các cột p-value Text. QA phát hiện năm giá trị PP trong bảng Granger stationarity ở Temporal cell `d5acb821` còn hiển thị `0.000000e+00`; các p-value ADF/PP ở `cf1f4ad8` cũng cần được thể hiện theo giới hạn mà thư viện hỗ trợ. QA đọc mã MacKinnon trong các phiên bản khóa của `arch` và `statsmodels`: thư viện có thể trả `0.0` khi thống kê vượt miền xấp xỉ, nên `0.0` không hỗ trợ khẳng định định lượng `<5e-324`.

Main thêm formatter cho bản sao hiển thị của hai bảng Temporal. P-value dương dùng ký pháp khoa học; giá trị 0 do giới hạn xấp xỉ/độ phân giải số hiện là `Dưới miền xấp xỉ`. Dấu `<` hoặc `>` của KPSS nằm ngay trong ô p-value; cột biên riêng được bỏ khỏi bản hiển thị. Các DataFrame số và điều kiện chọn biến đổi vẫn giữ nguyên. QA xác nhận tĩnh code tính toán không đổi.

QA cũng rà các hình Temporal đã lưu và thấy ba lỗi trình bày: tick ngày chồng nhau ở `c1bad3e2`, legend che điểm ở `97a21168`, và nét E1/E2 dễ lẫn trong `1f24e9e5`. Main đổi mốc ngày sang năm, chuyển legend ngoài vùng vẽ và đặt kiểu nét riêng cho các mô hình ở cả hai panel. Legend của panel sai số được giữ lại. Không tạo hình giả lập; output và execution count của `cf1f4ad8`, `d5acb821`, `97a21168`, `c1bad3e2`, `1f24e9e5` đã xóa để chờ người dùng chạy.

Temporal hiện SHA-256 `936f6452731152699c77c6ada108cdde07650d136d2eb088ab3461fc7cc58d88`; Text hiện `d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e`. Main chạy kiểm tra JSON và AST tĩnh; QA duyệt độc lập phần sửa. Không chạy cell hoặc build. Checklist không đổi: Quality & Book `597/880`, C.4 `96/103`. Cần người dùng chạy cả hai notebook theo thứ tự từ kernel mới, lưu output, rồi QA kiểm tra output và build Book render-only.

## Iteration 38 — kiểm định lại C.4.7 và C.4.8, 03/12/2026

QA độc lập kiểm tra lại hai nhóm tiêu chí trên đúng source hiện tại. Hai bảng p-value Text vẫn có p-value dương ở dạng khoa học, bốn giá trị dưới ngưỡng mỗi bảng hiển thị `<5e-324`, và không có p-value thô bằng 0. Hai bảng Temporal đã có formatter đúng trong source, nhưng `cf1f4ad8` và `d5acb821` chưa có output hoặc execution count. Tiêu chí p-value toàn Book vì vậy còn chờ output Temporal.

Độ đọc và độ rộng của bảng vẫn chưa được nghiệm thu: ảnh chụp trang hiện tại chỉ cho thấy phần giới thiệu và mục lục, chưa có bảng để kiểm tra. Cả ba hình Temporal vừa sửa (`97a21168`, `c1bad3e2`, `1f24e9e5`) cũng chưa có output; bản build hiện tại chứa 12 ảnh Temporal và 14 ảnh Text. Chưa đủ bằng chứng để nghiệm thu độ đọc của bảng hoặc hình trong Book. QA không tìm thấy lỗi source mới trong các phần đã sửa. Checklist giữ nguyên ở 597/880 tổng marker và C.4 là 96/103; không đổi nội dung hoặc trạng thái marker.

Để đóng C.4.7–C.4.8, người dùng cần chạy và lưu hai notebook theo Execution Request `ER-C2-C6-01`. Sau đó QA sẽ kiểm tra output Temporal, tạo build sạch ở chế độ render-only và xem bảng/hình trên cả chiều rộng desktop lẫn hẹp. Không chạy cell hoặc build trong Iteration 38.


## Iteration 39 — kiểm tra output cell `cf1f4ad8`, 03/12/2026

Người dùng chạy và lưu cell `cf1f4ad8` ở execution order 63. MCP và file notebook cùng ghi nhận 8 output, không có lỗi; source fingerprint là `9de166451a94`. Bảng được tách thành p-value/kết luận, thống kê kiểm định, độ trễ/băng thông, và thống kê biến đổi. P-value dương hiện ở ký pháp khoa học; giá trị PP trả về 0 hiển thị `Dưới miền xấp xỉ`; KPSS có dấu `<` hoặc `>` ngay trong ô. Kết luận tính dừng và các bảng thống kê cũng hiển thị đầy đủ.

QA tick tiêu chí C.4.7 về cách hiển thị p-value. Quality & Book hiện có 599/880 mục đã tick, C.4 có 98/103. C.4.7 còn mở việc kiểm tra bảng trên trang web và độ rộng bảng. Bản Book chưa được build lại sau output này, nên chưa xác nhận được cách bảng mới hiển thị trong trang. ER-C2-C6-01 vẫn yêu cầu chạy cả hai notebook từ kernel mới trước lần render-only cuối.


## Iteration 40 — kiểm tra hai tiêu chí còn mở của C.4.7 trên desktop, 03/12/2026

QA clean-build Book ở chế độ render-only bằng `uv run --locked --only-group book jupyter book build --html --strict`. Lệnh kết thúc với exit code 0 và tạo đủ bốn trang; không có `--execute`. Build dùng output đã lưu của cell `cf1f4ad8`.

QA xem trang Temporal ở viewport desktop 1440 × 1100. Vùng nội dung rộng 645 px; bốn bảng của cell rộng lần lượt 589, 431, 422 và 645 px. `scrollWidth` của từng bảng bằng đúng chiều rộng bảng; `document.body.scrollWidth` bằng viewport 1428 px. Các cột, nhãn hàng, giá trị và hàng cuối đều đọc được; không bảng nào tràn hoặc bị cắt. Hai marker cuối của C.4.7 đã được tick. Ảnh kiểm tra: [bảng kiểm định](../../../agent_runs/qa/c4-iteration40/temporal-stationarity-tables-desktop.png) và [bảng thống kê biến đổi](../../../agent_runs/qa/c4-iteration40/temporal-transformation-summary-desktop.png).

Quality & Book hiện có 601/880 mục đã tick; C.4 có 100/103 và C.4.7 là 10/10. Kiểm tra này chỉ bao phủ desktop theo yêu cầu của người dùng. Lượt chạy đủ hai notebook từ kernel mới và lần render tích hợp cuối vẫn còn trong ER-C2-C6-01.


## Iteration 41 — kiểm tra hai mục C.4.9 và rà lại bảng toàn Book, 03/12/2026

Build render-only gần nhất vẫn đạt exit code 0, tạo bốn route và không chạy notebook. Ở desktop 1440 × 1100, các trang có 40 bảng Temporal và 74 bảng Text; notebook lưu lần lượt 34 và 70 bảng HTML, cùng 15 và 14 hình. Tất cả hình đều tải được. KaTeX có 76 nút trên trang Temporal và 39 trên Text, không trang nào có lỗi render công thức. Không có output lỗi trong hai notebook. QA tick tiêu chí C.4.9 xác nhận các bảng/hình quan trọng được hiển thị.

QA kiểm tra rộng hơn trên toàn trang và thấy một số bảng rộng hơn vùng nội dung: bảng Temporal rộng 1299 px trong vùng 645 px; bảng Text rộng 843 px trong vùng 645 px. Các output wrapper có thể cuộn ngang, nhưng cần rà kỹ khả năng đọc ở desktop trước khi đóng tiêu chí thuận tiện đọc kết quả. QA vì vậy mở lại hai marker C.4.7 về độ đọc và độ rộng; bằng chứng Iteration 40 chỉ bao phủ bốn bảng trong `cf1f4ad8`, không đủ để nghiệm thu toàn bộ Book. Marker C.4.9 về công thức và kết quả cũng còn mở.

Hiện Quality & Book là 600/880, C.4 là 99/103, C.4.7 là 8/10 và C.4.9 là 8/9. Chưa cần người dùng chạy notebook ngay để kiểm tra layout. Lượt chạy đủ hai notebook từ kernel mới vẫn cần cho C.6 sau khi các sửa đổi đã hoàn tất.


## Iteration 42 — hoàn tất rà C.4.7 và C.4.9 trên desktop, 03/12/2026

Theo xác nhận của người dùng, bảng rộng có thể dùng cuộn ngang. QA kiểm tra cả tám bảng vượt chiều rộng cột nội dung: ba bảng Temporal và năm bảng Text. Mỗi bảng có vùng cuộn ngang hoạt động; các ảnh chụp tại mép phải xác nhận các cột cuối vẫn truy cập được. `document.body.scrollWidth` bằng viewport 1428 px trên cả hai route, nên trang không tràn ngang. Ở viewport 1440 × 1100, bảng kiểm định trong `cf1f4ad8` cùng ba bảng còn lại đều hiển thị đầy đủ.

Trang Temporal có 40 bảng, 15 ảnh và 76 công thức KaTeX; Text có 74 bảng, 14 ảnh và 39 công thức. Tất cả ảnh tải được, không có lỗi KaTeX hay output lỗi. Các bảng rộng cuộn được; kết quả và công thức đọc được trên desktop. QA tick hai marker còn lại của C.4.7 và marker đọc kết quả của C.4.9. Không kiểm tra mobile theo yêu cầu của người dùng.

Quality & Book hiện có 603/880 mục đã tick; C.4 có 102/103. C.4.7 là 10/10, C.4.8 là 13/13 và C.4.9 là 9/9. Lượt chạy sạch cả hai notebook từ kernel mới và render tích hợp cuối vẫn chờ theo ER-C2-C6-01.

Ảnh kiểm tra cuộn ngang: [Temporal](../../../agent_runs/qa/c4-iteration42/temporal-wide-table-scroll.png), [Text](../../../agent_runs/qa/c4-iteration42/text-preprocessing-wide-table-scroll.png).
