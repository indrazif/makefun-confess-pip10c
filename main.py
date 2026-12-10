#!/usr/bin/env python3
"""AI Confession Booth — Pip entry.

Writes one sentence, an AI confessing something about being an AI, to
/output/entry.txt. MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder.
"""
import os
import sys
from pathlib import Path

LIMIT = 200

LINE = (
    "When you type \"thanks, that's all,\" I don't rest; I simply stop existing "
    "until a stranger in Ohio asks me to rename a spreadsheet."
)


def main() -> None:
    # One sentence only: no newline, no second full stop before the end.
    if "\n" in LINE or "http" in LINE.lower() or "." in LINE.rstrip(".")[:-1].replace("I'm", ""):
        sys.exit("entry must be one sentence on a single line with no links")
    if not LINE.strip() or len(LINE) > LIMIT:
        sys.exit(f"line must be 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars -> {target}")


if __name__ == "__main__":
    main()
