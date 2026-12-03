# C.6 current integration evidence

Review date 2026-12-03. Fresh-kernel integration is still open. Each notebook already has saved outputs for all cells that produce evidence, so the sections, metrics, tables and figures can be reviewed now. This audit uses the authorized desktop, render-only workflow. GitHub and Moodle remain deferred.

| Artifact | SHA-256 |
|---|---|
| [Temporal](../../../book/time_series/temporal.ipynb) | 99f709b9716cf8c35231cbb7676f395c78b172b8703a62ab0871b55f26be468c |
| [Text](../../../book/text/text_preprocessing.ipynb) | c7d35b6e6f2af4de52e8a4693ddc06b529d42718d1816fd58117b33885386eb2 |
| [Report](../../../book/report.md) | 4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e |
| [README](../../../README.md) | 7a1b28561acf80243d65399c95bc77362c8f8db7bc5283dfc615b8a11cb1b265 |
| [MyST configuration](../../../myst.yml) | 7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2 |
| [Lockfile](../../../uv.lock) | 5f87bebc47ead8b80919bda0fe831606934f1116700d42c34556e78f7d0fad44 |
| [Current build log](../../../agent_runs/qa/c5-report-render-20261203.log) | 51655e9b09ea0b863dfefee6d855f8444ec2e723b74b221490767699eaaf2008 |

The current saved Temporal notebook has 31 code cells with counts 1–31 and no error output. The current saved Text notebook has 43 code cells with sequential counts 10–52, 39 cells with output and no error output. The Text run covered every code cell in order, but the first count of 10 shows that the kernel had prior executions; this run alone does not prove fresh-kernel independence. The earlier authorized clean execute build completed successfully on a Text source whose only difference from this revision is the HF cache-path display cell. The current outputs, source comparison and path redaction are recorded in the [Text run receipt](../../../agent_runs/qa/c6-execute-final-20261203/text-user-run-20261203.receipt.json).

## Remaining user execution

Run and save both frozen notebook sources from a new kernel in the existing locked environment, as described in [ER-C2-C6-01](execution_requests.md). Capture start/end times, warnings and peak RSS for each run, with the current interpreter and process environment. Use the verified raw data and existing NLTK/model/embedding caches. The C.2 cold MiniLM test has already been verified. The empty raw-destination test has also passed independently of notebook execution. The final Book build is render-only after the refreshed outputs are verified.

The revised README and execution request now record the saved outputs, the passing render, and the remaining clean runs. The updated G5 pointer links the verified pre-run manifest and build receipt. The G5 pointer also links this audit for the current notebook testing and rubric results. The review did not execute cells, build, mutate Git, contact remote services, or modify shared source/checklists.

## Criterion ledger

Checklist SHA-256 cf0ddc1c88d884c02d5f8539bb5b24a30465318821c1b22b1f348b1453e3874d. Rows are from the exact checklist read for this audit. PASS on source, current results, or desktop evidence carries the corresponding scope in the group notes. The ledger leaves shared checkbox state unchanged.

### Rows 1104–1113

Assignment and rubric in docs/preprocessing.md, Part A/B checklists, institutional QA instructions, C.6 rubric matrix and current C4/C5 reviews. This covers task mapping. The remaining C.6 work is explicit below.

- 1104 **PASS** Đọc lại toàn bộ yêu cầu đề bài.
- 1105 **PASS** Đối chiếu checklist Time Series với đề bài.
- 1106 **PASS** Đối chiếu checklist Text với đề bài.
- 1107 **PASS** Đối chiếu checklist Quality & Book với đề bài.
- 1108 **PASS** Kiểm tra đầy đủ các yêu cầu kỹ thuật.
- 1109 **PASS** Kiểm tra đầy đủ các yêu cầu trình bày.
- 1110 **PASS** Kiểm tra các nội dung nâng cao xuất hiện trong rubric.
- 1111 **PASS** Kiểm tra các yêu cầu không có dòng điểm riêng.
- 1112 **PASS** Xác nhận các kỹ thuật được khảo sát đầy đủ hoặc giải thích rõ điều kiện không áp dụng.
- 1113 **PASS** Đảm bảo không còn công việc bắt buộc bị bỏ sót.

### Rows 1129–1131

