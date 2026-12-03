# Temporal G4 addendum — current revision

**Verdict: PASS for current Part A / Temporal branch.** This is a metadata and evidence refresh for the current notebook hash; the prior G4 science conclusions remain valid. It is not a Part C/G5 release verdict.

## Exact revision and execution evidence

- Notebook SHA-256: `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e`.
- Ordered code-cell `(id, source)` SHA-256: `14b9018fb56ac6483af73e04268eb65da3d97d0b17580cc5c0a7b2f39481c233`.
- Temporal checklist SHA-256: `de46ffd740312558ee677ae802d604836d9bd44a1960a88c476f2b12745e283f`.
- Report SHA-256: `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b`.
- MCP run log: `agent_runs/qa/mcp-clean-rerun-temporal-20261201.log`, SHA-256 `d01140af75b3b2c585765f5d3464928aed2620c4330ebf560ca9ecfd267669ab`. Its persisted record reports 26/26 outputs, zero errors, `nbformat_valid=True`, and code-source SHA `14b901…`; current notebook code-source hash matches. Current notebook has 26/26 saved outputs, counts 1–26, zero error outputs, and passes `nbformat.validate`.

The earlier G4 report’s notebook/checklist metadata are stale (`c898…` / `ea61…`), but its scientific conclusions remain applicable: the current code-source hash matches the run that produced the outputs, and the current saved outputs agree with the current report.

## Report-to-output spot checks

- MCAR interpolation: current output has 82/1,630 points, linear MAE/RMSE 20.8516/34.1303 and Ljung–Box p=0.9536; report rounds these to 20,852/34,130 and 0.954.
- Stationarity and transformation: current output reports Box–Cox λ=0.04542 and second difference as the selected tested transform; the report’s stationarity and variance caveats agree.
- Decomposition: current output on 1,624 common days reports residual-variance ratios 0.0499/0.0520/0.0595 for additive/multiplicative/STL; report states 4.99%/5.20%/5.95%.
- Anomalies: saved counts are 39/33/285 and 303 dates with at least one flag; report matches.
- Forecast: saved MAE/RMSE are 57.813/77.386, 147.441/197.323 and 154.790/206.103 for persistence, lag-only RF and full RF; report matches.
- Granger: saved BH-adjusted p-values are 0.000878 and 0.000258, with residual whiteness p=4.689e-15; report matches and retains the insufficient-evidence conclusion.

The prior Temporal G4 limitations remain accurate: retrospective correction and target selection informed by full-period EDA constrain real-time interpretation; interpolation is retrospective; anomalies are diagnostic; Granger residuals remain autocorrelated. Current Temporal checklist open rows 481–483 and 499 are external release/submission tasks, not Part A blockers. The current Text source still needs execution and integrated G5; this Temporal PASS does not certify the whole book.

## Checks performed

Read current notebook output metadata and relevant saved result tables; recomputed the ordered code-cell source hash; compared the report’s listed values against the saved Temporal output; inspected the existing MCP log. No source, checklist, notebook execution, or build changes were made.
