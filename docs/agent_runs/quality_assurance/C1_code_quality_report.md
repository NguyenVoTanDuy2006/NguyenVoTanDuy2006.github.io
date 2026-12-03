# Code Quality Assurance

**Trạng thái gate:** PASS. Các kết quả kiểm định trước đây được giữ trong [biên bản checklist](../../../agent_runs/qa/checklist-acceptance-current.md), [biên bản kỹ thuật](../../../agent_runs/qa/partc-c1-c2-evidence-review-20261202.md) và [biên bản tổ chức mã](../../../agent_runs/qa/c1.1-c1.2-code-quality-review-20261202.md).

## Phạm vi và tiêu chí

Đối chiếu [đề bài](../../preprocessing.md), [hướng dẫn triển khai](../../instution.md) và toàn bộ nhóm **Code Quality Assurance** của [Quality & Book](../../Quality%26Book.md) cho hai notebook Temporal và Text. Checklist ghi kết luận từng ô. Gate yêu cầu mã sạch, có tài liệu, kiểm tra được công thức và kết quả, kiểm soát khả năng rò rỉ, và trình bày đầy đủ nguyên lý, thí nghiệm, kết quả và quyết định. Người dùng trực tiếp thực thi notebook.

## Lịch sử kiểm định và xử lý

| Vòng | Phát hiện, phản hồi và kết quả |
|---|---|
| Kiểm định ban đầu | QA rà cấu trúc, mã, kỹ thuật và chất lượng nội dung. Phát hiện cấu hình phân tán, tham số thiếu lý do, import và biến dư, định dạng, chú thích, câu hỏi nghiên cứu và công thức. MAIN đối chiếu các nhãn PASS rồi tick các mục có đủ bằng chứng. |
| Sửa hai notebook | A/B tập trung cấu hình, dọn mã, bổ sung kiểm tra hữu hạn và trường hợp biên, cải thiện tài liệu. QA kiểm tra hai bản sửa bằng Ruff, nbformat, AST và đối chiếu thông số, source và lịch sử output. Không suy ra đã chạy từ bằng chứng tĩnh. |
| Kiểm tra output người dùng | Người dùng chạy đủ 26 ô Temporal từ execution count 27–52 và 26 ô Text từ 1–26. MCP xác nhận ô sau chỉ bắt đầu sau khi ô trước kết thúc. Không có output lỗi. Kiểm tra hữu hạn đã chạy trên dữ liệu thật. Temporal dùng kernel đã có, nên lượt này không chứng minh nghiệm thu kernel mới ở gate cuối. |
| Rà Markdown và bổ sung F1 | QA đọc đủ 103 ô Markdown, chỉ ra đoạn lặp và hai điểm diễn đạt. Text bổ sung bảng F1 E2 − E0 từ điểm chưa làm tròn. Người dùng chạy bản có 27 ô Text, lưu đủ output, không có lỗi. Bảng khớp Markdown và ma trận nhầm lẫn. Q&B có 95/96 ô trong phạm vi gate được tick. |
| Sửa trình bày hiện tại | A/B sửa trên bản sao riêng. MAIN sẽ so sánh toàn bộ ô code và output, sau đó gửi đúng hash ứng viên cho QA độc lập. |

## Finding đang theo dõi

| ID | Owner, vị trí và mức độ | Bằng chứng, cách xử lý và điều kiện đóng | Trạng thái, nhu cầu thực thi |
|---|---|---|---|
| C1-ED-A | A · Temporal, **Chuỗi lũy kế và chuỗi thay đổi theo ngày**, **Sắp xếp dữ liệu theo ngày báo cáo** · MINOR | Hai ô Markdown diễn đạt lại thuật ngữ đã định nghĩa hoặc chỉ lặp tên thao tác. Giữ vai trò phân tích và lý do cần thứ tự thời gian. QA đọc nội dung trước/sau, xác nhận không mất giải thích. | CLOSED — QA PASS. Chỉ sửa Markdown. |
| C1-ANOM-A | A · Temporal, **Kết quả và quyết định** của phát hiện dị thường · MINOR | Gần nhau có 17,48% và 303 ngày trên tập ngày chung. Bảng/stream lưu 285/1.630 STL–MAD và 303/1.624 hợp ba phương pháp. Gắn rõ từng tỷ lệ với phương pháp và mẫu số; QA đối chiếu lại số đếm. | CLOSED — QA PASS. Chỉ sửa Markdown. |
| C1-ED-B | B · Text, **Sentence Transformer và biểu diễn ngữ nghĩa**, **D8 và D9 — Phạm vi kết luận** · MINOR | Lặp điểm silhouette, tỷ lệ cắt, diễn giải E0/E2 và vai trò tập nội bộ/valid. Rút ý lặp, giữ kết quả, nhận xét hình học, phạm vi suy luận, khả năng tái lập và Decision Log. QA so sánh cùng các bảng lưu. | CLOSED — QA PASS. Chỉ sửa Markdown. |
| C1-NORM-B | B · Text, **Chuẩn hóa và chính sách bảo toàn thuật ngữ** · MINOR | Mốc đo Lowercase trên văn bản gốc dễ bị đọc như thứ tự danh nghĩa của parser. Code chạy `parse_body`, giải mã entity trên Body nhận diện được rồi lowercase các đoạn để tạo N1. Markdown cần phân biệt mốc đo với pipeline, giữ nguyên quy tắc cho Body thô. | CLOSED — QA PASS. Chỉ sửa Markdown. |

