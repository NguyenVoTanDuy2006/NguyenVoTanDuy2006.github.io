# Local checklist acceptance QA — 2026-12-02

Independent, bounded QA pass; report only. No checklist, notebook, source, README, or build files were edited. No notebook cells were run. GitHub/Moodle, push/deploy, and release checks were excluded per task scope.

## Candidate fingerprints

- HEAD: `1b2305060734ac10bf1bb967f51bf4a99d80448d`; working tree has local edits/untracked submission files, so this is not the candidate content hash.
- SHA-256: README `b51a0cd1972aad6b64599319205cd1b2a1b6756f5467161329ae89a860fdf0b1`; `docs/instution.md` `295e9822ea02c28ebb9337dbc61e00a9f0ddd34634b22df640fc347dcb537848`; `docs/preprocessing.md` `d472c80256883f62e62a342cbd4e662de41ed70f5886a59dc778886d519b1e48`.
- Checklists: Master `fc2acf29af12d9eb641689806414e5cd348a3cb2aec7489ba04a4d2182c9d31f`; Temporal `de46ffd740312558ee677ae802d604836d9bd44a1960a88c476f2b12745e283f`; Text `d377a980550d46c7d58226cfc48c9d663061bb4add401da1bc9ae8038e4b0e65`; Quality&Book `c6eb53e0e0ae3ed4ce4f1f14b7d1cace7df19cc10cf9ab1e90df95d4281556bd`; finalization `83005d358e13a71e175760c5c18538ed6e9d48255c5e5217a9e21247e87dbbe5`.
- Current notebooks: Temporal `4146dca2194a3ed337a0694acd43fedc5550dad4dcc9c2010883892271ec8793`; Text `e5edf52d87e0d2755f58a8b8d8d0b30c554e65bab50b45588408155cf8ba5844`. `book/report.md`: `009cc0449bfc3f8f4644792b2a2fc0e403625bf201a1fcf1beb8f71964f1ba61`.

## Exact acceptance outcome

**Newly validated unchecked rows recommended for ticking: none.** Evidence in this bounded pass either identifies an unmet criterion or does not establish the exact criterion. Existing checked rows are not proposed as new ticks.

- A/B: observed counts are Master 21/32, Temporal 280/284, Text 579/580. All four open Temporal markers and the one open Text marker concern external release/Pages steps, explicitly out of scope here. Text row 468 (OOV acceptance) is already checked; this pass did not re-open or change it. The current Text notebook has 26/26 code cells with outputs and no error outputs, but that does not establish a complete uninterrupted run: prior run history records an abort at cell 50. Do not infer full-run acceptance from output presence alone.
- C.1.1 row 55: **NOT PASS**. `ruff format --check` passes for the three Python helpers, but the same check on `book/time_series/temporal.ipynb` and `book/text/text_preprocessing.ipynb` exits 1 and reports both notebooks would be reformatted. See [the focused row-55 audit](c1.1-row55-format-audit-20261202.md). C.1.1 rows 48–51 and C.1.2 rows 60/67 were not re-audited in this timebox.
- C.3.2 row 396: **NOT VERIFIED**. README identity information cannot be independently confirmed against an authoritative identity record in this local audit.
- C.3.6 row 444: **NOT VERIFIED**. The requirement to establish that all documented commands execute was not fully checked against the current environment. Existing row 443 (credential guide) has prior focused QA support; no marker update is proposed.
- C.3.7 is already checked (rows 449–455); prior focused audit supports the documented execute-build instructions at row 450. No new marker update.
- C.3.8 row 461: **NOT VERIFIED**; all links were not checked against current targets. Row 463 GitHub rendering is intentionally excluded. Row 458 is already checked and has prior scope-review support; no marker update.
- C.6 / M2 and aggregate Part C acceptance remain open. Current saved Text outputs and the already checked OOV result do not establish the exact current candidate's complete run, metrics/reproducibility acceptance, or a clean end-to-end executed Book build. Previously inspected G5 render-only/report artifacts were for earlier fingerprints; I did not certify a current exact-fingerprint execute build in this bounded pass. Keep execution/build acceptance gates open pending exact-current evidence.
- Quality&Book count observed: 347/880 checked; finalization: 26/584. These counts are status only, not acceptance evidence.

## Remaining local audit scope

