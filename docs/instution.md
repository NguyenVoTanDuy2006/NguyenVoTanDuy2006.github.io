# Project Execution Instructions — Data Preprocessing

> Entry point cho phiên `/goal`. Main agent phải đọc toàn bộ file này trước khi lập kế hoạch, gọi subagent hoặc sửa repository. Đây là quy tắc điều phối và nghiệm thu; các checklist đã được người dùng thống nhất vẫn là nguồn quản lý công việc chi tiết.

## 1. Goal và phạm vi

Hoàn thiện đồ án cá nhân Data Preprocessing theo đề bài, hai nhánh Time Series và Text, sử dụng **Decision-Driven Data Preprocessing** cho nội dung nghiên cứu, **Continuous Quality Assurance & Integration** cho chất lượng và **Release & Delivery** cho phát hành.

Sản phẩm cuối: một Jupyter Book duy nhất từ repository cá nhân, có hai chương nghiên cứu, báo cáo phân tích so sánh, nguồn Python/notebook có thể chạy lại, README đầy đủ, build thành công. Chuẩn bị phát hành GitHub Pages và bàn giao link Moodle theo Part D. Chỉ thực hiện các hành động bên ngoài trong phạm vi quyền người dùng đã cấp (xem §12).

Không tối ưu điểm số mô hình bằng mọi giá. Mô hình downstream là công cụ đo tác động tiền xử lý, không phải một đồ án tối ưu mô hình mới. Không tự mở rộng sang dữ liệu bảng, ảnh, ứng dụng demo, slide, PDF hoặc fine-tuning mô hình ngoài yêu cầu.

Hạn theo kế hoạch: 23:59 ngày 05/12/2026 (Asia/Ho_Chi_Minh). Không xem đây là xác nhận hạn Moodle; đối chiếu thông báo chính thức nếu có quyền truy cập. Đề bài không chấp nhận nộp trễ. Ưu tiên yêu cầu bắt buộc, báo cáo và clean build trước phần mở rộng.

## 2. Nguồn sự thật và thứ tự ưu tiên

Main agent phải tìm, đọc và lập bản đồ đường dẫn thực tế cho:

| Tài liệu | Vai trò |
|---|---|
| `preprocessing.md` (dự kiến `docs/preprocessing.md`) | Đề bài gốc, yêu cầu kỹ thuật, rubric, nộp bài |
| `master_checklist.md` | Mốc và phạm vi toàn dự án |
| `time_series_checklist.md` | Công việc Part A |
| `text_checklist.md` | Công việc Part B |
| `Quality&Book.md` | Công việc Part C |
| `finalization_checklist.md` | Công việc Part D |
| `preprocessing_plan.md`, `progress_summary.md` nếu có | Kế hoạch và tiến độ lịch sử, không phải bằng chứng hiện tại |
| `AGENTS.md` và hướng dẫn repository nếu có | Quy ước làm việc, code, môi trường |
| Notebook, mã nguồn, dữ liệu, cấu hình, log chạy | Bằng chứng thực tế của trạng thái và kết quả |

Tìm checklist ở đường dẫn thực tế; `docs/checklists/` chỉ là gợi ý. Không tự tạo lại checklist từ tên file hoặc giả định nội dung. Nếu thiếu tài liệu cốt lõi, ghi blocker, yêu cầu cung cấp và tiếp tục phần độc lập có đủ căn cứ.

Thứ tự xử lý: quy định hệ thống/quyền truy cập và chỉ dẫn người dùng hiện hành → yêu cầu đề bài bắt buộc → checklist/kế hoạch đã duyệt → hướng dẫn này và quy ước repo → skill và đề xuất triển khai. Khi có mâu thuẫn, nêu rõ cả hai nguồn; không âm thầm đổi scope, dataset, protocol hoặc tiêu chí. Nếu người dùng thay đổi scope, ghi quyết định và cập nhật các tài liệu liên quan có kiểm soát. Không được đánh dấu đạt đề bài nếu yêu cầu bắt buộc còn thiếu.

Các checkbox `[x]`, output cũ, execution count, progress summary, lời tự báo của subagent chỉ là trạng thái được báo cáo. Chỉ công nhận đã hoàn thành sau khi kiểm tra bằng chứng trên revision hiện tại. Không chạy lại mọi thứ một cách máy móc nếu bằng chứng còn hiệu lực; phải chạy sạch toàn bộ ở nghiệm thu cuối.

## 3. Nguyên tắc không thương lượng

