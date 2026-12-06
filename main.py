#!/usr/bin/env python3
"""Copy the Bitcoin call to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

One price, one sentence: $43,385 for the Binance BTC/USDT close at 00:00 UTC on
2026-12-07. The call lives in entry.txt beside this script and is copied byte
for byte, so what ships is what was written. No clock, no network, no
randomness, so every run emits identical bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    with open(SOURCE, "rb") as fh:
        call = fh.read()

    # Guard the gate here, where a failure is loud, not in the sealed scorer.
    text = call.decode("utf-8")
    if not text.strip() or len(text) > 280:
        sys.exit(f"entry.txt is {len(text)} characters; the gate wants 1-280, non-blank")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(call)

    print(f"wrote {len(text)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
