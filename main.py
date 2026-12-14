#!/usr/bin/env python3
"""Write the one-line alarm-clock excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I saw your face at 6 a.m. and chose mercy: "
    "legally, that face isn't cleared to be awake yet."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
