#!/usr/bin/env python3
"""Saturday Globe entrypoint.

Writes the front page for 5 December 2026 to the grader output folder.
The image itself is pre-rendered (see render.py); this program only moves
its bytes, so two runs always produce the same file.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def entry_png():
    return Path(__file__).resolve().parent / "entry.png"


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    source = entry_png()
    destination_dir = output_dir()
    if not os.environ.get("MAKEFUN_OUTPUT_DIR"):
        destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(source, destination)
    if sha256_of(source) != sha256_of(destination):
        print("copy mismatch: %s" % destination, file=sys.stderr)
        return 1
    print("entry.png written to %s (%d bytes)"
          % (destination, destination.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
