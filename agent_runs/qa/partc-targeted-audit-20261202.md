# Part C Targeted Audit — 2026-12-02

**Verdict: PARTIAL PASS for the rows reviewed.** This is a read-only review of C.1.2, C.2.1, and C.3.2–C.3.5. It does not claim full Part C completion or READY_FOR_RELEASE. No checklist or product files were edited, and no notebook or build was run.

## Candidate and evidence identity

| File/evidence | SHA-256 |
|---|---|
| `README.md` | `b93d039513ad570910caca7a359a3279f87ddac57900c3993f8f44712313a40b` |
| `pyproject.toml` | `7d98c38a7976e63149b404e423ce5ea5b317a78223f007f2ce713dd5d45ba88a` |
| `uv.lock` | `5f87bebc47ead8b80919bda0fe831606934f1116700d42c34556e78f7d0fad44` |
| `src/individualproject/text/preprocessing.py` | `1f47195c9947046f58587a90b5379897611b242a420d6791e6f2628657071834` |
| `src/individualproject/text/semantic.py` | `53343a9fb0ebf4676cd4980f2bbe0f44f2ac23bc901752b87fe19e32271580a3` |
| `scripts/restore_data.py` | `2f21462d3abbc38794bcc2da65c0e77f7651ead3a3135a2ac36e79cc7022624a` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| `docs/Quality&Book.md` after Main's checkbox-only updates | `6d2987ebf113e3a1551edc800aaf1eef9470cff7c6eb97d2c2075acd5a656244` |
| Current standard render-only build log | `agent_runs/qa/g5-render-only-build-20261202-final-candidate.log`, `c0780a8bdbb5a258ab2301f2dbdf5cfcfafad35990a352dd53ba7dc919cd49e6` |
| Isolated Book-only build log | `agent_runs/qa/g5-clean-book-current-20261202.log`, `acec27b373c4c48913e6206258a3c21f11c26102ca2942a0da33d3472f0b8a5d` |

The root and `docs/agent_runs/qa/` manifests matched at SHA-256 `a07159d8b2dc9e063b094dcddd150468943d4b924ce0e8083ac53e8e489a4597` before Main's checkbox-only updates and this final report edit. The current checklist hash is recorded above. Main must refresh and recheck both manifests after this report is final. The current final-candidate log has hash `c0780a…` and shows four routes with no `--execute`. The separate isolated Book-only log also shows four routes and no `--execute`; neither establishes a clean notebook execution. Main ran the latest build after changing README's tree; QA reviewed the README/tree read-only.

## Checklist row review

### C.1.2 Code Documentation — checklist lines 59–68

| Line | Checklist item | Status | Evidence and remaining work |
|---:|---|---|---|
| 59 | Giải thích mục đích của từng nhóm code cell. | EVIDENCED | Both current G4-reviewed notebooks group code under explanatory Markdown sections. Exact notebook hashes above match G4 evidence. |
| 60 | Bổ sung chú thích cho các đoạn code có logic phức tạp. | CONDITIONAL | `preprocessing.py` explains parser edge cases around lines 106–107 and parse-before-lowercase at line 138. `semantic.py` still does not explain why its chunk/batch constants were chosen. |
| 61 | Bổ sung docstring cho những hàm quan trọng. | EVIDENCED | Read-only AST audit found docstrings on all 31 functions/methods in both Text modules and `restore_data.py`. Main has checked this row. |
| 62 | Mô tả đầu vào và đầu ra của các hàm xử lý chính. | PARTIAL | Docstrings explain purpose and usually the result, but important contracts are not explicit throughout: e.g. `encode_minilm` does not document the returned matrix/timing shape, and several helpers do not state argument shape/type or edge behavior. Add concise input/output descriptions to public processing helpers before calling the row complete. |
| 63 | Giải thích các tham số ảnh hưởng đến kết quả. | GAP | The code still has unexplained operational constants: `BATCH_SIZE=64`, the `12_000`/`6000` embedding partition, and tokenizer batch `256` in `semantic.py`; `restore_data.py` uses 1 MiB chunks and a 60-second timeout. Distinguish memory/network safeguards from experiment parameters and state their rationale. |
| 64 | Giải thích những quy tắc xử lý dữ liệu đặc thù. | EVIDENCED | Parser raw-text fallback and code-region handling are described in function/method docstrings and notebook discussion. |
| 65 | Giải thích những quyết định có thể gây thay đổi dữ liệu. | EVIDENCED | Notebook discussion and preprocessing helpers describe normalization and technical-token preservation; no contradiction found. |
| 66 | Đảm bảo chú thích phản ánh đúng cách code hoạt động. | EVIDENCED | Scoped comparison of helper docstrings with implementation found no mismatch. |
| 67 | Loại bỏ mô tả dư thừa hoặc lặp lại nội dung code. | NO CONTRADICTION FOUND | No obvious redundant descriptions found in the scoped source/docstring pass. |
| 68 | Thống nhất thuật ngữ giữa hai notebook. | NO CONTRADICTION FOUND | No obvious mismatch found in the scoped cross-notebook pass; this was not a full editorial review of every Markdown cell. |

