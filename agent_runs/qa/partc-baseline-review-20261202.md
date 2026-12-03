# Part C baseline review — 2026-12-02

**Gate verdict: NEEDS_FIX — not READY_FOR_RELEASE.** The project framing, source links, lockfile, book TOC and most reported analysis are coherent. The exact current Text notebook has an unexecuted code cell, the latest successful render predates that cell, and release-facing status documents still report an older G5 PASS. No product files or checklists were edited.

## Reviewed revision

HEAD: `9dfdbc45d196d879b465b14392d139e2dff93160` (dirty workspace).

| File | SHA-256 |
|---|---|
| `README.md` | `108559c657baf77835ce66a501b152c0b688ec5bd971db25536165b62c1fc7ef` |
| `book/index.md` | `c6b38dc3da6142fbb33ce3cb6dcdc54229e36dbc5b1031ebd91e3380b2507973` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| `myst.yml` | `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2` |
| `pyproject.toml` / `uv.lock` | `5a26fecaf41464acac087cf8458567982083d93e22b34657a98414cda327ef94` / `ce122106f149eccf3133cdea95c43dcd0ee9dc2ce6f8a79ac7bdf54b365c4d17` |
| `.github/workflows/deploy.yml` | `11836dd0461b9d6c90bef0eb8b7af0e6c2e64c88cb682db1158d5c5e7d677209` |
| `docs/preprocessing.md` / `docs/instution.md` | `d472c80256883f62e62a342cbd4e662de41ed70f5886a59dc778886d519b1e48` / `295e9822ea02c28ebb9337dbc61e00a9f0ddd34634b22df640fc347dcb537848` |
| `docs/Quality&Book.md` / `docs/execution_state.md` | `583187da2f1e91a1be7cdf97f4d636beb4f6b1162304f0c3700a981470719766` / `088110ddb07139f80dc9fce437865068914c5f47cb1986842d9ed8328aac9288` |
| `docs/progress_summary.md` | `175cc12e3daf702a60630b509612b757bdaa03b3fef1945463e3b1c2e61e8ab2` |
| Text notebook / ordered code-cell `(id, source)` SHA | `0665e87699ce06a9e1f44b48eab33bba3fe3e5c7627ec843d03931892b5ca9fb` / `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| Temporal notebook / ordered code-cell `(id, source)` SHA | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` / `14b9018fb56ac6483af73e04268eb65da3d97d0b17580cc5c0a7b2f39481c233` |
| Text / Temporal checklist | `039ab619d31f3fc2b28bf9ce1840e5bcd9dfcae13885e35350f02f4587b651cc` / `de46ffd740312558ee677ae802d604836d9bd44a1960a88c476f2b12745e283f` |
| Prior `docs/agent_runs/qa/g5-final.md` | `173ca050bb78e02f81e0ea732e2b8f2e7ad336636433e01ff888c6fab93fa6c5` (its candidate hashes are older) |

## Nine-row rubric mapping

