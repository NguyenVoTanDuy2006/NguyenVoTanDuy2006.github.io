# C.5 marker reconciliation — 2026-12-03

**Current status: PASS, 277/277.** QA checked the current saved outputs and the final desktop render. Report SHA-256: `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`. See [current audit](C5_current_output_audit_20261203.md#final-report-render). Final clean notebook execution remains a separate C.6 requirement.

## Previous reconciliation (historical)
The current report wording now follows the user-owned notebook run and saved
outputs, followed by a render-only Book build. QA Iteration 12 rechecked those
status statements; 41 notebook cells still have no saved output.

## Candidate reviewed

| File | SHA-256 / status |
|---|---|
| `book/report.md` | `0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749` |
| Text notebook | `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753`; 15/43 cells have output |
| Temporal notebook | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191`; 18/31 cells have output |
| QA review | [C.5 Project Report Review, Iteration 12](C5_project_report_review.md#iteration-12--output-ownership-and-render-only-status), SHA-256 `c371e36d940982f34a39f2fac07e22fd37f26122bfc3474b8df9c31f525688f5` |

The Text source later changed from the Iteration 11 hash to `bf945daf974518dd10bb25babe638e8a289471483d04e03cab42f1f4c02b6cbc` for prose-only edits; its 15/43 saved-output count is unchanged. Current hashes and counts are recorded in Iteration 12.

## Checklist changes

I reopened 144 result-dependent statements whose supporting cells do not have
current outputs. This includes the Temporal data-quality summary, decomposition,
forecasting and Granger results; Text length tests, normalization, tokenization,
stop-word and morphology comparisons, traditional and semantic representations,
and final pipeline metrics. The corresponding decision-log evidence, pipeline
choices, discussion, conclusion and numeric-claim checks also remain open.

| C.5 section | Markers reopened |
|---|---:|
| Time Series results and summary | 35 |
| Text results and summary | 61 |
| Decision Log | 16 |
| Final pipeline consistency | 13 |
| General discussion | 6 |
| Conclusion | 8 |
| Report quality review | 5 |
| **Total** | **144** |

The `D1 — Data Quality Policy` check is open because its duplicate `Title/Body`
claim depends on an outputless audit cell. The saved `text-label-audit` output
does not cover that check. The traditional-text `Silhouette Score` check remains
checked because the saved `text-silhouette-per-label` output supports the values
in the report. Static report structure, documented limitations, citations and
other currently supported rows remain checked.

Only checkbox markers changed in `docs/Quality&Book.md`; no checklist wording or
ordering changed. C.5 now has 133/277 checked markers. The C.5 completion markers
in the Master Checklist and the Part C summary are also open while current output
traceability and the final render are pending.

No notebook or Book build was run. The user runs both notebooks from new
kernels and saves their outputs; QA then checks them before the render-only Book
build. The build omits `--execute`.


## Final reconciliation

QA restored evidence for 132 previously open criteria, then verified 16 repaired source criteria and the final render. All 277 C.5 items pass. The detailed C.5 completion marker and Master Checklist roll-up are checked. Only checkbox states changed; criterion wording and order are preserved. The render-only build exited 0 and created four routes, including 16 report tables and five rendered diagrams. No notebook cell was executed by an agent.
