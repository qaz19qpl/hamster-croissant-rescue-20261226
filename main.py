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


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_FILE)
    try:
        os.chmod(OUTPUT_FILE, 0o644)
    except OSError:
        pass
    size = os.path.getsize(OUTPUT_FILE)
    print(f"wrote {OUTPUT_FILE} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
