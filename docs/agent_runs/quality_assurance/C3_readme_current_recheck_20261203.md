# README current-state recheck — 2026-12-03

**Result:** The current status text is consistent with the notebook files. C.3
remains open because command execution, full link verification, GitHub review and
the final source candidate still need evidence.

## Candidate and status evidence

| File | SHA-256 / observation |
|---|---|
| `README.md` | `f6896037d1d8c169898f54743ebbc9275ab8922636cdc57717136c4dd98e75e8` |
| Text notebook | `625e7b9d8bdf211166d5762c707ab815f8673c4a665445f1189edc52b658b753`; 43 code cells, 15 with output and 28 pending |
| Temporal notebook | `5a56609a75817021f411aca2fde1f20f7e8d3bcdcfd920ecc5733612c9231191`; 31 code cells, 18 with output and 13 pending |

README now identifies the G4 results as evidence from earlier revisions and
states that the current source has 41 cells awaiting output. It does not claim
that the incomplete current outputs verify the reported results. C.2.5's cold
MiniLM check is described as a separate earlier check. QA reviewed the revised
status text and confirmed that it matches the current notebook counts.

## README commands and links

- All five fenced `bash` blocks pass `bash -n`. This checks shell syntax only; it
  does not prove every command succeeds when run.
- The README has 21 inline Markdown links and four angle autolinks. No relative
  target is missing among the inline links. Direct probes covered all 15 unique
  external URLs; they returned `200` for 11, `403` for the Stack
  Overflow licensing page and `404` for three Kaggle dataset URLs. These results
  do not establish that the latter links are broken; those destinations remain
  unverified from this environment. The local preview URL is expected to require
  a running preview server.
- No README notebook command, data download, preview server, notebook or Book
  build was run in this review.

C.3 now has 80/87 checked markers. The seven open items remain: verify all
documented commands; verify all links; inspect the README on GitHub; push completed
milestones; inspect the repository on GitHub; confirm required changes are on the
remote; and prepare the final source candidate. These checks remain open until
their stated evidence is available.
