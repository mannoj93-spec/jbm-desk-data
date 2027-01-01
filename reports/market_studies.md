# Market studies

Generated 2027-01-01T20:24:03.728Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 415 | 252 | 252 |
| range | collecting (descriptive) | 415 | 234 | 227 |
| state | collecting (descriptive) | 1659 | 554 | 552 |
| paired | collecting (descriptive) | 6634 | 4521 | 4516 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.421171 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00496696 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00122536 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00214515 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.55% | 15.48% | 35.52% | 18.38% | 52.9078 | 1196.05 |
| ordinary/B2_10 | -14.85% | 14.53% | 33.25% | 16.89% | 33.2951 | 943.695 |
| ordinary/VOL_05 | -13.81% | 15.57% | 29.09% | 15.94% | 5.52772 | 105.785 |
| ordinary/VOL_10 | -14.35% | 16.06% | 31.73% | 16.57% | 3.43034 | 65.5761 |
| stressed/B2_05 | -17.27% | 15.49% | 35.52% | 18.94% | 52.9815 | 1999.16 |
| stressed/B2_10 | -15.31% | 14.52% | 33.25% | 17.24% | 33.3401 | 1452.44 |
| stressed/VOL_05 | -13.89% | 15.56% | 29.10% | 15.97% | 5.53122 | 192.112 |
| stressed/VOL_10 | -14.40% | 16.06% | 31.73% | 16.58% | 3.43484 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.01% | 0.0435387 |
| calibrated | 75.77% | 0.0497548 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4516 | 2456 | 2060 | 48.66% |
| 60m | perp_synchronized_clock | 4516 | 2456 | 2060 | 48.66% |
| 60m | combined_synchronized_clock | 4516 | 2393 | 2123 | 49.10% |
| 15m | perp_original_clock | 4516 | 2456 | 2060 | 48.00% |
| 15m | perp_synchronized_clock | 4516 | 2456 | 2060 | 48.00% |
| 15m | combined_synchronized_clock | 4516 | 2393 | 2123 | 47.10% |

## Data usability pilots

- Options: 1658 captures; usable 7d RR25 in 1440, usable 30d RR25 in 717; 1271 valid hourly changes.
- Liquidations: 3320 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4515}`.
- Exchange stress: 3317/3317 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2265}`. Ratings: `{"low": 2265}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