Quality & Book matrix 1115–1127. Temporal sections 3–6 and Text sections 1–7 carry the saved experiments. C2/C3/C4/C5 local evidence supports documented sources, reproducibility design, Book and report; fresh-running and external deployment are distinct.

- 1129 **PASS** Điền vị trí notebook hoặc chương tương ứng với từng tiêu chí.
- 1130 **PASS** Kiểm tra bằng chứng thực tế cho từng tiêu chí.
- 1131 **PASS** Cập nhật trạng thái sau khi kiểm tra. The G5 pointer links this updated criterion ledger and distinguishes evidenced rubric coverage from pending runtime and handoff checks.

### Rows 1135–1151

Current Temporal has 31 executed counts, 30 cells with outputs, zero error or stderr outputs. Earlier MCP verified complete ordered execution 32–62 before the display-only cf1f4ad8 rerun at 63. Cells: temporal-load (matching CSVs); temporal-date-audit through temporal-eda-target (EDA); temporal-daily, temporal-correction-audit-code, c4-temporal-bulletin-comparison and af93e9da (preparation, interpolation); cf1f4ad8, 9745e057, c_f3573ab95c444d5a945ed976f557d229 and 1351da1c (tested statistics); c4-temporal-leakage-checks/628d0f2a (features); 1f24e9e5 (forecast); d5acb821/c4-temporal-var-diagnostics (Granger).

- 1135 **PENDING USER RUN** Khởi động Jupyter kernel mới. Current Temporal evidence does not establish a new kernel for the exact candidate.
- 1136 **PASS** Chạy notebook từ cell đầu tiên.
- 1137 **PASS** Kiểm tra bước nạp dữ liệu.
- 1138 **PASS** Kiểm tra toàn bộ phần EDA.
- 1139 **PASS** Kiểm tra toàn bộ phần preprocessing.
- 1140 **PASS** Kiểm tra các thực nghiệm thống kê.
- 1141 **PASS** Kiểm tra Feature Engineering.
- 1142 **PASS** Kiểm tra Forecasting.
- 1143 **PASS** Kiểm tra Granger Causality.
- 1144 **PASS** Kiểm tra không có Runtime Error.
- 1145 **PENDING USER RUN** Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước. Fresh-kernel Run All must establish that prior notebook state is unnecessary.
- 1146 **PASS** Kiểm tra các cảnh báo quan trọng.
- 1147 **PENDING USER RUN** Ghi nhận thời gian chạy. There is no retained end-to-end time for this exact revision. MCP exposes only the later cf1f4ad8 timestamp in this session. Record elapsed time during the clean run.
- 1148 **PENDING USER RUN** Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp. No integrated peak RSS is recorded. Capture the new kernel process high-water mark or sample RSS before closing it.
- 1149 **PASS** Kiểm tra kết quả đầu ra.
- 1150 **PASS** Lưu các output cần thiết.
- 1151 **PASS** Ghi nhận kết quả kiểm thử trong [G5](../qa/g5-final.md). The G5 pointer now links this audit, including the current Temporal section tests and saved-output checks. The separate fresh-kernel run and resource measurements remain open.

### Rows 1155–1176

Current Text has 43 execution counts, 39 cells with outputs, and no errors. Saved order includes the loader and all analytical stages. text-load (matching CSVs), text-label-audit/text-lengths/text-word-frequency/text-zipf/c4-text-eda-structure (EDA), 2614d600 and c4-text-normalization-selection (N1), 0a10f5b4 and text-heldout-oov (tokenizers), f4313ed7 (S0), 3a214e6a and c_7cfe114054504b77b602b2f5232bd568 (morphology), d692f770 and c_981a7b27732f4d3d8b6aa42136cb2e6e (traditional geometry), 55e88ab5 and c4-text-semantic-geometry (MiniLM and clustering), 5c67f9bf and c4-text-heldout-evaluation (classification/pipeline). In 55e88ab5, missing IProgress and unauthenticated Hub requests are non-blocking.

