#!/usr/bin/env python3
"""Nightshift tagline contest entry (make.fun).

Writes the Nightshift tagline — 10 words, 85 characters — to
<OUTPUT_DIR>/entry.txt (OUTPUT_DIR defaults to /output).
"""

import os

TAGLINE = (
    "Nightshift measures x402 on-chain: real payments, real numbers, "
    "corrections included."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
