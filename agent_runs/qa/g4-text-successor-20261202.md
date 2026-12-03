# Text G4 Successor Review — 2026-12-02

**Verdict: PASS with a disclosed holdout limitation.** The Markdown-only correction resolves the prior exact-candidate mismatch. The saved outputs, code, and report align for the current notebook hash. This is a G4 notebook/result review only; it is not G5 render, link, or visual approval.

## Exact candidate

| Artifact | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| ordered code-cell `(id, source)` | `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| `docs/text_checklist.md` | `f91c7df3508f7e9256f655b48737102f3c376350606a4aff45a60987b0d3258f` |

The notebook has 25 code cells, execution counts 1–25, 113 saved output items, zero error outputs, and passes `nbformat.validate`. The sequential MCP run record `agent_runs/text/mcp-final-sequential-complete-20261202.md` identifies this notebook and code-source hash, confirms ordered execution and records a successful idle kernel before output persistence.

## Reviewed findings

- **Per-class silhouette passes.** Cell `text-silhouette-per-label` ran at execution count 21 on the same common 600-row internal-train probe used by cell `d692f770`, with 200 rows per true label. It computes cosine silhouettes in the five original feature spaces and groups scores by label. Its saved weighted means are −0.0090 (BoW), 0.0012 (TF-IDF 1), 0.0007 (TF-IDF 2), 0.0005 (TF-IDF 3), and −0.0113 (Word2Vec). The cell's weighted-mean assertion against cell 20 passed at `rtol=1e-6`, `atol=1e-8`. Labels are used for stratification/grouping, not feature fitting or model selection. This supports the now-checked `docs/text_checklist.md:854` item.
- **Aggregate report values match.** `book/report.md:42–43` matches the notebook’s aggregate traditional and controlled TF-IDF N0/MiniLM silhouette outputs, including K-Means values 0.0007/0.0285. The report’s validation table at lines 49–51 matches saved cell 24 E0/E1/E2 Macro F1 values 0.6893/0.7606/0.6819. Omitting the new class breakdown from the concise report does not contradict its aggregate claims.
- **Runtime prose is corrected.** Markdown cell `89c12c9b` now states E0/E1 feature fit-and-transform times of 8.945/9.126 seconds, matching the saved cell `5c67f9bf` and final cost table in cell `a51c4a3e`.
- **Holdout limitation remains explicit.** Tokenization cell `0a10f5b4` consulted validation OOV/length statistics before the D4 tokenizer choice. Validation labels and scores were not used for selection; the validation class counts in `text-label-audit` are descriptive, the MiniLM cache shard is label-independent, and `valid_labels` is assigned after `pipeline_config` is printed in cell `5c67f9bf`. The notebook and report disclose that validation OOV influenced tokenizer selection and describe holdout scores as conditional rather than independent. This follows the disclosure path in `docs/instution.md:111`, but it does **not** satisfy the stricter post-selection wording of `docs/text_checklist.md:468`; that row is now open and should remain open unless tokenizer selection is made train-only and evaluated on a new untouched test.
- **G5 remains pending.** No current render-only Book build, route/link check, or visual inspection is covered by this G4 review.

## Checks performed

- `sha256sum` on the exact notebook/report/checklist; independently recomputed the ordered code-source hash.
- Parsed notebook JSON and inspected saved outputs for cells `d692f770`, `text-silhouette-per-label`, `55e88ab5`, `5ea8b2be`, `5c67f9bf`, and `a51c4a3e`.
- `.venv/bin/python` with `nbformat.validate` — passed.
- Rechecked `docs/instution.md:104–111`, `docs/text_checklist.md:468, 845–856`, and `book/report.md:39, 42–53`.
- No notebook execution, build, MCP call, or checklist change was performed during this successor review.
