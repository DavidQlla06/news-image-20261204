#!/usr/bin/env python3
"""Copy-only entrypoint for news-image-20261204.

Writes the finished entry.png (already in this repository) to
/output/entry.png. It never regenerates the image and never touches
the network, so both grader runs write exactly the same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
# The grader sets /output; locally MAKEFUN_OUTPUT_DIR stands in for it,
# mirroring the kit's starter main.ts behaviour.
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(OUT_DIR, "entry.png"),
    )


if __name__ == "__main__":
    main()
