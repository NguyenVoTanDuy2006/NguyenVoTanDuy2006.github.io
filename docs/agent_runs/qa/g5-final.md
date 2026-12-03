# G5 evidence pointer

The original 2026-12-01 review is preserved at [g5-final-20261201.md](g5-final-20261201.md). Earlier 2026-12-02 records remain available: [static-only review](../../../agent_runs/qa/g5-final-current-20261202.md), [visual successor](../../../agent_runs/qa/g5-visual-successor-20261202.md), and [post-documentation addendum](../../../agent_runs/qa/g5-postdocs-successor-20261202.md).

The latest review at that time was [G5 Final Hash Addendum — 2026-12-02](../../../agent_runs/qa/g5-final-hash-addendum-20261202.md), with the [final strict render-only build log](../../../agent_runs/qa/g5-render-only-build-20261202-final.log). It verifies current README/progress claims and matching page metadata. Verdict remains **PASS for the reviewed desktop and 500px narrow viewport range**; widths below 500px and direct external-link browsing remain unverified.


## Current evidence — 2026-12-03

The [C.5 audit](../quality_assurance/C5_current_output_audit_20261203.md) verifies all 277 report criteria against the saved notebook outputs and desktop render. The [render log](../../../agent_runs/qa/c5-report-render-20261203.log) and [command receipt](../../../agent_runs/qa/c5-report-render-20261203.receipt.json) record a successful strict render-only build. The [candidate manifest](../../../agent_runs/qa/c6-candidate-20261203.json) records current source hashes; it is a pre-run candidate, not final clean-execution acceptance.

C.6 is reviewing this evidence separately. Final fresh-kernel runs of both notebooks, elapsed time and peak memory remain pending. No agent executed notebook cells.

The [C.6 current criterion ledger](../quality_assurance/C6_current_evidence_audit_20261203.md) records section-level output checks, exact built-page source hashes, matching packaged notebook outputs, local links and desktop render evidence. Fresh-kernel execution and resource measurements are still pending; these are not inferred from saved counts.


## Authorized execute build and persisted outputs

The user authorized a clean execute build on 03/12/2026. It completed with exit 0 in 1,001.06 seconds. Both source notebooks now preserve the generated outputs and conventional execution counts 1–31 and 1–43. New kernels, process resource samples and build results are recorded in [the execute receipt](../../../agent_runs/qa/c6-execute-final-20261203/receipt.json). [Saved-output details](../../../agent_runs/qa/c6-execute-final-20261203/saved_outputs.json) record protocol normalization. The subsequent render-only rebuild also exited 0. The current candidate manifest links these results; final repository handoff remains separate. Earlier pending-run statements above are historical.