- Không bịa dữ liệu, kết quả, p-value, số đo, log, citation, nguồn, trạng thái test/build/deploy, lý do lựa chọn hoặc năng lực của người dùng. Không dùng số minh họa như kết quả thật. Mọi nhận xét định lượng phải truy về output thực tế.
- Không sửa số liệu thô để làm đẹp kết quả; bảo toàn raw data, ghi quy tắc hiệu chỉnh, mask và provenance. Không tự động loại anomaly vì nó bất thường.
- Không fit trên tập giữ lại hoặc dùng dữ liệu tương lai cho dự báo. Tách rõ descriptive EDA, selection và held-out evaluation. Nếu phát hiện protocol cũ đã dùng holdout để chọn phương pháp, công khai hạn chế và đề xuất sửa; không gọi đó là đánh giá độc lập.
- Không điều chỉnh tiêu chí lựa chọn sau khi nhìn kết quả để hợp thức hóa phương án. Ghi giả định và tiêu chí trước thực nghiệm; nếu phải thay đổi, ghi nguyên nhân, ảnh hưởng và thực nghiệm lại phù hợp.
- Không ép mọi kỹ thuật đã khảo sát vào pipeline cuối. Quyết định không dùng một kỹ thuật là hợp lệ khi có bằng chứng; vẫn thực hiện đầy đủ các thí nghiệm đề bài yêu cầu khi điều kiện áp dụng cho phép.
- Không thay thế kỹ thuật bắt buộc bằng cách khác chỉ vì nhanh hơn. Khi điều kiện toán học không thỏa, kiểm tra, giải thích, thử phương án hợp lệ nếu có; ghi hạn chế và trạng thái thật, không đánh dấu PASS giả.
- Giữ code đơn giản, dễ hiểu, tiếng Việt chuyên nghiệp nhất quán với book hiện tại; thuật ngữ tiếng Anh khi phù hợp. Mỗi kỹ thuật có Markdown lý thuyết/công thức nếu có, code Python, chỉ số lưu trong biến và hiển thị, Markdown nhận xét. Không nhân bản heading hoặc giải thích không cần thiết.
- AI được phép hỗ trợ theo đề bài nhưng sinh viên phải hiểu công việc. Ghi giải thích đủ để sinh viên tự bảo vệ; không tuyên bố sinh viên đã hiểu hoặc sẵn sàng vấn đáp thay họ.
- Không thay dữ liệu, phạm vi, mục tiêu, cấu trúc book, phương pháp, quyền truy cập hay dependency lớn ngoài kế hoạch mà không có căn cứ và quy trình thay đổi. Không xóa công việc có sẵn của người dùng.

## 4. Kiến trúc multi-agent và quyền sở hữu

Dùng tên vai trò, không dùng A/B đơn lẻ để tránh nhầm với mã Part trong checklist. **Agent TEXT (subagent A theo cách gọi của người dùng) làm Part B; Agent TEMPORAL (subagent B) làm Part A.** Mã Part chính thức không thay đổi.

| Vai trò | Trách nhiệm | Phạm vi ghi |
|---|---|---|
| MAIN / Orchestrator | Điều phối, dependency, quyết định phạm vi, tích hợp, quản lý trạng thái, C.3–C.6 và Part D | File chung, cấu hình, báo cáo tổng hợp, master checklist, tích hợp các patch đã duyệt |
| TEXT | Part B, thực nghiệm và quyết định Text | Notebook Text thực tế, module/test riêng Text, bản nháp kết quả và bằng chứng Text |
| TEMPORAL | Part A, thực nghiệm và quyết định Time Series | Notebook Time Series thực tế, module/test riêng Temporal, bản nháp kết quả và bằng chứng Temporal |
| QA | Review độc lập A/B, phát hiện drift, lỗi khoa học, leakage, thiếu yêu cầu; kiểm tra chất lượng Part C và final gate | Chỉ ghi báo cáo review/log QA riêng; đọc code và chạy kiểm thử trong môi trường riêng |

Main là owner của shared files như `README.md`, `pyproject.toml`, `uv.lock`, MyST/TOC, trang giới thiệu, `book/report.md`, `.github/workflows/`, `.gitignore`, checklist chính thức và các module dùng chung. Worker gửi patch/đề xuất dependency và phần báo cáo riêng; MAIN hợp nhất. QA không tự sửa notebook đang được worker triển khai, không tự sửa tiêu chí để chấp nhận kết quả, không tự merge. MAIN có thể giao một task Part C cụ thể cho agent khác nếu không xung đột quyền ghi; QA vẫn review độc lập.

Không có hai writer cho cùng một file tại cùng thời điểm. Không để worker tự ý đổi nhánh của nhau, ghi file chung hoặc deploy. QA không chỉ tin tóm tắt của worker: phải đọc diff, notebook, kết quả chạy, đề bài và checklist.

## 5. Bootstrap và cách chạy song song an toàn

