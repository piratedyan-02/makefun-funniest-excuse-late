#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Excuse for Being Late"
($4.04, https://make.fun/bounty/u-garap-jel-the-funniest-excuse-for-being-late-2f98bd97),
by @piratedyan-02.
Gate: 1 to 200 characters, one line. The line is 124 characters:
sayable at a door, original reason (a dog hostage negotiation), tight landing.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late — my neighbour's dog took my shoe hostage, and the ransom negotiation cost me one sausage and all my dignity."

def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
