# C.5 Project Report Review

**Current verdict: PASS, 277/277 C.5 criteria.** The final report is `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`. Independent QA verified numeric claims against current saved notebook outputs, checked the three added tables in generated HTML, and viewed the revised desktop diagrams. The render-only build exited 0. Evidence and exact criterion mapping are in [the current audit](C5_current_output_audit_20261203.md). C.6 still owns the final fresh-kernel execution requirement. Earlier findings below are historical.

## Revision and scope

| Source | SHA-256 |
|---|---|
| `book/report.md` | `32f3292b520b905ecd626ef76033ab86a63dda49c467e7b6a0f0ade3a8157b20` |
| `book/time_series/temporal.ipynb` | `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6` |
| `book/text/text_preprocessing.ipynb` | `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17` |
| `docs/Quality&Book.md` | `420a72bcc5a4b7118e4d4f95846033e28297a177b86edbf32c1b3ca20bb045b3` |

I read the active goal, `docs/instution.md`, all of C.5 in `docs/Quality&Book.md`, the full report, both current notebooks and relevant QA records. The detailed C.5 checklist contains 277 items; all 277 are still unchecked. I did not edit a checklist or any product source. I inspected notebook JSON and saved outputs only. I did not execute cells, notebooks or a Book build.

## Coverage by subsection

| Subsection | Coverage in `book/report.md` | Status |
|---|---|---|
| C.5.1 Report Planning | The report has a clear structure, research questions, decision summaries and pipeline diagrams. It does not record figure selection or clearly separate notebook analysis from report synthesis. | Partial |
| C.5.2 Research Methodology | The questions, split protocols, some thresholds and leakage history are described. The report does not explain the Decision-Driven workflow as a complete method, from EDA through criteria to evidence and decision. | Partial |
| C.5.3 Time Series Results & Discussion | Main dataset context and several final results are present. Required EDA summaries, test comparisons, anomaly agreement, feature detail and Granger presentation are incomplete. | **Major gap** |
| C.5.4 Text Results & Discussion | EDA, central decisions and held-out pipeline scores are summarized. Several required intermediate comparisons and analysis are absent. | **Major gap** |
| C.5.5 Decision Log Consolidation | Summary tables record many choices and limitations, but do not consolidate all named decisions with alternatives, criteria and evidence in a consistent form. | **Major gap** |
| C.5.6 Final Preprocessing Pipelines | Text's selected pipeline is described at a high level. The Time Series diagram is explicitly the notebook analysis order, not the final forecasting pipeline; the report omits its feature matrix and evaluation protocol details. | **Major gap** |
| C.5.7 General Discussion | The report discusses leakage, data-specific choices and why more features or a higher clustering silhouette do not guarantee better downstream scores. Broader lessons and several requested trade-offs are brief or absent. | Partial |
| C.5.8 Limitations | The report covers retrospective corrections, validation exposure, data labels, pretrained overlap, model limits and generalization. Some method and resource limits remain implicit. | Partial |
| C.5.9 Conclusion | The conclusion answers the main questions and keeps claims within the tested snapshot. It does not explicitly assess objective completion or gather next-step improvements into the conclusion. | Partial |
| C.5.10 References | Dataset, model, Word2Vec and Sentence-BERT sources appear in the final source list. Six methods cited in the body have no matching bibliography entries. | Partial, minor gap |
| C.5.11 Report Quality Review | The report is organized and the key numeric claims checked match saved outputs. It still contains a stale execution-status sentence and unresolved coverage gaps. | Partial |

## Findings

### C5-TS-COVERAGE — MAJOR — OPEN

- **Checklist:** C.5.3, especially EDA, stationarity, decomposition, anomaly agreement, forecasting and Granger results.
- **Location:** `book/report.md:13–24, 59–76`.
- **Evidence:** The report gives MCAR metrics, a stationarity conclusion, residual-variance ratios, anomaly counts, forecast errors and Granger p-values. The saved Temporal outputs contain additional required results that the report does not discuss: the ACF/PACF summary (`temporal-eda-acf`, `628d0f2a`); before/after ADF, KPSS and PP rows and log/Box-Cox comparisons (`cf1f4ad8`); the seasonal candidate comparison and decomposition using `PERIOD=7` (`9745e057`); the 1,624-day anomaly overlap matrix (`1351da1c`); the selected 14 lags, rolling windows, 38-column feature schema and split (`628d0f2a`); monthly test errors rising from 23.285 in November 2025 to 339.147 in October 2026 (`1f24e9e5`); and the Granger result matrix and directed graph (`d5acb821`). The report gives the anomaly union of 303, but not the pairwise agreement counts. It gives the selected differencing result, but not the required before/after and alternative-transformation comparison or discussion of over-differencing.
- **Acceptance criteria:** Add a concise synthesis of these results and explain how they affect each decision. State the decomposition period and its rationale, report anomaly agreement, describe the forecast feature groups and why 14 lags were retained, discuss good and poor test periods, and show the Granger matrix or equivalent directed summary. Keep the forecast feature construction distinct from exploratory analyses.
- **Verification:** Compare every added number and interpretation with the named saved output and source. Check that discussion does not overstate forecast performance or Granger evidence.
- **Notebook execution required:** No for report-only changes; the relevant current outputs are already saved. Re-run only if a source or experiment change invalidates them.

### C5-TEXT-COVERAGE — MAJOR — OPEN

