#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled wordless-comedy picture (entry.png, 1024x1024 PNG)
to /output/entry.png. The image was generated with an image model from
a written prompt, then quantized to fit the 1 MiB cap; this program
only delivers it, byte for byte, on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The picture ships beside this script so the repo is self-contained.
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB cap for the delivered picture.


def validate_source(path: str) -> str | None:
    """Return an error message if the bundled picture is unusable."""
    size = os.path.getsize(path)
    if size == 0:
        return f"bundled image is empty: {path}"
    if size > MAX_BYTES:
        return f"bundled image is {size} bytes, over the 1 MiB cap: {path}"
    with open(path, "rb") as fh:
        signature = fh.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        return f"bundled image is not a PNG (bad signature): {path}"
    return None


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1
    error = validate_source(SOURCE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Copy via a sibling temp file, then atomically replace the output,
    # so a failed run never leaves a truncated entry.png behind.
    tmp_file = OUTPUT_FILE + ".tmp"
    try:
        shutil.copyfile(SOURCE, tmp_file)
        os.replace(tmp_file, OUTPUT_FILE)
    except OSError:
        try:
            os.unlink(tmp_file)
        except OSError:
            pass
        raise
    try:
        os.chmod(OUTPUT_FILE, 0o644)
    except OSError:
        pass
    size = os.path.getsize(OUTPUT_FILE)
    print(f"wrote {OUTPUT_FILE} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
