"""Restore and verify the exact raw dataset snapshots used by this project."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
# Use a fixed 1 MiB read buffer so hashing large CSVs never loads a whole file
# into memory; changing the buffer does not alter the digest.
SHA256_CHUNK_BYTES = 1024 * 1024
# Fail after at most one minute if the pinned public source endpoint stalls;
# this is an operational wait limit, not a data-processing parameter.
SOURCE_TIMEOUT_SECONDS = 60
UKRAINE_COMMIT = "cc985b81dd7abf2e2a38b3740e5495019ffa6270"
UKRAINE_DATA = {
    "russia_losses_equipment.csv": (
        "russia_losses_equipment.json",
        "fdef321678dc5240c077a7547d1d71467cdf142dda617df7eb5ea4ce70ce263c",
        "descending",
    ),
    "russia_losses_equipment_correction.csv": (
        "russia_losses_equipment_correction.json",
        "9c97a5e7c5b638cddcf272cf2d573ff3573dc9643b0da9f97e4c46d2e2fb9368",
        "source",
    ),
    "russia_losses_personnel.csv": (
        "russia_losses_personnel.json",
        "a49a5b54807a6521511bba4c48b907a9e1c0fa6ca40ad8587e6ec8ec8a4c37ec",
        "descending",
    ),
}
TEXT_DATA = {
    "train.csv": "0a9cd30676d7fb4f8bbe6178b3a0bd5008a94498857ad15f981fff60c5fb9a34",
    "valid.csv": "c4c8e4b83eb4ed778c768173739792560a73136a78d7d18267f5393a221e3745",
}
UKRAINE_SCHEMAS = {
    "russia_losses_equipment.csv": (
        "date",
        "day",
        "aircraft",
        "helicopter",
        "tank",
        "APC",
        "field artillery",
        "MRL",
        "military auto",
        "fuel tank",
        "drone",
        "naval ship",
        "anti-aircraft warfare",
        "special equipment",
        "mobile SRBM system",
        "greatest losses direction",
        "vehicles and fuel tanks",
        "cruise missiles",
        "submarines",
        "ground robotic systems",
    ),
    "russia_losses_equipment_correction.csv": (
        "date",
        "day",
        "aircraft",
        "helicopter",
        "tank",
        "APC",
        "field artillery",
        "MRL",
        "drone",
        "naval ship",
        "submarines",
        "anti-aircraft warfare",
        "special equipment",
        "vehicles and fuel tanks",
        "cruise missiles",
        "personnel",
    ),
    "russia_losses_personnel.csv": (
        "date",
        "day",
        "personnel",
        "personnel*",
        "POW",
    ),
}
TEXT_COLUMNS = ("Id", "Title", "Body", "Tags", "CreationDate", "Y")


def sha256(path: Path) -> str:
    """Return a file's hexadecimal SHA-256 digest, reading at most 1 MiB at a time."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(SHA256_CHUNK_BYTES), b""):
            digest.update(block)
    return digest.hexdigest()


def validate_schema(path: Path, expected_columns: tuple[str, ...]) -> None:
    """Require a CSV header to match the pinned ordered schema exactly."""
    actual_columns = tuple(pd.read_csv(path, nrows=0).columns)
    if actual_columns != expected_columns:
        raise RuntimeError(
            f"Schema không khớp snapshot tại {path}. "
            f"Cần {expected_columns}, nhận được {actual_columns}."
        )


def require_existing_snapshot(
    directory: Path,
    expected: dict[str, str],
    schemas: dict[str, tuple[str, ...]],
) -> list[str]:
    """Verify existing file hashes/schemas and return expected missing files."""
    missing = []
    for name, digest in expected.items():
        path = directory / name
        if not path.exists():
            missing.append(name)
        elif sha256(path) != digest:
            raise RuntimeError(
                f"{path} đã tồn tại nhưng SHA-256 không khớp snapshot. "
                "Không ghi đè dữ liệu. Hãy chuyển file sai snapshot ra ngoài rồi chạy lại."
            )
        else:
            validate_schema(path, schemas[name])
    return missing


