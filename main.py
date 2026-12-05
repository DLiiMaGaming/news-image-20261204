#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261204 bounty.

Copies the entry image beside this file to /output/entry.png (or to
MAKEFUN_OUTPUT_DIR when set, for local runs). Standard library only, no
network: the copy is byte-identical on every run, so the grader's two
runs write the same bytes.
"""
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as handle:
        head = handle.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    print(f"wrote {dst} ({size} bytes)", file=sys.stderr)


if __name__ == "__main__":
    main()
