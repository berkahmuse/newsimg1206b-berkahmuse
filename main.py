#!/usr/bin/env python3
"""Emit the broadsheet front page for Sunday 6 December 2026.

build_image.py renders entry.png with Pillow at build time; this entrypoint
only checks the gate caps and copies the shipped PNG to the output folder,
so the sandbox run needs no third-party packages.
"""
import os
import shutil
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "entry.png"
LIMIT = 1024 * 1024


def main() -> None:
    blob = PAGE.read_bytes()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png: bad PNG signature")
    if len(blob) > LIMIT:
        raise SystemExit(f"entry.png: {len(blob)} bytes exceeds 1 MiB")
    width, height = struct.unpack(">II", blob[16:24])  # PNG IHDR
    if max(width, height) > 1024:
        raise SystemExit(f"entry.png: {width}x{height} exceeds 1024x1024")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PAGE, target / "entry.png")
    print(f"entry.png -> {target} ({len(blob)} bytes)")


if __name__ == "__main__":
    main()
