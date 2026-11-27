#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

A make.fun program/v1 entry. The whole job is one thing: write the
funniest one-line review of my own Monday, under 200 characters, to
/output/entry.txt — nothing else.

The joke treats Monday as a product being reviewed: it gets one star
because it over-delivers (Tuesday's workload, a day early), over-charges
(a full week for one day), and still has the nerve to ask for five stars.
"""

import os
from pathlib import Path

# The entry: one line, 109 characters, no title, no explanation.
ENTRY = "★☆☆☆☆ Monday delivered Tuesday's workload a day early, billed me a full week, and still asked for five stars."

# The bounty caps the review at under 200 characters.
MAX_CHARS = 200

# The harness expects the entry at this name inside the output directory.
OUTPUT_FILENAME = "entry.txt"


def entry_text() -> str:
    """Return the entry line exactly as it must appear in the output."""
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) >= MAX_CHARS:
        raise ValueError("entry must be under 200 characters")
    return line


def main() -> None:
    text = entry_text()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    # Byte-exact: the file holds exactly the entry line, nothing else.
    target.write_bytes(text.encode("utf-8"))
    # Read it back: the file on disk must be the entry, byte for byte.
    if target.read_bytes() != text.encode("utf-8"):
        raise RuntimeError("entry.txt on disk does not match the entry")
    # The grader collects outputs as another user (65534), so the file
    # itself must be world-readable. Only the file is chmodded here —
    # never the /output directory, which is root-owned.
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    main()
