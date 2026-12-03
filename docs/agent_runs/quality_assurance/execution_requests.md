# Execution Requests

## Current status — ER-C2-C6-01 complete

The user authorized an execute build on 03/12/2026. The clean command `uv run --locked jupyter book build --html --execute --execute-parallel 1 --strict` exited 0 after 1,001.06 seconds. Both notebooks ran in new kernels without MyST execution caches; their outputs were saved while source, IDs and Markdown were preserved. QA checked execution counts, cell errors, output values, report consistency and the follow-up render-only build.

Evidence: [execute receipt](../../../agent_runs/qa/c6-execute-final-20261203/receipt.json), [saved outputs](../../../agent_runs/qa/c6-execute-final-20261203/saved_outputs.json) and [build log](../../../agent_runs/qa/c6-execute-final-20261203/build.log). Temporal finished in approximately 34 seconds with an observed peak of 330 MiB; Text took about 15 minutes with an observed peak of 3,977 MiB. Process memory was sampled every two seconds, so the sampling may miss a later peak.

No notebook execution remains pending. GitHub publication is complete; Moodle submission remains deferred to Part D. The request history below is retained.

---


## ER-C2-C6-01 — Original request history before authorization

**Current status: COMPLETE.** The pending states below were written before the user authorized the execute build and have been superseded by the current status above and the [C.6 report](C6_integration_testing_report.md).

### Authorization update — execute build in progress

The user explicitly authorized the agent to build with execution on 03/12/2026. Main cleaned MyST outputs and started `uv run --locked jupyter book build --html --execute --execute-parallel 1 --strict`. The first shell session was interrupted with signal 15 before Text completed. Evidence for the resumed clean execution is being collected under `agent_runs/qa/c6-execute-final-20261203/` in Orca terminal `term_61a982b2-c653-43a9-9d2f-1252e97b2866`. The initial partial run is preserved in `agent_runs/qa/c6-execute-20261203/`. The previous user-run-only execution restriction below is historical for this authorized build. No execution criterion is accepted until the build outputs and kernel evidence are reviewed. Existing model and embedding caches are retained.


**Status:** PENDING_USER_EXECUTION for both notebooks. The user has saved output for Temporal cell `cf1f4ad8` at execution count 63; its p-value tables pass review. This is not a fresh-kernel run. Text counts are also not a clean 1–43 sequence. The user must run both notebooks from fresh kernels and save them. Agents must not execute notebook cells or run an execute-build.

Use the current saved notebook versions below. Both editor buffers were clean when output was inspected; no tab needs to be discarded solely for this request.

### Current source and output refresh after C.4 edits

- **Temporal notebook:** `b2871c79dce2bfe3a5983bfe5ce494a81a8a5ba545fefefeb5ca5d80f1f12762` (31 code cells). Cell `cf1f4ad8` has saved output at execution count 63; other saved outputs remain. The current execution counts are not from a fresh-kernel full run.
- **Text source:** `d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e` (43 code cells, 39 with saved outputs). Only Markdown cell `273d5970` changed since QA checked the p-value tables; code and saved outputs are intact. Counts still need a fresh sequential run.
- **Required scope:** Run all 31 Temporal and all 43 Text code cells in order, each from a new kernel, then save both notebooks. Several Temporal changes span independent sections, and the final C.6 gate requires complete runs.
- **What changed:** Temporal uses one copy-only formatter for both stationarity tables. Positive p-values use scientific notation; a library-returned zero displays as `Dưới miền xấp xỉ`, with a nearby explanation. KPSS `<`/`>` bounds appear in the p-value cells. Numeric data and eligibility decisions are unchanged. Three plots were revised: `97a21168` moves the legend outside the data region, `c1bad3e2` uses annual x-axis ticks, and `1f24e9e5` distinguishes model lines and retains both legends. Text cell `273d5970` now describes the saved `<5e-324` convention.
- **Acceptance:** Both notebooks have counts 1–31 and 1–43, no error outputs, and all expected tables and figures saved. Verify the Temporal stationarity tables show the sentinel and KPSS bounds, Text p-values retain scientific notation/`<5e-324`, and the three revised figures are readable. QA then checks the outputs and numerical consistency. Rebuild all four Book routes with a clean strict render-only build, without `--execute`, and review them.
- **Warnings:** The render-only build warnings are recorded in the C.4 report. Capture and assess warnings from the new notebook runs and build. No agent ran notebook cells. The Iteration 37 render predates the saved output for `cf1f4ad8`; it cannot verify the new table layout. The current report render passed C.5 review. Repeat the render-only build after both fresh-kernel notebook runs to validate the final integrated artifact.

### Gates and findings

