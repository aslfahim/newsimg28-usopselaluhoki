#!/usr/bin/env python3
"""Entrypoint for 'The Day in Panels' (news-image-20261128).

Stdlib only: the grader runs this in a bare python3.13 image with no
third-party packages, so it must not import PIL or anything else outside
the standard library. The image was pre-rendered by gen_image.py in this
session; this program only copies it into the output directory after
verifying it is a real 1024x1024 PNG under the 1 MiB limit.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Read width/height straight out of the PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(HERE, "output")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit("entry.png too large: %d bytes" % size)
    width, height = png_dimensions(SRC)
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png must be 1024x1024, got %dx%d" % (width, height))
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    if os.path.getsize(dest) != size:
        raise SystemExit("copied entry.png size mismatch")
    print("wrote %s (%d bytes, %dx%d)" % (dest, size, width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