Not reviewed sufficiently for new ticks: C.1.1 rows 48–51; C.1.2 rows 60/67; C.2.3–C.2.7; C.3.1; local parts of C.3.6/C.3.8 beyond the specific findings above; local C.3.9 checks; C.4/C.5 Book/report review; and the detailed C.6.4/C.6.5 criteria. Master C.3/C.6/aggregate acceptance, M2, and D/finalization were not accepted. External GitHub/Moodle/publish rows were deliberately not reviewed.

## Checks performed and limits

- `sha256sum` on the current README, requirements, checklists, notebooks, and report — fingerprints recorded above.
- `git rev-parse HEAD`, `git status --short` — HEAD and dirty/untracked candidate state recorded above.
- `ruff format --check scripts/restore_data.py src/individualproject/text/preprocessing.py src/individualproject/text/semantic.py` — pass; three files already formatted.
- `ruff check --select F src scripts` — pass.
- `ruff format --check book/time_series/temporal.ipynb book/text/text_preprocessing.ipynb` — fail; both notebooks require formatting.
- Python helper imports and in-memory compilation passed. `compileall` could not complete because `/tmp` reported no space (`OSError: [Errno 28]`); the workspace drive had free space. No retry or notebook execution was attempted.
- Notebook JSON was inspected read-only for code-cell/output/error counts. Output presence is not treated as proof of contiguous execution. Temporal equivalence to the previously pushed snapshot was supplied by Main's comparison and was not independently recomputed here.

## Phụ lục kiểm định Code Quality Assurance

Phụ lục này mở rộng lượt rà local ở trên và cập nhật trạng thái riêng cho toàn bộ Code Quality Assurance. Subagent TEXT QA đối chiếu mã và Markdown hiện tại. MAIN kiểm tra thêm output đã lưu, định dạng, cảnh báo và các trường hợp còn nghi ngờ. Hai notebook giữ nguyên nội dung, không chạy lại ô nào. Phụ lục này là biên bản QA, phần báo cáo tổng hợp của đồ án chưa được cập nhật.

### Bản được kiểm định

- `book/time_series/temporal.ipynb` SHA-256 `4146dca2194a3ed337a0694acd43fedc5550dad4dcc9c2010883892271ec8793`.
- `book/text/text_preprocessing.ipynb` SHA-256 `e5edf52d87e0d2755f58a8b8d8d0b30c554e65bab50b45588408155cf8ba5844`.
- Checklist SHA-256 trước khi tick `c6eb53e0e0ae3ed4ce4f1f14b7d1cace7df19cc10cf9ab1e90df95d4281556bd` và sau khi tick `ec13b9ea176abb77361b86313af5d2ff7e919e1b19750c3247be5024aae25c77`.
- Cả hai notebook hợp lệ theo nbformat, có output trên 26/26 ô code, không có output loại error. Text có một khoảng trống execution count của lần gián đoạn trước khi tiếp tục. Bằng chứng này chỉ dùng cho Quality Assurance.

### Kết quả nghiệm thu

| Nhóm | Đã tick trước | Tick thêm | Còn mở |
|---|---:|---:|---:|
| Code Organization | 12 | 0 | 5 |
| Code Documentation | 8 | 0 | 2 |
| Technical Correctness | 26 | 2 | 3 |
| Notebook Content Quality | 0 | 26 | 6 |
| Code Quality Final Review | 6 | 0 | 0 |
| **Toàn bộ Code Quality Assurance** | **52** | **28** | **16** |

Các ô đã tick trước được đối chiếu với [biên bản kỹ thuật](partc-c1-c2-evidence-review-20261202.md) và [biên bản tổ chức mã](c1.1-c1.2-code-quality-review-20261202.md). Các nhóm sắp xếp chuỗi, kiểm thử tương lai, xây đặc trưng, xử lý văn bản, vector hóa và review cuối có bằng chứng trước đó phù hợp với mã liên quan hiện tại. Mã OOV đã thay đổi và được rà lại độc lập theo split nội bộ mới. Không phát hiện lý do bỏ các dấu tick đã có. Các mục chưa đạt dưới đây cần sửa mã hoặc Markdown. Các mục chưa đủ bằng chứng cần một lượt kiểm tra rộng hơn.

### Code Organization

