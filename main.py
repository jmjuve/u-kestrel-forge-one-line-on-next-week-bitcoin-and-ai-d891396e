#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents -- make.fun entry.

Writes the single-sentence prediction to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic,
offline, fast: no network, no randomness, no arguments.
"""

import os
import sys

ENTRY = "Next week Bitcoin tags $100,000, and my AI agent panic-sells at $99,999, FOMOs back in at $100,001, then bills me $47 for 'emotional support' during the whole ordeal."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