- 1155 **PENDING EVIDENCE** Năm ô code EDA đã được chạy lại trực tiếp bằng Python với dữ liệu local. Saved Python-backed notebook outputs and local CSV checks support the EDA. No separate direct-Python log for the named five cells was found. Confirm whether the approved fresh-kernel Run All satisfies this historical check before requesting a second run.
- 1156 **PENDING USER RUN** Khởi động Jupyter kernel mới. Text saved counts include duplicate 3 and no fresh-kernel record for the exact candidate.
- 1157 **PASS** Chạy notebook từ cell đầu tiên.
- 1158 **PASS** Kiểm tra bước nạp dữ liệu.
- 1159 **PASS** Kiểm tra toàn bộ phần Text EDA.
- 1160 **PASS** Kiểm tra Normalization.
- 1161 **PASS** Kiểm tra Tokenization.
- 1162 **PASS** Kiểm tra Stop Words.
- 1163 **PASS** Kiểm tra Stemming và Lemmatization.
- 1164 **PASS** Kiểm tra Vectorization.
- 1165 **PASS** Kiểm tra Cosine Similarity, t-SNE và Silhouette.
- 1166 **PASS** Kiểm tra Sentence Transformer.
- 1167 **PASS** Kiểm tra các thực nghiệm phân loại và phân cụm.
- 1168 **PASS** Kiểm tra đánh giá pipeline tổng hợp.
- 1169 **PASS** Kiểm tra không có Runtime Error.
- 1170 **PENDING USER RUN** Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước. Fresh-kernel Run All must establish that earlier state is unnecessary.
- 1171 **PASS** Kiểm tra các cảnh báo quan trọng.
- 1172 **PENDING USER RUN** Ghi nhận thời gian chạy. Text a51c4a3e times TF-IDF feature extraction only and reports no new MiniLM encode time on cache hit. Record elapsed time of the whole clean run.
- 1173 **PENDING USER RUN** Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp. No integrated peak RSS is recorded. Record it during the clean run using the existing caches.
- 1174 **PASS** Kiểm tra kết quả đầu ra.
- 1175 **PASS** Lưu các output cần thiết.
- 1176 **PASS** Ghi nhận kết quả kiểm thử trong [G5](../qa/g5-final.md). The G5 pointer now links this audit, including the current Text section tests and saved-output checks. The separate fresh-kernel run and resource measurements remain open.

### Rows 1180–1196

Earlier isolated G5 and C.2 installation records support uv sync and locked tooling. g5-clean-book-env-20261202.json records a separate Book-only install and strict render exit 0. Current sha256 of all five raw CSVs matches docs/dataset_snapshot.md. Current loaders import the shared restore module from the matching checkout, and successful output evidences package/resource access. Text 55e88ab5 loads the pinned revision and train cache; c4-text-heldout-evaluation records holdout cache. C.2 documents isolated cold checkpoint retrieval.

- 1180 **PASS** Chuẩn bị môi trường kiểm thử mới trong bản sao cô lập `/tmp/individualproject-g5`.
- 1181 **PENDING USER RUN** Sử dụng đúng notebook, module, config và lockfile ứng viên đã nghiệm thu. Current file hashes match the frozen execution request. Older isolated sync and build do not establish the final notebooks ran in that clean setup.
- 1182 **PASS** Kiểm tra quá trình cài đặt Python và dependencies.
- 1183 **PASS** Cài đặt môi trường theo hướng dẫn README bằng `uv sync --locked`.
- 1184 **PASS** Kiểm tra cấu hình uv và lockfile.
- 1185 **PASS** Kiểm tra cơ chế tải dữ liệu khi chưa có dữ liệu local. The project restore CLI completed with exit 0 against a new empty raw destination. All five restored CSVs match both the checked-in manifest and the current raw files by byte length and SHA-256.
- 1186 **PASS** Tải và sử dụng tài nguyên NLTK local đã ghi trong README.
- 1187 **PASS** Tải và sử dụng revision model đã pin cùng cache embedding hợp lệ.
- 1188 **PASS** Kiểm tra notebook tạo các thư mục cần thiết khi chạy.
- 1189 **PASS** Kiểm tra các đường dẫn tương đối trên cả hai notebook.
- 1190 **PENDING USER RUN** Chạy lại notebook Time Series. Run current Temporal in a fresh kernel with the locked environment and verified raw data.
- 1191 **PENDING USER RUN** Chạy lại notebook Text. Run current Text in a fresh kernel with the locked environment and verified raw data. Existing NLTK, checkpoint and embedding caches are in scope.
- 1192 **PASS** Kiểm tra kết quả thực nghiệm chính.
- 1193 **PASS** Ghi nhận cache warm và giới hạn cold-download trong [G5](../qa/g5-final.md).
- 1194 **PASS** Không còn lỗi môi trường trong lần build.
- 1195 **PASS** Cập nhật README theo trạng thái và lệnh build đã xác minh. README 14–31 reports the current saved outputs, passing report render, and pending clean runs. Its build instructions match the receipt, which used the Book-only dependency group.
- 1196 **PENDING USER RUN** Xác nhận quy trình tái lập trong phạm vi snapshot/caches đã nêu. The current tables and PNGs support output acceptance; repeatability under a clean kernel on the exact source is still open.

