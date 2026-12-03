# G5 Final Hash Addendum — 2026-12-02

**Verdict: PASS for the reviewed desktop and 500px narrow viewport range.** README and progress-summary status claims now match the exact candidate and current G5 result. The final strict render-only log records four pages/routes and HTTP 200 responses; run metadata records exit 0 and no `--execute`. Widths below 500px and direct external-link browsing remain unverified.

| Artifact | SHA-256 |
|---|---|
| `README.md` | `8025f41f5a081c71b0f27e9dfab1ffbed2f033def1463aa5c2c61763c16dbeb4` |
| `docs/progress_summary.md` | `dc434cf5d569dd968ec3230dde994a290c9596326b0dbe504d551f62eb0b3700` |
| final render-only build log ([log](g5-render-only-build-20261202-final.log)) | `1a42a0f6a65095d113f6e2ee53e8bb4d7ed5849eac1154ab70fb90da80322d86` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| report | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |

Built page metadata matches all three notebook/report hashes. The unchanged Firefox diagnostics SHA is `4fc9a9d5784048d6048854e24a56ecf630dd8c225282ba3a94400627c42ed1a6`; all ten screenshot hashes still match its manifest.

README lines 23–24 and progress-summary lines 48–49 still link to the prior post-documentation addendum/log, not this final addendum and `g5-render-only-build-20261202-final.log`. Those targets exist and are still same-candidate evidence, but the newest rerun is not directly linked there. The checklist-linked `docs/agent_runs/qa/g5-final.md` now points to this final-hash addendum. No checklist, notebook, README, progress summary, or build was changed/run during this review.
