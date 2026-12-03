# G4 Independent Review — Temporal

Date: 2026-12-01 (Asia/Ho_Chi_Minh)

## Verdict

**PASS for Part A branch acceptance.** The required Time Series analyses and decisions are present, current outputs are complete, and I found no BLOCK or MAJOR finding. The six unchecked checklist rows are conditional or require external release permissions; they do not block local branch acceptance.

## Reviewed revision and execution evidence

- Notebook: `book/time_series/temporal.ipynb`
- Notebook file SHA-256: `c89805caf2c74d8d1e47f692490fb26cf30d420703b039c3524b7810a0548b93`
- Ordered `(cell id, source)` SHA-256 for code cells: `ef490046830dc5eb2ff779cef55f9d877b9b42e74b935a2df21d4b868b1ffe1a`
- Checklist SHA-256 (read-only): `ea61f3dff23da62174dfae1ab4d1c687007a76ecbd449a695db83d3089461977`
- MCP run record: [mcp-clean-rerun-temporal-20261201.log](mcp-clean-rerun-temporal-20261201.log), SHA-256 `d01140af75b3b2c585765f5d3464928aed2620c4330ebf560ca9ecfd267669ab`.
- The log records sequential execution of 26/26 code cells, all `succeeded`, 0 cell errors, source unchanged, outputs persisted, execution counts 1–26. Its start/end source hash matches the current notebook's ordered code-source hash.
- Independent `uv run --locked python` validation found a valid nbformat notebook, outputs in 26/26 code cells, zero error outputs, and execution counts 1–26. No notebook execution or source/checklist changes were made during this review.

## Requirements reviewed

- **Dataset and EDA:** The notebook covers the daily 2022-05-01–2026-10-17 interval, checks coverage and date continuity, differences cumulative series, audits negative differences and source corrections, describes all 12 eligible series, plots cumulative/daily series and distributions, compares candidates, and selects `vehicles and fuel tanks` with a documented rule. It includes rolling mean/standard deviation for 7/30/90 days and ACF/PACF through the specified sample-size-based maximum lag.
- **Correction source spot-check:** Official Ukraine MOD bulletins report field artillery cumulative totals 37,842 (03 Mar), 37,874 with +32 (04 Mar), and 37,915 with +41 (05 Mar), matching the notebook's manual correction and adjacent daily changes: [03 Mar](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku), [04 Mar](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku), [05 Mar](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku). The 27 May 2023 corrected cumulative report and the 28 May report's +3 tank / +11 artillery daily values support moving the correction effective date to 28 May: [27 May](https://www.pravda.com.ua/news/2023/05/27/7404179/), [28 May](https://www.ukrinform.net/rubric-ato/3715119-russias-military-death-toll-in-ukraine-climbs-to-206600.html).
- **Missing-value comparison:** Seed-42 MCAR masks 82/1,630 values (5.03%), with the same positions for forward fill, linear, polynomial degree 2/3, and cubic spline. Current output shows all 82 evaluated points imputed; linear has MAE 20.8516 and RMSE 34.1303, lowest of the five. The report correctly limits Ljung–Box interpretation because the errors are indexed by the compressed sequence of masked positions, whose calendar gaps vary.
- **Stationarity and transformations:** ADF, KPSS, and Phillips–Perron run on raw and corrected cumulative series, first/second differences, log, and Box–Cox. The code retains test statistics, p-values, lags/bandwidth, and KPSS boundary indicators. The notebook identifies second difference as the first tested series with three-test agreement and notes the remaining variance change and possible over-differencing.
- **Decomposition and anomalies:** Additive, multiplicative, and robust STL are compared on 1,624 common dates and a common original scale. Residual-variance ratios are 0.0499, 0.0520, and 0.0595 respectively. Weekly period 7 is treated as exploratory because ACF/periodogram support is mixed. Z-score on deseasonalized values, rolling-window Isolation Forest, and STL–MAD are all implemented, visualized, compared, and explicitly treated as diagnostic flags rather than true anomaly labels.
- **Forecasting protocol:** PACF and lag selection use only the initial training history. The chronological split is 1,214 train / 326 test days, with 38 features and 14 lags. Lag/rolling values are shifted to end before the target date; STL features use only the preceding 90-day window, and assertions compare representative prefix recomputations against the full feature frame. Calendar/holiday features are known independently of target values. E0 persistence, E1 lag-only RF, and E2 full-feature RF share the held-out period; current MAE/RMSE are 57.813/77.386, 147.441/197.323, and 154.790/206.103. The text correctly retains the simple persistence baseline and explains the model's weak extrapolation.
- **Granger:** Two candidate series are aligned and checked for stationarity; first-difference levels are selected. The notebook reports VAR lag selection, both directions, Benjamini–Hochberg adjustment, a p-value matrix, and a directed graph. It also reports residual autocorrelation (`p=4.689e-15`) and concludes that confirmed predictive evidence is insufficient; it does not claim real-world causation.

## Open checklist rows

| Row | Classification | Review evidence |
|---|---|---|
| 37 — Save correction data externally if needed | Conditional / N/A | Corrections are held in notebook variables and used within this notebook. I found no external downstream consumer or export. |
| 65 — Box plot if useful | Conditional / N/A | Twelve per-variable histograms plus quartiles, IQR, skew, minima/maxima already describe spread and extremes. |
| 481 — Commit/push | External action pending authorization | No commit/push performed. |
| 482 — Public Pages validation | External action pending deployment/authorization | Local G5 is evidence for the build; public deployment is not implied. |
| 483 — Moodle submission | External action pending authorization | No submission performed. |
| 499 — Check public Pages after permission | Conditional on deployment/authorization | No public release to validate. |

## Limitations retained

- Forecasting replays a retrospectively corrected snapshot. The notebook discloses that strict real-time use requires versioned/as-of historical reports; this limitation is not hidden or presented as a production backtest.
- The interpolation Ljung–Box p-values are nominal for the compressed masked-point sequence, not calendar-day lags; this is explicitly stated.
- Weekly seasonality and Granger relationships are exploratory. Granger residual serial correlation is reported and the conclusion remains `INSUFFICIENT_EVIDENCE`.

No notebook, checklist, or report content was edited during this G4 review.
