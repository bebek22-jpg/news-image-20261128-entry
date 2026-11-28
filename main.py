#!/usr/bin/env python3
"""Entry point for the news-image-20261128 make.fun entry.

Copies the pre-rendered front-page image (entry.png) to the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Standard library only, no network. Deterministic: the output bytes
are always identical to entry.png.
"""

import os
import shutil
from pathlib import Path

# The image is shipped in the repository; the program only places it
# where the grader looks. Nothing is generated or fetched at run time.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
