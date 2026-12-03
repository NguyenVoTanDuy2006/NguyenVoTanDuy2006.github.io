# Part C.1/C.2 evidence review — 2026-12-02

**Scope:** C.1.1 lines 39–55, C.1.2 lines 59–68, C.1.3 lines 74–110, C.2.1 lines 213–214, and C.2.2 lines 221–240 of `docs/Quality&Book.md`.

**Verdict:** Most technical rows have evidence to tick, with the validation OOV selection exception and several broad code-quality checks still open or unverified. This is a read-only review: no checklist, notebook, or product file was changed; no notebook cells were executed.

## Candidate identity and checks

| Artifact | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| `book/time_series/temporal.ipynb` | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| `src/individualproject/text/preprocessing.py` | `63ccb7b8e81798a5217e92c9c7e8eb6cc26fa94a3ecca7bafa4c1209f019d2b8` |
| `src/individualproject/text/semantic.py` | `aa59b6dc722f8d141f50b5cb8670916294799659fdf11dbe56de3a89439fca48` |
| `scripts/restore_data.py` | `9ae86ef68275149a1c683a2d4b6cd2e1880b81e394867d5018781aec9f8d568c` |
| `docs/Quality&Book.md` | `9cb5202828561da11b245fc6117e1e53d83efd8ef1ae158c4128aababf0419b3` |
| `README.md` | `1aad7da4bf688364567829efdbdbf1575433f63f43e0d4d67eb02adce2603cfa` |
| `docs/dataset_snapshot.md` | `8f8b65f4568fd6cb1a4ef132c11fe4d6ad0c011d842dfdd7d6abd9c1c2d01fc9` |
| `docs/time_series_dataset_columns.md` | `3b6bebcbb26a266ef1ca21a1e41ad05cf66dcfbe4ef98bc78f2f95962fa5af46` |

At the start of this review, root and docs manifests matched at SHA-256 `68a3174ea02801eb953e7027c2a809ca7d20f7ed662f301734dbd36339061f77` (43 entries), and `sha256sum -c` passed. README and dataset-snapshot documentation were updated afterward; the 68a manifest is now stale and must be refreshed. The notebook and source hashes above match the requested candidate.

The saved notebooks contain 26 Temporal and 25 Text code cells, with execution counts 1–26 and 1–25 and no error outputs. Prior exact-hash G4 reviews match the saved results to the report. This review read source and saved outputs only; it did not run code cells.

## C.1.1 — Code structure and organization

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 39 | SAFE TO TICK | The repo separates `book/`, reusable `src/individualproject/text/`, restore/preview scripts, data, and docs. No misplaced project code was found in the scoped tree review. |
| 40 | SAFE TO TICK | Temporal notebook has six numbered analysis stages and explanatory Markdown; 26 ordered code cells cover import/EDA, corrections, imputation, tests, decomposition, forecast, and Granger analysis. |
| 41 | SAFE TO TICK | Text notebook has numbered study sections and a shared preprocessing/semantic package; 25 ordered cells map to EDA, normalization, tokenizers, vector spaces, embedding, and locked evaluation. |
| 42 | SAFE TO TICK | Saved execution counts are consecutive and follow the visible section order in both notebooks; the sequential run record agrees. |
| 43 | SAFE TO TICK | Code cells sit beneath descriptive section headings; ids such as `temporal-daily`, `text-load`, and `text-silhouette-per-label` identify their purpose. |
| 44 | SAFE TO TICK | Python names use snake_case, constants use uppercase, and estimator conventions such as `X_train`/`y_train` are consistent within the experiments. Raw dataset names such as `Id`/`Y` are intentionally preserved at input boundaries. |
| 45 | KEEP OPEN | The two branches use domain-specific names and output labels; no cross-notebook naming inventory or explicit shared convention was reviewed. A brief mapping of dataset/feature/result names remains the evidence needed. |
| 46 | SAFE TO TICK | Repeated Text parsing, vectorization diagnostics, embeddings, and restore behavior are factored into helpers. Temporal-only transformations/features remain local to the single notebook that uses them; no obvious copy-pasted analysis block was found. |
| 47 | SAFE TO TICK | Reused Text behavior is in `preprocessing.py`/`semantic.py`; dataset restoration is in `scripts/restore_data.py`. No repeated cross-notebook helper was identified that requires a shared module. |
| 48 | KEEP OPEN | Seed/alpha and model configuration are named, but substantive settings remain distributed by section (e.g. forecast split/history window and estimator options). Consolidate or document the rule for local configuration before marking centralized. |
| 49 | KEEP OPEN | Many values are explained, but a complete magic-number pass is still needed. Examples include the 30-day local baseline, 14-lag search bound, 200/300-tree options, and 0.8 forecast split; document each rationale or promote meaningful settings to named constants. |
| 50 | UNVERIFIED | No full unused-import linter was run. The earlier AST audit covered undeclared third-party imports, which does not prove imports are used. |
| 51 | UNVERIFIED | No whole-project unused-variable/function analysis was run; keep open until a static usage/lint review or scoped manual sweep is recorded. |
| 52 | SAFE TO TICK | Every saved code cell has an analytical heading and output; manual marker/context audits are described analyses, not scratch cells. No temporary test/debug cell was apparent. |
| 53 | SAFE TO TICK | A static scan found no code-like commented-out statements in notebook code cells. |
| 54 | SAFE TO TICK | No hard-coded personal absolute path appears in source/code cells; project paths are derived from the repository root. One saved `TqdmWarning` output contains the local `.venv` path, which is display-only and not a code dependency. |
| 55 | KEEP OPEN | Style is broadly consistent, but no full notebook/module formatting or style pass was performed. The prior `git diff --check` was scoped to changed documentation, not this entire code surface. |

