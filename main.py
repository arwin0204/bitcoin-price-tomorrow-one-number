#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call to /output/entry.txt: one exact price
in USD for the Binance BTC/USDT daily close at 00:00 UTC on the day after
the entry deadline, plus one sentence of reasoning.

The call is fixed and deterministic: no clock, no randomness, no network.
The reasoning is grounded in the market as of 5 December 2026, when
Bitcoin had just suffered a violent flush — a Friday flash crash that
took BTC from the mid-$50,000s to an intraday low near $42,000 on roughly
$3.8B of forced liquidations, the lowest print since early 2024 — and
dip buyers were already stepping back in around that low.

Why $44,250: after a capitulation flush, the first bounce typically
stalls just under the breakdown level (the prior day's close near
$45,500) rather than reclaiming it outright, while the defended low
keeps the tape from re-testing the crash bottom. $44,250 sits in that
dead-cat-bounce pocket: above the bounce's early foothold, below the
level sellers defend.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $44,250. "
    "Friday's flash crash flushed leveraged longs at the intraday low, "
    "and dip buyers stepping in at that low push the price back toward "
    "the breakdown level, where sellers cap the bounce."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip()
    # Gate: UTF-8 text, 1 to 280 characters, not only whitespace.
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    # Judge criteria 1-2: exactly one price figure, no range or second price.
    assert text.count("$") == 1, "entry must name exactly one dollar price"
    for banned in (" - ", "–", " to $", " or $"):
        assert banned not in text, f"entry looks like a range: {banned!r}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
