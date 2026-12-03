# G5 Integrated Checklist Receipt — 2026-12-02

**Verdict: G5 PASS, with checklist traceability limitations recorded below.** This is a read-only audit of the integrated local candidate and current checklist/evidence pointers. No checklist, manifest, README, progress summary, or source file was changed.

## Verified hashes

`sha256sum -c agent_runs/qa/g5-source-hashes.sha256` exited 0: all 26 manifest entries match the current files. This includes the current notebooks, report, README, progress summary, all five checklist files, the visual diagnostics, G4/G5 reports, and final render-only build log.

| Artifact | SHA-256 |
|---|---|
| `agent_runs/qa/g5-source-hashes.sha256` | `c06c841d1ed61d9e5c1600ee32b46452689eb449501936c59dbb60c4647e6570` |
| `docs/Quality&Book.md` | `524b0768b940b59ee4396f95b9bf65d283679b4e3821f6dd6f151990c9e5406b` |
| `docs/finalization_checklist.md` | `83005d358e13a71e175760c5c18538ed6e9d48255c5e5217a9e21247e87dbbe5` |
| `docs/master_checklist.md` | `fc2acf29af12d9eb641689806414e5cd348a3cb2aec7489ba04a4d2182c9d31f` |
| `docs/text_checklist.md` | `f91c7df3508f7e9256f655b48737102f3c376350606a4aff45a60987b0d3258f` |
| `docs/time_series_checklist.md` | `de46ffd740312558ee677ae802d604836d9bd44a1960a88c476f2b12745e283f` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| Report | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| Final G5 addendum | `166cb7eb951d49d4a1ca7ddd16f2d0e2dfcb38b5d1e90ff5f4234a44d8fb4283` |
| Final strict render-only build log | `1a42a0f6a65095d113f6e2ee53e8bb4d7ed5849eac1154ab70fb90da80322d86` |
| Checklist-linked G5 pointer | `a7e16fc0cbe281b82d506b4cd8544c181ca505498af58182537c0b2c34038243` |

The current root manifest also contains the required `README.md`, `docs/progress_summary.md`, and both notebook hashes. Master, Text, and Time Series checklist hashes match the expected unchanged versions.

## Checklist and evidence status

The G5 rubric, notebook-run, and static-build references in `docs/Quality&Book.md` resolve to `docs/agent_runs/qa/g5-final.md`. That pointer links to the exact-hash final addendum and final strict render-only log above. The final log records four built pages and successful HTTP 200 routes; it is a render-only build without `--execute`.

The relevant open items remain open: `docs/Quality&Book.md` lines 1212–1213 leave the fresh-output clean build and full `--execute` build unchecked; line 1271 leaves direct external-link browsing unchecked; `docs/finalization_checklist.md` line 56 leaves execute-build success unchecked. The final G5 addendum, README, and progress summary state that widths below 500px and direct external links remain unverified. The broader Part C completion rows at lines 1392–1404 remain unchecked.

Main reports that two scripts made only the 14 marker flips in `docs/Quality&Book.md` and 4 in `docs/finalization_checklist.md`. The present hashes match the requested versions, and the reviewed G5 evidence supports the current checked G5 rows. I could not independently byte-compare prose/order or prove the exact before/after marker delta: the checklist files are untracked in this workspace and no historical full snapshots were available. The prior audit records older hashes, not complete source snapshots. No prose or order change was observed in the current files, but the marker-only claim is based on Main's script report rather than an independent historical diff.

## Stale wording and provenance to reconcile

- `docs/finalization_checklist.md:108` says “browser UI responsive UNVERIFIED.” G5 verified desktop and a 500px viewport; the narrower-than-500px range remains unverified.
- `docs/finalization_checklist.md:109` reports 40 code cells. The current reviewed notebooks have 25 Text and 26 Temporal code cells (51 total).
- `docs/finalization_checklist.md:110` says “local execute build” passed, while line 56 remains open and the current exact-candidate build log is render-only. Do not use that row as evidence of a current execute build.
- `docs/Quality&Book.md:1270` retains the checked count “53 internal paths”; the current G5 record reports 127 internal links and 91 fragments.
- `docs/finalization_checklist.md:103` links to `docs/agent_runs/qa/g5-source-hashes.sha256`, an older duplicate (SHA-256 `13dcb4b844687f136ada5ca022bda233c331c44a46e545f6ed33d68b81e9132e`) whose README/report/notebook hashes do not match the current candidate. The authoritative current manifest is `agent_runs/qa/g5-source-hashes.sha256`.
- README lines 23–24 and progress-summary lines 48–49 link to the prior post-documentation addendum/build log rather than the final rerun. The links resolve to same-candidate evidence; the checklist-linked G5 pointer does lead to the final addendum/log.

These are status/provenance wording issues, not failed G5 build or visual checks. The current review therefore preserves the G5 PASS while disclosing the open execution, external-link, and sub-500px limits and the checklist traceability caveats.
