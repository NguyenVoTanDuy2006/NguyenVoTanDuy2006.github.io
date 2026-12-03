# License intro visual and C.1.2 follow-up — 2026-12-02

**Verdict: PASS for the current license intro at desktop and 500px.** This review is read-only for product/checklist files. No notebook cells or build were run.

## Candidate and manifest

| Artifact | SHA-256 |
|---|---|
| `README.md` | `f753459984a825529a97c0504b68c86a265df031fe9c36943ed5b4fe3a601474` |
| `book/index.md` | `dbf3e39f9bb649ef9e2a33840e7f8203e2700930d23de0acf3b814aace1f1002` |
| `docs/Quality&Book.md` | `6f7802a4896b93d9f4bc557020276d3c41403f70551649f7998afb15b31f3c08` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| `book/report.md` | `ffc155da9bd064e2ae34c25d663d5c1fa3e1bd5ca71151c1d1908b7804bf388b` |
| Render-only build log | `agent_runs/qa/g5-render-only-build-20261202-final-candidate.log`, `2206e5307c9e980c7de384955c7aa1acbb952e5706ddf7bc7474c49962a10bc5` |
| `src/individualproject/text/preprocessing.py` | `63ccb7b8e81798a5217e92c9c7e8eb6cc26fa94a3ecca7bafa4c1209f019d2b8` |
| `src/individualproject/text/semantic.py` | `aa59b6dc722f8d141f50b5cb8670916294799659fdf11dbe56de3a89439fca48` |
| `scripts/restore_data.py` | `9ae86ef68275149a1c683a2d4b6cd2e1880b81e394867d5018781aec9f8d568c` |
| Root/docs manifest copies | matching SHA-256 `b9239a42e75e4acf083d6da5bbcb6739a1291af6e41efb77d74bd39d17b1061d` (37 entries) |

`sha256sum -c agent_runs/qa/g5-source-hashes.sha256` passed all 37 entries. The root and `docs/` manifest copies have identical hashes. The build log records four built pages and HTTP 200 responses for `/`, `/report`, `/temporal`, and `/text-preprocessing`. The Book page metadata SHA in `_build/html/index.json` matches the current `book/index.md` SHA above.

## Visual inspection

Firefox 159.0.1 headless loaded the current rendered site from a local static server serving `_build/html`. The screenshots were created with viewport sizes 1440×2800 and 500×4200:

| Screenshot | SHA-256 |
|---|---|
| `agent_runs/qa/g5-license-update-visual-20261202/book-home-desktop-full.png` | `7f2d20d0d46d83bfb60a59d30648a958266b790379039504bbfc5ababf220152` |
| `agent_runs/qa/g5-license-update-visual-20261202/book-home-narrow-full.png` | `4d58f0b7885733b01e6ba1c6899f877a76604f5e078170a869c5354d1944ae62` |

At both widths, the license paragraphs wrap within the article; headings, links, and paragraphs do not overlap or clip. The narrow view collapses navigation into a menu. The long checksum command in the final preformatted block extends beyond the visible line at 500px; the built theme sets `pre` to `overflow-x:auto`, so the line is horizontally scrollable within the code block and does not expand the page width. No layout defect was observed at these two viewport widths. This check does not cover widths below 500px or live external-link navigation.

Screenshot commands used the current local static build, without editing it:

```bash
firefox --headless --no-remote --profile <fresh-profile> --window-size 1440,2800 \
  --screenshot <desktop.png> http://127.0.0.1:8765/
firefox --headless --no-remote --profile <fresh-profile> --window-size 500,4200 \
  --screenshot <narrow.png> http://127.0.0.1:8765/
```

## C.1.2 documentation rows

**Line 62 — “Mô tả đầu vào và đầu ra của các hàm xử lý chính”: now evidence-backed; safe for Main to tick.** `preprocessing.py:287–309` documents `pair_indices` inputs, class/row constraints, seeded behavior, and a returned dictionary whose two integer arrays each have shape `(n_pairs, 2)`. The other primary preprocessing, embedding, and restore helpers have corresponding input/output contracts.

**Line 63 — “Giải thích các tham số ảnh hưởng đến kết quả”: now evidence-backed; safe for Main to tick.** The `pair_indices` docstring explains that the notebook’s 500-pair-per-category setting caps a descriptive workload and is not a tuned model parameter; the seed makes row pairs repeatable across representations. Notebook cell 52 explains the 600-row, 200-per-class shared probe and the fixed pair comparison. `semantic.py:15–18,32–44,121–124` states why batch and shard sizes bound per-call activations, cache artifacts, and temporary token IDs without selecting a model, changing document order, or truncating the token count. `restore_data.py:18–23` explains the bounded hash buffer and timeout as operational controls that do not change the digest/data-processing result. I found no remaining material parameter-documentation gap in these reviewed modules.

The current checklist shows lines 62 and 63 still unchecked, and line 212 checked. The previously reviewed 32 checked labels remain checked. QA did not edit the checklist; Main owns marker updates.
