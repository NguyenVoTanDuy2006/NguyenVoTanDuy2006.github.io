# Independent G4 QA — Text branch

**Verdict: PASS for the current Text revision, with disclosed limitations.** No BLOCK or MAJOR finding remains. The OOV/validation issue is now disclosed in the notebook protocol, D4 section and decision log, and report: validation OOV influenced tokenizer choice, but validation labels and performance did not; validation F1 is therefore conditional, not an untouched independent estimate. This follows the disclosure option in `docs/instution.md` §7.2. A future independent estimate requires train-only tokenizer selection and a new test set.

## Reviewed candidate and execution evidence

- Text notebook SHA-256: `be94024c52c2880aab6e8764e8a7ac3519e232204aa82f6343dceed69e416ca5`.
- Ordered code-cell `(id, source)` SHA-256: `30c575aaa931b557988b21222872991a5190d4afecfbb1db3d2f824005e29cbc`.
- Text checklist SHA-256: `be2e8b0f0f34aed17997e294f6ba8d0266c7ee9c54f3a544355de39cb6ad4a11` (unchanged).
- The MCP execution log `agent_runs/qa/mcp-clean-rerun-text-20261201.log` records kernel generation 2, sequential execution of 24/24 code cells, unchanged code-source hash, persisted outputs 24/24, no cell errors, and `nbformat_valid=True`. The saved notebook currently has execution counts 1–24 and 24 code-cell outputs. Narrative edits made after execution do not change the code-source hash or outputs.
- The log includes `FAIL KeyError('cells')` before `START`; the subsequent recorded notebook run completed and persisted all outputs. It does not appear in the 24-cell execution results.
- The latest full MyST execute build was user-stopped and is explicitly incomplete in `agent_runs/qa/g5-myst-execute-clean-rerun-20261201.log`. A render-only build does not establish G5 execution. This does not block this branch-level G4 review; G5 remains pending.

## Scientific and protocol review

The required text scope is present: balanced Stack Overflow train/validation splits (45,000/15,000; 15,000/5,000 per class), EDA and Zipf, staged normalization, word/sentence/character/BPE tokenization and OOV, stop-word MI and Naive Bayes, morphology with stratified five-fold CV, BoW/TF-IDF/Word2Vec comparisons, silhouette/cosine/t-SNE, Sentence Transformer analysis, and a locked end-to-end comparison.

Key results match the persisted outputs and current report: N1 vs N0 internal Macro-F1 0.7459 vs 0.6713; TF-IDF (1,2) 0.7521; E1 validation Macro-F1 0.7606 vs E0 0.6893 and E2 0.6819. The report distinguishes representation geometry from classification performance and does not attribute the bundled E1–E0 difference to one isolated preprocessing operation.

No supervised holdout leakage was found. The tokenizer, vocabulary, vectorizers and models are fit on their corresponding train/internal-fit data. The validation cache shard is selected from row IDs without labels; all validation embeddings are restored to original row order. `pipeline_config` is printed before `valid_labels` is read for held-out scoring. The new manual candidate audit uses only train rows. Validation OOV is the documented exception: it is a required descriptive measurement, but D4 also cites it in the tokenizer decision. The revised notebook and report disclose this as validation-input-informed selection; they do not claim the resulting F1 is independent of every design choice.

The mention/hashtag sample is correctly described as candidate confirmation, not true prevalence. It samples 300 train documents per class and manually reviews 29 detected mention-candidate documents and 16 hashtag-candidate documents; none were confirmed as natural-language candidates, with one ambiguous mention. The denominators and Wilson intervals are among detected candidates. Noncandidate documents were not screened for false negatives; regex recall is unknown, and there is no inter-rater check. Thus checklist line 188 remains genuinely open, but the notebook does not claim prevalence is zero.

## Open Text checklist: 30-line mapping

| Line | Classification | Evidence / remaining work |
|---:|---|---|
| 95 | Conditional / N/A | Missing, blank, duplicate-ID and exact duplicate checks found no invalid rows; D1 keeps original rows/splits. |
| 153 | Evidenced | Technical-token analysis and examples accompany frequency/EDA outputs. |
| 173 | Evidenced | Zipf/rare-word, vocabulary, BPE, stop-word and morphology comparisons inform reduction choices. |
| 188 | Truly missing (minor) | Actual mention/hashtag prevalence is unverified; the sample estimates candidate confirmation only. |
| 192 | Evidenced | C++, C#, .NET, function-name and error-code candidates are tabulated and shown with corpus context. |
| 240 | Evidenced | Three future train-only hypotheses are stated. |
| 307 | Conditional / N/A | Code keep/remove controls and technical examples are analyzed; no evidence requires a code placeholder, which is not used. |
| 318 | Evidenced | Raw-body `@Override`/`#import` false positives and sampled candidate contexts are shown. |
| 320 | Conditional / N/A | No placeholder is selected; the candidate sample does not confirm natural-language cases, while true prevalence remains unverified. |
| 329 | Evidenced | Before/after examples and token-retention analysis show where normalization loses technical punctuation. |
| 337 | Conditional / N/A | Standalone numbers are removed; versions/errors are protected. A placeholder comparison remains a future hypothesis. |
| 346 | Conditional / N/A | Whitespace is collapsed for token models; the notebook states indentation is not used and original data is retained. |
| 364 | Evidenced | Per-stage no-op/identity rates are computed and displayed. |
| 561 | Conditional / N/A | Final E0/E1/E2 confusion matrices are displayed; the optional stop-word comparison includes class-wise F1. |
| 580 | Conditional / N/A | No custom stop-word list is used; S0/S1 are the compared policies. |
| 651 | Conditional / N/A | WordNet uses noun POS only; no POS-tag mapping is implemented, and the limitation is disclosed. |
| 825 | Evidenced | Class separation is compared using label silhouette, cosine margins and classification results. |
| 854 | Truly missing (minor) | Per-class silhouette is not computed; global silhouette and per-class F1 are present. |
| 856 | Evidenced | D7 explicitly compares cosine/silhouette with qualitative t-SNE overlap and its limits. |
| 883 | Evidenced | Quantitative space results are summarized alongside cosine-distribution and t-SNE figures. |
| 937 | Truly missing (minor) | Truncation is measured and chunk count estimated, but no chunk-embedding/F1 comparison is run. This is disclosed as future work; required truncation analysis is present. |
| 938 | Conditional / N/A | Chunking is not used; aggregation is therefore not part of the selected pipeline. |
| 952 | Evidenced with limit | Timings/cache status are recorded; E2 was cached, so cold encode time is explicitly unavailable. |
| 1016 | Evidenced with limit | The report weighs F1, dimensions, memory and available timing; it makes no speed claim for cached E2. |
| 1046 | Evidenced | D1–D9 prose states the question each decision resolves. |
| 1047 | Evidenced | D1–D9 prose records alternatives considered. |
| 1048 | Evidenced | D1–D9 prose records selection thresholds/criteria. |
| 1051 | Evidenced | D1–D9 prose gives reasons for rejected options. |
| 1098 | Evidenced with limit | Representation dimensions, memory, fit/transform timing and cache status are reported; E2 cold runtime remains unmeasured. |
| 1212 | External | GitHub Pages publication and public-version check are not part of G4 and remain pending. |

The three substantive nonblocking analysis gaps are true prevalence (188), per-class silhouette (854), and an empirical truncation/chunking comparison (937). Cost timing is honestly limited by cache hits. External publication remains a human/release task. No checklist was edited during this review; this file is the only QA artifact created.
