# Dataset snapshot

The analyses used the CSV files listed below. Verify SHA-256 before rerunning so
an updated Kaggle release cannot silently change the experiment inputs.

## Ukraine equipment losses

Source: [2022 Russia Ukraine War on Kaggle](https://www.kaggle.com/datasets/piterfm/2022-ukraine-russian-war),
with the exact CSV contents reconstructed from the author's
[GitHub commit `cc985b81`](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/commit/cc985b81dd7abf2e2a38b3740e5495019ffa6270)
dated 17 October 2026. The equipment and personnel JSON tables are sorted by
date descending before CSV export. The correction table retains source order.
All three reconstructed CSV files match the analyzed local files byte for byte.
`individualproject.data_restore` pins the commit, performs this conversion and
verifies the ordered column schema and checksums before writing. Both notebooks
import these restore helpers directly; `scripts/restore_data.py` provides the
same functionality as a command-line wrapper. Existing files also have their
headers checked after the pinned hash matches.

| File | Bytes | SHA-256 |
|---|---:|---|
| `russia_losses_equipment.csv` | 150451 | `fdef321678dc5240c077a7547d1d71467cdf142dda617df7eb5ea4ce70ce263c` |
| `russia_losses_equipment_correction.csv` | 1445 | `9c97a5e7c5b638cddcf272cf2d573ff3573dc9643b0da9f97e4c46d2e2fb9368` |
| `russia_losses_personnel.csv` | 50291 | `a49a5b54807a6521511bba4c48b907a9e1c0fa6ca40ad8587e6ec8ec8a4c37ec` |

The date records are filtered to the study window in the Time Series notebook.
The checksum remains the authoritative snapshot identifier because Kaggle and
the upstream GitHub repository can receive later updates.

## Stack Overflow question quality

Source: [60k Stack Overflow Questions with Quality Rating on Kaggle](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate).
The current public metadata identifies version 13, updated 12 October 2020.
Both files in that archived version match the analyzed CSV byte for byte.

| File | Bytes | SHA-256 |
|---|---:|---|
| `train.csv` | 50356825 | `0a9cd30676d7fb4f8bbe6178b3a0bd5008a94498857ad15f981fff60c5fb9a34` |
| `valid.csv` | 16822118 | `c4c8e4b83eb4ed778c768173739792560a73136a78d7d18267f5393a221e3745` |

The restore helper validates the ordered header of both files on download and
when matching local files are reused.

Both files contain `Id`, `Title`, `Body`, `Tags`, `CreationDate`, and `Y`. The
analysis uses `Id` for row identity and overlap checks, `Title` and `Body` as
text inputs, and `Y` as the quality label; `Tags` and `CreationDate` are not
model features. A streaming audit of the checksum-matched files on 2 December
2026 found unique IDs, no empty fields, and balanced labels in each split:
15,000 examples per class in `train.csv` and 5,000 per class in `valid.csv`.
The three values of `Y` are `HQ`, `LQ_EDIT`, and `LQ_CLOSE`; their source meaning
is described in the Book introduction.

The raw files are excluded from Git. Verify their full checksums using the
command below before rerunning. If a download differs, treat it as a separate
snapshot.

```bash
sha256sum data/raw/ukraine_war/*.csv data/raw/stack_overflow_60k/*.csv
```