| Rubric row | Review status | Evidence and limits |
|---|---|---|
| Temporal — stationarity and STL | **PASS for Part A** | Current 26/26 outputs, zero errors, sequential counts 1–26; current code-source hash matches the persisted Temporal run. Saved stationarity/STL results match the report. See the current-hash addendum `g4-temporal-addendum-20261202.md`. |
| Temporal — anomaly detection and feature matrix | **PASS for Part A** | Saved Z-score/Isolation Forest/STL–MAD counts are 39/33/285, with 303 dates flagged by at least one method; prior G4 confirms feature protocol and limits. |
| Temporal — Random Forest and Granger | **PASS for Part A** | Current forecast outputs match report values; BH-adjusted Granger p-values and residual autocorrelation match. Report does not claim real-world causation. |
| Text — EDA and Zipf | **Conditional on exact-candidate run** | Prior Text evidence/output remains present, but current Text source has changed since the accepted G4/G5 snapshots. No current full sequential execution or G5 exists. |
| Text — normalization and tokenization/OOV | **Conditional on exact-candidate run** | Report discloses that validation OOV influenced D4, that labels/performance did not, and calls validation scores conditional. Exact-current integration gate remains open. |
| Text — vectorization, silhouette and Sentence Transformer | **Needs current output** | Existing overall representation outputs remain saved. New cell `text-silhouette-per-label` is statically sound and uses the same common `probe_positions`, `probe_labels`, five traditional `eval_matrices`, cosine metric and original feature spaces as the overall silhouette. It groups per-row scores and asserts the class-count-weighted mean equals the prior overall score. The matrices are fitted/trained on `inner_fit`; `inner_eval` is a stratified split from `train`, not `valid`. Labels are used for stratified sampling/group summaries, not feature fitting or model selection. Cell has no output; checklist row 854 remains open. |
| Code quality and reproducibility | **Needs exact-candidate execution** | `uv lock --check` passes; README has restore/build commands and local cache setup. Current Text has 25 code cells, 24 outputs, zero saved errors; one cell is unexecuted. The previous clean environment/build evidence predates this source. |
| Repository, README and Book | **Needs documentation refresh** | Student name/ID, data links, repository framing, TOC, Python/Node setup, workflow and root-domain base URL are coherent. However README still says Text has 24 cells and claims G4/G5 PASS plus four-route 500 px review; the current notebook has 25 cells and no exact-candidate G5/visual review. Local source links and all four TOC files exist. |
| Report, analysis and discussion | **Content largely matches saved evidence; exact render UNVERIFIED** | Report values checked against current Temporal outputs and existing Text outputs; validation-OOV and manual-marker limits are disclosed. No current render/build or browser review covers the new Text cell. |

## Release-blocking findings

- **P0 / BLOCK — current Text execution and integrated build are unverified.** The Text file has 25 code cells, 24 outputs/counts and zero saved errors; `text-silhouette-per-label` has no execution count or output. The current exact code hash is `6cef436…`. The latest successful render-only log (`agent_runs/qa/g5-render-only-build-20261201.log`, SHA `1adccdc5e060421e8f15149972e1369e754ac3e5c68b49095b5b239f49f07df5`) covers the prior Text SHA `1c92d3…`, before this cell. The full clean build log for the earlier 23-cell Text candidate is not current; the latest clean-rerun log states `CANCELLED_BY_USER` during Text and is not G5 evidence. This fails the exact-revision execution/build requirement in `docs/preprocessing.md` §§1 and 9 and `docs/instution.md` §11.
- **MAJOR — stale release status claims.** README lines 14–22 say both notebooks ran sequentially, Text had 24 cells, and G4/G5 passed with a four-route 500 px review. Current Text has 25 cells; `docs/execution_state.md` explicitly says the 500 px review was not run for the current candidate. `docs/progress_summary.md` still declares `READY_FOR_RELEASE` and a clean 40-cell run. `docs/Quality&Book.md` lines 1119–1127 and C.6/C.7 retain PASS/checked claims linked to old `docs/agent_runs/qa/g5-final.md`; its recorded README/report/notebook hashes do not match this revision. Reconcile these after exact-candidate QA; do not use them as current acceptance evidence.
- **MAJOR — no exact-candidate visual G5.** The current render-only build and its 150-link check cover Text `1c92…`; screenshots/500 px checks do not cover the new cell. After saving current outputs, run the requested strict render-only build and inspect the exact four routes, links, layout and diagrams.

The README’s “true mention/hashtag prevalence” limitation is compatible with row 188’s bounded manual sample audit: the sample is evidence under a literal-marker/parser definition, not ground-truth prevalence for all possible references.

## Required next step

Run the current Text notebook sequentially from a fresh MCP kernel, confirm the new silhouette weighted-mean assertion and save 25/25 outputs with zero errors. Then run the strict render-only build on those exact outputs, complete exact-candidate route/link/visual QA, and only then reconcile README, progress summary and Part C PASS claims. Keep public deployment and submission gated; none was performed.

## Checks performed

- `git rev-parse HEAD`; `sha256sum` on reviewed files; current notebook code-cell hash/count/output/error scan; `nbformat.validate` for both notebooks.
- `uv lock --check` — exit 0 (`Resolved 152 packages`).
- `git diff --check` — exit 0.
- YAML parse of `myst.yml`; all four TOC source files exist; relative local links in README, book index, report and `docs/Quality&Book.md` resolve to existing source files.
- Read existing MCP/G5 logs and current saved outputs. No notebook execution or build was run for this review.
