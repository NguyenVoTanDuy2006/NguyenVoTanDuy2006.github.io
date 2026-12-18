"""Verify the recorded NLTK archives and any extracted copies without modifying them."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys
import zipfile


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path(__file__).with_name("nltk_resources.sha256")


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(data_dir: Path) -> None:
    for line in MANIFEST.read_text().splitlines():
        expected, relative = line.split()
        archive = data_dir / relative
        if not archive.is_file():
            raise ValueError(f"Missing archive: {relative}")
        if sha256(archive) != expected:
            raise ValueError(f"SHA-256 mismatch: {relative}")

        # NLTK can use extracted files even while the matching ZIP remains present.
        # If an extracted copy exists, every packaged file must agree with the ZIP.
        extracted_count = 0
        if archive.with_suffix("").exists():
            with zipfile.ZipFile(archive) as package:
                for member in package.infolist():
                    if member.is_dir():
                        continue
                    extracted = archive.parent / member.filename
                    if not extracted.is_file():
                        raise ValueError(f"Missing extracted file: {extracted.relative_to(data_dir)}")
                    with package.open(member) as stream:
                        packaged_hash = hashlib.file_digest(stream, "sha256").hexdigest()
                    if sha256(extracted) != packaged_hash:
                        raise ValueError(f"Extracted file mismatch: {extracted.relative_to(data_dir)}")
                    extracted_count += 1
        print(f"OK {relative}: archive SHA-256; {extracted_count} extracted files checked")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=PROJECT_ROOT / "data/interim/nltk_data",
        help="Single NLTK data directory containing tokenizers/ and corpora/.",
    )
    args = parser.parse_args()
    try:
        verify(args.data_dir)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"NLTK resource verification failed: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
