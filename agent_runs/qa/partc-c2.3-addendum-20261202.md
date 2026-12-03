# Part C.2.3 acquisition evidence addendum — 2026-12-02

**Scope:** Read-only follow-up for C.2.3, checklist lines 246–258, plus confirmation of the current manifest. No checklist, notebook, or product files were changed and no notebook cells were run.

## Candidate and manifest

| Artifact | SHA-256 |
|---|---|
| Root and docs manifests (byte-identical, 43 entries) | `e3ce207662194ed0e49f102f80cb351445cb91b3e392bd4d9e9d2f6d4d50121c` |
| `docs/Quality&Book.md` | `9cb5202828561da11b245fc6117e1e53d83efd8ef1ae158c4128aababf0419b3` |
| `scripts/restore_data.py` | `9ae86ef68275149a1c683a2d4b6cd2e1880b81e394867d5018781aec9f8d568c` |
| `docs/execution_state.md` | `59131c6274c734ec7e6b1e6d697027e4732797b52979a13d6bcfb816c104cc9d` |
| Text notebook | `7381fbd1f0c10e24dad0a2f8e8d918e5798b54ce1aa2d10e07f3f3b42724fd15` |
| Temporal notebook | `cc618cbe97a7dd6601dc5b983c2ab0730a93f986201cbaa1349de9a5bcb7480e` |
| Dataset snapshot docs | `8f8b65f4568fd6cb1a4ef132c11fe4d6ad0c011d842dfdd7d6abd9c1c2d01fc9` |

I verified the root and docs manifest copies compare byte-for-byte and `sha256sum -c agent_runs/qa/g5-source-hashes.sha256` passes all 43 entries.

## C.2.3 row findings

| Line | Verdict | Evidence and boundary |
|---:|---|---|
| 246 | SAFE TO TICK | `require_existing_snapshot` detects missing files; `docs/execution_state.md:12` records both restore paths run from empty external roots. |
| 247 | SAFE TO TICK | Ukraine restore from the pinned GitHub commit completed from an empty root; all three generated CSV hashes matched (`execution_state.md:12`). |
| 248 | SAFE TO TICK | Kaggle Text v13 download and extraction completed from an empty root; both CSV sizes and pinned hashes matched (`execution_state.md:12`). |
| 249 | SAFE TO TICK | Restore functions create destination directories when files are missing; empty-root runs exercised the path. |
| 250 | SAFE TO TICK | Text downloader uses Kaggle `--unzip`; Ukraine source is JSON and is converted directly to CSV. |
| 251 | SAFE TO TICK | Both restore paths verify SHA-256 before copying. Existing mismatched files raise an error instead of being replaced. |
| 252 | KEEP OPEN | The Text loader asserts required columns and allowed labels. The Ukraine restore verifies exact bytes, and the dataset docs record schema, but neither the restore helper nor the Temporal loader explicitly asserts each Ukraine CSV's expected column schema. Add explicit schema validation for the restored files before marking this row. |
| 253 | SAFE TO TICK | The pinned files and notebook loaders match the documented study inputs; Temporal analysis applies its stated 2022-05-01–2026-10-17 window and Text uses the fixed train/validation files. |
| 254 | SAFE TO TICK | Ukraine is pinned to commit `cc985b81…`; Text is pinned to Kaggle v13; expected hashes reject changed bytes rather than silently accepting upstream updates. |
| 255 | SAFE TO TICK | Restore uses temporary staging and copies only missing files. Existing hash mismatches fail with an instruction not to overwrite the snapshot. |
| 256 | KEEP OPEN | Download/restore logic is in `scripts/restore_data.py`, but the notebook cells launch it as a subprocess (`temporal-load`, `text-load`) instead of importing the module. The row specifically asks for code in a notebook or imported module; clarify/adjust that boundary before ticking. |
| 257 | SAFE TO TICK | Both the Ukraine and Text paths completed from previously nonexistent external data roots (`execution_state.md:12`). |
| 258 | SAFE TO TICK WITH RECORD LIMIT | `execution_state.md:41` records `--part all` verifying the five existing CSV checksums. I found no separate captured stdout log for that already-present-data run, so this relies on the execution-state record. Note that line 41's adjacent statement that empty-root Text restoration is untested contradicts the later exact run at line 12 and should be treated as stale status prose. |

## Current C.1/C.2 handoff

For C.1.1–C.1.3, C.2.1, and C.2.2, see the row-by-row evidence and limitations in [`partc-c1-c2-evidence-review-20261202.md`](partc-c1-c2-evidence-review-20261202.md). It supports the documented safe-to-tick rows while retaining broad style/edge-case checks and the Text validation-OOV holdout row as open or unverified. C.2.1 platform/resource rows 213–214 are evidence-backed with the README's stated Linux/CPU-only scope and explicit unmeasured RAM/cross-platform limits. C.2.2 source/schema rows have snapshot, schema, checksum, and licensing evidence; preserve the disclosed source-license distinctions.

One additional current-state inconsistency is `docs/execution_state.md:15`, which still says C.2.3 markers await this review. The official checklist itself remains unchanged in this review; MAIN owns any marker updates.
