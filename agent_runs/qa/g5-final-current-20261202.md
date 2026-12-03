# G5 Integrated Book Review — 2026-12-02

**Verdict: NEEDS_FIX — static integration passes; visual/hydration review is UNVERIFIED.** The exact-candidate render-only build produced all four routes, embeds the current Text source hash, includes the saved per-class silhouette output in the page data, and has no missing local links/fragments or referenced assets. The browser host was unavailable, so I could not inspect hydrated pages, desktop/mobile layout, or rendered Mermaid diagrams. These are part of the requested G5 acceptance and cannot be marked passed from source/AST alone.

## Reviewed candidate

| Artifact | SHA-256 |
|---|---|
| `book/text/text_preprocessing.ipynb` | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| ordered Text code-cell `(id, source)` | `6cef4360d80af14492e7e118844d4ffe11dba832d35599e6f5660394a37aae8a` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| `README.md` | `5a9030a4ae6145a0bae8e85d50137732be3200ba9e0ae3e0c2e1d12fe21bbcb1` |
| `docs/progress_summary.md` | `edfef8c4b4d1f6d0f726753745f7e0e1d5ab8fb43ca06fd477424e5a379bd100` |
| render-only build log | `fa17ff09bc758f3eb3d2389dc0c8c4f1d00b1dcf8aaba796f07c94695d14ff96` |

The build run was render-only (no `--execute`) and exited 0 per the run metadata. The log records four built pages and HTTP 200 responses for `/`, `/temporal`, `/text-preprocessing`, and `/report`. It includes non-blocking Node warnings about localStorage and deprecated `url.parse`; no build error appears.

## Static artifact checks

- `_build/html/text-preprocessing.json` has `sha256` **exactly equal** to the current Text notebook SHA above.
- The built Text page data contains the `text-silhouette-per-label` notebook block and its saved HTML table output: 200 examples per class and weighted means −0.0090 (BoW), 0.0012 (TF-IDF 1), 0.0007 (TF-IDF 2), 0.0005 (TF-IDF 3), and −0.0113 (Word2Vec). The HTML route has the corresponding cell anchor; its client-hydrated table content is in the page JSON payload.
- All four route `index.html` files exist. An independent local link scan checked 127 same-origin internal `href`s, including 91 fragments; all targets and fragments resolved. All 150 same-origin linked assets examined were present.
- The report page AST contains three Mermaid nodes. This establishes that all three diagrams are present as source nodes in the build payload, not that they visibly rendered as SVGs.

## Visual review and documentation status

The CUA inventory returned no apps or browsers and reported: “Browser access host is unavailable.” No current-candidate desktop or mobile screenshots could be captured. Existing report screenshots in `agent_runs/qa/` predate this exact build and were not used as visual evidence. Therefore hydrated display of the silhouette table, notebook output layout, page navigation, responsive tables, and Mermaid SVG rendering remain **UNVERIFIED**.

The current README still says at lines 18–19 that the most recent render-only build predates Text `7381fbd…` and that G5 integration/display are waiting. The current progress summary says at lines 45–50 that G5 has not been refreshed and the last build used old Text. Those statements became stale after this build and should be revised to say the exact-hash static build/link checks passed while browser/layout/diagram verification remains open. `docs/master_checklist.md:45` still states “G5 PASS”; this review does not support that claim while the required visual portion remains UNVERIFIED. No checklist was changed during this review.

## Required next step

Open the exact current routes in an available browser, allow notebook outputs and Mermaid to hydrate, inspect desktop and mobile widths, and save screenshots tied to this build. Reconcile README/progress and the G5 status wording afterward. Do not claim G5 PASS until that review is complete.

## Checks performed

- Verified exact file hashes and the Text page JSON `sha256`.
- Read `agent_runs/qa/g5-render-only-build-20261202.log` and confirmed route responses/build completion.
- Parsed the four generated route HTML files to check internal hrefs, fragments, and local assets.
- Inspected `_build/html/text-preprocessing.json` for the exact Text hash and saved silhouette table payload; inspected report page AST Mermaid node count.
- Tried the available browser surface with CUA; the browser host was unavailable. No browser screenshot, build, notebook execution, or checklist edit was performed in this review.