- **Checklist:** C.5.4, especially normalization, tokenization, stop words, morphology, traditional representations and semantic representation.
- **Location:** `book/report.md:30–55`.
- **Evidence:** The report includes the EDA, final N1 decision, OOV counts, held-out scores and several embedding results. It omits required report-level comparisons already present in the Text notebook: per-step vocabulary changes, length changes and technical-token examples (`2614d600` and `7711e1b1`); the four tokenizers' sequence-length statistics alongside vocabulary and OOV (`0a10f5b4`); stop-word MI and token-count evidence (`f4313ed7`); vocabulary-reduction results and examples of morphology collisions (`3a214e6a` and `5a57890b`); BoW dimensions, intra/inter-class cosine values and the traditional-representation t-SNE results (`d692f770`). The current report gives TF-IDF dimensions and label silhouettes but not enough of these comparisons to explain the trade-offs requested by C.5.4.
- **Acceptance criteria:** Summarize the missing comparisons in compact tables or prose. Include sequence length with the tokenizer comparison, explain what normalization changes in technical text, report the stop-word evidence, and distinguish sparse/dense representation cost from class separation. Interpret t-SNE as a visual aid, not validation evidence.
- **Verification:** Trace each reported value to the named saved output. Check that OOV denominators remain explicit and that validation results are not described as an independent test.
- **Notebook execution required:** No for report-only changes; use the saved outputs. Re-run if notebook code or outputs change.

### C5-DECISIONS — MAJOR — OPEN

- **Checklist:** C.5.5, including Time Series decisions, Text D1–D9 and the Decision Log quality/template criteria.
- **Location:** `book/report.md:15–22, 38–61`.
- **Evidence:** The two report tables group decisions by experiment. They do not provide a clear crosswalk for each required Time Series choice and Text D1–D9, or consistently state the problem, alternatives, selection criterion, evidence, decision and limitation for every choice. The notebooks contain more complete decision records, including Text D1–D9 (`da818a29`) and the Time Series target/feature decisions (`temporal-eda-target`, `628d0f2a`), but the report does not consolidate that trace.
- **Acceptance criteria:** Add a compact report-level decision log or explicit decision crosswalk covering the required choices. Each entry must identify alternatives, the criterion used, the supporting result, the selected option and its limitation. Preserve the explanation that the earlier validation OOV exposure affected the old tokenizer decision.
- **Verification:** Match each report entry to the current notebook decision and output. Confirm that the stated criteria were set before the corresponding comparison or clearly disclose any change.
- **Notebook execution required:** No, unless an entry exposes a changed experiment or protocol that invalidates saved output.

### C5-FINAL-PIPELINES — MAJOR — OPEN

- **Checklist:** C.5.6, especially the final Time Series pipeline, Feature Matrix, research/final distinction and pipeline consistency.
- **Location:** `book/report.md:57–95`.
- **Evidence:** The prose recommends a Time Series workflow, but the first diagram states that it shows the order of notebook analysis (`65–76`). It does not show the final forecasting input, 14 lag features, rolling windows, STL-derived features, 38-column matrix, time split or persistence baseline. The feature source builds STL components from the history window ending before each target (`628d0f2a`), while the report only says features use information before the target day. The Text diagrams show E1 and E2 comparison flows, but the report could label the selected pipeline and the semantic comparator more directly.
- **Acceptance criteria:** Add a final Time Series forecast diagram that shows the actual input, as-of feature construction, feature groups, split and evaluation. Label decomposition/anomaly/Granger as research or diagnostic steps when they are not model inputs. Clarify that E1 is the selected Text pipeline and E2 is a comparator. Ensure every diagram agrees with the decision log and saved output.
- **Verification:** Compare the diagram against `628d0f2a`, `1f24e9e5` and the Text configuration saved in `5c67f9bf`. Review for future-data leakage claims; the current source uses only history through the day before the target for forecast features and documents full-period target selection as an EDA limitation.
- **Notebook execution required:** No for diagram and prose changes. Re-run if feature code or protocol changes.

### C5-REFERENCES — MINOR — OPEN

