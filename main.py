#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest - make.fun entry.

Writes one original one-line joke about a phone dying at 1% battery to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set), with no
trailing newline. Python 3.13, standard library only, no network.
Deterministic: the same joke every run.
"""

import os
from pathlib import Path

JOKE = (
    "At 1%, I whispered 'please, just one more text' to my phone "
    "\u2014 and it died anyway, leaving me alone with my thoughts "
    "and 0% dignity."
)

MAX_CHARS = 140


def main() -> None:
    if not JOKE or not JOKE.strip():
        raise SystemExit("joke must not be empty")
    if len(JOKE) > MAX_CHARS:
        raise SystemExit(
            f"joke is {len(JOKE)} characters, over the 140-character gate"
        )
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