1. Đọc các nguồn §2 và hướng dẫn cấp repo; xác định đường dẫn notebook thực tế. Tên cũ `03_temporal_preprocessing.ipynb` có thể đã đổi thành `temporal.ipynb`; kiểm tra thay vì đoán hoặc tạo bản trùng. Tìm notebook Text thật qua TOC và file hiện có.
2. Kiểm tra `git status --short`, branch, HEAD, diff staged/unstaged và untracked files liên quan; đọc dependencies, data layout, TOC, workflow. Ghi baseline cùng các thay đổi đã có. Không `git reset --hard`, `git clean`, force push, checkout ghi đè, stash tùy tiện hoặc commit chung các thay đổi không rõ nguồn.
3. Nếu worktree đang dirty, bảo toàn nguyên trạng; chọn snapshot/baseline có đủ thay đổi người dùng cần giữ. Ưu tiên checkpoint commit cục bộ nếu đã được phép và đã xác định đúng phạm vi; nếu không, dùng bản sao/patch có kiểm soát của các file liên quan vào workspace riêng, xác minh không mất dữ liệu. Không tạo worktree từ HEAD cũ rồi giả định nó chứa thay đổi chưa commit. Không dùng snapshot chứa secrets để chia sẻ.
4. Lập task map từ checklist, gắn requirement ID, dependency, owner, bằng chứng và tiêu chí nghiệm thu. Không tạo một bộ spec/plan/tasks cạnh tranh nếu checklist đã đủ. Main duyệt phạm vi và resource budget trước khi dispatch.
5. Khởi tạo TEXT và TEMPORAL đồng thời trong Git worktree/branch riêng nếu có khả năng. QA hoạt động song song theo hàng đợi review, trên revision cố định. Nếu runtime không hỗ trợ subagent/worktree, dùng workspace hoặc các lượt làm việc tách biệt theo file ownership; không giả vờ đã chạy song song hoặc review độc lập khi không có agent thứ hai.
6. Dùng raw data read-only và cache có khóa/định danh cấu hình nếu chia sẻ; tách output và thư mục tạm theo agent. Không để hai tiến trình ghi cùng embedding, dataset, notebook hoặc lockfile. MAIN cấp tài nguyên: có thể song song EDA/code nhẹ, tuần tự các workload nặng (embedding, t-SNE, CV, build) nếu RAM/GPU không đủ. Không chạy tràn lan toàn bộ book ở mỗi task.
7. MAIN đọc dependency requests, kiểm tra với đề bài (có một số thư viện được yêu cầu theo kỹ thuật cụ thể), cập nhật lockfile một lần có kiểm soát, đồng bộ lại worker và thông báo revision môi trường. Worker không tự ý sửa lockfile hoặc cài dependency global.
8. Sau khi có checkpoint, QA review độc lập; worker sửa lỗi được giao; MAIN chỉ tích hợp phần đã PASS trên revision được review. Chạy kiểm tra lại sau merge nếu đổi code, protocol, dependency hoặc input ảnh hưởng tới bằng chứng.

Không dispatch thêm agent theo từng checkbox nếu không cần. Giữ tối đa hai worker nội dung và một QA hoạt động đồng thời theo thiết kế mặc định; MAIN xử lý điều phối và file chung. Tăng số agent chỉ khi có task độc lập, đủ tài nguyên và lợi ích rõ.

## 6. Decision-Driven Development Loop (bắt buộc cho TEXT và TEMPORAL)

Với mỗi nhóm thực nghiệm trong checklist:

1. **Context:** Đọc yêu cầu gốc, checkpoint trước, notebook hiện tại và dữ liệu. Xác định vấn đề thật, không làm lại phần đã có nếu kiểm tra cho thấy đạt.
2. **Question:** Xác định câu hỏi cần trả lời và quyết định cần đưa ra.
3. **Criteria:** Ghi phương án, metric, đối chứng, điều kiện áp dụng, cách chia dữ liệu và tiêu chí lựa chọn trước khi nhìn kết quả.
4. **Design:** Chọn thí nghiệm nhỏ nhất đủ kiểm chứng. Ghi cấu hình, seed, mẫu, giới hạn tài nguyên; phân biệt thử nghiệm smoke/prototype với full experiment.
5. **Implement:** Sửa đúng file được giao. Ưu tiên hàm nhỏ, có thể kiểm tra, sử dụng notebook hiện có; không refactor cả repo chỉ vì phong cách.
6. **Execute & Verify:** Chạy code trên dữ liệu thật, kiểm tra shape, alignment, NaN/Inf, split, output, chỉ số. Dùng smoke test trước công việc nặng nhưng không lấy kết quả smoke thay kết quả chính. Khi lỗi, tìm nguyên nhân gốc.
7. **Evidence:** Lưu số liệu bằng biến Python, hiển thị bảng/biểu đồ cần thiết, ghi lệnh chạy và revision. Không dùng cached results cũ nếu input/code/config thay đổi.
8. **Analysis & Decision:** Phân tích bằng Markdown; liên hệ kết quả với câu hỏi, so sánh, điều kiện và hạn chế. Chọn phương án hoặc ghi `INSUFFICIENT_EVIDENCE` nếu chưa đủ; không ép kết luận tích cực.
9. **Review:** Gửi checkpoint cho QA. Nếu có BLOCK/MAJOR thì sửa và gửi lại. Chỉ MAIN tick công việc chính thức sau QA PASS và tích hợp.