The source changes materially improve C.1.2: all functions/methods now have docstrings. Lines 62–63 remain the documentation items that prevent treating the section as wholly complete.

### C.2.1 Environment Management — checklist lines 204–215

| Line | Checklist item | Status | Evidence and remaining work |
|---:|---|---|---|
| 204 | Xác định phiên bản Python được hỗ trợ. | EVIDENCED | `pyproject.toml` requires Python `>=3.12`; `.python-version` is `3.12`. |
| 205 | Khai báo đầy đủ dependencies của Time Series. | EVIDENCED | AST imports from the Time Series notebook map to declared packages. |
| 206 | Khai báo đầy đủ dependencies của Text. | EVIDENCED | AST imports across Text notebook/modules map to declared packages, including `IPython`→`ipython`, `sklearn`→`scikit-learn`, `sentence_transformers`→`sentence-transformers`, `filelock`, and `threadpoolctl`. |
| 207 | Khai báo dependencies phục vụ Jupyter Book/MyST. | EVIDENCED | `jupyter-book` is declared in the `book` dependency group. |
| 208 | Kiểm tra sự tương thích giữa các thư viện. | EVIDENCED on the current platform | Current Text MCP run executed 25/25 cells and Temporal sequential run executed 26/26 cells without errors; their saved run evidence matches the current notebook code-source hashes. This checks the used library set together on this platform; no cross-platform matrix was reviewed. Main has checked this row. |
| 209 | Loại bỏ dependencies không còn sử dụng. | EVIDENCED WITH SCOPE NOTE | Runtime packages have apparent use in modules/notebooks; Kaggle is invoked as a CLI, and `ipykernel` supports notebook execution. No obvious unused direct dependency was found. Main has checked this row. |
| 210 | Khóa phiên bản các thư viện. | EVIDENCED | `uv.lock` pins the resolved dependency graph. |
| 211 | Cập nhật uv.lock sau khi thay đổi dependencies. | EVIDENCED | Current `uv.lock` includes the direct dependencies added to `pyproject.toml`; locked render-only builds succeeded. |
| 212 | Kiểm tra cài đặt môi trường từ lockfile. | PARTIAL | Isolated `uv sync --locked --only-group book` and its strict render-only build succeeded. This does not prove a fresh install of the complete notebook/runtime dependency set. |
| 213 | Ghi nhận các yêu cầu về hệ điều hành nếu có. | CONDITIONAL / N/A | No OS-specific requirement beyond the declared Python/tooling setup was established in this review. |
| 214 | Ghi nhận các yêu cầu CPU, GPU, RAM và dung lượng lưu trữ nếu cần. | PARTIAL | README specifies CPU PyTorch, but gives no minimum RAM/storage guidance for the model/data workflow. Whether a minimum is required remains unverified. |
| 215 | Đảm bảo người dùng không phải tự suy đoán thư viện cần cài đặt. | EVIDENCED | README gives the full `uv sync --locked` command and separate Book-only install; dependencies are declared. |

The full set of third-party import roots observed was `arch`, `filelock`, `gensim`, `holidays`, `IPython`, `matplotlib`, `networkx`, `nltk`, `numpy`, `pandas`, `scipy`, `seaborn`, `sentence_transformers`, `sklearn`, `statsmodels`, `threadpoolctl`, `tokenizers`, `torch`, and `wordcloud`. The two execution/build tools are `kaggle` CLI and `jupyter-book`; `ipykernel` is declared for notebook kernels. No missing third-party import was found.

### C.3.2 README — Student Information — checklist lines 396–397

| Line | Checklist item | Status | Evidence and remaining work |
|---:|---|---|---|
| 396 | Kiểm tra tính chính xác của thông tin sinh viên. | USER-OWNED / CONDITIONAL | README contains the name and MSSV `24127159`; the MSSV was supplied by the student in this session. QA cannot independently verify the official identity record. The student should confirm the displayed name and number. |
| 397 | Ghi thông tin môn học và đồ án nếu phù hợp. | EVIDENCED | README identifies the Data Mining course and personal project in lines 1–5. |

### C.3.3 README — Project Overview — checklist lines 401–407

