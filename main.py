#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction/roast line about what AI does to accountants by
2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13 standard library only.
"""

import os
from pathlib import Path

# The line: AI files every return in minutes; the human survives for the
# one conversation no model can have -- telling a client the yacht is
# still not a tax deduction.
LINE = (
    "By 2027, AI will file every return in minutes, leaving accountants "
    "one job: telling the client his yacht still isn't deductible."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-blank UTF-8 text.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise SystemExit(
            f"entry line is {len(LINE)} characters; must be 1-140"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
