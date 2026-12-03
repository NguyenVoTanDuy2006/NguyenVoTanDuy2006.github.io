# Scoped Checklist Evidence Audit — 2026-12-01

**Scope:** Read-only snapshot audit of Part C (`docs/Quality&Book.md`) and Part D (`docs/finalization_checklist.md`). No checklist text or checkbox was changed. This report is tied to the exact hashes below; it does not certify any later Text candidate.

## Verdict

**Current candidate: NOT QA-complete / release-gated.** The latest G5 report is a PASS for an earlier Text notebook snapshot, but the workspace notebook changed after that report. Current Text notebook SHA is `bdabb1924dbd03cebc9de4c5b3819e38aa816e3b61c1b39be61840016d463b57`; it has 24 code cells, 23 saved outputs/counts, and 0 error outputs. Cell `56ce34a6` currently has no saved output. The ordered code-cell `(id, source)` hash is `a8d0422270a63e0fbef18fa95052ab7b5480b3fbe2ab0624fb918636ba31aafe`, while the latest G5 report covers `30c575aaa931b557988b21222872991a5190d4afecfbb1db3d2f824005e29cbc` and Text file SHA `5cf35bec7173d3f92b6d9e9069678ed204c0e699518fe0dcfb6c1959f8eb3f66`. The current report’s G5 static HTML hashes match the old G5 report, not the changed source. Do not carry the old Text G4/G5/execute evidence forward.

Temporal remains exactly the reviewed G4 source and has complete saved outputs. The latest Text edit means Part B, Part C integration, and D.1 prerequisites need refreshed exact-hash execution and independent QA before the candidate is accepted. No commit, push, deploy, or Moodle submission is evidenced or performed.

## Exact evidence hashes

| Artifact | Current SHA-256 | Relevance |
|---|---|---|
| `docs/Quality&Book.md` | `583187da2f1e91a1be7cdf97f4d636beb4f6b1162304f0c3700a981470719766` | Part C checklist snapshot |
| `docs/finalization_checklist.md` | `b4bb30ba1f23f62742ff545e9b6ccbcc075756713eb4e012a8a9190bc95e9147` | Part D checklist snapshot |
| `book/time_series/temporal.ipynb` | `c89805caf2c74d8d1e47f692490fb26cf30d420703b039c3524b7810a0548b93` | Still matches Temporal G4/G5 review |
| `book/text/text_preprocessing.ipynb` | `bdabb1924dbd03cebc9de4c5b3819e38aa816e3b61c1b39be61840016d463b57` | Changed after G5; current has 24 code cells, 23 outputs, 23 execution counts, 0 errors |
| Text ordered code `(id, source)` hash | `a8d0422270a63e0fbef18fa95052ab7b5480b3fbe2ab0624fb918636ba31aafe` | Does not match G4/G5 hash `30c575…` |
| `book/report.md` | `787134ca6e5a097ca4292d8ae2cfae1485c249e5abaee9818c69db00dd132a04` | Matches G5 report snapshot; does not include a G5 review of changed Text source |
| `README.md` | `108559c657baf77835ce66a501b152c0b688ec5bd971db25536165b62c1fc7ef` | Still describes prior G4/G5; its hash is listed in old G5 report |
| `.github/workflows/deploy.yml` | `11836dd0461b9d6c90bef0eb8b7af0e6c2e64c88cb682db1158d5c5e7d677209` | Local workflow source reviewed; no GitHub run |
| Latest G5 report `agent_runs/qa/g5-render-only-qa-20261201.md` | `da2019e5d03abbbeab0dc7a5e358dc3a7e36d7e1f47e2cc9d0c417ac4e6e5d17` | PASS for Text `5cf35…`, not current Text `bdabb1924dbd03cebc9de4c5b3819e38aa816e3b61c1b39be61840016d463b57` |
| Current Text MCP log | `76eae8f3ea232d06a0d6f4ecd311c4bf2387fb0f57f645f6f4c38f536c6fa10c` | Ends at 24/24 for code hash `30c575…`; not current source |
| Current Temporal MCP log | `d01140af75b3b2c585765f5d3464928aed2620c4330ebf560ca9ecfd267669ab` | 26/26, zero errors, source matches current Temporal |
| Incomplete MyST execute log | `37ad1cec81edb03f6ecc05d5398a1dc1fbf7977f141afa532b0627b94e6d5034` | Explicitly `CANCELLED_BY_USER`; not a successful execute build |
| Original assignment brief `docs/preprocessing.md` | `d472c80256883f62e62a342cbd4e662de41ed70f5886a59dc778886d519b1e48` | Local evidence for one public Book link on Moodle |

## Part C open-item mapping

| Checklist line | Open item | Evidence and disposition |
|---:|---|---|
| 1185 | Kiểm tra cơ chế tải dữ liệu khi chưa có dữ liệu local. | Keep open. The active checkpoint says Kaggle restore from an empty environment is unverified; no exact-current-candidate empty-data run artifact is linked. |
| 1271 | Kiểm tra mọi liên kết ngoài bằng trình duyệt; build phân giải các DOI chính đã qua. | Keep open. The previous G5 build resolved five DOI links, but no browser click-through of every external URL is evidenced. |
| 1273 | Kiểm tra trực tiếp bảng rộng và bố cục responsive trong browser. | Previous G5 did verify 500px viewport and horizontal table scrolling, but its rendered Text page is from the old Text hash. Keep open for the current source until refreshed static/browser QA. |
| 1277 | Kiểm tra khả năng đọc và điều hướng trực tiếp trên browser. | Previous G5 screenshots/routes were reviewed on the old Text source. Keep open for current source until refreshed visual QA. |

### Checked Part C claims that are stale or unsupported

- **C.6.1 rubric matrix, lines 1115–1124:** the PASS rows for Text and integrated G5 point to `agent_runs/qa/g5-final.md` (from `docs/Quality&Book.md`, this resolves to stale `docs/agent_runs/qa/g5-final.md`). That report contains old notebook hashes. Current Text source has no matching G4/G5 review. Temporal G4 rows remain supported by its current report.
- **C.6.2/C.6.3 lines 1151 and 1176:** checked references also point to stale `docs/agent_runs/qa/g5-final.md`. Prior MCP logs prove prior Text 24/24 and Temporal 26/26, but current Text code hash/output state differs.
- **C.6.4 lines 1180–1196:** checked “clean environment” claims are not established for the current Text source. The cited `/tmp/individualproject-g5` is from an older snapshot (the preserved temp copy has 14 Text code cells), while the current workspace has 24 with one code cell lacking output. Current G5 used fresh MCP kernels in the project environment, not a new clean `uv sync` environment; empty-Kaggle restore remains explicitly pending.
- **C.6.5 line 1212:** “clean build in a new output directory” is not evidenced by the latest render-only command record. The current HTML belongs to the previous Text source; keep the item open until a clean static build is rerun on the final candidate.
- **C.6.5 lines 1213–1214:** checked full-book `--execute` build and successful exit are false for this snapshot. `g5-myst-execute-clean-rerun-20261201.log` says `CANCELLED_BY_USER` during Text execution. Separate MCP execution does not satisfy a claim that the full Book execute build succeeded.
- **C.6.5 lines 1215–1217:** token redaction is evidenced for the cancelled log, and previous separate notebook runs had no errors; neither proves successful full-book execution or the current Text source. Reopen success/runtime claims for the changed Text notebook.
- **C.6.5 lines 1221–1222:** the static build passed for the previous source only. The evidence now lives in root `agent_runs/qa/`; the checked path says `docs/agent_runs/qa/`, whose `g5-final.md` is stale.
- **C.6.6 line 1270:** checked count “53 internal paths” is stale: the previous current G5 report examined 273 local references/fragments with zero missing targets. It is also prior-source render evidence, so recalculate for the final candidate.
- **C.6.8 line 1308:** checked source-hash link resolves to stale `docs/agent_runs/qa/g5-final.md`. Current G5 report is `agent_runs/qa/g5-render-only-qa-20261201.md`, but it does not cover current Text hash.
- **C.7/C.8 lines 1392, 1394, 1396, 1398–1404, 1429–1434:** completion/handover claims are unsupported for the current source. The Text notebook is incomplete after a source edit; no current G5 refresh exists. Specifically, full execute-build success (1396) is unsupported; “C.6 complete” and “ready for Part D” (1392, 1403–1404, 1429, 1434) must remain open until current A/B and C evidence is reconciled. The browser-unverified note is also stale relative to the prior G5 report, but current-source browser status is again pending.
- **Open C.6.6 lines 1273/1277:** prior snapshot has good responsive/browser evidence, but do not tick against the current changed Text source. **C.6.6 line 1271** remains open even for the prior G5 snapshot because external links were not clicked through.

