#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

Copies the shipped entry.png to the output directory and validates it
against the competition gate (whole PNG, at most 1 MiB, at most
1024x1024). Standard library only; no network access.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def png_dimensions(data):
    """Return (width, height) from the IHDR chunk, or None if malformed.

    PNG layout: 8-byte magic, then the IHDR chunk (4-byte length,
    4-byte type b"IHDR", then width and height as big-endian uint32).
    """
    if len(data) < 24 or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        return fail(f"shipped image not found: {source}")

    data = source.read_bytes()
    if len(data) == 0:
        return fail("entry.png is empty")
    if len(data) > MAX_BYTES:
        return fail(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_MAGIC):
        return fail("entry.png does not start with the PNG magic bytes")
    dimensions = png_dimensions(data)
    if dimensions is None:
        return fail("entry.png has no readable IHDR chunk")
    width, height = dimensions
    if width == 0 or height == 0:
        return fail(f"entry.png has degenerate dimensions {width}x{height}")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        return fail(
            f"entry.png is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} gate"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    written = destination.read_bytes()
    if written != data:
        return fail("written output differs from the shipped entry.png")
    digest = hashlib.sha256(written).hexdigest()
    print(
        f"wrote {destination} ({width}x{height}, {len(written)} bytes, "
        f"sha256 {digest})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