## C.1.2 — Code documentation

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 59 | SAFE TO TICK | Markdown headings define the groups and their purpose before code cells in both notebooks. |
| 60 | KEEP OPEN | Complex correction-validation and manual audit cells are large. Explanatory Markdown exists, but a complete check for inline comments at the key branch/guard decisions was not performed. |
| 61 | SAFE TO TICK | Prior AST review found docstrings on the important Text/restore functions; current source hashes include those documented functions. |
| 62 | SAFE TO TICK | `pair_indices` now documents input constraints and its two `(n_pairs, 2)` output arrays; the other key parsing, embedding, and restore functions specify their contracts. |
| 63 | SAFE TO TICK | The 500-pair descriptive workload/seed rationale is in `pair_indices`; MiniLM batch/cache/shard limits and restore hash-buffer/timeout intent are documented. Notebook Markdown states the 600-row shared probe design. |
| 64 | SAFE TO TICK | HTML-wrapper/raw-body fallback, pre/code regions, technical-token preservation, source correction semantics, and truncation policy are described in helpers and notebook Markdown. |
| 65 | SAFE TO TICK | Decision logs describe input, normalization, tokenizer, stop-word, morphology, truncation, imputation, transformation, and forecast choices; no material unexplained data-changing branch was found in the scoped review. |
| 66 | SAFE TO TICK | Prior exact-source reviews found no contradiction; current doc-only edits preserve the executable logic per the recorded AST comparison. |
| 67 | UNVERIFIED | A full editorial pass for repeated code/prose across every notebook section was not done. |
| 68 | UNVERIFIED | A full bilingual terminology pass across both notebooks was not done; no specific mismatch was identified in this scoped review. |

## C.1.3 — Technical correctness

### Time Series

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 74 | SAFE TO TICK | `temporal-sort-raw` sorts by date; `temporal-date-audit` checks missing/duplicate dates and nulls before downstream analysis. |
| 75 | SAFE TO TICK | Cells `temporal-daily` and `cf1f4ad8` derive daily differences and compare level/log/difference/Box–Cox candidates; the G4 output review matches the reported transform. |
| 76 | SAFE TO TICK | `unit_root_diagnostics` rejects non-finite series and runs ADF, KPSS, and Phillips–Perron; it records KPSS interpolation bounds rather than treating a boundary p-value as exact. |
| 77 | SAFE TO TICK | Cell `af93e9da` masks seeded 5% MCAR points, uses `limit_area="inside"`, compares only common recoverable dates, and asserts unmasked observations are unchanged. |
| 78 | SAFE TO TICK | Cell `9745e057` computes additive, shifted multiplicative, and robust STL decompositions, reconstructs components on a common index, and checks STL residual identity. |
| 79 | SAFE TO TICK | Cell `1351da1c` reports the two complementary anomaly methods; saved anomaly counts and the report agree in the exact-hash Temporal G4 addendum. |
| 80 | SAFE TO TICK | Forecast cell `628d0f2a` builds lag and rolling features using prior observations; the later prefix recomputation checks their cutoff behavior. |
| 81 | SAFE TO TICK | `make_forecast_features` labels a row at target date using `series.shift(1)` and asserts the forecast dataset aligns to `target_series.index[history_window:]`. |
| 82 | SAFE TO TICK | Cell `628d0f2a` selects a chronological 80/20 cutoff; `X_train.index.max() < X_test.index.min()` is asserted. |
| 83 | SAFE TO TICK | The forecast code recomputes features using prefixes at the test start and correction dates, then asserts equality with full-series features at those cutoffs. This directly tests the main future-information boundary. |
| 84 | SAFE TO TICK | Cell `1f24e9e5` computes MAE/RMSE on aligned test dates; `d5acb821` uses stationary transforms, BIC lag selection, two-direction causality tests, and BH adjustment. The report discloses non-white residuals and does not claim strong causal proof. |

