#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC/USD call plus one sentence of reasoning to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Call decided 2026-12-05 ~16:20 UTC from fresh CoinGecko data:
  spot BTC ~$42,459, -17.3% in 24h, 7-day range $41,334-$61,243.
  BTC has fallen ~30% in four days ($60,689 on Dec 1 -> $42,459 now).
  Base case: the capitulation flush exhausts sellers at the week's low
  and a relief bounce lifts the Binance BTC/USDT daily close (00:00 UTC
  2026-12-07) modestly back up, to $43,750.
"""
import os
import re
import sys

ENTRY = (
    "Bitcoin: $43,750 at the 7 December 00:00 UTC close. "
    "A -17% capitulation flush in 24 hours exhausts sellers at the week's low, "
    "and a relief bounce carries the Binance daily close back up to that level."
)


def validate(text):
    """Gate mirror: 1-280 chars, exactly one dollar price, no range words."""
    if not (1 <= len(text) <= 280) or not text.strip():
        return "bad length %d" % len(text)
    prices = re.findall(r"\$[0-9][0-9,]*", text)
    if len(prices) != 1:
        return "expected 1 price, found %r" % prices
    if re.search(r"\b(range|between|band|or|~|approx)\b", text, re.I):
        return "range/hedge wording present"
    return None


def main():
    err = validate(ENTRY)
    if err:
        print("INVALID ENTRY: %s" % err, file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
