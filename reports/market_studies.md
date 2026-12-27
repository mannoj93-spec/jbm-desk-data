# Market studies

Generated 2026-12-27T12:27:55.434Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 383 | 220 | 220 |
| range | collecting (descriptive) | 383 | 205 | 200 |
| state | collecting (descriptive) | 1531 | 482 | 479 |
| paired | collecting (descriptive) | 6122 | 4010 | 4005 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.206475 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00430191 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00133941 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00245006 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.98% | 15.65% | 36.33% | 18.38% | 54.0321 | 1148.75 |
| ordinary/B2_10 | -14.58% | 14.43% | 33.67% | 16.89% | 34.6263 | 923.702 |
| ordinary/VOL_05 | -13.60% | 15.68% | 29.42% | 15.94% | 5.50302 | 98.0562 |
| ordinary/VOL_10 | -13.97% | 16.42% | 32.32% | 16.57% | 3.68135 | 65.5761 |
| stressed/B2_05 | -16.67% | 15.65% | 36.33% | 18.94% | 54.0978 | 1913.88 |
| stressed/B2_10 | -15.03% | 14.42% | 33.68% | 17.24% | 34.6691 | 1416.28 |
| stressed/VOL_05 | -13.67% | 15.68% | 29.42% | 15.97% | 5.50641 | 178.068 |
| stressed/VOL_10 | -14.02% | 16.42% | 32.33% | 16.58% | 3.68615 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.50% | 0.0424127 |
| calibrated | 75.00% | 0.0484817 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4005 | 2208 | 1797 | 48.32% |
| 60m | perp_synchronized_clock | 4005 | 2208 | 1797 | 48.32% |
| 60m | combined_synchronized_clock | 4005 | 2159 | 1846 | 48.91% |
| 15m | perp_original_clock | 4005 | 2208 | 1797 | 47.78% |
| 15m | perp_synchronized_clock | 4005 | 2208 | 1797 | 47.78% |
| 15m | combined_synchronized_clock | 4005 | 2159 | 1846 | 46.97% |

## Data usability pilots

- Options: 1530 captures; usable 7d RR25 in 1341, usable 30d RR25 in 650; 1200 valid hourly changes.
- Liquidations: 2936 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4003}`.
- Exchange stress: 3061/3061 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2009}`. Ratings: `{"low": 2009}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