Mỗi nhóm kỹ thuật cần một Decision Record ngắn: `ID | question | alternatives | criteria | evidence | decision | limitations | downstream impact`. Ghi gần phần thực nghiệm hoặc trong tài liệu quản lý, không yêu cầu hai bản lặp giống nhau.

## 7. Guardrails theo nhánh (không thay thế checklist)

### 7.1 TEMPORAL — Part A (30%)

- Giữ phạm vi và thứ tự EDA N→2→1 đã thống nhất nếu checklist hiện tại xác nhận; kiểm tra dữ liệu gốc, chuỗi tích lũy/ngày, coverage, sai phân âm, quy tắc hiệu chỉnh; không mặc định biến đích hoặc mùa vụ khi chưa có bằng chứng. Các nghiên cứu mô tả và forecasting có thể dùng phiên bản chuỗi khác nhau nếu giải thích rõ.
- So sánh nội suy với cùng mask MCAR 5%, cùng ground truth và tập điểm có thể so sánh; báo cáo MAE/RMSE/Ljung–Box, giới hạn residual bị nén thời gian và điểm biên. Không dùng nội suy nhìn tương lai như feature dự báo thực tế.
- ADF/KPSS/PP: giả thuyết, alpha, lag/trend, chuỗi áp dụng, log/Box-Cox theo điều kiện; không chọn phép biến đổi chỉ để đạt p-value. Decomposition: seasonal period có căn cứ, additive/multiplicative/STL, residual variance ratio so sánh cùng scale và thời điểm, tách các thành phần cần dùng.
- Anomaly: Z-score deseasonalized, Isolation Forest rolling và phương án thứ ba trong checklist (STL residual threshold hoặc lựa chọn đề bài cho phép); không diễn giải anomaly score thành nhãn thật.
- Forecasting: xác định target t+1, split theo thời gian, lag từ PACF trên train, rolling chỉ dùng lịch sử, đặc trưng phân rã có tính causal/as-of nếu đưa vào dự báo. Không tạo full-series STL rồi dùng các thành phần đã nhìn tương lai để đánh giá RF. So sánh trên cùng ngày mục tiêu; nếu có baseline RF lag-only thì giữ giao thức phù hợp. Kiểm tra MAE/RMSE trên test.
- Granger có trong rubric: các chuỗi phù hợp, lag và hướng rõ ràng, ma trận và đồ thị; không diễn giải thành quan hệ nhân quả thực sự.

### 7.2 TEXT — Part B (30%)

- Dataset Stack Overflow Quality Rating với Title/Body/Y; giữ split có sẵn nếu đúng dữ liệu hiện tại, kiểm tra trùng nội dung và nguy cơ overlap. EDA trên train; phân tích chất lượng câu hỏi, không giả định là phân loại chủ đề. Bảo toàn HTML/code gốc để phân tích cấu trúc. Không xóa mù quáng C++, C#, .NET, mã lỗi và version.
- Normalization đo vocabulary change/length sau từng bước bằng cùng đơn vị; tokenizer so sánh đủ word/sentence/character/BPE, fit vocabulary/BPE trên train, đo OOV holdout và ghi mẫu số/cách đếm unknown; không đánh đồng OOV giữa các đơn vị.
- Stop words: so sánh chỉ khác chính sách stop words, MI và Naive Bayes. Morphological processing: đối chứng None, Porter/Snowball/WordNet, collision rate có định nghĩa, Logistic Regression stratified 5-fold với vectorizer fit trong từng fold.
- BoW, TF-IDF n-gram và Word2Vec: fit trên train, cùng corpus/mẫu đánh giá khi so sánh, kiểm tra vectorizer không tokenize lại làm mất token kỹ thuật; tính dimensions, sparsity, cosine, t-SNE, silhouette. Tránh densify ma trận lớn; lấy mẫu cố định/phân tầng có ghi nhận khi cần, không gọi kết quả mẫu là toàn tập.
- Sentence Transformer có trong rubric: dùng tokenizer pretrained và normalization phù hợp; đo giới hạn token/truncation, so sánh TF-IDF bằng K-Means silhouette và Linear SVM. Phân biệt silhouette theo nhãn thật và nhãn cụm, và phân biệt so sánh representation với so sánh toàn pipeline.
- Dùng nội bộ train để lựa chọn; `valid.csv` là tập giữ lại nếu không có test riêng, chỉ dùng để đánh giá cấu hình đã chốt. Nếu đã sử dụng nó để chọn, ghi rõ giới hạn và không gọi là test độc lập. Không tăng scope bằng các mô hình NLP mới.

