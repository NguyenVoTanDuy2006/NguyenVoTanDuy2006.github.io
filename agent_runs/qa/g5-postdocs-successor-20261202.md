# G5 Post-Documentation Build Addendum — 2026-12-02

**Verdict: PASS for the reviewed desktop and 500px narrow viewport range.** The README and progress summary now describe the verified G5 result and the below-500px limitation accurately. A subsequent render-only strict build completed successfully with the same exact notebook/report page metadata; diagnostics and screenshot hashes remain unchanged. Widths below 500px and direct external-link browsing remain unverified.

## Current hashes

| Artifact | SHA-256 |
|---|---|
| `README.md` | `475bcc06bf0bff33b00fdddf6ece5fa91f8e1db6c1815ff09697ca1e7014bfa7` |
| `docs/progress_summary.md` | `3b95bce66899294eda633134f91de7bcf49f5891ef3df9fbdd2eaf826d321d6f` |
| post-documentation strict render-only log | `5266cdd2d70d594cd1e6bb8f0b1bed866dae58d7ba57ffd9ac1623f891347f8f` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| report | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| Firefox diagnostics | `4fc9a9d5784048d6048854e24a56ecf630dd8c225282ba3a94400627c42ed1a6` |

The build was `uv run --locked jupyter book build --html --strict`, without `--execute`; run metadata reports exit 0. The log records four built pages and HTTP 200 responses for home, Temporal, Text, and report. Current page JSON metadata hashes equal the corresponding Text, Temporal, and report source hashes above.

I rechecked the ten screenshot hashes listed in the Firefox diagnostics manifest; all match. The screenshots, table, three hydrated Mermaid diagrams, 127 internal hrefs, 91 fragments, and 150 local assets remain as reviewed in [the visual successor report](g5-visual-successor-20261202.md). No layout finding changed.

One minor provenance note: `docs/progress_summary.md` still links the earlier same-candidate render log (`g5-render-only-build-20261202.log`) at line 48 rather than this post-documentation log. Both logs build the same notebook/report sources; this does not contradict the documented build result, but the post-documentation log is the latest record.

No notebook, README, progress summary, or checklist was edited during this review. No build or notebook execution was run by QA.
