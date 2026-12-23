"""Copy the finished cat crime scene picture to the output folder.

The picture itself is a composite of freely licensed photographs.
This script only places entry.png where the grader expects it.
"""

import os
import shutil
import sys


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_ENTRY_BYTES = 1024 * 1024


def candidate_dirs():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(env_dir)
    seen.append("/output")
    seen.append(os.path.join(os.getcwd(), "output"))
    unique = []
    for folder in seen:
        resolved = os.path.abspath(folder)
        if resolved not in unique:
            unique.append(resolved)
    return unique


def validate_source(source):
    size = os.path.getsize(source)
    if size == 0 or size > MAX_ENTRY_BYTES:
        return "entry.png size %d is outside the 1 byte to 1 MiB limit" % size
    with open(source, "rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        return "entry.png does not start with a PNG signature"
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    problem = validate_source(source)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    written = []
    for folder in candidate_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.png")
            if os.path.abspath(target) != os.path.abspath(source):
                shutil.copyfile(source, target)
            if os.path.getsize(target) == os.path.getsize(source):
                written.append(target)
        except OSError:
            continue
    if written:
        print("entry.png written to " + ", ".join(written))
        return 0
    print("no output folder was writable", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
