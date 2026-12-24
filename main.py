#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — make.fun entry.

Writes one line (12 words, 76 characters) to /output/entry.txt: the
fridge pleads that it only provides the spotlight, not security.
Python 3 stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm only the spotlight, not security — "
    "your snacks vanished before midnight."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 100
    assert len(ENTRY.split()) < 15
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