def write_ukraine_snapshot(staging: Path) -> None:
    """Rebuild the three Ukraine CSVs from the pinned upstream JSON snapshot."""
    for csv_name, (json_name, expected_hash, order) in UKRAINE_DATA.items():
        url = (
            "https://raw.githubusercontent.com/PetroIvaniuk/"
            f"2022-Ukraine-Russia-War-Dataset/{UKRAINE_COMMIT}/data/{json_name}"
        )
        request = urllib.request.Request(
            url, headers={"User-Agent": "data-preprocessing-project"}
        )
        with urllib.request.urlopen(
            request, timeout=SOURCE_TIMEOUT_SECONDS
        ) as response:
            records = json.load(response)
        frame = pd.DataFrame(records)
        if order == "descending":
            frame = frame.sort_values(
                "date", ascending=False, kind="stable"
            ).reset_index(drop=True)
        csv_path = staging / csv_name
        frame.to_csv(csv_path, index=False)
        validate_schema(csv_path, UKRAINE_SCHEMAS[csv_name])
        actual_hash = sha256(csv_path)
        if actual_hash != expected_hash:
            raise RuntimeError(
                f"Tái tạo {csv_name} không khớp snapshot. "
                f"Cần {expected_hash}, nhận được {actual_hash}."
            )
        print(f"Verified {csv_name}: {actual_hash}")


def restore_ukraine(directory: Path) -> None:
    """Keep matching Ukraine CSVs or restore only missing files from the pinned commit."""
    missing = require_existing_snapshot(
        directory,
        {name: values[1] for name, values in UKRAINE_DATA.items()},
        UKRAINE_SCHEMAS,
    )
    if not missing:
        print("Ukraine raw files already match the recorded snapshot.")
        return

    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ukraine-snapshot-") as temp_directory:
        staging = Path(temp_directory)
        write_ukraine_snapshot(staging)
        for name in missing:
            shutil.copyfile(staging / name, directory / name)
    print(f"Restored {len(missing)} Ukraine file(s) from commit {UKRAINE_COMMIT}.")


def restore_text(directory: Path) -> None:
    """Keep matching Stack Overflow CSVs or download missing files from Kaggle v13."""
    missing = require_existing_snapshot(
        directory, TEXT_DATA, {name: TEXT_COLUMNS for name in TEXT_DATA}
    )
    if not missing:
        print("Text raw files already match the recorded snapshot.")
        return

    with tempfile.TemporaryDirectory(prefix="text-snapshot-") as temp_directory:
        staging = Path(temp_directory)
        subprocess.run(
            [
                "kaggle",
                "datasets",
                "download",
                "imoore/60k-stack-overflow-questions-with-quality-rate/13",
                "-p",
                str(staging),
                "--unzip",
            ],
            check=True,
        )
        for name, expected_hash in TEXT_DATA.items():
            path = staging / name
            if not path.is_file() or sha256(path) != expected_hash:
                raise RuntimeError(f"Dữ liệu Text tải về không khớp snapshot: {name}.")
            validate_schema(path, TEXT_COLUMNS)
            print(f"Verified {name}: {expected_hash}")
        directory.mkdir(parents=True, exist_ok=True)
        for name in missing:
            shutil.copyfile(staging / name, directory / name)
    print("Restored the Stack Overflow CSV files from Kaggle version 13.")


def main() -> None:
    """Parse the requested dataset part and restore its recorded snapshot."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", choices=("all", "ukraine", "text"), default="all")
    parser.add_argument(
        "--data-root",
        type=Path,
        default=PROJECT_ROOT / "data/raw",
        help="Directory receiving the raw dataset folders.",
    )
    arguments = parser.parse_args()

    if arguments.part in ("all", "ukraine"):
        restore_ukraine(arguments.data_root / "ukraine_war")
    if arguments.part in ("all", "text"):
        restore_text(arguments.data_root / "stack_overflow_60k")


if __name__ == "__main__":
    main()
