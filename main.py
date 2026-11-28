#!/usr/bin/env python3
"""make.fun entry: Sum up 28 November's world news in one image.

The finished picture lives in this folder as entry.png. This
program copies it to the path the grader expects, which defaults
to /output/entry.png. It uses only the standard library, makes no
network call, reads no clock and writes the same bytes on every
run, so two runs always agree.
"""
import hashlib
import os
import sys
from pathlib import Path

IMAGE = Path(__file__).resolve().parent / "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                return digest.hexdigest()
            digest.update(chunk)


def copy_verified(source, dest):
    """Copy source to dest, then check the copy byte for byte.

    Returns the number of bytes written, or None if the copy did
    not come out identical.
    """
    data = source.read_bytes()
    dest.write_bytes(data)
    if sha256_of(dest) != sha256_of(source):
        return None
    return len(data)


def resolve_dest():
    """Work out where the picture should be written."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))


def main():
    dest = resolve_dest()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not IMAGE.is_file():
        print("entry.png is missing from this folder", file=sys.stderr)
        return 1
    size = copy_verified(IMAGE, dest)
    if size is None:
        print("output does not match entry.png", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
