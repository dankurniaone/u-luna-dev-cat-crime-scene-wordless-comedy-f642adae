"""Copy the committed entry image to wherever the grader expects it.

The picture itself is a photo collage built ahead of time (see README for
credits). This script only has to land it as entry.png, so it sticks to
the standard library and tries each output location in turn.
"""

import os
import shutil
from pathlib import Path


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir) / "entry.png")
    candidates.append(Path("/output/entry.png"))
    candidates.append(Path.cwd() / "output" / "entry.png")
    for path in candidates:
        if path not in seen:
            seen.append(path)
    return seen


def check_source(source):
    # The gate wants a whole PNG of at most 1 MiB. Catch a truncated or
    # swapped asset here rather than copying something unjudgeable.
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit(f"committed image is not a PNG: {source}")
    if len(data) > 1_048_576:
        raise SystemExit(f"committed image is over 1 MiB: {len(data)} bytes")
    return len(data)


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing committed image: {source}")
    size = check_source(source)
    written = []
    for target in destinations():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.png to any output location")
    for path in written:
        print(f"wrote {path} ({size} bytes)")


if __name__ == "__main__":
    main()