## Finalization open items: line-by-line inventory

Each currently open checkbox is listed by its exact line and text. The evidence code in the final column maps to the disposition below; this keeps the original checklist untouched.

### Evidence codes

- `D1-RELEASE`: commit/push/release operations have not occurred; all D.1.4 actions stay open.
- `D2-SETTINGS`: repository Pages settings, permissions, environment, and public access are external state and unverified.
- `D2-WORKFLOW`: this audit statically reviewed `.github/workflows/deploy.yml` (SHA in the evidence table). Lines 150–165 are source-level configuration checks and are evidence-backed for a local checklist tick, but not proof of GitHub Actions success.
- `D2-STRATEGY`: README and workflow choose a build from saved, validated outputs. Lines 176, 182, and 183 are evidence-backed method/selection/documentation checks. The checked/runtime and current-candidate consistency rows remain gated.
- `D2-N/A`: CI workflow is render-only, so notebook data/model/NLTK downloads are not needed by that job. Can be recorded as conditional N/A after confirming the workflow source; it is not evidence of external resource availability.
- `D2-COST`: GitHub runner limits and actual CI duration are not measured; keep open.
- `D2-SECRETS`: workflow source has no secret references and no data/model downloads. Lines 191–195 can be ticked as a source-level no-secret/N/A review. No GitHub secret settings, remote logs, or deployed artifacts were inspected.
- `D2-EXTERNAL`: external data/resource/credential/log/artifact behavior has not been verified on GitHub; keep open.
- `D2-RUN`: no GitHub Actions run exists for a release commit; keep all D.2.5 rows open.
- `D2-DEPLOY`: no Pages deployment, release URL, run ID, or deployment record; keep all D.2.6 rows open.
- `D2-FAILURE`: no deployment failure event occurred; conditional remediation rows remain open/N/A until an incident exists.
- `D3-PUBLIC`, `D3-CONSISTENCY`, `D3-ISSUES`: no published site exists; local HTML cannot verify production/public release. Keep open.
- `D4-REQ`: line 461 (brief read) and line 465 (one public Book URL) are evidenced by `docs/preprocessing.md` SHA above and are tickable as requirement checks. Latest Moodle notice/deadline/location are not verified, so lines 462–464 and 466–467 remain open.
- `D4-PRE`: current Text candidate is not accepted; deployment/public validation are absent. Keep open.
- `D4-SUBMIT`, `D4-POST`, `D4-MAINT`: no Moodle submission/public site exists; keep open.
- `D5-PERSONAL`, `D5-GATE`, `FLOW-ORAL`: oral-exam knowledge/practice is the student’s own state and cannot be certified from repo files; keep open.
- `D1-GATE`, `D2-GATE`, `D3-GATE`, `D4-GATE`, `M1-GATE`, `M2-GATE`, `FLOW-RELEASE`, `FLOW-DEPLOY`, `FLOW-PROD`, `FLOW-SUBMIT`, `D-GATE`: downstream gates depend on current candidate acceptance, CI deployment, production validation, submission, or personal preparation; keep open.

