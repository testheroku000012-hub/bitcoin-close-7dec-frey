# Strategy — Bitcoin Closing Price on 7 December 2026

## The call

**$43,850** — the Binance BTC/USDT daily close on 7 December 2026.

Entry text (195 characters, one exact price plus one sentence of reasoning):

> $43,850. Bitcoin holds above the twice-tested $40,833 low after $3.62B of leveraged positions were liquidated, so exhausted forced selling lets the close settle just above the $43,224 last print.

## Market data at research time (6 Dec 2026, ~04:00 WIB / 5 Dec 21:00 UTC)

| Data point | Value | Source |
|---|---|---|
| BTC last print | $43,224 USDT | Finnhub / Binance, snapshot 5 Dec 20:58 UTC |
| 5 Dec day range | open $48,786, high $48,895, low $40,833 | Finnhub |
| 4 Dec daily close | $45,500 (open $52,853, low $42,000) | Finnhub daily candles |
| 3 Dec daily close | $52,853 | Finnhub daily candles |
| 7-day move | about -29% | CoinMarketCap / Glassnode |
| 24h liquidations | $3.62B across crypto ($2.08B BTC) | CoinGlass via CryptoNews |
| Net futures selling since Thu morning | ~$8.3B vs ~$349M spot selling | CoinGlass estimates via BigGo/AlphaMaven |
| Spot BTC ETF flows | -$715.6M on 3 Dec, ~-$535.7M on 4 Dec | Farside |
| Fear & Greed Index | 8 (extreme fear) | CoinDesk |
| Next support | ~$40,000 (Glassnode cost basis; Deribit options) | CoinDesk / CoinMarketCap |

## Reasoning

1. **The crash was leverage-driven, not a broken thesis.** The trigger was
   a 2 December NSA advisory on post-quantum cryptography; a joint
   government statement said it posed no immediate widespread threat.
   Futures selling overwhelmed spot selling roughly 24-to-1, so the move
   was forced liquidation, which exhausts itself once positions are flushed.
2. **The low held twice.** Bitcoin dipped below $42,000 late Friday
   (~$41,700), recovered toward $44,600, then retested $40,833 on Saturday
   and held again. A twice-tested low is a real, checkable level.
3. **No V-shaped rally is assumed.** ETF outflows are still running
   ($715.6M then ~$535.7M) and fear is extreme, so the call is only a
   modest hold above the last print — not a round-number guess and not a
   retest of the low.
4. **Why $43,850, to the dollar:** it sits just above the $43,224 last
   print and below the $44,600 recovery high — the close settles inside
   the post-crash recovery range after the flush, which is exactly what
   the reasoning sentence describes.

## Program

`main.py` (Python 3 standard library only, no network, no clock, no
randomness) writes the entry text deterministically to `/output/entry.txt`.
Run it twice and the output is byte-identical.