- **C.2 — Reproducibility:** loader, cold MiniLM retrieval, and current embedding-cache evidence are already verified in C.2 QA. The only open C.2 item is the raw-data GitHub check, which the user deferred; it is excluded from this request.
- **C.6 — Integration Testing & Quality Validation:** final clean execution of both notebooks, followed by a strict render-only MyST/Jupyter Book build on the integrated source.

### Historical pre-run candidate hashes and required refresh

These pre-run hashes are historical references, not the current candidate:

- Temporal: `book/time_series/temporal.ipynb`, SHA-256 `280043621ffca5f24b35bc3ed83b8fb831570b42e1a331a4bbffad5fc9dad981`.
- Text: `book/text/text_preprocessing.ipynb`, SHA-256 `ddeefd693b9d420394d171106608de9e16dd5894ce0df4ed3f5b792b9100729c`.
- Restore module: `src/individualproject/data_restore.py`, SHA-256 `6b230023f72e9d60ba5071bb26f86a098c8a744e88f44cf43a90250acd709927`.

These hashes are historical and must not be used for the next user run. Use the current candidate hashes below; recheck them if later changes affect code, data, configuration, or outputs.


### Current candidate hashes

These hashes identify the source reviewed for this request. Recheck them if any source-only work changes the candidate before execution.

- README: `7a1b28561acf80243d65399c95bc77362c8f8db7bc5283dfc615b8a11cb1b265`.
- Book index: `ad8a605ae7c7ef88357eae888fc3b714d2a029f95a97fe752f2e5fe9259b16fc`.
- Report: `4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e`.
- Temporal notebook: `b2871c79dce2bfe3a5983bfe5ce494a81a8a5ba545fefefeb5ca5d80f1f12762` (31 code cells; `cf1f4ad8` now has saved output at execution count 63; fresh-kernel full run remains pending).
- Text notebook: `d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e` (43 code cells; 39 saved outputs, including both QA-checked p-value tables; execution counts need fresh-kernel confirmation).
- MyST configuration: `7e953b5fc29f7bba453d9ed5b50dafedf732d3049691cd7767c80cd4dbca2ba2`.
- Lockfile: `5f87bebc47ead8b80919bda0fe831606934f1116700d42c34556e78f7d0fad44`.
- Restore module: `6b230023f72e9d60ba5071bb26f86a098c8a744e88f44cf43a90250acd709927`.
- Text preprocessing module: `1b90623462573e1cf7d267c49125624bc0cfad54837da4dc0aaf6eb4bf101779`.
- Text semantic module: `e61715da0626bfda59fe188eeb4200eccd622ac365b31d0a7a1a06a4cad29771`.
- Restore script: `096aa0fc9bd56df9444465fe066b377e3f2e480974af5761616ad3f2a69ced74`.

These hashes identify the current candidate. Recheck them if any source-only work changes the candidate before execution.

### Why the current execution is required

Both current notebooks now contain saved output for all result-producing cells, and C.5 has passed comparison against those results. The current render-only Book also passed desktop review. The remaining execution requirement is to establish that both notebooks run from a new kernel with no prior state, record timing and peak memory, and verify the final saved results before the last render. Display fixes did not change the scientific calculations; neither cache nor model files need to be deleted.

### Environment and prerequisites for the later full C.6 run

- Use the locked project environment and `.venv/bin/python` kernel (Python 3.12, Linux x86_64, CPU). Do not change dependencies or experiment settings.
- Confirm all five raw CSVs match `docs/dataset_snapshot.md`; use the existing `NLTK_DATA` cache.
- Set `TEXT_THREADS=2` and `PYTHONHASHSEED=42` before each Python process starts. Do not set `PYTHONHASHSEED` after the kernel has started.
- Keep the existing Hugging Face cache and use the current `HF_HOME` setting before starting Text. C.2.5 already has separate cold-cache evidence; do not clear the cache for C.6. Leave `HF_HUB_OFFLINE` and `TRANSFORMERS_OFFLINE` unset so the notebook can load the pinned model if needed. Keep the cache under `data/interim/`, which `.gitignore` excludes.
- Keep `data/interim/text_embeddings` intact for the integrated cache check. The Text output must show the cache status for each requested shard; do not delete or rewrite cache files manually.
- Kaggle CLI credentials are needed only if Text raw files are absent. Never include credentials or tokens in notebook output or logs.

### User execution sequence for the later full C.6 run

