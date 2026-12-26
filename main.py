#!/usr/bin/env python3
"""Write the typing-dots one-liner entry.

Gate: one text, 1-140 characters, one line: the funniest thought
while watching someone type a reply and then stop, carrying one
believable personal detail from the writer's own day.
"""

import os
from pathlib import Path

ENTRY = (
    "Four minutes of dots at 11:48pm, then nothing, so I ate both "
    "plates of cold rendang set out for us — her deleted draft "
    "cost her dinner."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
