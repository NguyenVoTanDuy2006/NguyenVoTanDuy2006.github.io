# C.6–C.8 marker reconciliation — 2026-12-03

**Current status:** final integration acceptance remains open; the current saved-output and render audit is [C.6 current evidence](C6_current_evidence_audit_20261203.md). The 41 missing-result-cell claim below is historical: both notebooks now have outputs for every result-producing cell. The user has selected fresh notebook runs followed by render-only Book builds; execute-build and direct Python execution of extracted cells are superseded in the current workflow.

## Previous reconciliation (historical)

**Status at that time:** final integration acceptance remained open. The execution request still
requires the user to run both current notebooks from clean kernels and complete
the strict execute build. The prior end-to-end and visual checks used earlier
notebook sources or a rendered artifact that does not match the current files.

## Candidate evidence

| File | SHA-256 / status |
|---|---|
| Text notebook | `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753`; 28/43 cells lack output |
| Temporal notebook | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191`; 13/31 cells lack output |
| Report | `f04914667cee22757ed66bc318226c072acaaaa7a8d5212c35370778b2042bd2` |
| Execution request | [ER-C2-C6-01](execution_requests.md); final hashes must be refreshed at source freeze |
| Previous render | Log `e62248b387c899c611805c4a9eea9bb33bc60fd7b6d5a412d2aa41e4a7c6c72c`; it predates the current report and notebook sources |

## Marker changes

I reopened 85 C.6 checks that depended on the earlier notebook runs or rendered
artifact: current rubric evidence, all Temporal and Text run checks, affected
clean-environment results, execute-build results, visual review of the research
and report chapters, output-dependent cross-document comparisons, and final
candidate hashes/output handoff. Static requirement mapping and environment
checks that remain valid are still checked.

I also reopened 12 C.7 completion checks tied to current decision evidence,
reproducibility, result analysis, clean notebook runs and the rubric matrix. Three
C.8 order markers are open: C.6 completion, C.7 completion and handoff to Part D.
The README introduction checks remain checked because `book/index.md` has not
changed; source-level route and link checks also remain checked.

| Checklist group | Reopened | Checked after reconciliation |
|---|---:|---:|
| C.6 — Integration Testing & Quality Validation | 85 | 55/151 |
| C.7 — Definition of Done | 12 | 22/45 |
| C.8 — Execution Order | 3 | 2/8 |
| **Total reopened** | **100** | — |

Only checkbox markers changed in `docs/Quality&Book.md`; no criterion wording or
order changed. Quality & Book now has 580/880 checked markers, SHA-256
`abb28ce48a2b108721c702ba66289aa6868462f7f6d2fec1762ea42fa91de5a2`. C.3 remains
80/87, C.4 80/103 and C.5 133/277. The Master Checklist and Part C summary keep
C.5 open; the C.6 and final handoff summaries are also open.

No notebook, execute-build, GitHub push or Moodle submission was performed.


## Current reconciliation after source and render review

C.6 is 133/151. QA verified 72 reopened saved-result criteria, then the corrected README, current G5 recording, candidate hashes, clean render-only build and independent raw-data restoration. The clean artifact matches both notebooks and the report. All five CSVs restored into a new directory match the in-use snapshot. Final fresh-kernel runs, elapsed time, peak memory and repository handoff remain open. The current criterion ledger lists each item and its evidence; historical counts above do not describe the current state.