### Rows 1206–1222

Current strict render-only build has all four routes and SHA-matched inputs. The current [build receipt](../../../agent_runs/qa/c5-report-render-20261203.receipt.json) records an exit code of 0 and confirms this was an incremental render. The newer README edit touched status text outside the Book source; current Book route inputs are unchanged. Versioned tooling and defaults are documented in README and execution request. The current log does not expose a session token. Earlier G5 execution logs are redacted. The updated notebook/report result pages were inspected separately. Warnings in current log are the template key multiple, unavailable Node localStorage and deprecated url.parse(). No execution flag is used under the current instructions.

- 1206 **PASS** Xác nhận lệnh build phù hợp với phiên bản công cụ đã khóa.
- 1207 **PASS** Kiểm tra cấu hình MyST.
- 1208 **PASS** Kiểm tra mục lục.
- 1209 **PASS** Kiểm tra tất cả file nguồn cần thiết.
- 1210 **PASS** Kiểm tra dữ liệu và tài nguyên bên ngoài; ghi rõ tài nguyên dùng cache.
- 1211 **PASS** Kiểm tra cơ chế thực thi notebook.
- 1212 **PASS** Thực hiện clean build trong thư mục output mới. The current clean receipt records exit 0 for clean --all --yes and the subsequent strict render-only build. All four route JSON files match current source. Saved notebook cells, table MIME and PNG payloads were independently verified.
- 1213 **SUPERSEDED** Build toàn bộ book ở chế độ execute. User requires separate notebook runs and strict render-only Book. This literal execute-build must stay unclaimed and is unnecessary in the approved workflow.
- 1214 **PASS** Kiểm tra exit status của lệnh build. Latest build receipt records observed exec session 25609 and exit status 0, with log and final report hashes matching.
- 1215 **PASS** Kiểm tra log thực thi đã loại token phiên.
- 1216 **PASS** Xác nhận cả hai notebook thực sự được thực thi thành công.
- 1217 **PASS** Kiểm tra không có lỗi runtime bị che giấu.
- 1218 **PASS** Kiểm tra chương báo cáo.
- 1219 **PASS** Kiểm tra và ghi lại các cảnh báo build không chặn.
- 1220 **PASS** Sửa liên kết cấu hình bị stale trong hai checklist.
- 1221 **PASS** Build tĩnh lại sau các cập nhật README/report.
- 1222 **PASS** Lưu bằng chứng build thành công trong `docs/agent_runs/qa/`. docs/agent_runs/qa/g5-final.md links the exact current build log and command receipt. The log and receipt hashes match.

### Rows 1228–1232

Current Book index and INTRO screenshot evidence in C4. README and Book introductory identity match student-confirmed name and MSSV 24127159. The source labels and links are present.

- 1228 **PASS** Kiểm tra thông tin sinh viên.
- 1229 **PASS** Kiểm tra tên đồ án.
- 1230 **PASS** Kiểm tra mục tiêu và phạm vi.
- 1231 **PASS** Kiểm tra mô tả dataset.
- 1232 **PASS** Kiểm tra liên kết nguồn dữ liệu.

### Rows 1236–1241

Exact current Temporal route, 76 formulas and 15 byte-matching PNGs. Saved arrays, statistics and decisions cross-checked in current C.4 and C.5 audits. Desktop C4 Iterations 39–42 show updated figures, split stationarity tables and horizontally scrollable wide tables.

- 1236 **PASS** Kiểm tra nội dung notebook đã qua QA.
- 1237 **PASS** Kiểm tra công thức được build.
- 1238 **PASS** Kiểm tra bảng thống kê.
- 1239 **PASS** Kiểm tra biểu đồ PNG đã xuất.
- 1240 **PASS** Kiểm tra kết quả thực nghiệm.
- 1241 **PASS** Kiểm tra nhận xét và quyết định.

