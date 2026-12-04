#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

The image is drawn once, in this repository, by draw.py (Pillow, run by
the author while building the entry). At grade time the sandbox has no
network and only the standard library, so this program simply copies the
finished image to the output directory. Copying fixed bytes means the two
graded runs always write identical output.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    sys.exit(main())