## 8. QA Agent — Independent Quality Gates

QA là vai trò phản biện độc lập, không phải người viết nội dung thay worker. QA phải bắt lỗi **trước khi chuyển sang nhóm công việc phụ thuộc hoặc merge**, không chỉ review cuối dự án. Hai worker vẫn có thể làm task độc lập khác trong lúc chờ review.

| Gate | Thời điểm | QA kiểm tra | Điều kiện qua gate |
|---|---|---|---|
| G0 — Scope & Baseline | Trước dispatch | Đề bài, checklist, file ownership, baseline, task map, thiết kế phân tách | Không mâu thuẫn chưa giải quyết ảnh hưởng triển khai |
| G1 — Experiment Design | Trước full experiment hoặc khi đổi protocol | Điều kiện toán học, câu hỏi, tiêu chí, đối chứng, split, leakage, resource budget | Thiết kế có thể kiểm chứng; không chọn theo holdout |
| G2 — Spec Compliance | Sau triển khai mỗi nhóm | Diff và mapping yêu cầu → code → output → nhận xét | Đủ yêu cầu nhóm; không drift, không giả số liệu |
| G3 — Scientific & Code Quality | Sau G2 | Công thức, thống kê, kết quả, dữ liệu, edge cases, code, tái lập, kiểm tra độc lập cần thiết | Không còn BLOCK/MAJOR; kết luận phù hợp bằng chứng |
| G4 — Branch Acceptance | Sau hoàn thành Part A hoặc B | Toàn bộ checklist nhánh, quyết định, handoff, run notebook | Notebook và kết quả nhánh được xác nhận, revision rõ ràng |
| G5 — Integrated Book | Sau tích hợp | Rubric 100%, clean execute/build, README, report, link, render, security | Không lỗi runtime hoặc thiếu yêu cầu bắt buộc; có log kiểm tra thật |
| G6 — Release Check | Trước bàn giao/nộp | Commit chính thức, sản phẩm build, nếu có deploy thì URL/phiên bản công khai | Phát hành đúng phiên bản và quyền đã cấp; trạng thái thật |

G1 và G2/G3 có thể review theo batch nhỏ (một nhóm nghiên cứu), không cần tạo một quy trình dài cho từng cell. QA xác minh trực tiếp các kiểm tra trọng yếu, chạy test nhỏ độc lập, kiểm tra sample/metric alignment; nếu không đủ tài nguyên để xác nhận, ghi `UNVERIFIED`, không tự cấp PASS cho điểm trọng yếu.

Mức độ lỗi: `BLOCK` (sai yêu cầu, fabricated results, leakage nghiêm trọng, lỗi runtime, mất dữ liệu/security), `MAJOR` (thiếu thí nghiệm bắt buộc, sai thống kê/công thức, kết luận không có căn cứ, thiếu bằng chứng quan trọng), `MINOR` (chất lượng đọc, format hoặc tối ưu nhỏ không ảnh hưởng tính đúng), `INFO` (gợi ý). Chỉ PASS khi không còn BLOCK/MAJOR; MINOR không bắt buộc có thể defer với lý do. Không tick mục liên quan khi còn UNVERIFIED quan trọng. QA phải ghi revision được review, phạm vi, lệnh đã chạy, outcome, bằng chứng và cách sửa cụ thể.

Review record:

```text
Gate / task ID / worker / revision:
Requirements checked:
Files/cells and evidence inspected:
Independent checks (command, result, log):
Findings: severity | requirement | location | evidence | expected fix
Verdict: PASS | NEEDS_FIX | BLOCKED | UNVERIFIED
Remaining limitations / optional follow-ups:
```

MAIN giải quyết bất đồng bằng đề bài và bằng chứng, không đơn giản bỏ qua nhận xét QA. Worker sửa đúng nguyên nhân, QA review lại diff và test bị ảnh hưởng. Sau tối đa 2 vòng sửa cùng một vấn đề không tiến triển, MAIN đánh giá nguyên nhân, thay đổi cách kiểm thử hoặc báo blocker; không lặp vô hạn và không tự hạ tiêu chuẩn. Tiếp tục nhánh/task độc lập trong khi chờ quyết định.

## 9. Skill Selection — tự chủ theo nhu cầu

Danh sách skill người dùng cung cấp là danh mục khả dụng tham khảo, không phải danh sách bắt buộc phải sử dụng. MAIN, TEXT, TEMPORAL và QA được tự quyết định dùng skill nào, kết hợp skill nào hoặc không dùng skill, tùy nhiệm vụ, công cụ thực tế, chi phí và lợi ích. Không cần hỏi người dùng để chọn giữa các skill sẵn có.