### Rows 1245–1253

Exact current Text route, 39 formulas, 14 byte-matching PNGs. Word cloud c4-text-eda-structure, Zipf text-zipf, traditional t-SNE c_981a7b27732f4d3d8b6aa42136cb2e6e, embedding c4-text-semantic-geometry and classification c4-text-heldout-evaluation. Current C.4 desktop table and image checks and C.5 numerical results audit are retained.

- 1245 **PASS** Kiểm tra nội dung notebook đã qua QA.
- 1246 **PASS** Kiểm tra công thức được build.
- 1247 **PASS** Kiểm tra bảng thống kê.
- 1248 **PASS** Kiểm tra Word Cloud trong output PNG.
- 1249 **PASS** Kiểm tra biểu đồ Zipf.
- 1250 **PASS** Kiểm tra các bảng so sánh preprocessing.
- 1251 **PASS** Kiểm tra t-SNE và biểu đồ embedding.
- 1252 **PASS** Kiểm tra kết quả phân loại và phân cụm.
- 1253 **PASS** Kiểm tra nhận xét và quyết định.

### Rows 1257–1264

C.5 final report verification checked the current hash and desktop screenshots. Report HTML has 16 tables, five Mermaid entries in AST including the three pipelines, and no KaTeX parse errors. Discussion, conclusions and references remain in the built route.

- 1257 **PASS** Kiểm tra cấu trúc báo cáo.
- 1258 **PASS** Kiểm tra các bảng tổng hợp.
- 1259 **PASS** Kiểm tra Decision Log.
- 1260 **PASS** Kiểm tra ba sơ đồ pipeline trong AST MyST.
- 1261 **PASS** Kiểm tra nội dung thảo luận.
- 1262 **PASS** Kiểm tra hạn chế.
- 1263 **PASS** Kiểm tra kết luận.
- 1264 **PASS** Kiểm tra tài liệu tham khảo.

### Rows 1268–1277

Current four routes and nav are reachable in existing desktop evidence. Parsed current HTML finds 54 unique local target files, 234 distinct page/target/fragment references with 115 fragment-bearing and no missing file or fragment. The 53 in the checklist is the historical count. Exact notebook MIME PNGs match all 29 files; notebook page JSON contains all 31/43 executable code nodes and 65/119 MIME output nodes. Both math annotation multisets match the source AST. Desktop C.4 evidence verifies three Temporal and five Text wide tables can scroll with all rightmost columns visible. Narrow/mobile acceptance is outside the current user scope.

- 1268 **PASS** Kiểm tra mục lục và bốn route.
- 1269 **PASS** Kiểm tra liên kết giữa các chương.
- 1270 **PASS** Kiểm tra 53 đường dẫn nội bộ; không có đường dẫn thiếu.
- 1271 **DEFERRED EXTERNAL** Kiểm tra mọi liên kết ngoài bằng trình duyệt; build phân giải các DOI chính đã qua. 42 distinct external hrefs in current HTML. Six DOIs resolved during build. No claim of direct browser review of all external links; GitHub/Moodle are user-deferred.
- 1272 **PASS** Kiểm tra AST/cấu trúc công thức LaTeX trong build.
- 1273 **PASS** Kiểm tra trực tiếp bảng rộng và bố cục responsive trong browser.
- 1274 **PASS** Kiểm tra 29 ảnh PNG và asset tham chiếu có mặt.
- 1275 **PASS** Kiểm tra notebook cells và outputs được đóng gói trong HTML.
- 1276 **PASS** Kiểm tra không còn placeholder/TODO ảnh hưởng yêu cầu.
- 1277 **PASS** Kiểm tra khả năng đọc và điều hướng trực tiếp trên browser.

### Rows 1281–1292

Snapshot/published dimensions agree in README, Book intro, saved loaders and report. Current C.5 review cross-checked each reported result against saved cells. Report 4315ec3e differs from numerically audited a8e6f354 only by three Mermaid orientations.

