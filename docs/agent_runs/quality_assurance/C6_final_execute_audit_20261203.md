# C.6 final execute audit — 2026-12-03

Verdict: the authorized integrated notebook execution and successor saved-output render pass. C.6 has 146/151 evidenced criteria when the 13 rows below are checked. The candidate manifest includes the current README status edit; all 18 listed source hashes match the worktree. The five remaining checklist rows are stated below; no release or remote acceptance is claimed.

The clean command and execute build both exited 0. Total elapsed time was 1,001.06 seconds (16 minutes 41 seconds), including preparation/network waits. Build logging records Temporal at 34 seconds and Text at about 15 minutes. The new kernel processes were observed from process creation: Temporal PID 595305 had sampled peak VmHWM 337,856 KiB (329.9 MiB), Text PID 595308 had 4,072,876 KiB (3,977.4 MiB). Sampling occurred every two seconds; these are measured process high-water marks, not a claim about a machine-wide memory peak.

Both output caches contain no errors. Temporal has no stderr. Text stderr contains an IProgress warning, model-weight progress and an unauthenticated Hugging Face notice. They did not prevent successful execution. No cold model encoding runtime is claimed; embedding cache hits were retained.

I independently compared the saved notebook outputs with the execution caches by ordered code position. They match after removing the protocol-only `transient` field and normalizing MyST zero-based code ordinals to notebook counts 1–31 and 1–43. Source, IDs and Markdown match the premerge backups exactly. The built code AST and cache-key binding were independently established in the preceding review. Empty-source cache shells were not substituted for the real notebooks.

Every Temporal HTML/plain/image output equals the earlier QA-reviewed saved values after normalizing MIME string/list representation. Text scientific HTML/plain/image outputs also match; only cell `a51c4a3e` measured fit/transform seconds changed from 12.157/11.271 to 11.499/10.526. Dimensions and memory values in that table are unchanged. The C.5 report does not claim those variable timings, so its numeric conclusions remain supported.

The successor render-only build exited 0. Both route JSON SHA values match the final saved notebook files, so the final Book packages the persisted execution results. No agent changed notebook scientific code during this audit.

## Final saved notebook hashes

- `book/time_series/temporal.ipynb`: `99f709b9716cf8c35231cbb7676f395c78b172b8703a62ab0871b55f26be468c`.
- `book/text/text_preprocessing.ipynb`: `a115accd52ff58d4d6760fcd2983fc197e09ef15b22eea02f346e303aa74a37a`.

## Additional PASS criteria

- 1135 **PASS** Khởi động Jupyter kernel mới.
- 1145 **PASS** Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước.
- 1147 **PASS** Ghi nhận thời gian chạy.
- 1148 **PASS** Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp.
- 1156 **PASS** Khởi động Jupyter kernel mới.
- 1170 **PASS** Kiểm tra không phụ thuộc trạng thái kernel từ lần chạy trước.
- 1172 **PASS** Ghi nhận thời gian chạy.
- 1173 **PASS** Theo dõi bộ nhớ sử dụng trong lần chạy tích hợp.
- 1181 **PASS** Sử dụng đúng notebook, module, config và lockfile ứng viên đã nghiệm thu.
- 1190 **PASS** Chạy lại notebook Time Series.
- 1191 **PASS** Chạy lại notebook Text.
- 1196 **PASS** Xác nhận quy trình tái lập trong phạm vi snapshot/caches đã nêu.
- 1213 **PASS** Build toàn bộ book ở chế độ execute.

Row 1181 identifies the verified scientific source/lockfile candidate. I rechecked all 18 candidate-manifest hashes after the last README status edit; every entry matches the current worktree.

## Remaining criteria

- 1155 **OPEN / DEFERRED** Năm ô code EDA đã được chạy lại trực tiếp bằng Python với dữ liệu local. The user-owned notebook workflow superseded separately executing extracted EDA code. No direct-Python rerun is claimed.
- 1271 **OPEN / DEFERRED** Kiểm tra mọi liên kết ngoài bằng trình duyệt; build phân giải các DOI chính đã qua. Opening every external link in a browser has not been established by the execution build.
- 1307 **OPEN / DEFERRED** Commit các sửa đổi cuối cùng của Part C. Final Part C commit is intentionally pending handoff.
- 1309 **OPEN / DEFERRED** Xác nhận cả hai notebook trong commit bàn giao có đầy đủ output đã lưu và các kết quả khớp với báo cáo. No final handoff commit exists whose blobs can be checked.
- 1310 **OPEN / DEFERRED** Chuẩn bị phiên bản này để chuyển sang Part D; commit/push còn chờ quyền. Repository release/handoff remains deferred.

## Evidence

- [Execute receipt](../../../agent_runs/qa/c6-execute-final-20261203/receipt.json)
- [Sanitized build log](../../../agent_runs/qa/c6-execute-final-20261203/build.log)
- [Resource samples](../../../agent_runs/qa/c6-execute-final-20261203/resource_samples.json)
- [Saved-output render receipt](../../../agent_runs/qa/c6-execute-final-20261203/saved-output-render.receipt.json)
- [Output persistence record](../../../agent_runs/qa/c6-execute-final-20261203/saved_outputs.json)

I changed only this QA audit; I did not run notebooks, build the Book, alter the checklist or change product files.