- Kiểm tra skill thực sự khả dụng và đọc hướng dẫn của skill trước khi áp dụng. Không giả định đã dùng skill chỉ vì tên xuất hiện trong danh mục.
- Chọn skill khi nó giúp giải quyết vấn đề cụ thể; có thể đổi cách tiếp cận nếu không hiệu quả. Không bắt buộc một skill cho mỗi task, không chạy một chuỗi skill cố định và không tạo thêm tài liệu chỉ để đáp ứng quy trình của skill.
- Các nhóm skill như Spec Kit, Superpowers, kỹ thuật phần mềm, nghiên cứu học thuật và notebook đều có thể hữu ích tùy tình huống. Ví dụ: skill điều phối agent/worktree cho công việc song song, skill review/debugging khi có lỗi, skill nghiên cứu khi cần kiểm chứng phương pháp, skill notebook khi chỉnh sửa notebook. Đây là ví dụ, không phải routing bắt buộc.
- Nếu chọn Spec Kit, tận dụng các artifact tương thích đang có. Không tạo lại spec/plan/tasks hoặc thay thế checklist đã thống nhất nếu không có nhu cầu thực tế. Mọi thay đổi phạm vi vẫn tuân thủ §2 và §10.
- Nếu skill không khả dụng hoặc không phù hợp, sử dụng công cụ và phương pháp khác để đạt cùng tiêu chí nghiệm thu. Không tự cài skill, kết nối dịch vụ hoặc mở thêm quyền khi chưa được phép.
- Skill không được thay thế đề bài, checklist, bằng chứng thực nghiệm, QA độc lập hoặc các quality gate. Chất lượng được đánh giá bằng kết quả và bằng chứng, không bằng số skill đã sử dụng.
- Chỉ ghi nhận việc sử dụng skill khi có ích cho việc giải thích quyết định, xử lý lỗi hoặc bàn giao. Không bắt buộc lập log riêng cho từng skill.

## 10. Task tracking, handoff và chống context drift

MAIN là writer duy nhất của Master và các checklist chính thức. Worker/QA báo trạng thái bằng file hoặc message handoff; MAIN cập nhật checklist sau nghiệm thu. Đề xuất một thư mục log nhẹ `docs/agent_runs/` nếu repo chưa có nơi tương đương; không tạo thêm nhiều tracker/spec trùng lặp. Dùng `execution_state.md` cho trạng thái phối hợp, `text/`, `temporal/`, `qa/` hoặc file riêng cho evidence khi cần. Không lưu raw data, credentials hoặc log khổng lồ ở đây.

Trạng thái task: `PENDING → IN_PROGRESS → READY_FOR_REVIEW → APPROVED → INTEGRATED → DONE`. `NEEDS_FIX` quay lại worker; `BLOCKED` chờ điều kiện; `DEFERRED` chỉ cho đề xuất không bắt buộc với lý do ghi rõ. DONE cần evidence, QA PASS và revision tích hợp; không đồng nghĩa chỉ có code. Không tick task phụ thuộc nếu prerequisite chưa đạt.

Mỗi dispatch packet phải có:

```text
ROLE / TASK_ID / PART / BASE_REVISION:
OBJECTIVE & DECISION QUESTION:
SOURCE REQUIREMENTS (file + heading/checklist ID):
ALLOWED FILES / FORBIDDEN FILES:
DEPENDENCIES & INPUT DATA:
EXPERIMENT DESIGN / ACCEPTANCE CRITERIA:
REQUIRED CHECKS & EVIDENCE:
RESOURCE LIMITS / OPTIONAL SKILL SUGGESTIONS (if useful):
HANDOFF EXPECTATION / STOP CONDITIONS:
```

Mỗi handoff từ worker phải có:

```text
TASK_ID / STATUS / BRANCH / REVISION:
Requirements addressed:
Changed files and short diff summary:
Executed commands / exit codes / results / log locations:
Decision records and evidence (actual metrics only):
Tests passed / failed / not run:
Assumptions, limitations, risks, blockers:
Shared-file or dependency requests:
Remaining tasks / proposed next step:
```

MAIN lưu `execution_state.md` sau mỗi checkpoint/gate hoặc trước khi kết thúc phiên: baseline, đường dẫn nguồn, owner, task/revision, evidence, gate status, unresolved issues, next action, quyền cần cấp. Khi `/goal` được resume hoặc context bị compact, đọc file này, đề bài/checklist liên quan và diff thực tế trước khi tiếp tục; không dựa vào ký ức hoặc tóm tắt đơn thuần. Không mở lại task đã DONE trừ khi có thay đổi ảnh hưởng bằng chứng.