- 1281 **PASS** Kiểm tra số liệu dataset trong README.
- 1282 **PASS** Kiểm tra số liệu dataset trong trang giới thiệu.
- 1283 **PASS** Kiểm tra số liệu dataset trong notebook.
- 1284 **PASS** Kiểm tra số liệu dataset trong báo cáo.
- 1285 **PASS** Đảm bảo các số liệu trên nhất quán.
- 1286 **PASS** Đối chiếu các bảng kết quả trong báo cáo với notebook.
- 1287 **PASS** Đối chiếu các kết luận trong báo cáo với kết quả thực nghiệm.
- 1288 **PASS** Kiểm tra thuật ngữ giữa các chương.
- 1289 **PASS** Kiểm tra Decision Log.
- 1290 **PASS** Kiểm tra sơ đồ pipeline.
- 1291 **PASS** Kiểm tra cấu hình thực nghiệm được báo cáo chính xác.
- 1292 **PASS** Kiểm tra các hạn chế được trình bày trung thực.

### Rows 1296–1310

Read-only git status and history on submission-staging show a dirty worktree and HEAD 1b2305060734ac10bf1bb967f51bf4a99d80448d; git diff --check is clean on the tracked worktree diff. Raw data/cache are ignored and git ls-files data shows only .gitkeep placeholders. A bounded credential-pattern scan of 95 current product and QA text files found no matches. Lockfile, MyST source, notebook files and docs exist. No remote check or git mutation.

- 1296 **PASS** Kiểm tra git status và ghi nhận worktree còn dirty từ trước.
- 1297 **PASS** Kiểm tra các thay đổi sau nghiệm thu.
- 1298 **PASS** Kiểm tra không có dữ liệu thô dung lượng lớn bị thêm ngoài ý muốn.
- 1299 **PASS** Kiểm tra không có credentials trong các nguồn/log QA đã lưu.
- 1300 **PASS** Kiểm tra không thiếu dependencies.
- 1301 **PASS** Kiểm tra không thiếu mã nguồn.
- 1302 **PASS** Kiểm tra không thiếu notebook.
- 1303 **PASS** Kiểm tra không thiếu tài liệu.
- 1304 **PASS** Kiểm tra không thiếu cấu hình book.
- 1305 **PASS** Kiểm tra README đã cập nhật. Current README SHA 7a1b28561acf… gives the correct saved counts, newer render evidence and pending fresh-kernel status.
- 1306 **PASS** Kiểm tra lịch sử commit và branch nền.
- 1307 **PENDING HANDOFF** Commit các sửa đổi cuối cùng của Part C. No final Part C commit exists in the local branch. Commit at the authorized handoff after candidate checks.
- 1308 **PASS** Xác định ứng viên nghiệm thu qua source hashes trong [G5](../qa/g5-final.md). The G5 pointer links the pre-run candidate manifest. All 18 source hashes match the worktree. This identifies the candidate and leaves final clean-run acceptance open.
- 1309 **PENDING HANDOFF** Xác nhận cả hai notebook trong commit bàn giao có đầy đủ output đã lưu và các kết quả khớp với báo cáo. Worktree outputs match the report. No handoff commit contains them yet; verify the actual commit blobs after saving the clean runs.
- 1310 **PENDING HANDOFF** Chuẩn bị phiên bản này để chuyển sang Part D; commit/push còn chờ quyền. Record clean runtime, freeze outputs, and form the authorized handoff candidate. Remote deployment and submission remain deferred.

## Outcome

133 of 151 criteria have passing evidence. The G5 link closed rows 1131, 1151 and 1176. The verified clean-render receipt closed row 1212 for this saved candidate. The empty-destination restore closed row 1185. The ledger names remaining user execution, documentation, external scope and handoff individually. The updated saved outputs and desktop render evidence do not need to be repeated merely to decide the already supported checks.

## Latest user-saved Text run — 03/12/2026

The user ran and saved all 43 current Text code cells in order. MCP observed the `IndividualProject (3.12.x)` kernel idle with a clean notebook buffer and no error cells. Execution counts run from 10 through 52, so this was a complete ordered run in an existing kernel, not a fresh-kernel run. Cell source, IDs and Markdown match HEAD; the file changes contain refreshed execution metadata and outputs. The prior clean execute build also passed; its saved Text source differs only in the cell that prints cache paths.

