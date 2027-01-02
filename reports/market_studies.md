# Market studies

Generated 2027-01-02T03:06:24.360Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 416 | 253 | 253 |
| range | collecting (descriptive) | 416 | 235 | 229 |
| state | collecting (descriptive) | 1666 | 558 | 556 |
| paired | collecting (descriptive) | 6661 | 4548 | 4543 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.404248 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00506933 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.000972427 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00220119 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.89% | 16.13% | 35.51% | 18.38% | 52.7951 | 1196.05 |
| ordinary/B2_10 | -16.14% | 15.14% | 33.24% | 16.89% | 33.2223 | 943.695 |
| ordinary/VOL_05 | -15.08% | 16.10% | 29.09% | 15.94% | 5.51566 | 105.785 |
| ordinary/VOL_10 | -15.42% | 16.42% | 31.71% | 16.57% | 3.42295 | 65.5761 |
| stressed/B2_05 | -18.60% | 16.13% | 35.51% | 18.94% | 52.8693 | 1999.16 |
| stressed/B2_10 | -16.59% | 15.13% | 33.24% | 17.24% | 33.2674 | 1452.44 |
| stressed/VOL_05 | -15.15% | 16.10% | 29.10% | 15.97% | 5.51917 | 192.112 |
| stressed/VOL_10 | -15.47% | 16.42% | 31.71% | 16.58% | 3.42744 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.80% | 0.0436392 |
| calibrated | 75.55% | 0.0498706 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4543 | 2468 | 2075 | 48.70% |
| 60m | perp_synchronized_clock | 4543 | 2468 | 2075 | 48.70% |
| 60m | combined_synchronized_clock | 4543 | 2404 | 2139 | 49.17% |
| 15m | perp_original_clock | 4543 | 2468 | 2075 | 47.97% |
| 15m | perp_synchronized_clock | 4543 | 2468 | 2075 | 47.97% |
| 15m | combined_synchronized_clock | 4543 | 2404 | 2139 | 47.09% |

## Data usability pilots

- Options: 1664 captures; usable 7d RR25 in 1446, usable 30d RR25 in 717; 1275 valid hourly changes.
- Liquidations: 3341 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4543}`.
- Exchange stress: 3331/3331 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2279}`. Ratings: `{"low": 2279}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
