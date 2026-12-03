# License and targeted checklist QA addendum — 2026-12-02

**Verdict: PASS for the license wording and current static render; visual review of the updated intro is UNVERIFIED.** This was a read-only review. I did not edit source or checklist files, run a build, or execute notebooks.

## Reviewed candidate and evidence

| Artifact | SHA-256 |
|---|---|
| `README.md` | `f753459984a825529a97c0504b68c86a265df031fe9c36943ed5b4fe3a601474` |
| `book/index.md` | `dbf3e39f9bb649ef9e2a33840e7f8203e2700930d23de0acf3b814aace1f1002` |
| `docs/Quality&Book.md` | `6d2987ebf113e3a1551edc800aaf1eef9470cff7c6eb97d2c2075acd5a656244` |
| `pyproject.toml` | `7d98c38a7976e63149b404e423ce5ea5b317a78223f007f2ce713dd5d45ba88a` |
| `uv.lock` | `5f87bebc47ead8b80919bda0fe831606934f1116700d42c34556e78f7d0fad44` |
| `src/individualproject/text/preprocessing.py` | `676810660fcb53d0c39d820c8275cb405779ab34d16ddebd49b7b31fb017f86c` |
| `src/individualproject/text/semantic.py` | `f6e7ed96564136f7e24c410c260748a76b5393a645ec7196b7c68f1c59b681fb` |
| `scripts/restore_data.py` | `feeb4874cf0113e1f7ecce7553ebfa3e5b2b27098d3c71c09d19c8b8e0d1e771` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| Latest render-only log | `agent_runs/qa/g5-render-only-build-20261202-final-candidate.log`, `2206e5307c9e980c7de384955c7aa1acbb952e5706ddf7bc7474c49962a10bc5` |
| Fresh runtime install log | `agent_runs/qa/c2.1-clean-runtime-sync-20261202.log`, `1cd2802cd3bd64b8d12770961eacffa7d43fa9b763ea06adffdf4ff3e378eeda` |
| Clean Book-only install/build log | `agent_runs/qa/g5-clean-book-current-20261202.log`, `acec27b373c4c48913e6206258a3c21f11c26102ca2942a0da33d3472f0b8a5d` |

The latest render log records four pages built and successful GETs for `/`, `/report`, `/temporal`, and `/text-preprocessing`. The generated `_build/html/index.json` metadata SHA-256 is exactly the current `book/index.md` SHA-256 above. Its serialized page payload includes the reviewed license clauses. The build is render-only; this is not evidence of notebook execution.

## License wording

The Stack Overflow paragraph in README lines 46–53 and Book intro lines 57–64 separates three claims: Kaggle v13 metadata says `Data files © Original Authors`; the upstream dataset repository describes the packaged dataset as MIT; and the question content’s applicable CC BY-SA version depends on contribution/revision dates. The wording says the 2016–2020 dataset may contain both CC BY-SA 3.0 and 4.0 material, and does not treat the repository license as replacing post-level licensing. This is consistent with the primary sources checked:

- Kaggle’s public dataset metadata endpoint returned title “60k Stack Overflow Questions with Quality Rating”, current version 13, and `licenseName: Data files © Original Authors`: [Kaggle metadata](https://www.kaggle.com/api/v1/datasets/view/imoore/60k-stack-overflow-questions-with-quality-rate). Kaggle documents `license_name` as a dataset metadata field: [Kaggle API metadata docs](https://www.kaggle.com/docs/mcp).
- The upstream repository describes 60,000 Stack Overflow questions from 2016–2020 and says its packaged dataset is published under MIT: [upstream dataset repository](https://github.com/Moradnejad/StackOverflow-Questions-Quality-Dataset).
- Stack Overflow’s licensing page assigns CC BY-SA 3.0 to contributions from 2011-04-08 through before 2018-05-02, and CC BY-SA 4.0 to later contributions; it says the license for each revision is available in the post timeline: [Stack Overflow licensing](https://stackoverflow.com/help/licensing).
- The Ukraine dataset metadata endpoint returned `CC BY-NC-SA 4.0`, matching the README’s stated Kaggle dataset license: [Kaggle Ukraine metadata](https://www.kaggle.com/api/v1/datasets/view/piterfm/2022-ukraine-russian-war).

The current README also distinguishes source artifacts: Text data is pinned to Kaggle version 13, Ukraine data is reconstructed from a pinned GitHub commit, and checksums are verified. The current book metadata includes the new intro wording. Current desktop and 500px screenshots were not available: the saved `book-home-desktop.png` predates the latest `book/index.md` and build by over an hour. Therefore I cannot verify current visual clipping, line wrapping, or readability at either width. External-link navigation in the built site was not tested; the external facts above were checked at their primary-source pages/endpoints.

## C.1.2 documentation rows

**Line 62 — “Mô tả đầu vào và đầu ra của các hàm xử lý chính”: keep open.** The new docstrings materially improve contracts in `parse_body`, `structure_features`, `tokenization_statistics`, `stratified_sample`, `encode_minilm`, `untruncated_lengths`, and the snapshot restore helpers. A concrete remaining gap is `preprocessing.py:287`, where `pair_indices(labels, n_pairs, seed)` only says it samples pairs equally by class or ordered class pair; it does not describe the input contract or returned mapping/array shapes. This helper feeds an analysis result, so the current docstrings do not yet cover the main processing surface consistently.

**Line 63 — “Giải thích các tham số ảnh hưởng đến kết quả”: keep open.** New comments explain that MiniLM batch size 64, the 6,000-row slices above the 12,000-row threshold, and tokenizer batches of 256 bound resource use; `restore_data.py` explains the 1 MiB hash chunk and 60-second source timeout. Those comments describe intent, but not why those particular numeric choices were selected. Output-affecting `pair_indices` parameters `n_pairs` and `seed` also lack rationale. The docstrings and comments do not yet give a complete, evidence-linked explanation of the material parameter choices.

## C.2.1 lockfile installation row

**Line 212 — “Kiểm tra cài đặt môi trường từ lockfile”: evidence-backed; safe for Main to tick.** The fresh runtime log shows a new CPython 3.12.14 environment, 114 packages installed, the CPU Torch build, and successful imports; the command recorded by Main was `uv sync --locked --no-default-groups`, followed by imports of the declared runtime stack and both Text modules. The separate clean Book-only record reports the locked Book group install and successful four-route strict render. Together these cover the runtime and Book dependency groups from the lockfile. This supports installation and importability; it does not claim a single combined clean environment, notebook execution, data restoration, model download, or GPU support. The log itself records stdout rather than echoing the runtime command, so the exact command string comes from Main’s run record.

## Current checklist markers and manifest

At the reviewed `docs/Quality&Book.md` hash, the 32 previously identified labels remain checked: line 61; lines 204–211 and 215; line 397; lines 401–407, 414–419, and 423–430. Lines 62, 63, and 212 remain unchecked. I confirmed the current marker states, but the checklist files are untracked and no historical full snapshot is available here, so I cannot independently prove the historical marker-only delta or that prose/order was unchanged. No checklist edits were made for this review.

The root and `docs/` copies of `g5-source-hashes.sha256` are byte-identical at SHA-256 `79c4389e74206193df324b6478612c244072a51eee785d9121a8a9225fe3e1c5`, with 35 entries. They are stale against this exact candidate: `sha256sum -c agent_runs/qa/g5-source-hashes.sha256` fails five entries (`agent_runs/qa/g5-render-only-build-20261202-final-candidate.log`, `book/index.md`, `scripts/restore_data.py`, `src/individualproject/text/preprocessing.py`, and `src/individualproject/text/semantic.py`). Refresh both manifests after adding this report.

`docs/execution_state.md:13` also still cites the earlier render log hash `bda831…` and says the current license review is pending. The latest build log is `2206e530…` and this addendum records the review result; Main should refresh that status reference if it is meant to describe the latest candidate.