| Line | Open checkbox text (verbatim) | Evidence / disposition code |
|---:|---|---|
| 87 | Commit những thay đổi cuối cùng đã được nghiệm thu. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 88 | Sử dụng commit message mô tả đúng nội dung thay đổi. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 89 | Push phiên bản chính thức lên GitHub. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 90 | Kiểm tra trạng thái đồng bộ giữa local và remote. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 91 | Kiểm tra repository trực tiếp trên GitHub. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 92 | Xác nhận tất cả file cần thiết đã được push. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 93 | Ghi nhận commit hash của phiên bản phát hành. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 94 | Tạo Git tag cho phiên bản nộp bài nếu cần. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 95 | Ghi nhận thời điểm phát hành. | D1-RELEASE: No release commit/push/tag exists; keep open. |
| 139 | Kiểm tra cấu hình GitHub Pages trong repository settings. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 140 | Xác định phương thức triển khai GitHub Pages đang sử dụng. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 141 | Kiểm tra nhánh hoặc workflow được sử dụng để xuất bản. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 142 | Kiểm tra quyền của GitHub Actions. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 143 | Kiểm tra quyền triển khai GitHub Pages. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 144 | Kiểm tra GitHub Pages environment nếu có. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 145 | Kiểm tra các thiết lập liên quan đến URL của book. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 146 | Đảm bảo sản phẩm có thể được truy cập công khai. | D2-SETTINGS: Repository Pages settings/permissions/public access were not checked; keep open. |
| 150 | Kiểm tra .github/workflows/deploy.yml. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 151 | Kiểm tra các sự kiện kích hoạt workflow. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 152 | Kiểm tra nhánh kích hoạt workflow. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 153 | Kiểm tra phiên bản các GitHub Actions được sử dụng. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 154 | Kiểm tra bước checkout repository. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 155 | Kiểm tra bước chuẩn bị môi trường. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 156 | Kiểm tra phiên bản Python. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 157 | Kiểm tra bước cài đặt uv. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 158 | Kiểm tra bước cài đặt dependencies. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 159 | Đảm bảo môi trường build tương thích với lockfile. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 160 | Kiểm tra bước chuẩn bị dữ liệu và tài nguyên nếu cần. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 161 | Kiểm tra bước build Jupyter Book. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 162 | Kiểm tra đường dẫn build output. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 163 | Kiểm tra bước upload artifact. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 164 | Kiểm tra bước deployment. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 165 | Đảm bảo workflow không sử dụng các đường dẫn phụ thuộc máy cá nhân. | D2-WORKFLOW: Source-level review completed in this audit against `.github/workflows/deploy.yml` SHA above; evidence supports ticking after A/B/candidate gate, but this is not a GitHub Actions run. |
| 176 | Kiểm tra phương thức đang được workflow sử dụng. | D2-STRATEGY: Workflow uses saved outputs/render-only build; README documents this. Source-level method check is evidence-backed. |
| 177 | Đánh giá thời gian và tài nguyên cần thiết. | D2-COST: CI timing/resource envelope has no GitHub run evidence; local warm-cache times do not establish CI limits. Keep open. |
| 178 | Kiểm tra khả năng tải dữ liệu trong môi trường CI nếu thực thi notebook. | D2-N/A: Current workflow does not execute notebooks or fetch dataset/model/NLTK resources. May be recorded N/A from workflow source; no CI execution was performed. |
| 179 | Kiểm tra khả năng tải pretrained model nếu cần. | D2-N/A: Current workflow does not execute notebooks or fetch dataset/model/NLTK resources. May be recorded N/A from workflow source; no CI execution was performed. |
| 180 | Kiểm tra tài nguyên NLTK nếu cần. | D2-N/A: Current workflow does not execute notebooks or fetch dataset/model/NLTK resources. May be recorded N/A from workflow source; no CI execution was performed. |
| 181 | Kiểm tra giới hạn RAM, dung lượng và thời gian thực thi. | D2-COST: GitHub runner RAM/disk/time limits not measured; keep open. |
| 182 | Lựa chọn phương thức triển khai phù hợp. | D2-STRATEGY: README and workflow identify the chosen saved-output strategy; evidence-backed for selection/explanation. |
| 183 | Giải thích phương thức triển khai được sử dụng. | D2-STRATEGY: README and workflow identify the chosen saved-output strategy; evidence-backed for selection/explanation. |
| 184 | Đảm bảo kết quả xuất bản đến từ phiên bản notebook đã được nghiệm thu. | D2-RELEASE: Current Text source differs from accepted G4/G5 hashes and has a cell without output; keep open until refreshed candidate is accepted and built from its release commit. |
| 185 | Đảm bảo phương thức triển khai không che giấu lỗi runtime. | D2-RUNTIME: Current Text source has not been rerun after edits; keep open until new clean run. |
| 191 | Xác định workflow có cần Kaggle credentials hay không. | D2-SECRETS: Workflow source has no secret references and performs no data/model download. May tick as source-level no-secret/N/A review; no GitHub secret settings/logs were inspected. |
| 192 | Xác định workflow có cần thông tin xác thực cho tài nguyên khác hay không. | D2-SECRETS: Workflow source has no secret references and performs no data/model download. May tick as source-level no-secret/N/A review; no GitHub secret settings/logs were inspected. |
| 193 | Cấu hình GitHub Secrets nếu cần. | D2-SECRETS: Workflow source has no secret references and performs no data/model download. May tick as source-level no-secret/N/A review; no GitHub secret settings/logs were inspected. |
| 194 | Kiểm tra tên secrets được sử dụng trong workflow. | D2-SECRETS: Workflow source has no secret references and performs no data/model download. May tick as source-level no-secret/N/A review; no GitHub secret settings/logs were inspected. |
| 195 | Không hard-code credentials trong workflow. | D2-SECRETS: Workflow source has no secret references and performs no data/model download. May tick as source-level no-secret/N/A review; no GitHub secret settings/logs were inspected. |
| 196 | Không hiển thị credentials trong log. | D2-EXTERNAL: No GitHub run/artifact or current clean external-resource test; keep open. |
| 197 | Không lưu credentials trong artifact. | D2-EXTERNAL: No GitHub run/artifact or current clean external-resource test; keep open. |
| 198 | Kiểm tra việc tải dữ liệu và tài nguyên bên ngoài. | D2-EXTERNAL: No GitHub run/artifact or current clean external-resource test; keep open. |
| 199 | Đảm bảo các tài nguyên cần thiết có thể truy cập được. | D2-EXTERNAL: No GitHub run/artifact or current clean external-resource test; keep open. |
| 203 | Kích hoạt workflow từ phiên bản phát hành. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 204 | Kiểm tra GitHub Actions run. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 205 | Xác nhận workflow sử dụng đúng commit. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 206 | Kiểm tra log cài đặt môi trường. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 207 | Kiểm tra log tải dữ liệu và tài nguyên nếu có. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 208 | Kiểm tra log build Jupyter Book. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 209 | Kiểm tra các lỗi runtime nếu workflow thực thi notebook. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 210 | Kiểm tra các lỗi liên kết và cấu hình. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 211 | Kiểm tra các cảnh báo có ảnh hưởng đến sản phẩm. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 212 | Xác nhận quá trình build thành công. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 213 | Xác nhận artifact được tạo đầy đủ. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 214 | Kiểm tra artifact tương ứng với phiên bản phát hành. | D2-RUN: No GitHub Actions run for a release commit; keep open. |
| 218 | Kiểm tra bước triển khai GitHub Pages. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 219 | Xác nhận deployment hoàn thành. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 220 | Xác định URL chính thức của Jupyter Book. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 221 | Kiểm tra trạng thái deployment trong GitHub. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 222 | Xác nhận deployment tương ứng với commit phát hành. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 223 | Ghi nhận GitHub Actions run ID hoặc URL. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 224 | Ghi nhận thời điểm triển khai. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 225 | Lưu bằng chứng workflow thành công. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 226 | Chuyển sang Production Validation. | D2-DEPLOY: No deployment/public URL/run ID; keep open. |
| 232 | Xác định bước workflow gặp lỗi. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 233 | Đọc log và xác định nguyên nhân. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 234 | Phân loại lỗi môi trường, dependencies, dữ liệu, runtime, build hoặc deployment. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 235 | Sửa lỗi tại nhóm công việc tương ứng. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 236 | Nghiệm thu lại các phần bị ảnh hưởng. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 237 | Commit bản sửa lỗi. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 238 | Push và kích hoạt lại workflow. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 239 | Cập nhật commit hash của phiên bản phát hành. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 240 | Kiểm tra workflow mới chạy thành công. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 241 | Không bỏ qua lỗi chỉ để workflow hiển thị trạng thái thành công. | D2-FAILURE: No deployment workflow failure has occurred; conditional handling has no event evidence. Keep open/N/A until needed. |
| 280 | Mở URL chính thức của Jupyter Book. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 281 | Kiểm tra URL bằng trình duyệt không đăng nhập GitHub. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 282 | Kiểm tra bằng chế độ ẩn danh. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 283 | Xác nhận không cần cấp quyền truy cập. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 284 | Xác nhận không yêu cầu đăng nhập. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 285 | Xác nhận website không trả về lỗi 404. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 286 | Xác nhận trang chủ tải thành công. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 287 | Kiểm tra khả năng truy cập các chương thông qua mục lục. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 288 | Kiểm tra khả năng mở trực tiếp URL của từng chương. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 289 | Kiểm tra khả năng tải lại trang tại từng chương. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 290 | Xác nhận các tài nguyên cần thiết có thể tải được. | D3-PUBLIC: No public Pages deployment/anonymous-browser check; local HTML is not production evidence. Keep open. |
| 294 | Kiểm tra phiên bản công khai tương ứng với release commit. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 295 | Đảm bảo notebook Time Series thuộc phiên bản đã nghiệm thu. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 296 | Đảm bảo notebook Text thuộc phiên bản đã nghiệm thu. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 297 | Đảm bảo báo cáo thuộc phiên bản đã nghiệm thu. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 298 | Kiểm tra các nội dung mới nhất đã xuất hiện trên website. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 299 | Kiểm tra không có kết quả từ phiên bản cũ bị hiển thị ngoài ý muốn. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 300 | Kiểm tra không có placeholder hoặc TODO từ phiên bản phát triển. | D3-CONSISTENCY: No public release commit/site; keep open. |
| 304 | Kiểm tra tên đồ án. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 305 | Kiểm tra tên sinh viên. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 306 | Kiểm tra MSSV. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 307 | Kiểm tra mục tiêu và phạm vi đồ án. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 308 | Kiểm tra mô tả hai dataset. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 309 | Kiểm tra giới thiệu phương pháp Decision-Driven Data Preprocessing. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 310 | Kiểm tra liên kết đến các chương. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 311 | Kiểm tra liên kết đến nguồn dữ liệu. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 312 | Kiểm tra liên kết đến repository. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 316 | Xác nhận chương Time Series có thể truy cập. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 317 | Xác nhận tất cả các mục đã xuất bản đầy đủ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 318 | Kiểm tra nội dung EDA. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 319 | Kiểm tra kết quả Missing Values & Interpolation. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 320 | Kiểm tra kết quả Stationarity Testing. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 321 | Kiểm tra kết quả Transformation. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 322 | Kiểm tra kết quả Decomposition. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 323 | Kiểm tra kết quả Anomaly Detection. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 324 | Kiểm tra kết quả Feature Engineering. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 325 | Kiểm tra kết quả Random Forest Forecasting. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 326 | Kiểm tra kết quả Granger Causality. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 327 | Kiểm tra các quyết định tiền xử lý. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 328 | Kiểm tra công thức, bảng và biểu đồ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 329 | Kiểm tra các code cell và output cần thiết. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 330 | Đảm bảo không có nội dung bị thiếu trong quá trình xuất bản. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 334 | Xác nhận chương Text có thể truy cập. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 335 | Xác nhận tất cả các mục đã xuất bản đầy đủ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 336 | Kiểm tra nội dung Text EDA. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 337 | Kiểm tra Word Cloud và Zipf Analysis. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 338 | Kiểm tra kết quả Text Normalization. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 339 | Kiểm tra kết quả Tokenization. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 340 | Kiểm tra kết quả Stop Words Removal. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 341 | Kiểm tra kết quả Stemming & Lemmatization. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 342 | Kiểm tra kết quả BoW, TF-IDF và Word2Vec. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 343 | Kiểm tra kết quả Cosine Similarity. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 344 | Kiểm tra t-SNE và Silhouette Score. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 345 | Kiểm tra kết quả Sentence Transformer. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 346 | Kiểm tra kết quả phân loại và phân cụm. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 347 | Kiểm tra kết quả Final Pipeline Evaluation nếu thực hiện. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 348 | Kiểm tra các quyết định tiền xử lý. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 349 | Kiểm tra công thức, bảng và biểu đồ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 350 | Kiểm tra các code cell và output cần thiết. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 351 | Đảm bảo không có nội dung bị thiếu trong quá trình xuất bản. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 355 | Xác nhận chương báo cáo tổng hợp có thể truy cập. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 356 | Kiểm tra các bảng so sánh. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 357 | Kiểm tra Results & Discussion. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 358 | Kiểm tra Decision Log. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 359 | Kiểm tra các pipeline được đề xuất. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 360 | Kiểm tra Limitations. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 361 | Kiểm tra Conclusion. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 362 | Kiểm tra References. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 363 | Xác nhận báo cáo nhất quán với phiên bản notebook được xuất bản. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 364 | Đảm bảo không có mục báo cáo bị thiếu. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 368 | Kiểm tra mục lục. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 369 | Kiểm tra liên kết giữa các chương. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 370 | Kiểm tra các liên kết nội bộ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 371 | Kiểm tra các liên kết bên ngoài. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 372 | Kiểm tra liên kết đến tài liệu tham khảo. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 373 | Kiểm tra liên kết nguồn dataset. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 374 | Kiểm tra liên kết đến repository. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 375 | Kiểm tra tất cả công thức LaTeX. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 376 | Kiểm tra bảng không bị cắt hoặc lỗi hiển thị. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 377 | Kiểm tra hình ảnh và biểu đồ tải đầy đủ. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 378 | Kiểm tra caption và legend. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 379 | Kiểm tra code syntax highlighting. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 380 | Kiểm tra output của notebook. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 381 | Kiểm tra không có tài nguyên bị lỗi 404. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 382 | Kiểm tra cách hiển thị trên trình duyệt thông thường. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 386 | Kiểm tra repository có thể truy cập theo hình thức phù hợp với việc chấm điểm. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 387 | Kiểm tra README trên GitHub. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 388 | Kiểm tra thông tin sinh viên. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 389 | Kiểm tra liên kết dữ liệu công khai. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 390 | Kiểm tra hướng dẫn cài đặt. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 391 | Kiểm tra hướng dẫn build. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 392 | Cập nhật URL Jupyter Book chính thức vào README nếu chưa có. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 393 | Kiểm tra liên kết từ README đến Jupyter Book. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 394 | Nếu cập nhật README hoặc mã nguồn sau khi deploy, commit và kiểm tra lại deployment tương ứng. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 395 | Xác nhận repository và book là một sản phẩm thống nhất. | D3-PUBLIC: Criterion is framed as production/public-site validation; current local HTML and prior-source G5 do not validate the current Text candidate on Pages. Keep open. |
| 401 | Ghi nhận URL hoặc vị trí gặp lỗi. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 402 | Ghi nhận mô tả lỗi. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 403 | Xác định mức độ ảnh hưởng đến việc chấm điểm. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 404 | Phân loại lỗi hiển thị, điều hướng, nội dung hoặc runtime. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 405 | Xác định phần công việc chịu trách nhiệm xử lý. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 406 | Sửa lỗi tại mã nguồn. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 407 | Nghiệm thu lại những phần bị ảnh hưởng. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 408 | Commit và cập nhật release. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 409 | Deploy lại Jupyter Book. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 410 | Kiểm tra lại sản phẩm công khai. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 411 | Chỉ đóng lỗi khi đã xác nhận lỗi thực sự được xử lý. | D3-ISSUES: No production deployment or issue log; conditional handling cannot be completed from local preview. Keep open. |
| 461 | Đọc lại mục Nộp bài trong đề bài. | D4-REQ: Original brief `docs/preprocessing.md` states one public Jupyter Book link on Moodle; evidence-backed to mark after checking the brief. |
| 462 | Kiểm tra thông báo mới nhất của giảng viên trên Moodle. | D4-REQ: Latest Moodle notices/deadline/assignment slot/change status not checked; keep open. |
| 463 | Xác nhận thời hạn nộp chính thức. | D4-REQ: Latest Moodle notices/deadline/assignment slot/change status not checked; keep open. |
| 464 | Xác nhận đúng mục nộp bài của đồ án. | D4-REQ: Latest Moodle notices/deadline/assignment slot/change status not checked; keep open. |
| 465 | Xác nhận hình thức nộp là một link Jupyter Book công khai. | D4-REQ: Original brief `docs/preprocessing.md` states one public Book URL; evidence-backed as a requirement check, not as submission. |
| 466 | Kiểm tra có yêu cầu bổ sung nào từ giảng viên hay không. | D4-REQ: Latest Moodle notices/deadline/assignment slot/change status not checked; keep open. |
| 467 | Xác nhận không có thay đổi về quy định nộp bài. | D4-REQ: Latest Moodle notices/deadline/assignment slot/change status not checked; keep open. |
| 471 | Xác nhận Part A đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 472 | Xác nhận Part B đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 473 | Xác nhận Part C đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 474 | Xác nhận D.1 — Release Preparation đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 475 | Xác nhận D.2 — GitHub Pages Deployment đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 476 | Xác nhận D.3 — Production Validation đã hoàn thành. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 477 | Kiểm tra tên sinh viên. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 478 | Kiểm tra MSSV. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 479 | Kiểm tra repository cá nhân. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 480 | Kiểm tra phiên bản release. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 481 | Kiểm tra đường dẫn công khai lần cuối. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 482 | Kiểm tra chương Time Series. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 483 | Kiểm tra chương Text. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 484 | Kiểm tra báo cáo tổng hợp. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 485 | Kiểm tra không có lỗi nghiêm trọng chưa được xử lý. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 486 | Đảm bảo còn đủ thời gian để hoàn tất thao tác nộp bài. | D4-PRE: Release/G5 current candidate, deployment, and public validation are not complete; keep open. |
| 490 | Đăng nhập Moodle. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 491 | Truy cập đúng môn học. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 492 | Truy cập đúng mục nộp đồ án. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 493 | Sao chép URL chính thức của Jupyter Book. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 494 | Kiểm tra URL trước khi nộp. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 495 | Nộp duy nhất một đường link theo yêu cầu. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 496 | Thực hiện thao tác xác nhận nộp bài nếu Moodle yêu cầu. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 497 | Kiểm tra trạng thái nộp bài. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 498 | Xác nhận Moodle đã ghi nhận bài nộp thành công. | D4-SUBMIT: Moodle submission is an external action and has not occurred; keep open. |
| 502 | Mở lại bài đã nộp trên Moodle. | D4-POST: No submission exists to verify; keep open. |
| 503 | Kiểm tra đường link đã nộp chính xác. | D4-POST: No submission exists to verify; keep open. |
| 504 | Truy cập Jupyter Book từ đường link đã nộp. | D4-POST: No submission exists to verify; keep open. |
| 505 | Xác nhận website vẫn hoạt động. | D4-POST: No submission exists to verify; keep open. |
| 506 | Kiểm tra trạng thái và thời điểm nộp bài. | D4-POST: No submission exists to verify; keep open. |
| 507 | Lưu bằng chứng nộp bài nếu cần. | D4-POST: No submission exists to verify; keep open. |
| 508 | Ghi nhận commit hash tương ứng với sản phẩm đã nộp. | D4-POST: No submission exists to verify; keep open. |
| 509 | Ghi nhận deployment tương ứng với sản phẩm đã nộp. | D4-POST: No submission exists to verify; keep open. |
| 513 | Duy trì repository và GitHub Pages. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 514 | Không xóa repository. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 515 | Không vô hiệu hóa GitHub Pages. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 516 | Không đổi tên repository hoặc URL nếu có thể làm hỏng link đã nộp. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 517 | Không thay đổi quyền truy cập làm giảng viên không thể xem sản phẩm. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 518 | Duy trì khả năng truy cập đến khi kỳ chấm điểm kết thúc. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 519 | Giữ nguyên phiên bản đã nộp, trừ khi quy định cho phép sửa đổi. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 520 | Nếu cần sửa đổi sau khi nộp, kiểm tra quy định hoặc xin xác nhận của giảng viên. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 521 | Ghi nhận minh bạch mọi thay đổi được phép sau khi nộp. | D4-MAINT: Publication/submission has not occurred; maintenance commitments/permissions remain pending. |
| 563 | Hiểu mục tiêu chung của đồ án. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 564 | Giải thích vai trò của Data Preprocessing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 565 | Giải thích vì sao tiền xử lý không chỉ là làm sạch dữ liệu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 566 | Giải thích lý do lựa chọn Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 567 | Giải thích lý do lựa chọn Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 568 | Giải thích lý do lựa chọn hai dataset. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 569 | Hiểu ý nghĩa của các thuộc tính và nhãn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 570 | Giải thích phạm vi nghiên cứu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 571 | Giải thích phương pháp Decision-Driven Data Preprocessing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 572 | Giải thích vai trò của các mô hình downstream trong đánh giá preprocessing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 573 | Phân biệt mục tiêu nghiên cứu tiền xử lý với mục tiêu tối ưu mô hình dự báo hoặc phân loại. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 579 | Hiểu dữ liệu chuỗi thời gian. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 580 | Hiểu Trend, Seasonality và Noise. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 581 | Phân biệt chuỗi tích lũy và chuỗi thay đổi theo ngày. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 582 | Hiểu First-order Differencing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 583 | Hiểu Second-order Differencing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 584 | Hiểu Rolling Mean và Rolling Standard Deviation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 585 | Hiểu ACF và PACF. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 589 | Hiểu MCAR, MAR và MNAR. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 590 | Hiểu Forward Fill. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 591 | Hiểu Linear Interpolation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 592 | Hiểu Polynomial Interpolation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 593 | Hiểu Cubic Spline. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 594 | Hiểu MAE và RMSE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 595 | Hiểu Ljung–Box Test. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 596 | Hiểu giới hạn của kiểm định khi các điểm thiếu không liên tiếp theo thời gian. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 600 | Hiểu khái niệm Stationarity. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 601 | Hiểu giả thuyết của ADF. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 602 | Hiểu giả thuyết của KPSS. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 603 | Hiểu giả thuyết của Phillips–Perron. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 604 | Giải thích sự khác biệt giữa ba kiểm định. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 605 | Hiểu Differencing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 606 | Hiểu Log Transformation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 607 | Hiểu Box-Cox Transformation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 608 | Hiểu điều kiện áp dụng các phép biến đổi. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 609 | Hiểu Over-differencing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 613 | Hiểu Additive Decomposition. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 614 | Hiểu Multiplicative Decomposition. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 615 | Hiểu STL Decomposition. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 616 | Hiểu Seasonal Period. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 617 | Hiểu Residual Variance Ratio. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 618 | Phân biệt Deseasonalized, Detrended và Residual Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 622 | Hiểu Z-score. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 623 | Hiểu Isolation Forest. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 624 | Hiểu STL Residual Thresholding. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 625 | Hiểu ý nghĩa của anomaly score. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 626 | Hiểu contamination và threshold. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 627 | Phân biệt dị thường thống kê với lỗi dữ liệu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 628 | Hiểu hạn chế khi không có nhãn dị thường thực tế. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 632 | Hiểu Cyclical Encoding. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 633 | Hiểu Calendar Features. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 634 | Hiểu Lag Features. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 635 | Hiểu Rolling Features. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 636 | Hiểu Feature Matrix. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 637 | Hiểu cách căn chỉnh feature tại t và target tại t+1. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 638 | Hiểu Random Forest Regressor. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 639 | Hiểu Persistence Baseline. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 640 | Hiểu cách chia dữ liệu theo thời gian. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 641 | Hiểu Data Leakage trong forecasting. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 645 | Hiểu nguyên lý Granger Causality. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 646 | Hiểu giả thuyết gốc của kiểm định. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 647 | Hiểu vai trò của lag. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 648 | Hiểu yêu cầu về tính dừng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 649 | Hiểu cách diễn giải p-value. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 650 | Hiểu ma trận và đồ thị có hướng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 651 | Phân biệt Granger Causality với quan hệ nhân quả thực sự. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 655 | Giải thích phạm vi thời gian được lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 656 | Giải thích cách xử lý các sai phân âm. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 657 | Giải thích tiêu chí lựa chọn biến ứng viên. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 658 | Giải thích căn cứ lựa chọn biến đích. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 659 | Giải thích cách tạo MCAR mask. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 660 | Giải thích vì sao các phương pháp sử dụng cùng mask. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 661 | Giải thích phương pháp nội suy được lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 662 | Giải thích kết quả kiểm định tính dừng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 663 | Giải thích phép biến đổi được lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 664 | Giải thích seasonal period được sử dụng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 665 | Giải thích phương pháp phân rã được lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 666 | Giải thích các ngưỡng phát hiện dị thường. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 667 | Giải thích quyết định xử lý dị thường. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 668 | Giải thích cách lựa chọn lag và rolling windows. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 669 | Giải thích cách xây dựng Feature Matrix. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 670 | Giải thích cách tránh Data Leakage. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 671 | Giải thích giao thức dự báo one-step-ahead. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 672 | Giải thích kết quả MAE và RMSE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 673 | Giải thích tác động của Feature Engineering. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 674 | Giải thích các kết quả Granger Causality. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 675 | Giải thích những hạn chế của thực nghiệm Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 681 | Hiểu phân phối độ dài văn bản. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 682 | Hiểu Mann–Whitney U Test. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 683 | Hiểu p-value và multiple testing correction. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 684 | Hiểu Word Frequency. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 685 | Hiểu Type-Token Ratio. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 686 | Hiểu Zipf's Law. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 687 | Hiểu giới hạn của Word Cloud. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 691 | Hiểu mục đích của Lowercasing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 692 | Hiểu việc xử lý HTML. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 693 | Hiểu việc xử lý URL, mention và hashtag. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 694 | Hiểu việc xử lý ký tự đặc biệt và chữ số. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 695 | Hiểu Whitespace Normalization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 696 | Hiểu nguy cơ mất thông tin do normalization quá mức. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 700 | Hiểu Word-level Tokenization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 701 | Hiểu Sentence-level Tokenization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 702 | Hiểu Character-level Tokenization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 703 | Hiểu Subword Tokenization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 704 | Hiểu nguyên lý BPE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 705 | Hiểu Vocabulary Size. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 706 | Hiểu OOV Rate. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 707 | Hiểu sự đánh đổi giữa vocabulary và sequence length. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 711 | Hiểu khái niệm stop words. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 712 | Hiểu Mutual Information. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 713 | Hiểu Multinomial Naive Bayes. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 714 | Hiểu vì sao loại bỏ stop words không luôn mang lại lợi ích. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 718 | Phân biệt Stemming và Lemmatization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 719 | Hiểu Porter Stemmer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 720 | Hiểu Snowball Stemmer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 721 | Hiểu WordNet Lemmatizer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 722 | Hiểu POS tagging và vai trò đối với lemmatization. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 723 | Hiểu Collision Rate. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 724 | Hiểu Logistic Regression. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 725 | Hiểu Stratified 5-fold Cross Validation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 729 | Hiểu Bag of Words. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 730 | Hiểu Term Frequency. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 731 | Hiểu Inverse Document Frequency. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 732 | Hiểu TF-IDF. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 733 | Hiểu N-gram. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 734 | Hiểu CBOW và Skip-gram. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 735 | Hiểu Word2Vec. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 736 | Hiểu cách tổng hợp word embeddings thành document embeddings. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 737 | Hiểu Dimensions và Sparsity. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 738 | Hiểu Cosine Similarity. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 742 | Hiểu mục đích và hạn chế của t-SNE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 743 | Hiểu Silhouette Score. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 744 | Phân biệt silhouette theo nhãn thật và nhãn phân cụm. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 745 | Hiểu Sentence Transformer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 746 | Hiểu contextual embeddings. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 747 | Hiểu giới hạn token và truncation. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 748 | Hiểu K-Means. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 749 | Hiểu Linear SVM. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 750 | Hiểu Accuracy và Macro F1. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 751 | Hiểu Data Leakage trong Text Preprocessing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 755 | Giải thích ý nghĩa các nhãn HQ, LQ_EDIT và LQ_CLOSE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 756 | Giải thích sự khác biệt giữa các lớp. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 757 | Giải thích kết quả Mann–Whitney U. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 758 | Giải thích ý nghĩa của các p-value rất nhỏ. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 759 | Giải thích kết quả TTR và Zipf. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 760 | Giải thích các phát hiện từ Structural Analysis. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 761 | Giải thích căn cứ lựa chọn Title, Body hoặc Title + Body. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 762 | Giải thích từng bước Normalization Policy. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 763 | Giải thích cách bảo toàn thuật ngữ kỹ thuật. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 764 | Giải thích kết quả so sánh bốn tokenizer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 765 | Giải thích sự khác biệt về OOV. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 766 | Giải thích Tokenization Strategy được lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 767 | Giải thích kết quả Mutual Information. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 768 | Giải thích kết quả Naive Bayes trước và sau Stop Words Removal. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 769 | Giải thích Stop Words Policy. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 770 | Giải thích kết quả Collision Rate. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 771 | Giải thích kết quả Logistic Regression 5-fold CV. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 772 | Giải thích Morphological Normalization Policy. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 773 | Giải thích cấu hình N-gram. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 774 | Giải thích cấu hình Word2Vec. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 775 | Giải thích sự khác biệt giữa các biểu diễn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 776 | Giải thích kết quả Cosine Similarity. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 777 | Giải thích các biểu đồ t-SNE. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 778 | Giải thích kết quả Silhouette Score. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 779 | Giải thích căn cứ lựa chọn TF-IDF đối chứng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 780 | Giải thích kết quả Sentence Transformer. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 781 | Giải thích sự khác biệt giữa TF-IDF và embedding ngữ nghĩa. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 782 | Giải thích kết quả K-Means và Linear SVM. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 783 | Giải thích tác động của pipeline tổng hợp nếu đã đánh giá. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 784 | Giải thích cách kiểm soát Data Leakage. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 785 | Giải thích những hạn chế của thực nghiệm Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 791 | Rà soát toàn bộ Decision Log của Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 792 | Rà soát toàn bộ Decision Log của Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 793 | Hiểu vấn đề mà mỗi quyết định giải quyết. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 794 | Hiểu các phương án đã được xem xét. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 795 | Hiểu tiêu chí lựa chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 796 | Hiểu bằng chứng thực nghiệm. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 797 | Giải thích phương án được chọn. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 798 | Giải thích lý do không chọn các phương án còn lại. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 799 | Giải thích những giả định và hạn chế. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 803 | Giải thích vì sao không sử dụng tất cả kỹ thuật đã khảo sát trong pipeline cuối cùng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 804 | Giải thích khi nào một kỹ thuật có thể làm giảm chất lượng dữ liệu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 805 | Giải thích khi nào kết quả thống kê chưa đủ để đưa ra quyết định. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 806 | Giải thích sự khác biệt giữa tương quan và nhân quả. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 807 | Giải thích những kết quả không phù hợp với giả thuyết. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 808 | Giải thích các trường hợp không có phương pháp tốt nhất tuyệt đối. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 809 | Giải thích sự đánh đổi giữa chất lượng và chi phí. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 810 | Xác định những quyết định có thể thay đổi khi sử dụng dataset khác. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 811 | Phân biệt kết luận thực nghiệm với nhận định mang tính giả thuyết. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 815 | Đọc lại toàn bộ notebook Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 816 | Đọc lại toàn bộ notebook Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 817 | Hiểu mục đích của từng nhóm code cell. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 818 | Hiểu đầu vào và đầu ra của các hàm quan trọng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 819 | Hiểu cách dữ liệu được biến đổi qua từng bước. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 820 | Hiểu các tham số của thuật toán. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 821 | Hiểu cách tính các chỉ số. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 822 | Hiểu cách tạo bảng và biểu đồ. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 823 | Hiểu cách kiểm soát randomness. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 824 | Hiểu cách xử lý các trường hợp đặc biệt. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 825 | Hiểu cách kiểm soát Data Leakage. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 826 | Có thể giải thích code do AI hỗ trợ tạo ra. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 827 | Có thể sửa hoặc điều chỉnh một đoạn code quan trọng khi được yêu cầu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 828 | Không phụ thuộc vào AI để giải thích những nội dung đã thực hiện. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 832 | Giải thích cấu trúc repository. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 833 | Giải thích vai trò của pyproject.toml. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 834 | Giải thích vai trò của uv.lock. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 835 | Giải thích cách tải và chuẩn bị dữ liệu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 836 | Giải thích cách chuẩn bị tài nguyên bên ngoài. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 837 | Giải thích cách tái lập thực nghiệm. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 838 | Giải thích vai trò của random seed. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 839 | Giải thích cách tổ chức Jupyter Book. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 840 | Giải thích cách build book. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 841 | Giải thích cách hoạt động của GitHub Actions workflow. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 842 | Giải thích cách triển khai GitHub Pages. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 843 | Hiểu các giới hạn của khả năng tái lập. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 847 | Chuẩn bị phần giới thiệu tổng quan đồ án. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 848 | Chuẩn bị phần giải thích mục tiêu và phạm vi. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 849 | Chuẩn bị phần giải thích phương pháp nghiên cứu. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 850 | Chọn những phát hiện EDA nổi bật nhất. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 851 | Chọn những kết quả thực nghiệm Time Series quan trọng nhất. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 852 | Chọn những kết quả thực nghiệm Text quan trọng nhất. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 853 | Chọn những bảng và biểu đồ có giá trị giải thích cao. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 854 | Chuẩn bị sơ đồ pipeline của hai phần. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 855 | Chuẩn bị cách trình bày các quyết định quan trọng. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 856 | Chuẩn bị phần thảo luận hạn chế. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 857 | Chuẩn bị phần kết luận. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 858 | Xác định vị trí của từng nội dung trong Jupyter Book để có thể mở nhanh khi vấn đáp. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 864 | Chuẩn bị câu hỏi về mục tiêu đồ án. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 865 | Chuẩn bị câu hỏi về lựa chọn dataset. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 866 | Chuẩn bị câu hỏi lý thuyết Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 867 | Chuẩn bị câu hỏi lý thuyết Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 868 | Chuẩn bị câu hỏi về công thức toán học. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 869 | Chuẩn bị câu hỏi về kiểm định thống kê. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 870 | Chuẩn bị câu hỏi về thiết kế thực nghiệm. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 871 | Chuẩn bị câu hỏi về kết quả và biểu đồ. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 872 | Chuẩn bị câu hỏi về lựa chọn tham số. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 873 | Chuẩn bị câu hỏi về Data Leakage. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 874 | Chuẩn bị câu hỏi phản biện các quyết định tiền xử lý. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 875 | Chuẩn bị câu hỏi về hạn chế và khả năng cải thiện. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 876 | Chuẩn bị câu hỏi về khả năng tái lập. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 877 | Chuẩn bị câu trả lời dựa trên kết quả thực tế của đồ án. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 887 | Thực hành giới thiệu đồ án mà không đọc toàn bộ nội dung báo cáo. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 888 | Thực hành giải thích một kỹ thuật Time Series. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 889 | Thực hành giải thích một kỹ thuật Text. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 890 | Thực hành trình bày công thức toán học. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 891 | Thực hành giải thích một bảng kết quả. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 892 | Thực hành giải thích một biểu đồ. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 893 | Thực hành bảo vệ một quyết định preprocessing. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 894 | Thực hành trả lời câu hỏi phản biện. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 895 | Thực hành giải thích một đoạn code. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 896 | Ghi nhận các câu hỏi chưa thể trả lời. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 897 | Xác định các lỗ hổng kiến thức. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 898 | Ôn tập lại những nội dung chưa hiểu rõ. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 899 | Thực hiện lại vấn đáp thử sau khi bổ sung kiến thức. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 900 | Kiểm tra khả năng trả lời mà không phụ thuộc vào AI. | D5-PERSONAL: This is the student’s own knowledge, preparation, or oral-practice claim; repository evidence cannot certify it. Keep open for the student. |
| 927 | D.1 hoàn thành. | D1-GATE: Current release candidate is unsettled; no release commit. Keep open. |
| 928 | Part A, B và C đã được nghiệm thu. | D1-GATE: Current release candidate is unsettled; no release commit. Keep open. |
| 929 | Phiên bản phát hành chính thức được xác định. | D1-GATE: Current release candidate is unsettled; no release commit. Keep open. |
| 930 | Repository chứa đầy đủ mã nguồn. | D1-GATE: Current release candidate is unsettled; no release commit. Keep open. |
| 931 | Release commit đã được ghi nhận. | D1-GATE: Current release candidate is unsettled; no release commit. Keep open. |
| 935 | D.2 hoàn thành. | D2-GATE: No CI workflow run or GitHub Pages deployment. Keep open. |
| 936 | GitHub Actions workflow chạy thành công. | D2-GATE: No CI workflow run or GitHub Pages deployment. Keep open. |
| 937 | GitHub Pages deployment thành công. | D2-GATE: No CI workflow run or GitHub Pages deployment. Keep open. |
| 938 | Jupyter Book có URL công khai. | D2-GATE: No CI workflow run or GitHub Pages deployment. Keep open. |
| 939 | Phiên bản triển khai nhất quán với phiên bản phát hành. | D2-GATE: No CI workflow run or GitHub Pages deployment. Keep open. |
| 943 | D.3 hoàn thành. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 944 | Website có thể truy cập mà không cần đăng nhập. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 945 | Hai chương nghiên cứu xuất hiện đầy đủ. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 946 | Báo cáo tổng hợp xuất hiện đầy đủ. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 947 | Công thức, bảng và hình hiển thị đúng. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 948 | Không có lỗi nghiêm trọng ảnh hưởng đến việc chấm điểm. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 949 | Production Acceptance Record hoàn chỉnh. | D3-GATE: No public site or Production Acceptance Record. Keep open. |
| 953 | D.4 hoàn thành. | D4-GATE: No Moodle submission/record. Keep open. |
| 954 | Đã xác nhận thời hạn nộp chính thức. | D4-GATE: No Moodle submission/record. Keep open. |
| 955 | Đã nộp đúng một link Jupyter Book. | D4-GATE: No Moodle submission/record. Keep open. |
| 956 | Đã nộp trước thời hạn. | D4-GATE: No Moodle submission/record. Keep open. |
| 957 | Moodle xác nhận nộp bài thành công. | D4-GATE: No Moodle submission/record. Keep open. |
| 958 | Link đã nộp có thể truy cập. | D4-GATE: No Moodle submission/record. Keep open. |
| 959 | Submission Record hoàn chỉnh. | D4-GATE: No Moodle submission/record. Keep open. |
| 960 | Có phương án duy trì URL đến hết kỳ chấm điểm. | D4-GATE: No Moodle submission/record. Keep open. |
| 964 | D.5 hoàn thành. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 965 | Hiểu các nội dung lý thuyết. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 966 | Hiểu toàn bộ thiết kế thực nghiệm. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 967 | Có thể giải thích code. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 968 | Có thể giải thích kết quả. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 969 | Có thể bảo vệ các quyết định. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 970 | Hiểu những hạn chế của đồ án. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 971 | Sẵn sàng tham gia vấn đáp. | D5-GATE: Personal readiness cannot be independently attested; keep open. |
| 977 | Hoàn thành D.1. | M1-GATE: Release, deployment, production validation, and submission incomplete; keep open. |
| 978 | Hoàn thành D.2. | M1-GATE: Release, deployment, production validation, and submission incomplete; keep open. |
| 979 | Hoàn thành D.3. | M1-GATE: Release, deployment, production validation, and submission incomplete; keep open. |
| 980 | Hoàn thành D.4. | M1-GATE: Release, deployment, production validation, and submission incomplete; keep open. |
| 981 | Đồ án đã được nộp thành công. | M1-GATE: Release, deployment, production validation, and submission incomplete; keep open. |
| 985 | Hoàn thành D.5. | M2-GATE: Oral preparation not evidenced; keep open. |
| 986 | Đã chuẩn bị đầy đủ cho phần vấn đáp. | M2-GATE: Oral preparation not evidenced; keep open. |
| 990 | Hoàn thành M1. | D-GATE: Part D not complete; keep open. |
| 991 | Hoàn thành M2. | D-GATE: Part D not complete; keep open. |
| 992 | Hoàn thành toàn bộ Part D — Finalization & Delivery. | D-GATE: Part D not complete; keep open. |
| 1000 | Tiếp nhận phiên bản đã nghiệm thu từ Part C. | FLOW-RELEASE: Candidate acceptance/release version is not final; keep open. |
| 1001 | Xác định release version. | FLOW-RELEASE: Candidate acceptance/release version is not final; keep open. |
| 1002 | Commit và push phiên bản chính thức. | FLOW-RELEASE: Candidate acceptance/release version is not final; keep open. |
| 1006 | Kiểm tra GitHub Actions. | FLOW-DEPLOY: No GitHub Actions build/deployment run; keep open. |
| 1007 | Build sản phẩm. | FLOW-DEPLOY: No GitHub Actions build/deployment run; keep open. |
| 1008 | Deploy GitHub Pages. | FLOW-DEPLOY: No GitHub Actions build/deployment run; keep open. |
| 1012 | Kiểm tra khả năng truy cập công khai. | FLOW-PROD: No public production validation; keep open. |
| 1013 | Kiểm tra nội dung. | FLOW-PROD: No public production validation; keep open. |
| 1014 | Kiểm tra hiển thị và điều hướng. | FLOW-PROD: No public production validation; keep open. |
| 1015 | Xử lý các lỗi phát sinh. | FLOW-PROD: No public production validation; keep open. |
| 1019 | Xác nhận yêu cầu nộp bài. | FLOW-SUBMIT: Submission requirements/current deadline and Moodle submission not confirmed; keep open. |
| 1020 | Nộp link Jupyter Book. | FLOW-SUBMIT: Submission requirements/current deadline and Moodle submission not confirmed; keep open. |
| 1021 | Xác nhận bài nộp thành công. | FLOW-SUBMIT: Submission requirements/current deadline and Moodle submission not confirmed; keep open. |
| 1022 | Duy trì sản phẩm công khai. | FLOW-SUBMIT: Submission requirements/current deadline and Moodle submission not confirmed; keep open. |
| 1026 | Ôn tập trong quá trình triển khai Part A và Part B. | FLOW-ORAL: Personal oral prep is not certified by repo evidence; keep open. |
| 1027 | Tổng hợp kiến thức và Decision Log trong Part C. | FLOW-ORAL: Personal oral prep is not certified by repo evidence; keep open. |
| 1028 | Hoàn thiện Question Bank. | FLOW-ORAL: Personal oral prep is not certified by repo evidence; keep open. |
| 1029 | Thực hành vấn đáp. | FLOW-ORAL: Personal oral prep is not certified by repo evidence; keep open. |

