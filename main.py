#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Python 3.13 standard library only. No network. Deterministic: the same
review on every run.
"""

import os
import re
import sys

ENTRY = (
    "The hotel's free breakfast ended at ten, and the staff cleared "
    "my plate while I was still chewing. "
    "One star; I will not be reincarnating on this planet."
)

MIN_CHARS = 1
MAX_CHARS = 250
EXPECTED_SENTENCES = 2


def sentence_count(text: str) -> int:
    """Count sentences: fragments ending in . ! or ?"""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def main() -> int:
    text = ENTRY

    # Runtime guard: refuse to write anything that fails the gate.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"refusing to write: entry is {len(text)} chars, "
            f"gate requires {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if text.strip() == "":
        print("refusing to write: entry is only whitespace", file=sys.stderr)
        return 1
    sentences = sentence_count(text)
    if sentences != EXPECTED_SENTENCES:
        print(
            f"refusing to write: entry has {sentences} sentences, "
            f"expected {EXPECTED_SENTENCES}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {sentences} sentences -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