## Bằng chứng người dùng và điều kiện nghiệm thu

- Temporal trước sửa Markdown SHA-256 `829284b1c0d3e8620c87aa445fee13ccee398fb8ad45da6d1c0d399d4004472b`, đủ 26 ô có output.
- Text trước sửa Markdown SHA-256 `bde9f761728d7fc8bada7b4ca4811e93ac73be3281aae70232c0383c15601a5a`, đủ 27 ô có output. Bảng F1 theo nhãn lưu −0,0041 / +0,0018 / −0,0199. Đánh giá held-out, bảng F1 và OOV có thứ tự được xác nhận trực tiếp qua MCP.
- OOV tính sau khi khóa cấu hình. Lịch sử đã xem validation được công khai. Saved results và kiểm tra hữu hạn trên hai notebook được ghi trong [QA output](../../../agent_runs/qa/checklist-acceptance-current.md#qa-output-do-người-dùng-chạy-và-rà-markdown).
- Với chỉnh sửa chỉ ở Markdown, tái dùng output nếu toàn bộ mã, order, metadata, execution count và payload của ô code được chứng minh giữ nguyên. Không cần yêu cầu chạy lại ngay. Nghiệm thu bản tích hợp từ kernel mới và build execute vẫn là yêu cầu riêng ở gate cuối.

## Tái kiểm định độc lập và nghiệm thu

QA đối chiếu từng ô được sửa và xác nhận PASS trên đúng hai file tích hợp:

- Temporal SHA-256 `0e081f3122ab2871530a71866c6ea2e791f46ea371657948f963fe2bedbafbe7`. Thay ba ô `temporal-eda-purpose-body`, `temporal-filter-title-body`, `e64c89fa`. Giữ vai trò phân tích, làm rõ ý nghĩa thứ tự ngày và phân biệt STL–MAD 285/1.630 (17,48%) với hợp phương pháp 303/1.624 (18,66%). Bảng và stream lưu xác nhận mẫu số.
- Text SHA-256 `1af7fef38b3b9b183cfb467b3717622bbb0679c8bd91e9d12f400a3bcc1b9c57`. Thay ba ô `07673bd5`, `91f6bdfe`, `89c12c9b`. Nhánh N1 giải mã HTML/entity trước khi lowercase phần đã phân tích, còn mốc đo lowercase gốc được tách rõ. Không lặp silhouette và tỷ lệ cắt, giữ cosine/t-SNE, nghiệm thức N0, chi phí, giới hạn và bảng F1. Chênh lệch −0,0041, +0,0018, −0,0199 khớp output.

A/B chứng minh các thay đổi chỉ nằm trong sáu mảng source Markdown. MAIN và QA tái kiểm tra SHA, nhãn ô và thứ tự, metadata, source, execution count và output của tất cả 26/27 ô code. Tất cả giữ nguyên, đủ output và không có lỗi. `nbformat`, Python AST, Ruff format và Ruff F đạt. Không có hồi quy kết quả hoặc giao thức. QA chấp nhận tái sử dụng output đã lưu, vì mã thực nghiệm hoàn toàn tương đương. Không phát sinh Execution Request riêng cho lượt sửa này.

**Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code — PASS.** MAIN chỉ tick đúng ô này sau khi QA xác nhận. Toàn bộ Code Quality Assurance đạt **96/96**. Không còn finding mở trong gate. Việc chạy cả hai notebook từ kernel mới và build execute của bản tích hợp cuối vẫn là điều kiện tại **Integration Testing & Quality Validation**, do người dùng thực hiện. Kế tiếp là **Reproducibility**.
