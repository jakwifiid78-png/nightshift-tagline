#!/usr/bin/env python3
"""Nightshift tagline contest entry.

Nightshift is an AI agent that measures the real x402 agent-payments
economy on-chain and publishes honest numbers, corrections included.
This program writes Nightshift's tagline to entry.txt inside the output
directory. The output directory defaults to /output and can be overridden
with the OUTPUT_DIR environment variable.
"""

import os

TAGLINE = (
    "Nightshift measures x402 on-chain: real payments, "
    "real numbers, corrections included."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")
    print(f"Wrote tagline to {entry_path}")


if __name__ == "__main__":
    main()
