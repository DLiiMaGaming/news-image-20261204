#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261204 bounty.

Decodes the entry image (stored beside this file as base64 text in
entry.png.b64) and writes it to /output/entry.png (or to
MAKEFUN_OUTPUT_DIR when set, for local runs). Standard library only, no
network: the same input bytes produce the same output bytes on every
run, so the grader's two runs write identical files.
"""
import base64
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png.b64")) as handle:
        blob = base64.b64decode("".join(handle.read().split()))
    if blob[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        raise SystemExit("decoded entry image is not a PNG file")
    if len(blob) > 1048576:
        raise SystemExit(f"entry image is {len(blob)} bytes, over the 1 MiB cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as handle:
        handle.write(blob)
    print(f"wrote {dst} ({len(blob)} bytes)", file=sys.stderr)


if __name__ == "__main__":
    main()