| Mục trong checklist | Kết luận | Bằng chứng trên bản hiện tại |
|---|---|---|
| Tập trung các tham số cấu hình quan trọng tại vị trí dễ kiểm tra. | Chưa đạt | Các cấu hình Random Forest, STL, Word2Vec và K-Means vẫn phân tán giữa các ô. |
| Loại bỏ magic numbers không có giải thích. | Chưa đạt | Random Forest dùng 300 cây và lá tối thiểu 5. Word2Vec dùng 100 chiều, cửa sổ 5 và 5 epoch. Giá trị đã có trong mã nhưng thiếu lý do chọn. |
| Loại bỏ import không sử dụng. | Chưa đạt | Ruff F811 xác nhận Text import lại parse_body và raw_text. Có binding import bị ghi đè trước khi dùng. |
| Loại bỏ biến và hàm không sử dụng. | Chưa đạt | Temporal tạo selected_interpolation và detrended nhưng không đọc lại. Text giữ binding thread_limiter không đọc lại, dù lời gọi thiết lập giới hạn luồng có tác dụng. |
| Kiểm tra định dạng và tính nhất quán của mã nguồn. | Chưa đạt | Ruff format --check yêu cầu format cả hai notebook. Thử trong bộ nhớ cho thấy 23 ô code Temporal và 26 ô Text cần thay đổi trình bày, với cây cú pháp, output và execution count giữ nguyên. |

### Code Documentation

| Mục trong checklist | Kết luận | Bằng chứng trên bản hiện tại |
|---|---|---|
| Bổ sung chú thích cho các đoạn code có logic phức tạp. | Chưa đạt | Thiếu chú thích nội tuyến ở các khối phức tạp, ví dụ temporal-correction-validation, d5acb821 và d692f770. |
| Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code. | Chưa đạt | Text da818a29 có phần diễn giải D1–D9 và bảng ngay sau đó lặp các quyết định, bằng chứng và hạn chế. |

### Technical Correctness

| Mục trong checklist | Kết luận | Bằng chứng trên bản hiện tại |
|---|---|---|
| Kiểm tra nguy cơ Data Leakage. | Đạt | Text 0a10f5b4 dùng 36.000/9.000 từ train nội bộ. 5c67f9bf khóa cấu hình trước khi đọc nhãn valid để đánh giá. text-heldout-oov đo OOV valid sau khi khóa. Giới hạn của tập valid đã từng được xem và nguy cơ trùng gần được ghi trong Markdown. |
| Kiểm tra công thức toán học tương ứng với cách cài đặt. | Chưa đủ bằng chứng | Đã so MAE/RMSE, sai phân, phân rã, MAD, TF-IDF, OOV và silhouette với mã. Chưa có đối chiếu toàn bộ công thức và thống kê xuất hiện trong hai notebook. |
| Kiểm tra NaN và Infinite Values tại các đầu ra quan trọng. | Chưa đủ bằng chứng | Đã rà 32 bảng HTML Temporal và 69 bảng HTML Text. Các giá trị thiếu quan sát được là dữ liệu gốc, xác suất xác nhận khi mẫu số bằng 0, và thời gian MiniLM khi dùng cache. Ma trận dự báo có assert hữu hạn và module nhúng kiểm tra np.isfinite. Chưa kiểm được toàn bộ đầu ra quan trọng không được lưu nguyên mảng, ví dụ các ma trận biểu diễn truyền thống. |
| Kiểm tra những trường hợp đặc biệt có thể gây lỗi. | Chưa đủ bằng chứng | Mã có kiểm tra ngày trùng, chuỗi không hữu hạn, MAD bằng 0, nhóm hiếm và shape embedding. Chưa kiểm định có hệ thống các trường hợp biên của các nhóm hàm. |
| Kiểm tra các cảnh báo thống kê và cảnh báo từ thư viện. | Đạt | Đã rà stderr bên cạnh kiểm định thống kê. Temporal xử lý InterpolationWarning của KPSS và hiển thị cột KPSS biên. Text chỉ có cảnh báo IProgress và xác thực HF Hub ở MiniLM trong lượt đã lưu. Ô vẫn hoàn tất, có bảng embedding và cache. Bản kiểm định không suy ra khả năng chạy offline từ các cache hit. |

### Notebook Content Quality

