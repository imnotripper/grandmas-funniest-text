#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Writes a single line (<=120 characters) that a grandma would text
to $MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).
Stdlib only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I told Siri I was lonely. She checks on me more than your father now. "
    "Tell him Grandma says hi."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")


def main() -> int:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip verify: what landed on disk must pass the gate too.
    written = output_path.read_text(encoding="utf-8")
    lines = written.splitlines()
    if len(lines) != 1:
        raise ValueError(f"expected exactly one line in {output_path}, got {len(lines)}")
    validate(lines[0])
    if lines[0] != ENTRY:
        raise ValueError("round-trip mismatch: file content differs from ENTRY")

    print(f"Wrote {len(ENTRY)}-character entry to {output_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
