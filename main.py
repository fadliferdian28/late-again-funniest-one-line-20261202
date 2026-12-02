#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — writes the entry to entry.txt.

Stdlib only. Deterministic. Reads the output directory from
$MAKEFUN_OUTPUT_DIR (default "/output") and writes directly to
<out>/entry.txt — no temp files, no staging, never deletes the dir.
"""

import os
from pathlib import Path

ENTRY = "The lift stopped between floors and the only other person in it was my own conscience, which had a lot to say."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 chars"
    dest.write_text(ENTRY, encoding="utf-8")
    # Read-back check: the file on disk must be exactly the entry.
    assert dest.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()