| Mục trong checklist | Kết luận | Bằng chứng trên bản hiện tại |
|---|---|---|
| Xác định mục đích thực hiện kỹ thuật. | Đạt | Temporal 2d95c714 và 4aac43b8 nêu mục đích khôi phục điểm bị che và dự báo ngày tiếp theo. Text text-section-0-1 cùng các nhóm Chuẩn hóa, Stop words, Hình thái và Biểu diễn nêu mục đích khảo sát. |
| Xác định vấn đề dữ liệu cần giải quyết. | Đạt | Temporal mô tả giá trị thiếu, thay đổi chế độ báo cáo, tính dừng, dị thường và lịch sử sẵn có. Text mô tả thuật ngữ kỹ thuật dễ mất, token ngoài từ vựng, biến thể từ và cắt ngắn đầu vào. |
| Xác định câu hỏi nghiên cứu hoặc câu hỏi cần trả lời. | Chưa đạt | Text có câu hỏi nghiên cứu rõ ở text-section-0-1. Temporal trình bày mục tiêu và tiêu chí theo phần nhưng chưa ghi rõ câu hỏi nghiên cứu hoặc câu hỏi cần trả lời tương ứng. |
| Giải thích nguyên lý của kỹ thuật. | Đạt | Temporal giải thích giả thuyết đối lập của các kiểm định tính dừng, phân rã cộng/nhân và STL, phát hiện dị thường và VAR. Text giải thích đơn vị token, BPE, stop words/MI, ánh xạ hình thái, TF-IDF, Word2Vec và MiniLM. |
| Trình bày công thức toán học nếu có. | Chưa đạt | Các công thức chính đã có ở nhiều phần. Text mô tả đồ thị log–log và độ dốc trong text-zipf-title-description nhưng chưa trình bày quan hệ Zipf bằng công thức trong Markdown. |
| Giải thích ý nghĩa các ký hiệu. | Chưa đạt | Nhiều ký hiệu được giải thích. Trong công thức IDF ở Text 60ea5d79, n và df_t vẫn chưa được định nghĩa trực tiếp. |
| Trình bày điều kiện áp dụng. | Đạt | Temporal nêu điều kiện dương của log và Box–Cox, điều kiện phân rã nhân, điều kiện dừng và kiểm tra phần dư của VAR. Text nêu điều kiện giữ token kỹ thuật, corpus chung khi so tokenizer và giới hạn 256 word pieces của MiniLM. |
| Trình bày các giả định quan trọng. | Đạt | Temporal công khai MCAR giả lập, lịch sẵn có của dự báo, hiệu chỉnh hồi cứu và giới hạn Granger. Text công khai giả định POS danh từ, đơn vị mẫu số khác nhau giữa tokenizer và nguồn pretrained có thể trùng dữ liệu. |
| Xác định dữ liệu đầu vào. | Đạt | Temporal ghi cột, phạm vi thời gian, chuỗi mục tiêu và snapshot. Text ghi nguồn, Title + Body, ba nhãn và các tập train/valid. |
| Xác định các phương án thực nghiệm. | Đạt | Temporal liệt kê năm cách nội suy, các phép biến đổi, ba cách phân rã và cấu hình dự báo. Text liệt kê N0/N1, bốn tokenizer, S0/S1, các biến thể hình thái và E0/E1/E2. |
| Xác định phương án đối chứng nếu phù hợp. | Đạt | Temporal dùng forward fill trong so sánh nội suy và E0 giá trị gần nhất trong dự báo. Text có N0, S0, M0 và TF-IDF E0 làm đối chứng. |
| Xác định các yếu tố cần giữ cố định. | Đạt | Temporal dùng cùng mặt nạ/ngày so sánh và chung tập test theo thời gian. Text dùng cùng split, fold và mẫu đánh giá chung trong từng nhóm kiểm soát. |
| Xác định chỉ số đánh giá. | Đạt | Temporal nêu MAE, RMSE, kiểm định tính dừng và Granger. Text nêu OOV, chiều dài, F1, MI, collision, cosine và silhouette. |
| Xác định tiêu chí ra quyết định. | Đạt | Temporal nêu xếp hạng MAE/RMSE, đồng thuận kiểm định và chọn lag theo BIC. Text nêu ngưỡng Macro F1, giảm vocabulary và tie-break trong D3–D9. |
| Có code Python triển khai đầy đủ, kể cả mã được import từ module phụ trợ. | Đạt | Hai notebook có mã triển khai các kỹ thuật bắt buộc, gồm mã nhập từ preprocessing.py, semantic.py và script khôi phục dữ liệu khi cần. Tất cả ô code có output đã lưu. |
| Code tương ứng với lý thuyết đã trình bày. | Chưa đủ bằng chứng | Các đối chiếu tiêu biểu khớp. Chưa hoàn thành đối chiếu lý thuyết với triển khai cho mọi kỹ thuật và trường hợp biên. |
| Các tham số thực nghiệm được xác định rõ ràng. | Đạt | Seed, split, số fold, cấu hình BPE/MiniLM, ngưỡng, cửa sổ và tham số mô hình có giá trị xác định trong code hoặc cấu hình. Mức độ tập trung và lý do chọn các giá trị được đánh giá ở Code Organization. |
| Đầu ra của code có thể kiểm tra lại. | Đạt | Cả hai bản qua nbformat.validate và AST parse. Mỗi bản có 26/26 ô code với output đã lưu và 0 output lỗi. Đây là bằng chứng có thể kiểm tra output hiện tại. |
| Mọi kết quả số, gồm score và p-value, đều được lưu trong biến Python và được in hoặc hiển thị. | Chưa đủ bằng chứng | Score và p-value chính có trong các biến và bảng ví dụ imputation_metrics, granger_metrics, morph_cv và heldout_scores. Chưa xác nhận điều kiện “mọi kết quả số” trên toàn bộ hai notebook. |
| Có bảng so sánh khi thực nghiệm nhiều phương pháp. | Đạt | Có bảng so sánh nội suy, phân rã, dự báo, bốn tokenizer, hình thái, biểu diễn và pipeline. |
| Có biểu đồ phù hợp với mục tiêu phân tích. | Đạt | Có biểu đồ thời gian, ACF/PACF, đồ thị phần dư, Zipf, phân bố độ dài và t-SNE. Đếm MIME hình ảnh đã lưu: 15 ở Temporal và 14 ở Text. |
| Có thể truy xuất các kết quả cần dùng cho báo cáo. | Đạt | Các bảng imputation_metrics, forecast_metrics, granger_metrics, tokenization_internal, tokenization_valid, pipeline_internal và heldout_scores có thể truy xuất từ các output đã lưu. |
| Có nhận xét bằng Markdown sau mỗi nhóm thực nghiệm. | Chưa đạt | Các nhóm phân tích chính đều có diễn giải, nhưng nhóm hậu kiểm OOV mới ở Text có Markdown thiết kế trước bảng. Sau bảng, phần kế tiếp chuyển sang nhận xét D8/D9 và tái lập, chưa nhận xét riêng tỷ lệ OOV trên valid.csv. |
| Giải thích ý nghĩa của kết quả. | Đạt | Temporal giải thích sai phân âm, ACF sau sai phân, phần dư và MAE/RMSE. Text giải thích Zipf, MI, collision, silhouette và Macro F1. |
| So sánh các phương pháp dựa trên bằng chứng. | Đạt | Chọn nội suy tuyến tính bằng sai số, giữ E0 Temporal theo hiệu năng, và dùng các bảng so sánh nội bộ để chọn S0, M0 và E1 Text. |
| Thảo luận những kết quả trái với kỳ vọng. | Đạt | Temporal giải thích E2 Random Forest thua đối chứng E0 và kết quả Granger bị giới hạn bởi phần dư. Text phân tích trường hợp MiniLM có silhouette tốt hơn nhưng Macro F1 nội bộ thấp hơn TF-IDF. |
| Trình bày các hạn chế liên quan. | Đạt | Temporal nêu ảnh hưởng hiệu chỉnh hồi cứu, lựa chọn mục tiêu và tự tương quan phần dư. Text nêu hạn chế parser, khác biệt đơn vị OOV, truncation và tập valid đã từng được xem. |
| Xác định quyết định cần đưa ra. | Đạt | Temporal nêu lựa chọn mục tiêu, nội suy, biến đổi, dị thường, đặc trưng và cách dùng kết quả Granger. Text ghi D1–D9 và các cấu hình tương ứng. |
| Đối chiếu kết quả với tiêu chí lựa chọn. | Đạt | Temporal đối chiếu sai số, tiêu chí dừng, phần dư và p-value với ngưỡng. Text đối chiếu ngưỡng F1/chi phí và các tiêu chí từ vựng trên đánh giá nội bộ. |
| Giải thích phương án được chọn. | Đạt | Các đoạn sau bảng kết quả ghi lý do chọn nội suy, biến đổi, đối chứng dự báo và Text pipeline. |
| Giải thích lý do không chọn các phương án còn lại khi cần. | Đạt | Temporal giải thích sai số của các nội suy khác và hạn chế xác nhận Granger. Text giải thích bỏ tokenizer không phù hợp, loại S1, biến đổi hình thái và pipeline kém hơn. |
| Ghi nhận quyết định để sử dụng cho các bước tiếp theo. | Đạt | Temporal dùng phân rã và biến đổi đã chọn trong mục hạ nguồn phù hợp với thiết kế. Text giữ các lựa chọn trong D1–D9 và xuất pipeline_config trước đánh giá valid. |

