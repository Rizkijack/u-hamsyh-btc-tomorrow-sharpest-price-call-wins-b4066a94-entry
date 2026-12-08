#!/usr/bin/env python3
"""Write tomorrow's BTC call to entry.txt.

The call commits to one direction, one catalyst and one exact
invalidation level. The text is a fixed constant, so every run
writes the same bytes.
"""

import os
from pathlib import Path

CALL = (
    "Tomorrow BTC squeezes to $50,850 as late shorts cover the Dec 5 "
    "flush to $43,780 into thin year-end books, clearing the $48,702 "
    "Dec 8 high on the way. Invalidated by a daily close below $46,159, "
    "the Dec 8 range low whose loss reopens $43,780."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
