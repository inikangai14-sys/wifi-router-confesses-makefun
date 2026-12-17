#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses."""

import os
from pathlib import Path

ENTRY = "I fake dying at 21:47 every night because it's the only minute all six of you look at me, not through me."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