### Code Quality Final Review

Các ô trong nhóm này đã có bằng chứng và giữ dấu tick. Điều này ghi nhận review toàn bộ notebook/module, dọn mã dư ảnh hưởng kết quả, không còn TODO ảnh hưởng kết quả và đối chiếu code–nhận xét theo bằng chứng hiện có.

MAIN giữ mở ba tiêu chí toàn nhóm mà subagent đề xuất PASS qua mẫu minh họa. Các thiếu sót cụ thể là công thức Zipf, diễn giải ký hiệu TF-IDF và Markdown nhận xét sau bảng OOV trên valid.csv. Đây là khoảng trống trình bày trong notebook. Kết quả OOV đã lưu và check OOV kỹ thuật riêng vẫn đạt.

Chưa nghiệm thu toàn bộ Code Quality Assurance vì còn các ô mở. Lượt này không đánh giá tài liệu phát hành, GitHub hoặc Moodle.

## Kiểm định sau khi sửa Code Quality Assurance cho hai notebook

QA chuyển các việc cần sửa cho hai worker Temporal và Text. Hai worker sửa bản sao riêng, sau đó QA độc lập kiểm tra đúng hai bản được tích hợp. MAIN xác nhận notebook hợp lệ theo nbformat, tất cả ô code phân tích cú pháp được, Ruff format và Ruff F đều đạt. Không phát hiện thay đổi logic lựa chọn thực nghiệm. Không chạy ô notebook nào trong lượt này. Người dùng sẽ tự chạy cả hai notebook.