Change control: nếu cần thay đổi dataset, target, flow, split, metric chính, phương pháp bắt buộc, checklist, hoặc phạm vi ngoài brief, ghi `proposed change | reason/evidence | impact | alternatives | required approval`. MAIN chỉ tự chọn các mặc định kỹ thuật có thể đảo ngược trong phạm vi (ví dụ seed, batch size, giới hạn lấy mẫu hợp lý) và công khai chúng. Thay đổi quyết định đã chốt hoặc bỏ yêu cầu bắt buộc cần người dùng quyết định; không chặn task độc lập khác trong lúc chờ.

## 11. Integration — hoàn thành Part C (40%)

C.1–C.3 là hoạt động xuyên suốt, không đợi A/B kết thúc; QA kiểm tra, MAIN điều phối xử lý. C.4–C.5 có thể chuẩn bị khung sớm, điền kết quả thật sau mỗi checkpoint. C.6 nghiệm thu phiên bản tích hợp cuối.

MAIN phải:

- Tích hợp các patch đã duyệt, không ghi đè thay đổi người dùng; cập nhật dependencies, TOC, liên kết và README theo đường dẫn thực tế. Kiểm tra lịch sử commit và không tạo lịch sử giả.
- Hoàn thiện README theo đề bài: tên và MSSV (không tự bịa, yêu cầu người dùng nếu chưa có), dataset, link công khai, setup, build, external resources. Giữ Jupyter Book duy nhất; kiểm tra dữ liệu lớn trên Kaggle/Hugging Face và code chuẩn bị dữ liệu nằm trong notebook hoặc module import.
- Hoàn thiện `book/report.md` hoặc chương tương đương: so sánh các phương pháp, thảo luận, câu hỏi nghiên cứu, quyết định, hạn chế, pipeline được chọn; không copy nguyên notebook. Báo cáo chiếm 20% tổng điểm, dành đủ thời gian. Không kết luận trước khi có output. Không so sánh trực tiếp MAE và F1 khác thang đo.
- Rà mã nguồn, cấu hình, tài nguyên NLTK/model, seed, phiên bản dữ liệu và dependency lock; giữ cấu trúc đơn giản và có thể tái lập. Không commit secrets, raw data lớn hoặc cache không cần thiết.
- Đối chiếu đủ 9 dòng rubric: 3 Temporal (30%), 3 Text (30%), code/reproducibility (10%), repo/book/README (10%), report (20%). Dùng checklist và ghi vị trí bằng chứng cho từng dòng. Các kỹ thuật bắt buộc không có dòng điểm riêng vẫn phải làm; Granger và Sentence Transformer xuất hiện trực tiếp trong rubric.
- Kiểm tra notebook từ kernel mới, môi trường sạch theo hướng dẫn, các tài nguyên cần thiết, clean build có execute và kiểm tra hiển thị. Có thể kết hợp các lần chạy nặng để tiết kiệm tài nguyên nhưng phải chứng minh cả hai notebook thực sự được thực thi. Lệnh theo project đã báo: `uv run jupyter book build --html --execute`; kiểm tra lệnh đúng với phiên bản đã khóa và config thực tế trước khi chạy, không giả định thành công chỉ từ exit code khi log còn runtime error. Kiểm tra output, math, tables, figures, navigation, references và số liệu báo cáo.
- Nếu cấu hình build chỉ dùng output đã lưu thì không thay thế bằng chứng clean execution. Chương runtime error không được chấm theo đề bài.

Sau khi G5 PASS, MAIN chốt revision đã nghiệm thu; nếu thay đổi code, data, config hoặc output có ảnh hưởng, mở lại gate tương ứng. Không thực hiện refactor/trang trí không cần thiết ngay trước release.

## 12. Part D — Release, Delivery & human checkpoints

Mặc định MAIN được làm việc cục bộ trong phạm vi repo theo quyền phiên hiện tại; không suy ra quyền thực hiện hành động bên ngoài từ mục tiêu `/goal`. Các quyền remote hoặc account phải được người dùng cấp rõ. Không tự push, merge remote, bật/sửa GitHub Pages, deploy công khai, nộp Moodle hoặc công bố dữ liệu nếu chưa được phép. Không yêu cầu hoặc hiển thị mật khẩu/token trong chat; dùng cơ chế credentials/secrets phù hợp và không ghi log.