- **Checklist:** C.5.10, cited-source completeness and consistent formatting.
- **Location:** `book/report.md:18–22, 117–123`.
- **Evidence:** The body links to six methods: Dickey–Fuller, KPSS, Phillips–Perron, Box–Cox, STL and Granger. None has a full matching entry in the final source list. The titles, publication details and DOI links can be checked at the [Taylor & Francis record for Dickey and Fuller](https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1080%252F01621459.1979.10482531), [KPSS DOI record](https://doi.org/10.1016/0304-4076(92)90104-Y), [Oxford Academic record for Phillips and Perron](https://academic.oup.com/biomet/article-abstract/75/2/335/292919), [Wiley record for Box and Cox](https://rss.onlinelibrary.wiley.com/doi/10.1111/j.2517-6161.1964.tb00553.x), [Statistics Sweden copy of the STL paper](https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/stl-a-seasonal-trend-decomposition-procedure-based-on-loess.pdf), and [JSTOR record for Granger](https://www.jstor.org/stable/1912791). The two dataset sources, pinned MiniLM revision, Word2Vec and Sentence-BERT are listed.
- **Acceptance criteria:** Add matching bibliography entries for every body citation, include author, year, title, publication/source and DOI or stable URL, then use one citation format consistently.
- **Verification:** Check one-to-one matching between body citations and list entries and open each link in the rendered report.
- **Notebook execution required:** No. Final route rendering is part of the later Book integration check.

### C5-REPORT-STATUS — MINOR — OPEN

- **Checklist:** C.5.11, current and accurate report status.
- **Location:** `book/report.md:28`.
- **Evidence:** The sentence says the saved Text results are not evidence from a new-kernel run. The current [C.2 QA record](C2_reproducibility_report.md) documents the user-saved Text revision with 27/27 code cells containing outputs, no cell errors, and a cold checkpoint retrieval through the separate `HF_HOME`. The final integrated clean execution and execute build remain pending under [ER-C2-C6-01](execution_requests.md#er-c2-c6-01), so the report should retain that pending status without saying current run evidence is absent.
- **Acceptance criteria:** Replace the sentence with an accurate statement that current user-run Text outputs and cold-checkpoint evidence exist, while final integrated execution/build is still pending.
- **Verification:** Compare the updated wording to the C.2 report and the current execution request. Recheck hashes if notebook outputs change.
- **Notebook execution required:** No, unless a later source revision invalidates the cited evidence.

### C5-STATUS-ROLLUP — MINOR — OPEN AT INITIAL REVIEW; RESOLVED IN ITERATION 12

- **Checklist:** C.5 status consistency.
- **Location:** `docs/master_checklist.md:41` and C.5 in `docs/Quality&Book.md`.
- **Evidence:** The master checklist currently marks C.5 complete, while all 277 detailed C.5 items remain unchecked and this review has major open findings. The master marker does not match the detailed checklist or QA outcome.
- **Acceptance criteria:** After C.5 findings are fixed and reviewed, reconcile the master roll-up with the detailed checklist and QA verdict. Do not use the roll-up as evidence of acceptance.
- **Verification:** Check both status files after remediation. This review did not change either file.
- **Notebook execution required:** No.

## Metric and protocol check

I compared the report's principal numbers with the matching saved output cells. The MCAR errors and Ljung–Box result (`af93e9da`), selected differencing and Box–Cox values (`cf1f4ad8`), decomposition ratios (`9745e057`), anomaly counts and union (`1351da1c`), forecast errors (`1f24e9e5`), Text tokenizer OOV, representation scores, held-out E0/E1/E2 metrics and per-class scores (`0a10f5b4`, `d692f770`, `5c67f9bf`) match the current saved outputs to the report's stated rounding. I found no numeric mismatch in these checked claims.

The report discloses that target choice used full-period EDA, corrections are retrospective, validation had affected the earlier tokenizer choice, and Granger residuals are not white. The forecast source constructs lags and rolling summaries through the day before the target and recomputes STL on a preceding history window. I found no source-level look-ahead in that feature construction. The report still needs the pipeline detail noted above so a reader can verify the protocol.

## Limits of this review

This was a static report audit against the current notebook source and saved outputs. It does not accept C.5, C.4 rendering or C.6 integration. The older C.4 report contains prior notebook hashes and should not be used as current evidence for the Text revision. No notebook, cell, or execute build was run. The user still owns the final integrated notebook run and execute build described in ER-C2-C6-01.

## Iteration 2 — Re-review of revised report (2026-12-03)

**Revision reviewed:** `book/report.md` SHA-256 `75f2dc6776442d113ebc9b1bcbaaea5d94806979a88b53f8a0549b1778c0c6e3`.

The notebook revisions did not change: Temporal `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6`; Text `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17`. The detailed C.5 checklist is still 0/277 checked. I reviewed the report and the saved source/output only. I did not run notebooks, cells or a build, and I did not edit product sources or checklist markers.

**Re-review verdict: NEEDS_FIX.** The report has closed most of the original coverage gaps. Three items remain open: the report does not show a Granger directed graph, the official bulletins behind the Time Series correction are not cited in the report, and one Text technical-token percentage conflicts with the notebook's saved narrative.

| Finding from iteration 1 | Re-review status | Severity now | Evidence and remaining work |
|---|---|---|---|
| C5-TS-COVERAGE | **OPEN** | MINOR | The report now includes candidate ACF results, rolling-statistics direction, transformation comparison, period-7 rationale, anomaly overlaps, feature schema, partial-month forecast errors and a directed Granger results table (`book/report.md:15–60`). The table shows both source-to-destination directions and their F/p values, but the report still has no directed graph. Add a small graph or equivalent rendered diagram. The saved Granger output is in Temporal cell `d5acb821`. No notebook execution is needed for this report-only change. |
| C5-TEXT-COVERAGE | **PASS** | Closed | Sections on normalization, technical-token handling, tokenizer vocabulary/OOV/length, stop-word MI and Naive Bayes, morphology, traditional representations, cosine, t-SNE, MiniLM, class scores and final pipelines now cover the identified C.5.4 gaps (`book/report.md:84–155`). The principal values I checked match saved Text outputs. The `.NET` retention disagreement is tracked separately below. |
| C5-DECISIONS | **PASS** | Closed | The report now has a decision log for the Time Series choices and Text D1–D9 (`book/report.md:157–177`). Each row gives alternatives/criteria, evidence/choice and limitations. It retains the history of validation OOV exposure. |
| C5-FINAL-PIPELINES | **PASS** | Closed | The report separates the research sequence from the forecasting comparison, shows the 14-lag and 38-feature branches, gives the temporal split and metrics, and labels E1 as selected and E2 as the semantic comparator (`book/report.md:179–233`). The described features match Temporal cell `628d0f2a` and the Text configuration in `5c67f9bf`. |
| C5-REFERENCES | **OPEN** | MINOR | The six missing methods references are now in the bibliography, and the dataset entries now include owner/version/source details (`book/report.md:264–274`). The correction claim at lines 22 and 161 still says it follows a Ministry of Defence bulletin without linking that bulletin. The notebook links the [3 March 2026 bulletin](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku) and [4 March 2026 bulletin](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku); the latter reports 37,874 artillery systems and a daily increase of 32. Add the supporting source link or bibliography entries in the report. No notebook execution is needed. |
| C5-REPORT-STATUS | **PASS** | Closed | Line 66 now records the user-provided Text output and isolated-HF_HOME checkpoint evidence while keeping the final integrated run/build pending. This matches the current C.2 QA record and ER-C2-C6-01. |

### New finding: C5-TECHNICAL-TOKEN-RETENTION — OPEN — MINOR

- **Location:** `book/report.md:92–100`; Text notebook cells `80149d79` and `7711e1b1`.
- **Evidence:** The report's `.NET` row, 1,000 of 1,711 occurrences (58.45%), matches the saved output from cell `80149d79`. The adjacent notebook discussion in `7711e1b1` instead gives 27.4% and describes that figure as retention of a standalone `.net` token. The current regex in cell `3f4825d9` counts both `ASP.NET` and `.NET`, so the two percentages use different candidate definitions. The report currently labels its broader regex count simply `.NET` and does not explain that scope.
- **Acceptance criteria:** Use one definition across report and notebook, or label the two measures separately. State that the 58.45% figure uses the current regex candidates, including `ASP.NET`, if that remains the intended metric. Ensure the explanatory prose and row label match the saved output.
- **Verification:** Compare the updated label, numerator, denominator and explanation against cells `3f4825d9`, `80149d79` and `7711e1b1`; no experiment rerun is needed if only the written definition changes.
- **Notebook execution required:** No for a prose-only reconciliation. If the metric definition or code changes, update the saved output through the user's execution workflow before reporting a new value.

The remaining items are report citation, diagram and wording fixes. Their evidence is already saved; none requires running a notebook unless the metric code or experiment changes. C.5 is still not accepted because the Granger graph and source citation are explicit report requirements, and the token-retention definition is inconsistent across report and notebook.

## Iteration 3 — Independent re-review of final report revision (2026-12-03)

**Revision reviewed:** `book/report.md` SHA-256 `24eb2485c0419996e4a50bf1f0c2617c9d21f91d8ca074fdec0396b74837d78a`.

The notebook and checklist hashes are unchanged: Temporal `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a`; Text `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17`; `docs/Quality&Book.md` `420a72bcc5a4b7118e4d4f95846033e28297a177b86edbf32c1b3ca20bb045b3`. C.5 still has 277 unchecked items. I read the current report and checked the changed sections against saved notebook content and authoritative source pages. I did not execute notebook cells, run a notebook, build the Book, edit product sources or change checklist markers.

**Re-review verdict: PASS for C.5 source coverage.** The current report resolves the three open content findings from iteration 2 and reconciles the technical-token measure. The report is included in the Jupyter Book navigation (`myst.yml:12`). The separate full notebook and `--execute` integration run remains pending as stated in the report; this review did not perform it.

| C.5 subsection | Status | Evidence in current revision |
|---|---|---|
| C.5.1 Report Planning | **PASS** | Defines the report structure and research questions, selects summary tables and figures, and distinguishes notebook analysis from report synthesis (`book/report.md:5–11`). |
| C.5.2 Research Methodology | **PASS** | Describes the Decision-Driven sequence, controlled comparisons, decision criteria, evaluation measures and leakage controls (`book/report.md:9–11`). |
| C.5.3 Time Series Results & Discussion | **PASS** | Covers EDA, interpolation, transformations, decompositions, anomalies, forecast features and errors, and Granger results. The source→target table and two-way directed graph are present (`book/report.md:13–76`). |
| C.5.4 Text Results & Discussion | **PASS** | Covers EDA, normalization, tokenization, stop words, morphology, traditional and semantic representations, class results and final pipeline comparisons (`book/report.md:78–169`). |
| C.5.5 Decision Log Consolidation | **PASS** | Records Time Series choices and Text D1–D9 with alternatives, criteria, evidence, decisions and limitations (`book/report.md:171–191`). |
| C.5.6 Final Preprocessing Pipelines | **PASS** | Separates study sequence from forecasting, gives the Time Series comparison and final Text and semantic pipelines, and explains excluded steps (`book/report.md:193–249`). |
| C.5.7 General Discussion | **PASS** | Discusses domain differences, metric interpretation and when preprocessing did not improve downstream results (`book/report.md:250–256`). |
| C.5.8 Limitations | **PASS** | States data, statistical, leakage, validation, one-holdout, resource and generalization limits (`book/report.md:258–268`). |
| C.5.9 Conclusion | **PASS** | Answers the study questions within the tested snapshots and identifies next evaluations (`book/report.md:270–274`). |
| C.5.10 References | **PASS** | Dataset, statistical, Word2Vec, Sentence-BERT and pinned model sources are cited in the text and listed. The three official Ministry bulletins supporting the correction are linked and listed (`book/report.md:7, 24–28, 132–166, 276–291`). |
| C.5.11 Report Quality Review | **PASS** | The report is wired into the Book navigation; static review found the revised sections coherent with the saved outputs and sources. Final end-to-end Book execution remains a separate C.6 task. |

| Finding | Status | Severity | Verification and acceptance result |
|---|---|---|---|
| C5-TS-COVERAGE | **PASS** | Resolved | The report includes a two-way directed Mermaid graph with dashed nominal edges and the residual-whiteness caveat (`book/report.md:61–74`). It matches the saved Granger table and graph from Temporal cell `d5acb821`: both adjusted p-values are shown as nominal, while the VAR residual test rejects whiteness. The report does not claim causal evidence or recommend artillery as a forecast feature. |
| C5-TEXT-COVERAGE | **PASS** | Resolved | The required analysis and comparisons remain covered (`book/report.md:78–169`). The technical-token table now labels the 58.45% measure as the combined `.NET`/`ASP.NET` regex candidate group and distinguishes it from the 27.4% standalone `.net` token measure (`book/report.md:106–114`; Text cells `3f4825d9`, `80149d79`, `7711e1b1`). Numerators, denominators and wording are consistent with those definitions. |
| C5-DECISIONS | **PASS** | Resolved | The consolidated log contains the Time Series decision groups and Text D1–D9, with criteria, evidence, choices and limits (`book/report.md:171–191`). The values and selected choices match the previously checked saved outputs. |
| C5-FINAL-PIPELINES | **PASS** | Resolved | The report distinguishes independent studies from the Time Series forecasting comparison; its feature counts, split and selected persistence baseline match Temporal output. The traditional E1 and semantic E2 Text diagrams match the saved pipeline configuration (`book/report.md:193–249`; Temporal cell `628d0f2a`; Text cell `5c67f9bf`). |
| C5-REFERENCES | **PASS** | Resolved | The report now cites and lists the 3, 4 and 5 March 2026 Ministry of Defence bulletins (`book/report.md:24–26, 286–288`). Official pages confirm 37,842 on 3 March, 37,874 (+32) on 4 March and 37,915 (+41) on 5 March. The source claims and correction table agree with those pages. Dataset, statistical-method and embedding references also have in-text links and bibliography entries. |
| C5-REPORT-STATUS | **PASS** | Resolved at source level | The report gives the current Text output status and says the integrated notebook/Book execute run is pending (`book/report.md:80, 268`). The report source is in `myst.yml`; this review checked source coverage and route inclusion. It did not verify a rendered build of this exact hash. |
| C5-TECHNICAL-TOKEN-RETENTION | **PASS** | Resolved | The report defines the combined candidate regex denominator and distinguishes it from standalone `.net` retention. The saved table output reports 1,000/1,711 = 58.45% for the combined regex measure; the notebook prose separately reports 27.4% for standalone `.net` (`book/report.md:106–114`; Text cells `3f4825d9`, `80149d79`, `7711e1b1`). |

The added Ministry links were checked against the primary bulletin pages: [3 March](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-3-bereznya-2026-roku), [4 March](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku), and [5 March](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-5-bereznya-2026-roku). No new unsupported metric or stale claim was found in the latest additions. This verdict covers the report source and its Book navigation entry; it does not certify the pending full integration run.

## Iteration 4 — Terminology-only re-verification (2026-12-03)

**Revision reviewed:** `book/report.md` SHA-256 `492edabd7dafb8c0060a731a8ef06fea12f083ef83d9cd8ba1036b2bd5b653c2`.

This revision follows the C.5 review at `24eb2485c0419996e4a50bf1f0c2617c9d21f91d8ca074fdec0396b74837d78a`. The reported edit replaces the mixed phrases “phân rã additive” and “additive decomposition” with “phân rã cộng.” The current report uses “phân rã cộng” in the affected explanatory text. I found no change to results, source links or reference entries, Mermaid diagrams, substantive claims, or Decision Log rows. The report still has five Mermaid blocks and 14 references; the Granger graph and the Time Series/Text decision crosswalks remain present. The C.5 source review in Iteration 3 remains valid.

The checklist has since changed revisions. At `docs/Quality&Book.md` SHA-256 `422034647f62c6273210a405624ce6e1289000e5c4701442786c2bd4ffe4812a`, the C.5 section has 277 checked items and 0 unchecked items. Iteration 3's count of 277 unchecked items referred to its earlier checklist hash `420a72bcc5a4b7118e4d4f95846033e28297a177b86edbf32c1b3ca20bb045b3`. I did not edit the checklist or markers in either review.

**Focused verdict: C.5 remains valid for the reviewed report source.** The terminology edit does not affect the prior coverage findings. No notebook, cell or Book build was run; the rendered build for this report hash remains outside this focused review.

## Iteration 5 — Current-source cross-check after editorial update (2026-12-03)

**Report reviewed:** `book/report.md` SHA-256 `5e1ca0f3cc9e02e118c7e7ae9c7a69433aafedd143b43b8a03110d6ebd240c9a`.

The report's terminology edits and validation-exposure consolidation preserve the previously accepted C.5 results. I found no changed metric, citation target, Mermaid figure, substantive conclusion, or D1–D9 choice. The current Text decision-log cell `da818a29` retains the same alternatives, thresholds, results and selected choices. The current report still has the same references and figures as Iteration 4.

The current notebook revisions differ from the sources reviewed in Iteration 3: Temporal is `bd4759af50b649fb50c275339eadc2d8070a3176fc5d20854fe87dbca205cf55` and Text is `8cd6311b7e0e90dea4f180a6b3cc5ed0585fdf2e4b29e6ceffe95e034b3160c8`. Some saved outputs still match the report, including the Temporal interpolation, stationarity, decomposition, anomaly and forecast tables, and the Text tokenizer OOV, stop-word, morphology and traditional-representation tables. However, current code cells `628d0f2a` and `d5acb821` in Temporal and `5c67f9bf` and `c4-text-heldout-evaluation` in Text have no saved outputs. The current notebook hashes therefore do not provide output evidence for the feature-matrix/Granger claims or the final E0/E1/E2 evaluation. Earlier QA records support those same values on the older notebook hashes, but they do not verify the current revisions. In particular, the report's statement that its Text tables match saved notebook output cannot be fully rechecked against the current notebook revision.

| Finding | Status | Severity | Evidence and result |
|---|---|---|---|
| C5-EDITORIAL-REVISION | **PASS** | Resolved | Compared the current report with the accepted content record from Iterations 3–4. Result values, cited sources, figures, substantive claims and D1–D9 decisions remain the same. The validation caveat still accurately states that the current protocol locks decisions on the internal train split, while the older run used held-out OOV to choose the tokenizer. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MINOR | The report's feature schema/Granger evidence and final Text pipeline scores are supported by the prior accepted notebook outputs, but the corresponding cells in the current notebook hashes have no saved output. No notebook execution was permitted in this review, so current revision traceability remains unverified. |

**Re-review verdict: OPEN for current source/output alignment.** The report edits are editorial and preserve the accepted C.5 content. The prior source-level PASS remains supported by its recorded hashes; the latest notebook revisions still need output evidence for the listed cells before their results can be re-accepted against those exact hashes. No notebook, cell, build, source or checklist was changed or executed in this review.

## Iteration 6 — Final wording corrections (2026-12-03)

**Revision reviewed:** `book/report.md` SHA-256 `1c989ba6590a150d5935ff5c6fab58fdec5ae345b01583bf13a592eb07effe7c`.

The latest wording changes preserve the C.5 results, source links, five Mermaid diagrams, reference list and D1–D9 decisions. The current Text decision log (`da818a29`) still agrees with the report on the selected alternatives, thresholds and scores. The consolidated validation caveat remains accurate: the current tokenizer decision uses the internal train split, while the earlier run used OOV on `valid.csv`; the held-out score therefore is not independent of that earlier exposure.

| Finding | Status | Severity | Current evidence |
|---|---|---|---|
| C5-EDITORIAL-REVISION | **PASS** | Resolved | Rechecked the final wording against the accepted content record. No result, citation, diagram, substantive claim or D1–D9 decision changed. Previously accepted values that remain in saved notebook outputs still match the report. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MINOR | Current notebook hashes remain Temporal `bd4759af50b649fb50c275339eadc2d8070a3176fc5d20854fe87dbca205cf55` and Text `8cd6311b7e0e90dea4f180a6b3cc5ed0585fdf2e4b29e6ceffe95e034b3160c8`. Cells `628d0f2a`, `d5acb821`, `5c67f9bf` and `c4-text-heldout-evaluation` still have no saved outputs. This leaves the feature-matrix/Granger results and the final E0/E1/E2 holdout scores unverified against those exact notebook revisions. Prior QA supports the same values on earlier notebook hashes, not these revisions. |
| C5-BOOK-RENDER | **OPEN for C.6** | MINOR | `book/report.md` remains in the Book navigation, but no build was run for hash `1c989ba6…`. The report states the integrated execute build is pending. This review does not certify the latest rendered artifact. |

**Current verdict: OPEN for output traceability.** The report wording preserves C.5 content, but the current notebook revisions need saved outputs for the listed cells before full C.5 evidence alignment can be closed. No notebook, cell, build, source, checklist or execution state was changed in this review.

## Iteration 7 — Re-review after prose corrections (2026-12-03)

**Revision reviewed:** `book/report.md` SHA-256 `d3447d567bb1b0f494fb5550b49d3dc4e9c0c93b30bb64f997bb66bd747250d0`.

**Notebook revisions inspected:** Text `f383b6affee50ea8fa70bba405d901318123eb8d9581eba05f14456688a3fa0f`; Temporal `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4`.

| Finding | Status | Severity | Evidence |
|---|---|---|---|
| C5-CONTENT-DECISIONS | **PASS** | Resolved | The report retains the reviewed results and limitations. Its D1–D9 choices, thresholds and internal scores agree with the current Text notebook's decision log. The report continues to disclose the earlier `valid.csv` OOV exposure and limits the conclusion to this protocol. |
| C5-CITATION-CROSSWALK | **PASS** | Resolved | Every external link used in the report body has a corresponding bibliography entry; the local dataset manifest, audit evidence and README links resolve. Citation metadata is unchanged from the previously reviewed revision. External pages were not reopened in this wording-only pass. |
| C5-SAVED-OUTPUT-TRACE | **OPEN** | MODERATE | Current Temporal outputs for MCAR, stationarity, decomposition, anomaly counts and the fitted forecast metrics match the report. However, feature construction and the time-leakage checks (`628d0f2a`, `c4-temporal-leakage-checks`) have no saved execution/output; the Granger calculation, diagnostics and graph cells (`d5acb821`, `c4-temporal-var-diagnostics`, `c4-temporal-granger-plot`) also have none. In Text, the current normalization selection, MiniLM geometry and final pipeline evaluation cells (`c4-text-normalization-selection`, `55e88ab5`, `c4-text-semantic-geometry`, `5c67f9bf`, `c4-text-heldout-evaluation`) have no saved execution/output. The stored E0/E2 classwise table and OOV table are partial downstream evidence; they do not reproduce the final E0/E1/E2 evaluation for this notebook hash. Several earlier structural-audit cells are also unexecuted. |
| C5-STATUS-DISCLOSURE | **PASS** | Resolved | The Text status paragraph correctly says that final outputs and integrated acceptance remain pending. This review also found missing upstream Text normalization/embedding outputs and Temporal feature/leakage/Granger outputs; the sentence is accurate, though it does not list every affected cell. |

**Current verdict: OPEN for current-hash output traceability.** The prose corrections preserve C.5 content, citation mapping and D1–D9 decisions. Some saved numerical outputs still match, but they do not cover the unexecuted cells listed above. This review was static; no notebook, build, source, checklist or execution state was changed.

## Iteration 8 — Cycle terminology and output-status check (2026-12-03)

**Report reviewed:** `book/report.md` SHA-256 `b5a54899f765aa3911f05911b23731e74ded12709fff2429d99f393dc1fbb174`.

**Notebook revisions checked:** Text `645955d5baef4a70d1bc7291b4529ea8e32d15fd022f06f594674a3689a350df`; Temporal `371f3786d306677940704bac60012a073c11cc3915118f216ec87c4122c8a6c4`.

| Finding | Status | Severity | Evidence |
|---|---|---|---|
| C5-METHOD-WORDING | **PASS** | Resolved | The final wording uses “chu kỳ 7 ngày” and “chu kỳ tuần” for the weekly setting. Both refer to `PERIOD = 7` in Temporal. The report still describes the weekly signal as weak and the period as a calendar-based assumption; the saved 7/14/30-day comparison supports that qualification. The MCAR, temporal split, pre-target feature timing and internal Text selection protocol remain consistent with notebook source. |
| C5-OUTPUT-STATUS | **PASS** | Resolved | The report says its results were checked against outputs saved before several cells were split, and that final integrated acceptance remains pending. The C.2 record documents the earlier user-run Text revision; the execution request states the later split cells had their outputs cleared and that the final C.6 run is still pending. The wording does not claim the current hashes have completed execution. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MODERATE | On the exact current hashes, Text has 12 code cells without execution counts or outputs and Temporal has 7; this matches the C.6 execution request. The main Text internal/held-out pipeline evaluation cells (`5c67f9bf`, `c4-text-heldout-evaluation`) are among them. Partial downstream E0/E2 classwise and OOV outputs remain, but they do not reproduce the full E0/E1/E2 evaluation. Temporal retains the fitted forecast metrics, while feature construction/leakage checks (`628d0f2a`, `c4-temporal-leakage-checks`) and Granger calculations/diagnostics/graph (`d5acb821`, `c4-temporal-var-diagnostics`, `c4-temporal-granger-plot`) remain without output. Thus, the status sentence is accurate; output traceability for the current revisions remains open until the requested C.6 run. |

**Current verdict: OPEN for current-hash output traceability.** The terminology edits do not change results, citations, figures or decisions. No notebook, build, source, checklist or execution state was changed in this review.

## Iteration 9 — Cross-links, formula notes and output invalidation (2026-12-03)

**Report reviewed:** `book/report.md` SHA-256 `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2`.

**Notebook revisions checked:** Text `12892198c70e5889db05805a7df54d734810efb0a405678c9ab32f09d197f1e0`; Temporal `e8bc695137dbaac0a5d556099d661c672d0759a69befe7d919e7f9eab8273997`.

| Finding | Status | Severity | Evidence |
|---|---|---|---|
| C5-REPORT-CROSSLINKS | **PASS** | Resolved | The report adds direct links to the Temporal and Text notebooks; both relative paths resolve. The report's results, citations, five Mermaid diagrams and D1–D9 choices remain unchanged from Iteration 8. |
| C5-FORMULA-CONSISTENCY | **PASS, source-level** | Resolved | The Text notebook now states the signed rank-biserial formula and defines the vocabulary-change/reduction measures. The report describes the absolute rank-biserial range, gives vocabulary counts and presents collision rates without contradicting those definitions. Temporal still uses `PERIOD = 7`; the report calls it a 7-day/weekly cycle, labels it a calendar assumption and notes that the weekly signal is weak. No report formula or numeric result changed. Cells whose numerical outputs were invalidated remain pending C.6. |
| C5-FIGURE-OUTPUT-STATUS | **OPEN** | MINOR | Figure-label edits in Text cells `text-lengths` and `f4313ed7` invalidated their old outputs. The report does not embed those notebook plots; its five Mermaid blocks remain in report source. The report's Granger Mermaid values still need confirmation from the current Granger cells, which have no saved output. Final notebook figure outputs and the rendered Book therefore remain unverified. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MODERATE | Exact current counts are 14 of 34 Text code cells and 7 of 30 Temporal code cells without execution counts/outputs. Text cells: `text-lengths`, `b545e9a7`, `c4-text-eda-structure`, `c4-text-audit-sample`, `c4-text-audit-labels`, `56ce34a6`, `2614d600`, `c4-text-normalization-duplicates`, `c4-text-normalization-selection`, `f4313ed7`, `55e88ab5`, `c4-text-semantic-geometry`, `5c67f9bf`, `c4-text-heldout-evaluation`. Temporal cells: `temporal-correction-validation`, `c4-temporal-bulletin-comparison`, `628d0f2a`, `c4-temporal-leakage-checks`, `d5acb821`, `c4-temporal-var-diagnostics`, `c4-temporal-granger-plot`. This matches the current C.6 request. Retained outputs from earlier cells are not final evidence for these revised source hashes and cell structure. |

**Current verdict: OPEN pending C.6 output and render evidence.** The cross-links and report wording are consistent with the current source. Formula definitions and figure-label changes do not introduce a report mismatch, but report claims tied to cleared or invalidated notebook outputs cannot be accepted against these hashes yet. No notebook, build, source, checklist or execution state was changed.

## Iteration 10 — Updated figure outputs and C.6 counts (2026-12-03)

**Report reviewed:** `book/report.md` SHA-256 `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` (unchanged since Iteration 9).

**Notebook revisions checked:** Text `4ba01774f494a1d950cbd4449f647bb618d77b480766338e5ceaeb889c913e2a`; Temporal `2b0a62b276778001533055605990ac27bbc14b0f399276fd208a5bc226c3a517`.

| Finding | Status | Severity | Evidence |
|---|---|---|---|
| C5-REPORT-CONTENT | **PASS** | Resolved | The report hash and its results, method descriptions, citations, cross-links, figures and D1–D9 choices are unchanged. Current notebook edits are figure-label changes; inspection of the updated metric code shows the reported formulas and numeric definitions are unchanged. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MODERATE | The current Text notebook has 17 of 34 code cells without execution counts/outputs: `text-lengths`, `text-word-frequency`, `b545e9a7`, `c4-text-eda-structure`, `c4-text-audit-sample`, `c4-text-audit-labels`, `56ce34a6`, `2614d600`, `c4-text-normalization-duplicates`, `c4-text-normalization-selection`, `0a10f5b4`, `f4313ed7`, `d692f770`, `55e88ab5`, `c4-text-semantic-geometry`, `5c67f9bf`, `c4-text-heldout-evaluation`. Temporal has 11 of 30: `temporal-correction-validation`, `c4-temporal-bulletin-comparison`, `temporal-eda-rolling`, `temporal-eda-acf`, `97a21168`, `628d0f2a`, `c4-temporal-leakage-checks`, `1f24e9e5`, `d5acb821`, `c4-temporal-var-diagnostics`, `c4-temporal-granger-plot`. The execution request confirms five additional Text and four Temporal figure-label edits invalidated prior outputs. No metric formula changes were found in those edits, but outputs for these hashes must be refreshed before the report's affected values and figures can be rechecked. |
| C5-C6-RENDER | **OPEN** | MODERATE | The execution request still requires sequential notebook runs and an execute build. Report diagrams are source-authored Mermaid; current notebook figures from changed cells and the rendered Book are not certified by this static review. |

**Current verdict: OPEN pending C.6 notebook outputs and rendered Book.** The latest figure-label edits do not change reported values in source. Since outputs were invalidated, those values cannot be reverified against the current notebook hashes until the requested run and build. No notebook, build, source, checklist or execution state was changed.

## Iteration 11 — C.4.9 split evidence and report cross-check (2026-12-03)

**Report reviewed:** `book/report.md` SHA-256 `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` (unchanged).

**Notebook revisions checked:** Text `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753`; Temporal `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191`.

| Finding | Status | Severity | Evidence |
|---|---|---|---|
| C5-SPLIT-MATH-INTERPRETATION | **PASS, source-level** | Resolved | The C.4.9 record says the original nonblank code statements were kept in the same order across the splits. The report hash is unchanged, and I found no new formula, result, decision or interpretation change attributable to the splits. Reported numbers remain consistent with the previously reviewed pre-split outputs and decision summaries. |
| C5-CURRENT-OUTPUT-TRACE | **OPEN** | MODERATE | Text has 28 of 43 code cells and Temporal has 13 of 31 without saved output/execution counts. The C.4.9 QA record confirms the remaining saved outputs belong to the earlier cell structure, so they do not establish a complete run of these exact hashes. Text values now lacking current output include length/Mann–Whitney effects (`text-lengths`), TTR (`text-word-frequency`), structural and manual-audit summaries (`c4-text-eda-structure`, `c4-text-audit-sample`, `c4-text-audit-labels`, `c_d0b188179b654051bc238d7c34c68f11`, `56ce34a6`), normalization/N0–N1 (`2614d600`, `c4-text-normalization-selection`), internal tokenizer and stop-word comparisons (`0a10f5b4`, `f4313ed7`), morphology CV (`3a214e6a` and its split cells), traditional representation and t-SNE (`d692f770` and its split cells), MiniLM geometry, and final E0/E1/E2 evaluation (`55e88ab5`, `c4-text-semantic-geometry`, `5c67f9bf`, `c4-text-heldout-evaluation`). Temporal output gaps affect bulletin validation, rolling/ACF/PACF summaries, seasonal/decomposition ratios, feature schema and leakage checks, forecast metrics/monthly errors, and Granger results (`temporal-correction-validation`, `c4-temporal-bulletin-comparison`, `temporal-eda-rolling`, `temporal-eda-acf`, `9745e057`, `c_f3573ab95c444d5a945ed976f557d229`, `628d0f2a`, `c4-temporal-leakage-checks`, `1f24e9e5`, `d5acb821`, `c4-temporal-var-diagnostics`, `c4-temporal-granger-plot`). Existing MCAR, stationarity and anomaly outputs remain visible, but they do not close the missing evidence above. |
| C5-STATUS | **PASS, pending** | Resolved | The report states that values were checked against saved outputs before some cells were split and that integrated acceptance is still pending. That matches the pre-split QA record and the current execution request; it does not assert a fresh run on these hashes. |

**Current verdict: OPEN for current-hash evidence.** The splits do not appear to change the reported numerical definitions or conclusions, but the listed values and interpretations cannot be revalidated against the newly structured notebooks until C.6 produces current outputs and the Book is rendered. No notebook, build, source, checklist or execution state was changed.

## Iteration 12 — Output ownership and render-only status (2026-12-03)

**Sources reviewed:** report `0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749`; Text `bf945daf974518dd10bb25babe638e8a289471483d04e03cab42f1f4c02b6cbc`; Temporal `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191`.

The Text status paragraph (`book/report.md:84`) now says the user will run both notebooks from new kernels and save their outputs before QA checks the results and the Book is built in render-only mode. The replication paragraph (`book/report.md:272`) gives the same order and omits `--execute`. These statements describe status and workflow; they changed no numbers, metrics, results, or scientific interpretations. They add no external link or terminology change, so C.4.4 and C.4.5 findings remain unaffected.

Static inspection of the current notebook JSON found 28/43 Text code cells and 13/31 Temporal code cells without an execution count or output. C.5 therefore remains **OPEN** for current-hash result traceability and the rendered Book. The user owns the notebook run and saved outputs; QA can verify those outputs and the subsequent render-only build afterward.

The earlier roll-up discrepancy is **RESOLVED**: the Master Checklist C.5 marker and the Part C summary are both open. The detailed C.5 checklist remains 133/277 checked, with 144 result-dependent markers open.

No notebook, build, checklist, or scientific result was changed or executed in this review.