- Temporal SHA-256 `e6cf78545bb9f784a05a1ae4ff57cc2be0ffd08e5d57ca1b56256a13a107868b`.
- Text SHA-256 `b9521c3fca25c88cd02034b1c367e971fadf3270e33689520642a2514fc23382`.
- Giữ toàn bộ ID/thứ tự ô gốc, execution count, metadata và payload output. Text thêm một ô Markdown ngay sau bảng OOV trên valid.csv. Các output vẫn thuộc lượt chạy trước khi sửa, vì vậy bằng chứng cho lần chạy đầy đủ vẫn đang chờ.
- Đã xác nhận thứ tự D4, pipeline_config và hậu kiểm OOV giữ nguyên. Hai notebook đều có 26 ô code.

| Mục trong checklist | Kết luận | Bằng chứng hoặc việc còn lại |
|---|---|---|
| Tập trung các tham số cấu hình quan trọng tại vị trí dễ kiểm tra. | Đạt, đã tick | Gom cấu hình thử nghiệm tại ô thiết lập trong mỗi notebook. Temporal đối chiếu 28 giá trị với bản gốc. Text giữ các thông số, split và seed. |
| Loại bỏ magic numbers không có giải thích. | Đạt, đã tick | Chú thích lý do chọn cấu hình Random Forest, Word2Vec, các cửa sổ và ngưỡng chính. |
| Loại bỏ import không sử dụng. | Đạt, đã tick | Bỏ các import parse_body/raw_text bị khai báo lại. Ruff F và rà thứ tự import đều đạt. |
| Loại bỏ biến và hàm không sử dụng. | Đạt, đã tick | Bỏ các binding đã chỉ ra. Không có khai báo hàm hoặc binding cấp notebook không được đọc trong lần rà AST của MAIN. |
| Kiểm tra định dạng và tính nhất quán của mã nguồn. | Đạt, đã tick | Ruff format --check đạt cho cả hai notebook và ba module/helper đã rà. ID, cấu trúc và output giữ nguyên. |
| Bổ sung chú thích cho các đoạn code có logic phức tạp. | Đạt, đã tick | Thêm chú thích cho các khối phức tạp, gồm hiệu chỉnh, đối chiếu công thức kiểm định, Granger, tạo corpus và đối chứng vector hóa. |
| Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code. | Giữ mở | Đã bỏ bảng lặp trong Decision Log D1–D9, còn cần một lượt rà biên tập cả hai notebook để xác nhận các phần trùng khác. |
| Kiểm tra công thức toán học tương ứng với cách cài đặt. | Đạt, đã tick | Đối chiếu giải thích công thức với code cho nội suy, phân rã, Granger, Zipf, độ thưa, MI, OOV, TF-IDF và chỉ số chính. Bổ sung bảng đối chiếu công thức với đầu ra trong Temporal. |
| Kiểm tra NaN và Infinite Values tại các đầu ra quan trọng. | Giữ mở | Đã triển khai kiểm tra số hữu hạn và kiểm thử cô lập, còn cần chạy đúng bản đã tích hợp để các kiểm tra chạm vào đầu ra thực. |
| Kiểm tra những trường hợp đặc biệt có thể gây lỗi. | Đạt, đã tick | Kiểm tra cô lập theo dữ liệu giả lập cho trường hợp rỗng, sai shape, NaN/Inf, thời điểm chưa có target và biên giới hạn bậc VAR. Giữ giả định và trường hợp thiếu có chủ đích. |
| Xác định câu hỏi nghiên cứu hoặc câu hỏi cần trả lời. | Đạt, đã tick | Temporal bổ sung câu hỏi nghiên cứu trực tiếp về phục hồi điểm thiếu, tính dừng, dị thường, dự báo và Granger. |
| Trình bày công thức toán học nếu có. | Đạt, đã tick | Text bổ sung quan hệ Zipf f(r) = C r^(-s) và cách ước lượng độ dốc trên log–log. Temporal bổ sung công thức và bảng đối chiếu tương ứng. |
| Giải thích ý nghĩa các ký hiệu. | Đạt, đã tick | Text giải nghĩa n, df_t và c_dt trong TF-IDF. Temporal làm rõ ký hiệu trong nội suy, phân rã, dị thường và đặc trưng lịch. |
| Code tương ứng với lý thuyết đã trình bày. | Đạt, đã tick | QA đối chiếu lời giải thích với cách triển khai và giữ nguyên tham số của các kỹ thuật đã chọn, gồm quy trình OOV và căn chỉnh dự báo. |
| Mọi kết quả số, gồm score và p-value, đều được lưu trong biến Python và được in hoặc hiển thị. | Giữ mở | Đã đặt tên và hiển thị thêm các bảng/kết quả cần đối chiếu, còn cần rà toàn bộ output của lượt chạy mới, gồm score và p-value. |
| Có nhận xét bằng Markdown sau mỗi nhóm thực nghiệm. | Đạt, đã tick | Text thêm ô text-heldout-oov-interpretation ngay sau bảng hậu kiểm OOV. Bốn tỷ lệ viết trong nhận xét khớp bảng đã lưu, và khác đơn vị mẫu số được nêu rõ. |

