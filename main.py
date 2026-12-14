#!/usr/bin/env python3
"""Write the one-line late excuse entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "At 7:12 my doorbell camera helpfully sent my boss Priya a clip of "
    "me snoring in yesterday's shirt, then charged $10 to delete it; "
    'she replied, "Frame this."'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