1. Reopen `book/time_series/temporal.ipynb` from Explorer. Choose `.venv/bin/python`, start a fresh kernel, run all 31 code cells in order, and save. Confirm the stationarity tables use `Dưới miền xấp xỉ` for library-returned zeros, show KPSS bounds beside the p-values, and contain no error output. Confirm the revised MCAR, transformation, and forecast figures render.
2. Reopen `book/text/text_preprocessing.ipynb` from Explorer. Choose `.venv/bin/python` with the existing `HF_HOME`, start a fresh kernel, run all 43 code cells in order, and save. Confirm the loader output, model revision, per-shard cache status, train-internal D4 table, configuration lock before held-out OOV, final held-out metrics, both p-value tables, and candidate audit table. The run may use cached model files; do not describe it as a cold retrieval.
3. After QA confirms both notebooks, run a clean strict render-only build. The current `myst.yml` has no execution setting; omit `--execute`:

   ```bash
   uv run --locked jupyter book clean --all --yes
   uv run --locked jupyter book build --html --strict
   ```

   Keep the build log and exit status. Confirm the four configured routes were rendered from the saved notebook outputs and that the build did not execute cells.
4. Do not publish, push, or submit as part of this request.

### Evidence to provide

- Both saved `.ipynb` files and their SHA-256 hashes.
- For each notebook, confirmation that all code cells ran in order from a new kernel, no cell error output occurred, and the final source hash matches the frozen candidate.
- Text output showing the pinned model revision loaded in the final run. C.2.5's existing QA report is the evidence for cold retrieval; the C.6 run may use the populated cache.
- Text output showing actual cache hit/miss status for every embedding shard requested under the current source/configuration.
- Text cell `56ce34a6` output showing the candidate audit table with `Candidate type`, `Y`, `Id`, `Candidates in document`, and `Manual context label`, and without `First candidate` or `Context`.
- Temporal outputs from `cf1f4ad8` and `d5acb821` showing positive p-values in scientific notation, library-returned zero as `Dưới miền xấp xỉ`, and KPSS `<`/`>` bounds in the p-value cells. Confirm numeric result variables remain numeric.
- PNG outputs from `97a21168`, `c1bad3e2`, and `1f24e9e5` showing clear date ticks, an unobstructed legend, and distinct model line styles.
- Text outputs from `text-lengths` and `c4-text-eda-structure` showing positive p-values in scientific notation and underflowed zeros as `<5e-324`, with numeric result variables preserved.
- Render-only build command, exit status, log and built routes. Record any warnings. Notebook run evidence is provided separately.
- Any error trace or warning needed to diagnose a failed criterion; preserve exact text while removing tokens or credentials.

### Acceptance criteria

- Every code cell in Temporal and Text has an execution count in strict order from a fresh kernel. Cells expected to show evidence have saved outputs, and no cell errors occurred.
- Revised loader cells import `individualproject.data_restore` and confirm both exact snapshot datasets without altering an existing matching file.
- Text loads the pinned model revision from the configured cache. C.2.5 cold retrieval is accepted from its separate saved evidence; the C.6 run does not repeat that download.
- The real embedding cache is used only for matching model/revision, encoder configuration, library versions and ordered input text; its per-shard runtime output is consistent with the saved results.
- The rendered candidate audit table omits the `First candidate` and `Context` excerpt columns while retaining the five approved review fields.
- D4 is selected on the train-internal split, `pipeline_config` is locked before held-out OOV is read, and the report's saved numbers match the outputs while retaining the prior validation-exposure limitation.
- Strict render-only build exits 0 and builds all configured Book routes from the saved outputs without executing notebook cells. Warnings must be recorded and assessed; exit status alone is insufficient.

### Failure handling

If a cell fails, capture its cell ID, traceback and environment without editing or clearing other outputs. Stop at the first failure and report the last successful cell. Do not restart from the beginning until the cause and affected dependencies are understood. If any source changes after execution, identify which outputs and build evidence are no longer valid and update this request before the next user run.


## C.6 preparation update — 2026-12-03

Current section outputs and the report have passed QA. A clean render-only Book build succeeded; see `agent_runs/qa/c6-clean-render-20261203.receipt.json`. Restoring all five raw CSVs into a new directory also succeeded; each file matches the current raw data byte for byte. See `agent_runs/qa/c6-empty-raw-restore-20261203.receipt.json`. Neither check ran notebook cells.

For the final user run, keep the model, NLTK and embedding caches. Start a new kernel for Temporal, run all 31 code cells and save; repeat for all 43 Text code cells. Record start and finish times. Peak memory can be read from the kernel process `VmHWM` in `/proc/<kernel-pid>/status` before closing that kernel; agent monitoring may read that process while the user runs the notebook. The process must be tied to the correct notebook kernel, and its fresh start must be confirmed. A process lifetime peak from an older kernel is not valid evidence for the final run.

After both notebooks are saved, QA checks their errors, result outputs, warning messages, runtime measurements and hashes, then builds the Book in strict render-only mode. The C.5 report edits require no additional notebook experiment.