Code Quality Assurance hiện có 93/96 ô tick. Quality & Book có 388/880 ô tick. Báo cáo tổng hợp của đồ án, GitHub và Moodle không thuộc phạm vi thay đổi này.


## QA output do người dùng chạy và rà Markdown

- Notebook Temporal `829284b1c0d3e8620c87aa445fee13ccee398fb8ad45da6d1c0d399d4004472b`, Text `0aa91f6b7dea146b8e817475b214164b9ccb55fff36a8d98d23665ed49075148`. Source theo thứ tự, kiểu và ID ô khớp hai bản QA đã duyệt trước chạy. Cả hai file hợp lệ theo nbformat, đã lưu đủ output cho 26/26 ô code, không có output lỗi.
- MCP xác nhận 26/26 ô mỗi notebook có trạng thái succeeded và bắt đầu sau khi ô trước kết thúc. Temporal chạy từ 05:31:03 đến 05:31:32 UTC trong kernel đã sử dụng (execution count 27–52). Text chạy từ 05:32:06 đến 05:43:33 UTC (execution count 1–26). Cả hai tab sạch. Không suy ra Temporal được chạy từ kernel mới.
- Các chỉ số chính khớp lần trước: Temporal chọn nội suy tuyến tính, MAE/RMSE 20,8516/34,1303, dự báo E0 MAE 57,813 và RMSE 77,386, kiểm định phần dư VAR p=4,689e-15. Text vẫn chọn E1 với Macro F1 valid 0,7606. OOV Word 121.985/1.820.664, còn tỷ lệ của Sentence, Character và BPE khớp chú giải Markdown. Hai cảnh báo MiniLM về IProgress và xác thực Hugging Face không làm ô chạy thất bại.
- **Kiểm tra NaN và Infinite Values tại các đầu ra quan trọng — Đạt, đã tick.** Kiểm tra số hữu hạn mới đã chạy trên dữ liệu thật thành công. Rà 32 bảng HTML Temporal và 69 bảng HTML Text không thấy Inf hay NaN bất thường. Giá trị thiếu có chủ đích xuất hiện trong bảng dữ liệu gốc Temporal, tỷ lệ candidate khi mẫu số bằng 0, và thời gian MiniLM khi dùng cache. Các bảng MAE/RMSE, p-value, Macro F1, silhouette và OOV đều có giá trị số hữu hạn.
- **Mọi kết quả số, gồm score và p-value, đều được lưu trong biến Python và được in hoặc hiển thị — Giữ mở.** Có các bảng nguồn `imputation_metrics`, `stationarity_metrics`, `forecast_metrics`, `granger_metrics`, `morph_cv`, `heldout_scores` và `tokenization_valid`. Tuy vậy, chênh lệch F1 từng nhãn E2–E0 được nêu trong Markdown Text `91f6bdfe` hiện chưa được lưu/hiển thị riêng trong code `5c67f9bf`. Có thể kiểm tra lại bằng hai hàng điểm nguồn, nhưng chưa đáp ứng câu chữ “mọi kết quả số” nếu giữ các chênh lệch như kết quả báo cáo riêng. Cần lưu bảng chênh lệch hoặc diễn giải trực tiếp các điểm có sẵn.
- **Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code — Giữ mở.** Subagent QA đã đọc đủ 59 ô Markdown Temporal và 44 ô Text trên hai hash này. Temporal `temporal-filter-title-body` diễn đạt lại tiêu đề, `temporal-eda-purpose-body` lặp định nghĩa đã ghi trong giới thiệu dữ liệu và phần sai phân. Text `91f6bdfe` lặp điểm silhouette, nhận xét chồng nhãn và tỷ lệ cắt. Text `89c12c9b` lặp phần giải thích cơ chế E0/E2 và vai trò split nội bộ/valid. Giữ Decision Log D1–D9 làm phần tra cứu.
- Hai điểm diễn đạt cần sửa trong lượt Markdown sau. Temporal `e64c89fa` cần gắn 17,48% với riêng STL–MAD, 285/1.630; 303/1.624 là hợp cả ba phương pháp, xấp xỉ 18,66%. Text `07673bd5` nên tách “Lowercase” trên văn bản thô là một mốc đo, còn ở nhánh N1 parser đọc Body/giải mã entity trước khi lowercase các đoạn đã phân tích. Đây là cách mã `full_stages` thực hiện.
- Chỉ đổi marker của mục kiểm tra NaN/Inf. Code Quality Assurance hiện 94/96 và Quality & Book 389/880. Không chỉnh notebook hoặc báo cáo tổng hợp trong lượt kiểm tra này.


## QA bảng chênh lệch F1 trên valid.csv

Notebook Text SHA-256 `bde9f761728d7fc8bada7b4ca4811e93ac73be3281aae70232c0383c15601a5a` qua nbformat, có output cho 27/27 ô code và không có output lỗi. MCP xác nhận ô đánh giá `5c67f9bf` chạy xong trước ô `text-heldout-f1-comparison`, và ô OOV chạy sau đó. Tab đã lưu, kernel idle.

**Mọi kết quả số, gồm score và p-value, đều được lưu trong biến Python và được in hoặc hiển thị — Đạt, đã tick.** Bằng chứng còn thiếu trong lượt rà trước đã có. Bảng lưu ở `heldout_f1_comparison` và hiển thị E0, E2, chênh lệch E2 − E0. Ba chênh lệch HQ −0,0041, LQ_CLOSE +0,0018 và LQ_EDIT −0,0199 khớp Markdown và phép tính từ ma trận nhầm lẫn ở độ chính xác đầy đủ. Các bảng score và p-value chính đã có ở lượt QA trước.

Code Quality Assurance hiện 95/96. Ô **Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code** giữ mở theo kết quả rà Markdown trước đó. Notebook và báo cáo tổng hợp giữ nguyên trong lượt đối chiếu này.
