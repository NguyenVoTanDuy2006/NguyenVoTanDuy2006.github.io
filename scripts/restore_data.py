"""Restore and verify the exact raw dataset snapshots used by this project."""

from __future__ import annotations

import argparse
from pathlib import Path

from individualproject.data_restore import restore_text, restore_ukraine


PROJECT_ROOT = Path(__file__).resolve().parents[1]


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
