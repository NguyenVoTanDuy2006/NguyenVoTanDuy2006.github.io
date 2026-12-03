# C.4 current-state reconciliation — 2026-12-03

**Trạng thái cuối: PASS, 103/103 tiêu chí.** Các kiểm tra trình bày desktop vẫn đạt; QA đã xác nhận thêm cấu hình GitHub Pages bằng API và theo dõi lần deploy thành công. Những iteration bên dưới lưu lại trạng thái của các revision cũ.

## Candidate evidence at Iteration 38 (historical)

| File | SHA-256 / observation |
|---|---|
| `docs/Quality&Book.md` | `3c600d33caedf00287af1b142d65f9cbe83806a6f31444bddf49e68b21c8f8fa`; only checkbox markers changed; criterion wording is unchanged |
| `book/index.md` | `ad8a605ae7c7ef88357eae888fc3b714d2a029f95a97fe752f2e5fe9259b16fc` |
| `book/report.md` | `0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749` |
| Text notebook | `d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e`; 43 code cells, 39 with output; only Markdown note `273d5970` changed since QA verified both p-value tables |
| Temporal notebook | `b2871c79dce2bfe3a5983bfe5ce494a81a8a5ba545fefefeb5ca5d80f1f12762`; 31 code cells; `cf1f4ad8` has saved output at execution count 63 |
| C.4 QA report | Updated through Iteration 42 |

The report revision changes only the Text status and replication workflow paragraphs (`book/report.md:84,272`): the user saves outputs from both notebook runs, then builds the Book in render-only mode. No numeric or scientific claim, external link, or reviewed term changed. C.4.4 and C.4.5 remain PASS_STATIC.

## C.4.4 — Navigation & Cross-references

**PASS_STATIC.** A balanced parser found 32 unique external Markdown targets across the Book sources, referenced 59 times. GET responses were 19×200, 11×403, one connection reset, and one DNS error. QA manually corroborated the blocked destinations through publisher metadata, official search results, or page content. Crossref matched all five DOI records; official Statistics Sweden results matched the STL paper and cited PDF. The checks also covered the Kaggle dataset/version pages, GitHub repositories and commit anchors, MoD bulletins, KMU, Ukrinform, ArmyInform, Pravda, ZSU, Stack Overflow licensing, Creative Commons, Kaggle CLI, Hugging Face revisions, ACL Anthology, and arXiv. The 403 and transport errors were not treated as evidence of broken targets by themselves.

The three C.4.4 source-link markers are now checked. The source destinations and labels match. A final rendered-page navigation check remains part of the later Book build review.

## C.4.3 — Image and resource paths

**PASS_STATIC.** QA confirmed all four MyST routes point to existing sources and all 14 local Markdown/resource links across the four Book sources resolve. No Markdown image directives or linked image files appear; the figures currently saved in notebooks are embedded PNG outputs, with no file-backed image path in the source. Visual presentation still needs review after the user saves final outputs and the Book is rendered. This criterion is checked in the checklist.

## C.4.7 — Captions and descriptions for important tables

**PASS_STATIC.** QA found a nearby introduction or interpretation for the important report tables and notebook outputs. The decision summary is self-describing through its headers and row labels. Table rendering, p-value formatting, width, readability, and agreement with final results remain open for output and render review. This criterion is checked in the checklist.

## C.4.5 — Language & Terminology

**PASS_STATIC.** The index explains EDA at first use. The report expands TF-IDF, t-SNE, percentile 95, BPE, BoW, SVD, MAD, MI, Macro F1, BH, POS, and other reviewed terms. The Text notebook explains BPE, POS, and CSR in Markdown. QA found no substantive prose defect in the reviewed passages.

## Current checklist state

Quality & Book has 597/880 checked markers. C.4 has 96/103 checked markers and 7 open, distributed as follows:

- C.4.3: 1 open. GitHub Pages settings need repository confirmation; the local Time Series route passed.
- C.4.6: 0 open. Both formula markers passed the current rendered HTML audit.
- C.4.7: 3 open. QA passed the current display-code review; outputs for both Temporal stationarity tables still need user execution. Table width and readability need browser review; report traceability passed.
- C.4.8: 1 open. QA passed the current source fixes for date ticks, legends, and line styles. New PNGs and rendered-Book readability remain pending. Style, color distinction, size consistency, and figure captions have prior evidence.
- C.4.9: 2 open. The important-output marker remains open because five edited Temporal outputs were cleared; convenient reading awaits visual review.

