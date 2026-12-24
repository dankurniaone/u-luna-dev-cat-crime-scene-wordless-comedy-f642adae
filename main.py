#!/usr/bin/env python3
"""Deliver the finished wordless-comedy picture.

The artwork is a wide 1920x1080 scene: tipped fishbowl, numbered
evidence markers, a paw-print trail, and the cat caught with the
fish's tail in its mouth. It is committed next to this script as
``entry.png``.
Running the script simply places a copy wherever the caller expects to
collect it, so the picture can be picked up without any image library
or other third-party package being installed.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1920, 1080)


def check_picture(path):
    """Return an error string unless *path* is the expected PNG.

    Only the signature and the IHDR width/height are read, which is
    enough to catch a truncated or wrong file before it is delivered.
    """
    try:
        with path.open("rb") as handle:
            header = handle.read(24)
    except OSError as exc:
        return f"cannot read {path}: {exc}"
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return f"{path} is not a PNG file"
    if header[12:16] != b"IHDR":
        return f"{path} has no IHDR chunk where one belongs"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        return (f"{path} is {width}x{height}, "
                f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}")
    return None


def candidate_folders():
    """Yield output folders in order of preference, without repeats."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    options = []
    if env_dir:
        options.append(Path(env_dir))
    options.append(Path("/output"))
    options.append(Path("./output"))
    for folder in options:
        key = str(folder)
        if key not in seen:
            seen.add(key)
            yield folder


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"entry.png not found beside main.py: {source}", file=sys.stderr)
        return 1
    problem = check_picture(source)
    if problem:
        print(problem, file=sys.stderr)
        return 1

    delivered = []
    for folder in candidate_folders():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.png"
            if target.resolve() != source.resolve():
                shutil.copyfile(source, target)
            delivered.append(str(target))
        except OSError as exc:
            # A read-only or missing mount should not stop the other
            # locations from receiving the picture.
            print(f"could not write to {folder}: {exc}", file=sys.stderr)

    if not delivered:
        print("no output folder was writable", file=sys.stderr)
        return 1
    for path in delivered:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
