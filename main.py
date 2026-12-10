#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Outputs exactly one sentence: an exact BTC/USD closing price for
Friday, December 11, 2026, and the one catalyst that gets it there.
Deterministic, standard library only, no network, no input.
"""

import os
import sys

ENTRY = "Bitcoin closes Friday at $52,150 as a two-day $632 million spot-ETF inflow keeps dip buyers pressing the market back above $50,000."


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if len(line) > 160:
        print(
            f"error: entry is {len(line)} chars, over the 160 limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