## Checked Part D claims to reconcile

- **D.1.1 line 50:** Text G4 PASS cites the old code/source hash `30c575…`; current Text ordered code hash is `a8d0422270a63e0fbef18fa95052ab7b5480b3fbe2ab0624fb918636ba31aafe` and `56ce34a6` has no output. Reopen.
- **D.1.1 line 51:** Part C G5 PASS is for the previous Text hash `5cf35…`; current source is `bdabb1924dbd03cebc9de4c5b3819e38aa816e3b61c1b39be61840016d463b57`. Reopen.
- **D.1.1 line 52–55, 57–58:** the blanket DoD/mandatory-coverage/report/runtime/TODO claims are not current-candidate acceptance because the Text source changed after G4/G5 and the user-authorized Text content additions are in progress. Reconcile after current G4.
- **D.1.1 line 54:** “both notebooks ran clean” is no longer true for current files as stored: Temporal is complete, but Text has only 23/24 output cells after the source change.
- **D.1.1 line 56:** “Book execute build succeeded” is unsupported. The combined execute build was user-cancelled during Text execution.
- **D.1.2 line 65–66:** source hashes and notebook/report consistency were once exact in G5, but current Text hash diverged. Refresh the hashes and consistency review.
- **D.1.2 line 67:** the candidate is still expanding to address non-conditional Text research rows; do not call scope frozen.
- **D.1.3 lines 72–83:** branch remains `main` and worktree is dirty. Recheck the inventory after Text work; README and current Text source have changed/stale claims. No release commit exists.
- **D.1.5 Release Record:** Part B/G5 source hashes are stale; “40 cells” is not the current layout (24 Text + 26 Temporal code cells; current Text has 23 outputs); “local execute build PASS” conflicts with the cancelled execute log. Replace the record only after final-candidate QA; no checklist edits were made by this audit.
- **D.2.1 line 138:** workflow initialization is supported by current `.github/workflows/deploy.yml`; repository Pages configuration is still unverified.

## Release boundary

No checklist changes were made. No commit, push, GitHub Pages configuration change, deployment, Moodle activity, or submission was performed. The mapping is a read-only audit of the current snapshot; rerun G4/G5 and refresh this mapping after any further Text source/output change.
