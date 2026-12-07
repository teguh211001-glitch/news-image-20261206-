#!/usr/bin/env python3
"""make.fun news-image-20261206 entry v3: copy the finished front page to the
output directory. Deterministic: same bytes every run, no network.
Upload this file to the repo as `main.py` (repo root), next to entry-v3.png.
Run: python3 main_v3.py  -> writes $MAKEFUN_OUTPUT_DIR/entry.png
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry-v3.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    sys.exit(main())
