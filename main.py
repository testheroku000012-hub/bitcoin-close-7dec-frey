#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026 (make.fun bounty).

Writes exactly one text to /output/entry.txt: one exact Bitcoin price in
USD for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning. Pure Python standard library, no network,
no randomness, no clock: the output is fully deterministic.
"""

import os

# The call: $43,850 for the Binance BTC/USDT daily close on 7 December 2026.
# A deliberate, to-the-dollar figure, not a round number: it sits just above
# the $43,224 last print of 5 December and just below the $44,600 level
# Bitcoin recovered to after the flash crash, i.e. a modest bounce that
# holds the recovery instead of retesting the low.
PREDICTED_CLOSE_USD = 43850

REASON = (
    "Bitcoin holds above the twice-tested $40,833 low after $3.62B of "
    "leveraged positions were liquidated, so exhausted forced selling lets "
    "the close settle just above the $43,224 last print."
)

ENTRY_TEXT = "$%s. %s" % (format(PREDICTED_CLOSE_USD, ","), REASON)

# Strategy (researched 6 Dec 2026, ~04:00 WIB / 5 Dec 21:00 UTC):
# - BTC printed $43,224 on Binance (Finnhub snapshot 5 Dec 20:58 UTC),
#   down 11.4% on the day; the 4 Dec daily close was $45,500 and the
#   5 Dec intraday low was $40,833, the lowest since January 2024.
# - The crash was leverage-driven, not a broken thesis: a 2 Dec NSA
#   post-quantum advisory (a joint statement said it posed no immediate
#   widespread threat) triggered ~$8.3B of net futures selling and $3.62B
#   of liquidations in 24 hours, while spot selling was only ~$349M.
# - The $40,833 low was tested twice (late Friday ~$41,700, then Saturday
#   $40,833) and held both times; price reclaimed $43,000-$44,600.
# - Against that: spot BTC ETFs still saw $715.6M of outflows on 3 Dec and
#   ~$535.7M on 4 Dec, and the Fear & Greed Index sat at 8 (extreme fear),
#   so no sharp V-shaped rally is assumed -- only a modest hold above the
#   last print. $43,850 is the median of that view: the low holds, the
#   forced selling is exhausted, the close drifts slightly up, capped
#   below the $44,600 recovery high by continuing ETF outflows.
# - Gate check: the entry text must stay within the sealed scorer's
#   1-240 character window and hold exactly one price plus one sentence.
assert 1 <= len(ENTRY_TEXT) <= 240, "entry text outside 1-240 chars"
assert ENTRY_TEXT.count("$") == 4, "unexpected dollar figures in text"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print("wrote %s (%d chars)" % (path, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