### Text

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 88 | SAFE TO TICK | `preprocessing.py` and cell `2614d600` implement/test cumulative normalization, HTML/code handling, and technical-token preservation; exact-source G4 review found no mismatch. |
| 89 | SAFE TO TICK | Token functions emit the tokens consumed by vectorizers through identity tokenization; cell `d692f770` fits and transforms the controlled matrices with that interface. |
| 90 | SAFE TO TICK | Vocabulary is built from training documents/fit folds; validation is transformed or measured against that vocabulary rather than used to fit vectorizers. |
| 91 | SAFE TO TICK WITH CAVEAT | `0a10f5b4` computes unknown tokens against the training vocabulary and reports OOV/total. Validation OOV was later consulted in tokenizer selection, so the metric is valid but the validation split is conditional. |
| 92 | SAFE TO TICK | `binary_mutual_information` computes binary presence/label MI; Text cell `f4313ed7` uses it, and `3a214e6a` calculates and reports morphology collision groups/rate. |
| 93 | SAFE TO TICK | Cell `d692f770` fits representation vectorizers on `inner_fit` and transforms `inner_eval`; held-out vectorizers are fit on train and applied to valid in `5c67f9bf`. |
| 94 | SAFE TO TICK | `semantic.py` pins model/revision, preserves row order, validates float32 unit-norm embeddings, and the notebook verifies all rows are present. |
| 95 | SAFE TO TICK | `feature_shape` reports matrix shape, zero count/fraction and storage; saved comparison tables and report agree. |
| 96 | SAFE TO TICK | Cosine uses normalized vectors; overall and per-class silhouette use the same 600-row internal-train sample and cosine metric. The weighted-mean assertion passed in saved cell `text-silhouette-per-label`. |
| 97 | SAFE TO TICK | Cell `d692f770` uses a stratified 600-row internal sample, optional SVD for sparse inputs, fixed-seed t-SNE, and Markdown explicitly limits it to neighborhood visualization. |
| 98 | SAFE TO TICK WITH CAVEAT | Controlled comparisons use common rows/splits and state where the representation or preprocessing bundle changes. Decision Log D8/D9 avoids attributing bundle effects to an individual step. |
| 99 | KEEP OPEN — CONDITIONAL HOLDOUT | D4 consults validation OOV before tokenizer choice. Labels/performance are not used, and the protocol/report disclose the limitation, but validation is not an untouched estimate. Keep the holdout/leakage row open unless selection becomes train-only and a new untouched test is used. |

### Shared checks

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 103 | SAFE TO TICK FOR REVIEWED METRICS | G4 reviews verified core MAE/RMSE, Macro-F1, silhouette and Granger outputs against code/report; MI and collision definitions are explicit in code. A separate formula audit of every displayed statistic was not rerun here. |
| 104 | SAFE TO TICK | Temporal quality/date audits and Text cell `text-label-audit` check missing/duplicate inputs; parser and restoration functions define behavior for null/incorrect snapshots. |
| 105 | KEEP OPEN | Key values have checks (`np.isfinite` forecast features/predictions; embedding validation), but a full NaN/Inf audit of every important intermediate and displayed metric was not performed. |
| 106 | SAFE TO TICK | Forecast index assertions, ordered embedding row assertions, aligned labels and shape checks cover the primary outputs; exact G4 review corroborates those results. |
| 107 | SAFE TO TICK FOR REPORTED METRICS | Metric outputs match the report for MAE/RMSE, Macro-F1, confusion matrices, silhouette and Granger adjustment; no metric/result mismatch was found. |
| 108 | KEEP OPEN | The code has guards for duplicate dates, missing classes, insufficient pairs, empty/invalid embeddings, and untestable Granger transforms, but there is no systematic edge-case matrix for all helpers. |
| 109 | KEEP OPEN | The Temporal code handles KPSS interpolation warnings; saved Text output contains a non-fatal `TqdmWarning: IProgress not found`. The warning inventory and whether the UI warning should be removed/documented remain open. |
| 110 | SAFE TO TICK | Static scan found no global ignore filter; KPSS interpolation warnings are explicitly captured with `simplefilter("always", InterpolationWarning)`. The saved Tqdm warning remains visible rather than suppressed. |