QA verified Text p-value outputs at execution counts 5 and 9: positive values use scientific notation and underflow displays `<5e-324` in HTML and plain text. Temporal uses one copy-only formatter for both stationarity tables; it labels library-returned zero as `Dưới miền xấp xỉ` and attaches KPSS bounds to the p-value cells. The underlying numeric results and Granger eligibility checks remain unchanged. Text counts are not a clean sequence 1–43. The five revised Temporal cells have no saved output/count. Both notebooks need a final fresh-kernel run, then QA can inspect outputs and the render-only Book build.

The normalized checklist content hash remains `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`, so criterion wording and order are unchanged. No checklist markers changed through Iteration 38. C.4 remains **PREPARATORY / NOT ACCEPTED** until both notebook runs and the current Book render are reviewed.

## Remaining-work difficulty and order

The source review and static fixes for C.4.6–C.4.8 are recorded above. The five changed Temporal cells need user-generated output. Then QA must inspect the outputs and the current render-only Book build.

1. Run all 31 Temporal and 43 Text code cells in order from fresh kernels and save both notebooks. Confirm Temporal labels library-returned zero as `Dưới miền xấp xỉ`, shows KPSS `<`/`>` bounds in the p-value cells, and produces the three corrected figures.
2. Have QA review the saved outputs, then rebuild all four Book routes in render-only mode. Inspect table width/readability and figure readability in the rendered pages.
3. Confirm GitHub Pages settings when the user resumes release work. The local workflow is already reviewed; only the repository setting remains.

Text p-value output review still applies because the latest Text change only updates Markdown cell `273d5970`; its 39 saved code outputs remain intact. Temporal's display and figure code has passed static QA, but five changed cells need user-generated outputs. After both fresh-kernel runs are saved, QA will inspect them and build the Book without `--execute`.

## Iteration 38 — kiểm định lại C.4.7 và C.4.8, 03/12/2026

QA độc lập kiểm tra lại hai nhóm tiêu chí trên đúng source hiện tại. Hai bảng p-value Text vẫn có p-value dương ở dạng khoa học, bốn giá trị dưới ngưỡng mỗi bảng hiển thị `<5e-324`, và không có p-value thô bằng 0. Hai bảng Temporal đã có formatter đúng trong source, nhưng `cf1f4ad8` và `d5acb821` chưa có output hoặc execution count. Tiêu chí p-value toàn Book vì vậy còn chờ output Temporal.

Độ đọc và độ rộng của bảng vẫn chưa được nghiệm thu: ảnh chụp trang hiện tại chỉ cho thấy phần giới thiệu và mục lục, chưa có bảng để kiểm tra. Cả ba hình Temporal vừa sửa (`97a21168`, `c1bad3e2`, `1f24e9e5`) cũng chưa có output; bản build hiện tại chứa 12 ảnh Temporal và 14 ảnh Text. Chưa đủ bằng chứng để nghiệm thu độ đọc của bảng hoặc hình trong Book. QA không tìm thấy lỗi source mới trong các phần đã sửa. Checklist giữ nguyên ở 597/880 tổng marker và C.4 là 96/103; không đổi nội dung hoặc trạng thái marker.

Để đóng C.4.7–C.4.8, người dùng cần chạy và lưu hai notebook theo Execution Request `ER-C2-C6-01`. Sau đó QA sẽ kiểm tra output Temporal, tạo build sạch ở chế độ render-only và xem bảng/hình trên cả chiều rộng desktop lẫn hẹp.


## C.4.8 — Captions for important figures

**PASS_STATIC.** QA found nearby explanatory Markdown for the main figures in both notebooks. The Text plot in cell `d692f770` has no separate lead-in, but repeats measurements already shown in the preceding table and serves as a supporting plot. Figure readability in the rendered Book remains open.


## Latest output and source reconciliation — Iteration 22

The user-run Text and Temporal outputs were verified on the pre-visual-fix revisions. Text output was saved from a fresh kernel, uses code hash `63121659bf4ad136b82396264b97fac1d380c96ec2f47192c74bb9450d6d3ff9`, and remains valid after Markdown-only interpretation edits. Temporal code hash `fc967cffb7c4608e468b8b5dc0546399e9a83353bf3e09cb13d800c1ee20af1b` contains two changed plot cells; only their outputs were cleared. All other saved Temporal results remain intact.

QA has ticked the C.4.9 result-comments criterion. Current checklist totals are C.4 89/103 and Quality & Book 590/880. The normalized criterion-content hash remains `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`. The remaining C.4.8 color, size, style and Book-readability checks await the updated outputs and render.

## Iteration 23 live execution observation

MCP reports a clean kernel state (idle, generation 2) and a dirty notebook buffer. The two revised cells succeeded at execution orders 20 and 24 and emitted images. Main's visual check found the MCAR date labels readable and the decomposition phase chart legible at phases 1–7. The saved notebook on disk remains the pre-execution file with both outputs empty, so runtime acceptance and checklist updates remain pending until the user saves.

