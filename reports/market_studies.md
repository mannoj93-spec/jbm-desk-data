# Market studies

Generated 2026-12-30T01:41:11.034Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 398 | 235 | 235 |
| range | collecting (descriptive) | 398 | 217 | 212 |
| state | collecting (descriptive) | 1592 | 517 | 513 |
| paired | collecting (descriptive) | 6367 | 4254 | 4248 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.214937 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480791 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00114179 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00233934 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.85% | 15.37% | 35.93% | 18.38% | 53.2995 | 1167.35 |
| ordinary/B2_10 | -15.50% | 14.29% | 33.55% | 16.89% | 33.4705 | 923.702 |
| ordinary/VOL_05 | -14.22% | 15.31% | 29.09% | 15.94% | 5.31954 | 98.0562 |
| ordinary/VOL_10 | -14.71% | 16.07% | 32.02% | 16.57% | 3.56006 | 65.5761 |
| stressed/B2_05 | -17.55% | 15.37% | 35.93% | 18.94% | 53.3698 | 1947.43 |
| stressed/B2_10 | -15.94% | 14.28% | 33.56% | 17.24% | 33.5152 | 1416.28 |
| stressed/VOL_05 | -14.30% | 15.30% | 29.09% | 15.97% | 5.32285 | 178.068 |
| stressed/VOL_10 | -14.76% | 16.07% | 32.03% | 16.58% | 3.56471 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.06% | 0.0428436 |
| calibrated | 75.00% | 0.0489673 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4248 | 2322 | 1926 | 48.45% |
| 60m | perp_synchronized_clock | 4248 | 2322 | 1926 | 48.45% |
| 60m | combined_synchronized_clock | 4248 | 2271 | 1977 | 49.01% |
| 15m | perp_original_clock | 4248 | 2322 | 1926 | 47.76% |
| 15m | perp_synchronized_clock | 4248 | 2322 | 1926 | 47.76% |
| 15m | combined_synchronized_clock | 4248 | 2271 | 1977 | 47.03% |

## Data usability pilots

- Options: 1591 captures; usable 7d RR25 in 1401, usable 30d RR25 in 711; 1245 valid hourly changes.
- Liquidations: 3119 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4247}`.
- Exchange stress: 3184/3184 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2132}`. Ratings: `{"low": 2132}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
