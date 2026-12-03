# Text G4 Addendum — exact saved candidate — 2026-12-02

**Verdict: NEEDS_FIX for the exact G4 gate.** The 25-cell execution and the new per-class silhouette analysis pass. Two record-level issues remain: a saved runtime paragraph contradicts its own current outputs, and the checked post-selection validation-OOV requirement is not met under the disclosed D4 protocol. No notebook, report, README, or checklist was changed in this review.

## Candidate and execution evidence

| Artifact | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `24c763a94512ef1aa507d8d16e34a6ae3810a294d6d191ff7495779d167436c5` |
| ordered code-cell `(id, source)` | `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| `docs/text_checklist.md` | `039ab619d31f3fc2b28bf9ce1840e5bcd9dfcae13885e35350f02f4587b651cc` |

The notebook has 25 code cells, consecutive execution counts 1–25, 113 saved output items, no error outputs, and passes `nbformat.validate`. The sequential MCP run record `agent_runs/text/mcp-final-sequential-complete-20261202.md` reports the same source/notebook hashes and verifies ordered execution.

## Silhouette cell and scientific protocol

Cell `text-silhouette-per-label` (execution count 21) uses the same 600-row `probe_positions`, `probe_labels`, five `eval_matrices`, original feature spaces, and cosine distance as the overall silhouette calculation in cell `d692f770`. The matrices were fitted/trained on `inner_fit`; the stratified evaluation sample is from `inner_eval`, which comes from `train.csv`. The saved cell output shows 200 examples per label and reports:

| Representation | HQ | LQ_CLOSE | LQ_EDIT | Weighted mean |
|---|---:|---:|---:|---:|
| BoW | 0.0284 | −0.0169 | −0.0385 | −0.0090 |
| TF-IDF 1 | 0.0026 | 0.0014 | −0.0002 | 0.0012 |
| TF-IDF 2 | 0.0021 | −0.0000 | −0.0000 | 0.0007 |
| TF-IDF 3 | 0.0018 | −0.0002 | 0.0001 | 0.0005 |
| Word2Vec | 0.1358 | −0.0407 | −0.1289 | −0.0113 |

The cell's `assert_allclose` compares the class-count-weighted means with cell 20's overall silhouette values (`rtol=1e-6`, `atol=1e-8`) and passed. True labels are used to stratify and group this descriptive internal-train analysis, not to fit feature matrices or choose a model. The output supports `docs/text_checklist.md:854` (“Cân nhắc phân tích silhouette theo lớp.”); it can be ticked now that the output is persisted.

The aggregate values in `book/report.md:42–43` match notebook outputs: TF-IDF silhouette by true label 0.0012/0.0007/0.0005, Word2Vec −0.0113, and controlled TF-IDF N0/MiniLM true-label values 0.0005/0.0096 with K-Means values 0.0007/0.0285. The report does not reproduce the per-class breakdown, but its aggregate claims remain consistent with the weighted means. Saved holdout Macro F1 values E0/E1/E2 (0.6893/0.7606/0.6819) also match report lines 49–51.

There is **no target-label selection leakage**: the validation class-count table in cell `text-label-audit` is descriptive; no model-selection path uses those counts. The code selects the pipeline in cell `5c67f9bf` before assigning `valid_labels` for held-out scoring. The MiniLM validation cache shard is a seeded sample of `valid_ids` and does not use labels; all validation rows are embedded in order.

There is, however, a disclosed holdout-input deviation: tokenization cell `0a10f5b4` computes validation OOV/length statistics before the tokenizer choice, and D4 cites validation OOV in that choice. The notebook's protocol/Decision Log and report line 39 disclose this; they state that validation labels and performance were not used and that validation scores are **conditional**, not independent estimates. This meets the disclosure rule in `docs/instution.md:111`, but it does not meet the then-checked `docs/text_checklist.md:468` requirement to report validation OOV after configurations are determined. If preserving the disclosed choice, that checklist marker must remain open; meeting the strict timing criterion requires train-only tokenizer selection and a new untouched test for an independent estimate.

## Required G4 fixes

1. Notebook Markdown cell `89c12c9b` still says the E0/E1 feature fit-and-transform took **11.61/8.81 seconds**. Its saved output in cell `5c67f9bf` and the final cost table report **8.945/9.126 seconds**. Correct the prose to the saved values or rerun the measurement and update both records.
2. The previously checked post-selection validation-OOV item at `docs/text_checklist.md:468` has since been reopened by MAIN. Keep it open while retaining the disclosed D4 use; it can only be satisfied by making tokenizer selection train-only and reporting validation OOV afterward.

This addendum covers G4 only. It does not certify a current Jupyter Book render, links, or visual layout; those remain G5 work.

## Checks performed

- `sha256sum` on the notebook, report, and Text checklist; independently recomputed the ordered code-source hash.
- Parsed the notebook JSON; counted execution counts, outputs, and error outputs; inspected saved output tables for cells `d692f770`, `text-silhouette-per-label`, `55e88ab5`, `5ea8b2be`, `5c67f9bf`, and `a51c4a3e`.
- `.venv/bin/python` with `nbformat.validate` — passed.
- Read `docs/instution.md:104–111`, `docs/text_checklist.md:468, 845–856`, and `book/report.md:39, 42–53`.
- No notebook execution, build, MCP call, or checklist change was performed during this review.