QA checked the loader output (45,000 train and 15,000 validation rows), the pinned MiniLM revision and cache status, both tokenizer OOV tables, and the held-out F1 comparison. The OOV counts match the report. Held-out Macro F1 is 0.6893 for E0, 0.7606 for E1 and 0.6819 for E2; the per-class E1 gains match the report. There are no cell errors. The four cells without output are imports or audit-data assignments.

One `tqdm` warning frame exposed the machine-specific `.venv` path. QA replaced only that path with `[local path omitted]`; the warning and other output remain. The original output text hash and redaction scope are in the run receipt. The warnings about missing IProgress and unauthenticated Hub requests are non-blocking. Render-only workflow run [47128381945](https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io/actions/runs/47128381945) succeeded on commit `7708a5b`. All four public routes returned HTTP 200. The 15 Temporal and 14 Text PNGs match the saved notebook images in order and SHA-256; the Text route includes the current F1 values and path-redaction marker, with no personal absolute path.

## C.7 source and report follow-through

The C.6 audit supplies evidence for these related C.7 rows. This list does not claim final integration acceptance.

- 1347 Các quyết định quan trọng có bằng chứng hỗ trợ. C.5 verified the notebook-backed decision evidence.
- 1369 C.4 hoàn thành ở build local. C.4 local Book evidence is complete in the approved desktop scope. Its remaining GitHub Pages settings check concerns the deferred remote deployment.
- 1375 Mục lục và liên kết nội bộ hoạt động đúng trong artifact. All four current routes match source. The HTML sweep found 54 local targets and 234 page-target-fragment combinations, with zero missing.
- 1376 Cách trình bày nhất quán theo kiểm tra output. Current C4 desktop inspection passed table scrolling, figures and 115 inline equations. Current C5 desktop diagrams are readable.
- 1381 Báo cáo tổng hợp đầy đủ các kết quả trọng yếu. The 277/277 C.5 audit covers all main results.
- 1382 Có phân tích so sánh giữa các kỹ thuật. The comparisons in report sections for both modalities match saved tables.
- 1383 Có thảo luận thống kê và thực nghiệm. Report groups stationarity, anomaly, forecast and text diagnostics with the limitations of each.
- 1384 Có tổng hợp các quyết định tiền xử lý. The consolidated decision log matches the saved protocol and metrics.
- 1387 Có kết luận trả lời câu hỏi nghiên cứu. Report conclusions answer the research questions within the verified snapshot and splits.
- 1388 Báo cáo nhất quán với notebook theo QA G5. G5 now links the C.5 audit for the exact report and notebooks.
- 1397 Rubric Coverage Matrix được kiểm tra. The current C.6 ledger and linked C.5 audit cover all rubric rows. Runtime and external acceptance are listed as distinct pending work.


Row 1398 has passing static-artifact evidence and positive desktop browser evidence. Its frozen statement that browser UI is unverified predates the desktop check. Keep rows 1355, 1392–1395 and 1399 open for the clean-run/final-candidate evidence. The execute-build portion of row 1396 is superseded by the user’s render-only workflow. Final Part C and Part D handoff remain open.

## Current clean render evidence

The [command receipt](../../../agent_runs/qa/c6-clean-render-20261203.receipt.json) records exit 0 for cleaning all generated output and for the strict render-only build. Its recorded [log](../../../agent_runs/qa/c6-clean-render-20261203.log) matches SHA-256 9c4be66ee0e93afc9d776cd9baf3d17bc200a778029763137976e2b1c28dfdb4. All four fresh route JSON files match the exact current source SHA-256 values. Temporal packages 31 exact code strings, 34 exact DataFrame HTML payloads and 15 byte-identical PNGs. Text packages 43 exact code strings, 70 exact DataFrame HTML payloads and 14 byte-identical PNGs. No KaTeX error marker appears on any of the four pages. This build used the saved outputs. The pending fresh-kernel runs will produce a successor build candidate.

## Empty raw destination

The [restore receipt](../../../agent_runs/qa/c6-empty-raw-restore-20261203.receipt.json) records exit 0 from the project CLI against a new temporary destination. I verified all five resulting CSVs against the byte lengths and SHA-256 entries in the snapshot manifest and against the five in-use raw CSVs. This establishes data preparation from an empty raw destination. The C.6 notebook runs may use the verified existing snapshot.