## Iteration 24–25 current checks

Main reviewed a contact sheet of 15 Temporal figures (including the two live images) and 14 saved Text figures. The two revised Temporal plots are readable at notebook size; Book-width readability still needs a current render. The VS Code buffer remains dirty, while the saved file has SHA-256 `f15f38fd333ca36995c307839faabd88dd255d9770b14262667ac41ab13a31db`; neither revised cell has saved output or an execution count. A rerun is unnecessary if the live results remain present.

For C.4.7, the saved Text outputs in `text-lengths` and `c4-text-eda-structure` show some p-values as `0.000000e+00`. The explanation in Markdown cell `273d5970` is separated from those tables, so the p-value presentation criterion remains open. Checklist wording and markers were not changed during Iterations 24–25.

## Iteration 27 source check

QA independently passed the Text p-value formatter in source. It formats copies, preserves numeric tables, and places the explanation beside both result tables. The outputs and execution counts for the two changed cells are cleared, so C.4.7 still needs user-generated output before acceptance. The current Text source hash is `42dc1b4697c9213e97ff4820269ce3b5f511d6f815e2ce5902741f6966de361b`.

## Iteration 28 buffer check

The stale Text buffer is dirty but inactive. A full source comparison found differences only in `text-lengths-title-description`, `text-lengths`, `c4-text-eda-structure-intro`, and `c4-text-eda-structure`; no other cell source differs. The buffer still carries the former p-value outputs. Do not save it over the current on-disk notebook; reopen the disk file before the final run.

## Iteration 29 live execution check

MCP now reports all 31 Temporal code cells succeeded in execution order 1–31, with 30 cells containing output and no errors. Source fingerprints match the saved file across all 96 cells. The current editor buffer is dirty, so save it before treating the output as persisted evidence. No Temporal rerun is needed while that buffer remains unchanged.

The inactive dirty Text buffer ran 43 cells in order, but its source differs from the current file in the four cells listed above and it retains `0.000000e+00` p-values. That run does not verify the current Text candidate. Reopen the on-disk revision and run the full notebook before output review. C.4.8 remains open for size consistency and readability in the rendered Book; no checklist markers changed in this iteration.

## Iteration 30 size review

Independent QA found no source change necessary to make the figure sizes consistent. Text's narrowest saved PNG, `f4313ed7` at 630 × 470 px, is a simple two-bar comparison; its pixel area is close to the 790 × 390 px label-audit plot, and its labels are clear. Temporal's 3 × 4 figures and the revised multi-panel plots use sizes that fit their layouts. The size criterion can be ticked after the current Temporal run is saved. Book-page readability still needs the render from the current outputs. No checklist markers changed.

## Iteration 31 saved-run verification

QA checked the saved Temporal notebook at SHA-256 `1e4f5659809d31e2d7075eda26f7c1afabad9aab9995d9e10df06270e81b7555`. All 31 code cells have counts 1–31; 30 have outputs; there are no error outputs. MCP reports `dirty=false`, kernel idle, and all source fingerprints match the on-disk cells. The two revised figures are saved and visually legible at notebook size. The size-consistency marker is now checked. Book-page readability remains open pending a render of the current candidate.

## Iteration 32 C.4.6–C.4.8 quick review

QA confirmed that C.4.6 still has two open render checks: inline formula display and errors in rendered formulas. C.4.7 still has four open checks: p-value display, web readability, table width/cropping, and alignment with experiment results. The current Text file at `42dc1b4697c9213e97ff4820269ce3b5f511d6f815e2ce5902741f6966de361b` has no saved output/count for `text-lengths` or `c4-text-eda-structure`. MCP exposes an inactive dirty buffer with old zero-valued p-value output, which does not match the on-disk source. C.4.8 has one open check: readability in the rendered Book. QA found no additional marker ready to tick.

## Iteration 34 — current output and render-only build

The current Text file is SHA-256 `e0d2f38dcadee9d9993403b3899502ff95ab723aefd775b50426e32438b9889b`. Independent QA verified both saved p-value tables in HTML and plain text at counts 5 and 9. The outputs contain scientific notation for positive values and `<5e-324` for underflow; they contain neither `0.000000e+00` nor cell errors. Main ticked only the matching C.4.7 marker.

The render-only command `uv run --locked jupyter book build --html --strict` exited 0 and produced the four configured HTML routes. No `--execute` flag was passed, and the CLI help reports that execution is off by default. The build logged three non-blocking warnings: the template ignored its `multiple` option key, Node reported unavailable `localStorage`, and Node reported deprecated `url.parse()`. Browser access was unavailable, so visual checks remain pending. Text counts are present but not sequential from 1–43; final C.6 execution remains open.


