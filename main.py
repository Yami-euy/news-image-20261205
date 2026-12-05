#!/usr/bin/env python3
"""THE SATURDAY GLOBE — entrypoint for news-image-20261205.

Copies the pre-rendered front page (entry.png, drawn locally with PIL by
render.py) into the grader's output directory. Standard library only, no
network, fully deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "out")
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print("wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
