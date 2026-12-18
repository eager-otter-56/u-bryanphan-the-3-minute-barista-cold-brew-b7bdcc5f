#!/usr/bin/env python3
"""Write the cold brew concentrate recipe entry to entry.txt.

Output location, in priority order:
  1. --output <path> (a file path, or a directory to place entry.txt in)
  2. $MAKEFUN_OUTPUT_DIR/entry.txt
  3. /output/entry.txt
"""

import argparse
import os
import sys

ENTRY = (
    "Use 120g coffee, 360g water, medium coarse grind. "
    "Steep 12h at 20°C. Filter. Dilute 1:4 cold. "
    "Add pinch of sea salt to cut bitterness. Chill, serve."
)


def resolve_output(output_arg):
    if output_arg:
        if os.path.isdir(output_arg) or output_arg.endswith(os.sep):
            return os.path.join(output_arg, "entry.txt")
        return output_arg
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None, help="output file or directory")
    parser.add_argument("--input", default=None, help="accepted for compatibility; unused")
    args = parser.parse_args(argv)

    # Gate guard: the scorer accepts 1-180 UTF-8 characters, not only space.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(ENTRY)}")

    path = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
