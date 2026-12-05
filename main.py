#!/usr/bin/env python3
"""Copy entry.png to the output directory.

Standard library only (os, sys, pathlib) — nothing is installed before the
program runs in the grader, so no third-party imports are allowed.
"""
import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = src.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) >= MAX_BYTES:
        print("entry.png is too large: %d bytes (limit %d)" % (len(data), MAX_BYTES),
              file=sys.stderr)
        return 1
    (out_dir / "entry.png").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