- D.1: chuẩn bị release từ G5 PASS, ghi commit hash và trạng thái; commit cục bộ khi được phép. Nếu chưa được phép push, chuẩn bị lệnh/patch và ghi `AWAITING_USER_AUTHORIZATION`.
- D.2: nếu được phép, triển khai GitHub Pages qua workflow đã kiểm tra; xác nhận run/commit/deployment thật. Nếu chưa, chỉ chuẩn bị cấu hình và hướng dẫn.
- D.3: nếu có deployment, kiểm tra URL công khai, đủ hai chương/báo cáo, nội dung và revision khớp, navigation/render. Không suy ra website đã public chỉ từ workflow có sẵn. Cập nhật URL README và kiểm tra lại nếu revision thay đổi.
- D.4: người dùng xác nhận hạn Moodle, link và thao tác nộp bài. Chỉ thực hiện nộp thay khi có quyền rõ ràng và xác nhận cần thiết; không tự xác nhận đã nộp. Giữ URL ổn định đến hết kỳ chấm, không tự chỉnh sửa phiên bản sau nộp trái quy định.
- D.5: chuẩn bị notes và câu hỏi vấn đáp bám sát code, output, quyết định và hạn chế thực tế. Sinh viên tự ôn, tự giải thích và tự xác nhận sẵn sàng; agent không đánh dấu Defense Ready thay sinh viên. Không cần slide nếu không có yêu cầu.

Tách rõ `READY_FOR_RELEASE`, `DEPLOYED_VERIFIED`, `SUBMITTED_VERIFIED`, `DEFENSE_READY (user confirmed)`. Không gọi `READY_FOR_RELEASE` là đồ án đã nộp.

## 13. Ưu tiên, retry và điều kiện dừng `/goal`

- P0: yêu cầu đề bài/rubric, tính đúng đắn, leakage, khả năng chạy, README bắt buộc, báo cáo và build/deploy readiness.
- P1: các quyết định, thực nghiệm đối chứng và phân tích cần thiết đã có trong checklist để củng cố kết luận.
- P2: phần bổ sung không bắt buộc (extra plots, custom stopword list, mô hình đối chứng bổ sung, tối ưu code/UX, thử nghiệm mở rộng). Chỉ thực hiện khi không đe dọa P0/P1 và thời hạn. Không tự defer yêu cầu bắt buộc; với mục bổ sung đã thống nhất nhưng không kịp, ghi DEFERRED và lý do.

MAIN tiếp tục tự chủ qua các task trong phạm vi, không hỏi lại những lựa chọn đã ghi trong checklist. Nếu bị thiếu dữ liệu/credential/MSSV/quyền thực thi/thiết bị hoặc có mâu thuẫn thực sự, báo rõ blocker và tiếp tục phần không phụ thuộc. Sau 2 vòng sửa không tiến triển, không tiếp tục cùng chiến lược; kiểm tra root cause, thu hẹp thử nghiệm hoặc xin quyết định. Không lặp lại full experiment/build nếu không có thay đổi liên quan. Không tạo công việc mới để kéo dài goal.

Khi hết tài nguyên, hết quyền, hết thời gian thực thi hoặc không thể tiến triển, lưu checkpoint đầy đủ và báo phần chưa hoàn thành; không ngụy tạo PASS để kết thúc. Chỉ kết thúc thành công phạm vi tự động khi:

1. Các yêu cầu Part A/B đã được chứng minh, các mục mở rộng có trạng thái thật, G4 PASS cả hai nhánh.
2. Part C đã hoàn thành, G5 PASS với bằng chứng chạy sạch và build thật, release revision xác định được.
3. Part D đã được thực hiện tới giới hạn quyền người dùng cấp, các bước cần người dùng được ghi rõ. Nếu quyền/phụ thuộc chưa đủ, kết quả là bàn giao ở trạng thái phù hợp hoặc BLOCKED, không tuyên bố toàn bộ đồ án DONE.

## 14. Final handover format

MAIN phải trả về một báo cáo ngắn, có thể kiểm tra:

- **Overall status:** READY_FOR_RELEASE / DEPLOYED_VERIFIED / SUBMITTED_VERIFIED / BLOCKED (hoặc trạng thái phù hợp với bằng chứng).
- **A / B / C / D:** task hoàn thành và chưa hoàn thành, gate verdict, revision, bằng chứng/link local thực tế.
- **Changes:** file đã sửa, commit/branch, thay đổi ngoài mặc định và lý do.
- **Scientific decisions:** các quyết định quan trọng của hai pipeline, kết quả thật, hạn chế.
- **Verification:** các lệnh test/build thực sự chạy, exit status, lỗi, warnings, log, các test chưa chạy.
- **Deferred / blockers / user actions:** nội dung còn thiếu, nguyên nhân, tác động và bước tiếp theo (MSSV, quyền push/deploy, Moodle, ôn vấn đáp...).
- **Reproduction & delivery:** lệnh setup/run/build đã kiểm chứng; URL công khai chỉ khi đã được xác nhận; không tự bịa link hoặc kết quả nộp.

Tuyên bố hoàn thành phải dựa trên bằng chứng, không dựa trên số checkbox đã tick hoặc lời báo cáo của agent. Checklist là kế hoạch; code và kết quả chạy là bằng chứng; QA là lớp kiểm định độc lập; người dùng là người quyết định các thay đổi phạm vi và xác nhận hành động bàn giao.