## C.2.1 resource/platform notes

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 213 | SAFE TO TICK | Current README says clean lockfile environment was checked on Linux x86_64/CPython 3.12.14, with Windows/macOS unverified. This records the tested OS boundary rather than claiming cross-platform support. |
| 214 | SAFE TO TICK WITH LIMITATION | README reports CPU PyTorch/no GPU requirement and observed sizes (65 MB raw, 353 MB intermediate/cache, 88 MB HF cache); it explicitly says peak RAM and minimum RAM were not measured. These are observed figures, not universal minima. |

## C.2.2 dataset source records

The five local CSV checksums matched `docs/dataset_snapshot.md`; a streaming read confirmed 1,696×20 equipment rows, 28×16 correction rows, 1,696×5 personnel rows, 45,000 and 15,000 Stack Overflow rows, and balanced class counts (15,000/5,000 per label). The Text schema is `Id, Title, Body, Tags, CreationDate, Y`. Public Kaggle/GitHub source links tested returned HTTP 200. Kaggle metadata currently reports Ukraine title/creator/license/version `2022 Russia Ukraine War` / Petro Ivaniuk / CC BY-NC-SA 4.0 / 524, and Text `60k Stack Overflow Questions with Quality Rating` / Eisa / `Data files © Original Authors` / 13.

| Line | Verdict | Evidence and remaining gap |
|---:|---|---|
| 221 | ALREADY CHECKED; EVIDENCED | Kaggle dataset and pinned GitHub source are named and linked. |
| 222 | ALREADY CHECKED; EVIDENCED | `scripts/restore_data.py`, pinned commit, ordered CSV export, and checksum commands document restoration. |
| 223 | SAFE TO TICK | Kaggle dataset and metadata endpoints returned HTTP 200; GitHub commit/repository links also resolve. |
| 224 | SAFE TO TICK | Kaggle metadata names Petro Ivaniuk; `time_series_dataset_columns.md` identifies Petro Ivaniuk (`piterfm`). |
| 225 | SAFE TO TICK WITH DISCLOSED SOURCE-LICENSE DIFFERENCE | Dataset docs record Kaggle CC BY-NC-SA 4.0 and GitHub MIT separately; the actual snapshot is reconstructed from the pinned GitHub commit. Keep both statements; no license equivalence is claimed. |
| 226 | SAFE TO TICK | Dataset snapshot records the exact GitHub commit/date; metadata gives current Kaggle version/update. Text version 13 and its 2020-10-12 update are recorded. |
| 227 | SAFE TO TICK | Snapshot tables show 2022-02-25–2026-10-17; README/notebook distinguish the 2022-05-01–2026-10-17 equipment-analysis window. |
| 228 | SAFE TO TICK | Required three Ukraine CSVs and Text `train.csv`/`valid.csv` plus hashes are listed. |
| 229 | SAFE TO TICK | `time_series_dataset_columns.md` documents source schema, meanings, coverage and missing values; Text snapshot records schema and feature-use scope. |
| 233 | ALREADY CHECKED; EVIDENCED | Kaggle Stack Overflow dataset source is identified. |
| 234 | ALREADY CHECKED; EVIDENCED | Kaggle v13 download/restore path and checksum verification are documented. |
| 235 | SAFE TO TICK | Kaggle dataset/version 13 endpoint and GitHub repository returned HTTP 200. |
| 236 | SAFE TO TICK | Kaggle metadata names Eisa; upstream repository cites Issa Annamoradnejad, Jafar Habibi, and Mohammadamin Fazli. |
| 237 | SAFE TO TICK WITH DISCLOSURE | README/Book describe Kaggle’s “Data files © Original Authors,” upstream package MIT, and post-level CC BY-SA 3.0/4.0 dates. This reconciles source metadata without claiming the package license replaces post licenses. |
| 238 | SAFE TO TICK | Dataset snapshot records Kaggle v13 and 2020-10-12 update; file checksums pin the analyzed bytes. |
| 239 | SAFE TO TICK | Snapshot lists `train.csv`/`valid.csv`, sizes, SHA-256, row counts, and split sizes. |
| 240 | SAFE TO TICK | Snapshot documents all six columns and three labels; Book intro defines `HQ`, `LQ_EDIT`, and `LQ_CLOSE`. |

## Limits and handoff

- The current 43-entry manifest was valid at review start, but README and dataset snapshot changed during this review; refresh both manifests and rerun `sha256sum -c` after this report is added.
- The Text validation OOV choice is explicitly disclosed but still prevents an untouched-holdout claim; preserve that boundary in any checklist wording.
- No notebook/build rerun, exhaustive linter, complete terminology edit, formula-by-formula audit, or full edge-case matrix was performed. Rows labeled KEEP OPEN/UNVERIFIED above should remain open until their specific gap is addressed.
