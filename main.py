#!/usr/bin/env python3
"""news-image-20261128 entrypoint: deliver the poster as /output/entry.png.

The poster (entry.png, 1024x1024) was rendered programmatically while this
entry was built and ships inside this repository. All this program does is
place that file where the harness looks for it.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def place_poster() -> Path:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    source = ROOT / "entry.png"
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    return target


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    placed = place_poster()
    source = ROOT / "entry.png"
    expected = source.stat().st_size
    actual = placed.stat().st_size
    if actual != expected:
        raise SystemExit(f"copy incomplete: got {actual} bytes, want {expected}")
    if sha256_of(placed) != sha256_of(source):
        raise SystemExit("copy corrupted: sha256 mismatch")
    print(f"wrote {placed} ({actual} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