## Iteration 39 — output check for `cf1f4ad8`, 03/12/2026

The user ran and saved `cf1f4ad8` at execution order 63. It produced the p-value table, test-statistic table, lag/bandwidth table, and transformation summary with no error. Positive p-values use scientific notation, PP zeros display as `Dưới miền xấp xỉ`, and KPSS bounds appear beside their values. The source fingerprint matches the reviewed source. This evidence closes the C.4.7 p-value-formatting criterion.

The current Temporal notebook SHA-256 is `b2871c79dce2bfe3a5983bfe5ce494a81a8a5ba545fefefeb5ca5d80f1f12762`. The kernel is idle, but execution count 63 does not establish a fresh-kernel full run. The C.4.7 web-readability and table-width criteria still need the render-only Book review. C.4 is now 98/103 checked; Quality & Book is 599/880. No checklist wording changed.


## Iteration 40 — xác nhận bảng C.4.7 trên desktop, 03/12/2026

Render-only build đạt exit code 0 và tạo đủ bốn route. QA xem cell `cf1f4ad8` ở viewport 1440 × 1100: bốn bảng rộng 589/645, 431/645, 422/645 và 645/645 px; trang không tràn ngang. Bảng và hàng cuối hiển thị đầy đủ. Hai tiêu chí độ đọc và độ rộng của C.4.7 đã được tick dựa trên ảnh [bảng kiểm định](../../../agent_runs/qa/c4-iteration40/temporal-stationarity-tables-desktop.png) và [bảng thống kê biến đổi](../../../agent_runs/qa/c4-iteration40/temporal-transformation-summary-desktop.png).

Quality & Book hiện có 601/880 mục đã tick; C.4 có 100/103. Chưa có bằng chứng chạy đủ cả hai notebook từ kernel mới; lượt render này chỉ xác nhận output hiện tại của source đang lưu.


## Iteration 41 — cập nhật C.4.7 và C.4.9, 03/12/2026

QA rà hai trang sau render-only build: 40 bảng và 15 ảnh trên Temporal; 74 bảng và 14 ảnh trên Text. Các ảnh tải đầy đủ; KaTeX không báo lỗi. Tiêu chí C.4.9 về sự hiện diện của bảng/hình quan trọng đã được tick.

Kiểm tra toàn trang phát hiện các bảng rộng 1299 px và 843 px trong vùng nội dung 645 px; chúng dựa vào cuộn ngang. QA mở lại hai marker độ đọc/độ rộng C.4.7, vì ảnh Iteration 40 chỉ kiểm tra bảng trong `cf1f4ad8`. C.4.9 về độ đọc thuận tiện vẫn mở. C.4 hiện 99/103; Quality & Book 600/880. Notebook không cần chạy lại ngay cho phần kiểm tra layout; lượt chạy sạch cả hai notebook vẫn thuộc C.6 cuối.


## Iteration 42 — xác nhận cuộn bảng C.4.7 và độ đọc C.4.9, 03/12/2026

QA đo tám bảng rộng ở hai route. Cả ba bảng Temporal và năm bảng Text có vùng `overflow-x` cuộn tới cuối; ảnh xác nhận các cột phải đọc được. Hai trang có body width bằng viewport desktop 1428 px. Tất cả 15 ảnh Temporal, 14 ảnh Text tải được; 76 và 39 công thức KaTeX không có lỗi. Người dùng xác nhận cuộn ngang là chấp nhận được. QA đóng hai marker C.4.7 và marker C.4.9 về độ đọc kết quả.

Quality & Book hiện 603/880; C.4 là 102/103; C.4.7 và C.4.9 đều hoàn tất. Mobile được bỏ qua theo yêu cầu. Hai notebook vẫn cần lượt chạy sạch cuối và render tích hợp cho C.6.

## Kiểm tra cấu hình Pages và artifact công khai — 03/12/2026

GitHub API xác nhận Pages dùng GitHub Actions, nguồn là `main:/`, deployment đang ở trạng thái `built` và HTTPS được bật. Workflow run `47091931526` kết thúc `success` trên commit `74041adf718dee18bb4cfca67514437363178f8f`. QA mở trang chủ cùng ba route nghiên cứu trên browser ở desktop 1440 × 1100; tất cả tải đúng nội dung, trang không tràn ngang, và 29 ảnh trên hai notebook route đều tải đủ. Chi tiết route nằm trong [production audit](D3_public_routes_browser_audit_20261203.json).

Tiêu chí dòng 582 về thiết lập Pages đã đạt. C.4 hiện **PASS, 103/103**. Các tiêu chí mobile tiếp tục được bỏ qua theo lựa chọn của người dùng.
