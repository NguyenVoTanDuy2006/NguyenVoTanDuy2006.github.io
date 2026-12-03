# G5 Visual Successor Review — 2026-12-02

**Verdict: PASS for the exact local build at the reviewed desktop and 500px narrow viewports.** All four current routes and their payloads match the candidate, internal links/fragments/assets resolve, and screenshots show readable text, tables, and diagrams without label overlap or horizontal clipping. The narrow Mermaid capture was retaken top-aligned and the full first diagram fits. Firefox/Selenium could not reduce the actual viewport below 500 CSS px, so behavior below 500px remains unverified; this is a viewport coverage limit, not an observed defect.

## Exact candidate and build

| Artifact | SHA-256 |
|---|---|
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Text ordered code-cell `(id, source)` | `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| Report | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| Render-only build log | `fa17ff09bc758f3eb3d2389dc0c8c4f1d00b1dcf8aaba796f07c94695d14ff96` |
| Firefox visual diagnostics | `4fc9a9d5784048d6048854e24a56ecf630dd8c225282ba3a94400627c42ed1a6` |

The run was render-only, without `--execute`, and exited 0 per the run record. The log records four built pages and HTTP 200 responses for `/`, `/temporal`, `/text-preprocessing`, and `/report`. The only log notices were non-blocking Node localStorage and deprecated `url.parse` warnings.

The built page metadata hashes match the exact source files: `temporal.json` → Temporal notebook SHA, `text-preprocessing.json` → Text notebook SHA, and `report.json` → report SHA. The Text payload includes the `text-silhouette-per-label` cell and its saved table output; the rendered table has 200 rows per class and weighted values −0.0090, 0.0012, 0.0007, 0.0005, and −0.0113 for BoW, TF-IDF 1, TF-IDF 2, TF-IDF 3, and Word2Vec.

A local scan of the four route HTML files found 127 same-origin anchor hrefs, including 91 fragments; all targets and fragments resolve. All 150 same-origin linked assets inspected exist. The three report Mermaid diagrams hydrated as SVGs with sizes 276×846, 276×766, and 276×686.

## Visual findings

Screenshots and diagnostics are in `agent_runs/qa/g5-visual-20261202/`. I verified the recorded SHA-256 for every screenshot against the diagnostics manifest.

- **Home, 1440×1114:** the page title, student information, data summaries, navigation, and text are readable. No overlap or clipping is visible.
- **Temporal, 1440×1114 and 500×758:** the heading and long contents list remain legible; the narrow title wraps normally. The sampled table and figures fit the content column. Diagnostics report body/document widths of 1428px and 488px respectively, with no horizontal overflow.
- **Text, 1440×1114 and 500×758:** the per-class silhouette table is fully visible with all five rows and columns. At 500px the table is about 399px wide inside a 488px document; values and headers remain readable. No horizontal overflow is visible.
- **Report diagrams:** all three full desktop screenshots show readable labels, adequate spacing, and no overlaps. The top-aligned narrow screenshot `report-mermaid-1-narrow-full.png` shows the complete first SVG: its 276×846 bounds run from y=80 to y=926 in a 500×1314 capture. The earlier cropped narrow screenshot was not used to judge clipping.

## Limits and status documentation

The actual Firefox viewport floor was 500px even when Selenium requested a narrower window. No claim is made about widths below 500px. The narrow report view is a full-height capture of the first pipeline diagram; the other two diagrams were visually inspected at desktop width and their SVG dimensions are recorded. Direct external-link browsing was not part of this review.

README lines 18–19 and `docs/progress_summary.md` lines 45–50 still say the render-only build predates this notebook and G5 is waiting. Those statements became stale after the current build; they were not edited under this QA task. No notebook, README, progress summary, or official checklist was changed.

## Checks performed

- Verified exact source/build hashes and page JSON metadata hashes.
- Confirmed four generated route files and build-log route responses.
- Rechecked local hrefs, fragments, and linked assets.
- Confirmed the silhouette output table in the built page payload and the three Mermaid AST/SVG payloads.
- Inspected all current screenshots, including both Temporal views, Text desktop/narrow, home desktop, all three desktop diagrams, and the full-height narrow first diagram.
- No notebook execution or build was run during this review.
