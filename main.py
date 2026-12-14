#!/usr/bin/env python3
"""Write the one-line entry: a phone battery at 3% delivers its verdict."""

import os
from pathlib import Path

LINE = (
    "At 3% I am not dying, I am rationing my last words for your "
    "47 open tabs and that charger you left in another room."
)
MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the 25-word limit")
    if "  " in line or line != line.strip():
        raise ValueError("entry has stray spacing")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds the 200-character gate")


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    validate(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
