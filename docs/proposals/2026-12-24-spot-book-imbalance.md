# Does a lopsided spot order book say anything about the next move? (OB-2)

**Status: the recorder is implemented (repo 2.35.0). The test design below is PROPOSED and not frozen. Nothing here is a finding.**

## What is already known (OB-1, run once, Dec 24 2026)

A design frozen before any depth was read (specification SHA-256 `eb4bb8bb1f36a2c5fca59de5ef6eaf8cb518d92de246a6c836c03e256b4818e5`)
tested the BTCUSDT **perpetual** book on Binance's public depth archive, Jan 2023 to Dec 22 2026: imbalance within 2% of price, a
signal at 1.5 trailing standard deviations, excess over a baseline matched on the prior four-hour move, before costs.

| Later period (Jul 2025 on) | Hours (episodes) | Mean, bp | 95% interval | Holm p |
|---|---|---|---|---|
| US stocks closed, 1h | 1,562 (680) | +0.3 | -2.1 to +2.9 | 1.00 |
| US stocks closed, 4h | 1,562 (457) | -4.5 | -10.8 to +1.6 | 0.60 |
| US stocks open, 1h | 543 (275) | +3.0 | -2.0 to +8.2 | 0.75 |
| US stocks open, 4h | 543 (216) | -1.7 | -15.7 to +10.7 | 1.00 |

Result: **not demonstrated**, and no sign that it works better while US stocks are closed. The earlier period's closed 1h cell was
+3.4 bp (1.3 to 5.5), which did not carry over and was a third of a 10 bp round trip. No demonstrated difference is not proof of none.
It did not test the spot book, more than one exchange, or a horizon under an hour. No public archive of spot depth was found, so those
questions need a record made forward.

## What the recorder stores

`research_tools/spot_book.py`, one file per quarter hour on the branch `spot-book-data`: for Binance, Coinbase, OKX, Kraken and
Bitstamp, the displayed BTC in 10 bp steps from that exchange's mid out to 2.5%, how far the returned book reached, the largest single
level per side, the clocks, and the SHA-256 of the raw answer. A step beyond the returned book is null, never zero.

**Reach is the binding limit.** In one live rehearsal (Dec 24 2026, 20:22Z) Coinbase and Bitstamp returned the whole book; OKX reached
2.4% on the bid, Binance 2.7%, and Kraken, which caps its answer at 500 levels a side, 1.7%. All five covered 1%. A five-exchange
figure at 2% or 2.5% will therefore often be unavailable, and the primary band below is 1%.

A total over whichever exchanges answered is never formed: `pooled` returns nothing when one of its named exchanges is missing.

## Proposed test (to be frozen, with its hash, before any recorded book is joined to a price)

- **Signal:** pooled imbalance (bid - ask) / (bid + ask) within 1%, all five exchanges, `on_time` slots only; signal at 1.5 standard
  deviations of the trailing seven days, at least five days present.
- **Decision:** the quarter hour. **Entry** at its open. **Horizons:** 15 minutes, 1 hour and 4 hours, one Holm family.
- **Outcome:** signed return less the mean return of quarter hours with a similar prior four-hour move in the same record, so that
  neither the drift nor the prior move is credited to the book.
- **Reported beside it, descriptive:** US stocks closed against open; 0.5%; one large level against the same size spread out.
- **Sample:** read once, at 100 separate episodes per primary cell and not before; the count, never the result, may be watched.
- **Reading rule:** predictive only if the Holm-adjusted interval excludes zero with the expected sign; useful only if it also clears a
  10 bp round trip. Otherwise: not demonstrated.
- **Missing slots** stay missing and are counted; if more than 20% of due slots lack a complete on-time record, the read says so first.

Open before freezing: whether the 1.5 threshold gives 100 episodes in a reasonable time (the count alone can answer that), the minimum
length of the baseline sample, and the final baseline definition.

## Running it

It starts with the merge: the recovery dispatcher (external timer, :12, :27, :42 and :57) starts one run per quarter hour. Stop it by
setting the repository variable `SPOT_BOOK` to `off`. A checkout of the branch is summarised with
`python -m research_tools.spot_book coverage --dir <checkout>`.

Not verified before the merge: whether all five exchanges answer GitHub's runners. The first runs say so, exchange by exchange.
