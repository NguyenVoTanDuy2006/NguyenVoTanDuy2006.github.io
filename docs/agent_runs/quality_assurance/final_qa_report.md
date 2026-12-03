# Part C QA handoff — in progress

Status: INCOMPLETE. This is a current evidence index, not final acceptance.

| Gate | Current evidence | Remaining scope |
|---|---|---|
| C.1 Code Quality | [QA report](C1_code_quality_report.md), 96/96 | Preserve reviewed source in final candidate |
| C.2 Reproducibility | [QA report](C2_reproducibility_report.md), 112/113 | Raw-data GitHub check deferred by user |
| C.3 Repository | [QA report](C3_repository_report.md) | Final commands/remote rendering and release handoff |
| C.4 Book | [QA report](C4_jupyter_book_report.md), 102/103 | GitHub Pages settings deferred |
| C.5 Report | [Current audit](C5_current_output_audit_20261203.md), 277/277 | Recheck if final outputs change |
| C.6 Integration | [Current ledger](C6_current_evidence_audit_20261203.md) | Final fresh-kernel runs, resource measurements and repository handoff |

The user owns notebook execution. Agents inspected saved outputs, built the Book without execution and tested raw-data restoration in a separate temporary directory. Current report values match saved notebook results. Desktop checks cover the authorized display scope; mobile checks were skipped at the user's request.

The [execution request](execution_requests.md) defines the remaining user runs and final render-only build. Candidate hashes are in `agent_runs/qa/c6-candidate-20261203.json` at the repository root; these identify the pre-run source and are not final clean-run acceptance.

GitHub publication and Moodle submission remain deferred. No final Part C acceptance or release readiness is claimed.


## Execute build completed; handoff pending

The user authorized the clean execute build. Both notebooks completed without cell errors in new kernels. Total wall time was 1,001.06 seconds; observed kernel high-water memory was approximately 330 MiB for Temporal and 3,977 MiB for Text. Source notebooks retain their source/IDs/Markdown and now store the generated outputs. A subsequent render-only build of those saved files succeeded. Evidence is under `agent_runs/qa/c6-execute-final-20261203/`.

The user requested pausing after C.6. Repository handoff, external publication checks and deferred GitHub/Moodle tasks are not claimed complete. No additional notebook run is required solely to repeat this completed execution.
