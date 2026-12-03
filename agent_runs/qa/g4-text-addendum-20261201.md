# G4 Text addendum: truncation/chunking decision

**Review:** Independent, read-only wording and evidence review for checklist line 937.  
**Recommendation:** The criterion is satisfied; row 937 may be ticked based on the current evidence. No checklist or notebook source/output was changed during this review.

## Reviewed revision and execution evidence

- Notebook: `book/text/text_preprocessing.ipynb`, SHA-256 `5cf35bec7173d3f92b6d9e9069678ed204c0e699518fe0dcfb6c1959f8eb3f66`.
- Report: `book/report.md`, SHA-256 `787134ca6e5a097ca4292d8ae2cfae1485c249e5abaee9818c69db00dd132a04`.
- Ordered code-cell `(id, source)` SHA-256 remains `30c575aaa931b557988b21222872991a5190d4afecfbb1db3d2f824005e29cbc`; the revision under review changed Markdown only. The prior clean MCP execution log records this code hash and 24/24 persisted outputs (`agent_runs/qa/mcp-clean-rerun-text-20261201.log`). I independently confirmed the current notebook has 24/24 code cells with execution counts and outputs, and zero error outputs.
- The checklist remains unchanged at SHA-256 `21aabd21ba2532302224edb1527d62bb083638830c3d34d3a4ac93f10ef07927`.

## Criterion and evidence

Checklist line 937 reads: “Lựa chọn truncation hoặc chunking dựa trên kết quả và tài nguyên.” (“Choose truncation or chunking based on results and resources.”)

The current Text notebook Markdown cell `91f6bdfe` explicitly retains head truncation for the current MiniLM comparison. It grounds that operational decision in measured train lengths and estimated resource burden: 29.34% of questions exceed the 256-WordPiece limit, with a mean 115.15 tokens lost; non-overlapping chunking is estimated at 73,219 windows for 45,000 questions, or 28,219 additional windows (+62.7%). It also says this is a resource-based operational choice, not evidence that truncation is more accurate, and discloses that chunking, pooling, and runtime were not experimentally evaluated.

Direct numeric support is in code cell `5ea8b2be` (execution count 22), outputs 0–2. The source calculates estimated non-overlapping chunks with two special tokens per chunk and a 254-token payload at the 256-token limit. Its saved output reports 45,000 train questions, 73,219 estimated windows, 28,219 additional windows, 29.34% over-limit questions, and 115.15 mean tokens lost. The report’s Sentence Transformer row repeats the estimate and limitation without claiming accuracy superiority.

## Judgment

The wording meets the checklist criterion: it selects truncation based on observed text lengths and an explicit resource estimate, while separating this decision from accuracy claims and identifying the untested chunked-accuracy comparison as future work. The criterion does not require an empirical chunking F1/runtime comparison, and no such comparison is claimed. This item is therefore evidenced without new notebook code or a rerun.
