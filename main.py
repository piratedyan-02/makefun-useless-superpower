#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One-Line Useless Superpower: 140-Character Pitch" ($3, https://make.fun/bounty/u-jefflie-one-line-useless-superpower-140-character-a5ec5771),
by @piratedyan-02. One line, 107 of at most 140 characters.
Fixed and deterministic: same bytes on every run, no network.
"""
import os
from pathlib import Path

LINE = "I can perfectly fold fitted sheets, but only other people's, and only while they're still sleeping on them."

def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
