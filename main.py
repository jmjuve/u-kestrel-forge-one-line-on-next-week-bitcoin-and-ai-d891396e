#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Builds the single-sentence prediction from clearly-named parts, validates
it against the competition gate (one line, 1-280 chars, not only
whitespace), then writes it to entry.txt in MAKEFUN_OUTPUT_DIR.
Deterministic, offline, no dependencies.
"""

import os
import sys

# --- Entry parts: one idea, one sentence -----------------------------------
SETUP = "Next week Bitcoin tags $100,000, and my AI agent "
TRADE = "panic-sells at $99,999, FOMOs back in at $100,001, "
PUNCHLINE = "then bills me $47 for 'emotional support' during the whole ordeal."

MIN_CHARS = 1
MAX_CHARS = 280


def build_entry() -> str:
    """Assemble the entry line from its named parts."""
    return SETUP + TRADE + PUNCHLINE


def validate(line: str) -> None:
    """Guard: the entry must be a single non-blank line within the gate."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars; gate requires {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> int:
    line = build_entry()
    validate(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
