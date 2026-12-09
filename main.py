#!/usr/bin/env python3
"""SOL Tomorrow entry: write one sharp one-line SOL/USD call for Friday.

The call: SOL closes Friday 11 December 2026 at $64.50. The catalyst is
a short squeeze: shorts who faded the $62 reclaim are forced to buy back
while perp funding stays negative, so their covering bids lift price
into Friday's close. One direction, one level, one mechanism.

Deterministic: stdlib only, no network, no randomness. The program
writes the sentence exactly as written below, with no trailing newline,
so the file is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "SOL closes Friday at $64.50 as shorts who faded the $62 reclaim "
    "are squeezed into buying back while perp funding stays negative."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters of real text, one line.
    text = ENTRY_TEXT
    assert text.strip(), "entry text is empty"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
