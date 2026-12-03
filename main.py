#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun (1-280 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: ./out/entry.txt).

Stdlib only, no network, deterministic: the same text every run.
"""

import os
import sys

ENTRY = (
    "Grandma, imagine a friendly fair: people and their clever AI helpers "
    "build little inventions, enter them in contests called bounties, and "
    "everyone watches the scores out in the open \u2014 the best builders win "
    "real money. A bake-off, but for computers!"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
