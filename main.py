#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single original bold prediction (one line, 1-200 chars) to
``<output_dir>/entry.txt``. Python 3.13, standard library only, no
network, no clock, no randomness: the output is fully deterministic.
"""

import argparse
import os
import sys

ENTRY = (
    "By December 2027, an AI agent will hold more crypto than any single "
    "human wallet, spending it on compute without ever asking a human for permission."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the 2027 crypto-and-AI prediction to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    output_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