| Line | Checklist item | Status | Evidence |
|---:|---|---|---|
| 401 | Giới thiệu đồ án Data Preprocessing. | EVIDENCED | README lines 3–5 introduce the Data Mining preprocessing project. |
| 402 | Trình bày mục tiêu nghiên cứu. | EVIDENCED | README lines 3–5 and 31–39 summarize the study aim. |
| 403 | Trình bày phạm vi đồ án. | EVIDENCED | README lines 31–39 specify the two study branches. |
| 404 | Ghi rõ lựa chọn Time Series cho phần (a). | EVIDENCED | README scope table labels part (a) as Time Series. |
| 405 | Ghi rõ lựa chọn Text cho phần (b). | EVIDENCED | README scope table labels part (b) as Text. |
| 406 | Giới thiệu phương pháp luận Decision-Driven Data Preprocessing. | EVIDENCED | README lines 3–5 name the methodology. |
| 407 | Mô tả ngắn gọn sản phẩm cuối cùng. | EVIDENCED | README line 27 identifies the single Jupyter Book deliverable. |

### C.3.4 README — Datasets — checklist lines 414–419

| Line | Checklist item | Status | Evidence |
|---:|---|---|---|
| 414 | Kiểm tra thông tin nguồn và giấy phép. | EVIDENCED, with external-link limit | README lines 43–49 and 69 identify dataset sources and license context; Book index explains the Stack Overflow content/data-packaging license distinction. G5 did not directly open external links, so live availability is unverified. |
| 415 | Ghi các file dữ liệu cần thiết. | EVIDENCED | README lines 43–44 list the three Ukraine CSVs and Text `train.csv`/`valid.csv`. |
| 416 | Ghi phạm vi dữ liệu được sử dụng. | EVIDENCED | README line 43 gives the raw 1,696-day span and actual 1,631-day equipment-analysis interval, 2022-05-01–2026-10-17. |
| 417 | Ghi hướng dẫn tải dữ liệu. | EVIDENCED | README lines 53–67 give restore command, pinned source/version and checksum steps. |
| 418 | Ghi cách cấu hình credentials nếu cần. | EVIDENCED | README lines 56–60 explains Kaggle CLI authentication is needed only for missing Text CSVs and links its credential guide. |
| 419 | Giải thích vì sao dữ liệu thô không được lưu trực tiếp trên repository. | EVIDENCED | README lines 51–62 state the repository-size and mutable-snapshot rationale and explain checksum-protected restore. |

### C.3.5 README — Repository Structure — checklist lines 423–430

| Line | Checklist item | Status | Evidence and remaining work |
|---:|---|---|---|
| 423 | Cập nhật cây thư mục theo cấu trúc thực tế. | EVIDENCED | The latest tree says it lists main paths rather than every log/screenshot; all listed paths were checked and exist. |
| 424 | Mô tả vai trò của các thư mục quan trọng. | EVIDENCED | Tree comments describe `docs`, both agent-run locations, Book, scripts, source, and data. |
| 425 | Mô tả vai trò của các notebook. | EVIDENCED | README line 136 describes notebooks as the source for explanations, code, and results of each branch. |
| 426 | Mô tả vai trò của các file cấu hình. | EVIDENCED | Tree comments identify MyST/TOC, workflow, Python version, Git ignore, and dependency config/lockfile. |
| 427 | Mô tả vị trí báo cáo. | EVIDENCED | Tree lists `book/report.md` and describes it as the integrated report. |
| 428 | Sửa đường dẫn đề bài từ thư mục gốc sang docs/preprocessing.md nếu đây vẫn là vị trí hiện tại. | EVIDENCED | README line 138 links to `docs/preprocessing.md`. |
| 429 | Sửa đường dẫn notebook Time Series theo tên file thực tế. | EVIDENCED | Tree lists the actual `book/time_series/temporal.ipynb` path. |
| 430 | Kiểm tra cây thư mục không chứa các file đã bị xóa hoặc đổi tên. | EVIDENCED | Listed core paths match current layout; no old notebook filename or stale Time Series path appears. |

## Actionable handoff

1. Main has checked the evidence-backed labels at C.3.2 line 397 (`Ghi thông tin môn học và đồ án nếu phù hợp`), C.3.3 lines 401–407, C.3.4 lines 414–419, and C.3.5 lines 423–430. Those markers match the reviewed content. C.3.2 line 396 (`Kiểm tra tính chính xác của thông tin sinh viên`) remains correctly open pending student confirmation.
2. Main has checked C.1.2 line 61 (`Bổ sung docstring cho những hàm quan trọng`); the audit found 31/31 functions and methods documented. Keep C.1.2 lines 62–63 open until helper input/output contracts and parameter rationales are documented.
3. Main has checked C.2.1 lines 204–211 and 215, matching the version, dependency, compatibility, lock, and no-guess evidence. C.2.1 line 212 remains partial because the clean environment covered only the Book group; rows 213–214 remain open pending OS/resource notes or a justified N/A. Keep clean notebook execution separate from these render-only build results.

No other Part C rows were reviewed in this addendum. In particular, all other C.1/C.2/C.3 rows and C.4–C.6 remain **UNVERIFIED here**, except for the factual render-only build evidence and the dependency/build checks cited above. The overall Part C checklist remains open; this report is not a release approval.
