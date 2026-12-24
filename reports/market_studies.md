# Market studies

Generated 2026-12-24T12:22:30.225Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 365 | 202 | 202 |
| range | collecting (descriptive) | 365 | 191 | 185 |
| state | collecting (descriptive) | 1459 | 446 | 444 |
| paired | collecting (descriptive) | 5834 | 3722 | 3717 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.0645086 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00407118 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00163025 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00295938 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.61% | 15.71% | 36.69% | 18.38% | 53.5715 | 1103.04 |
| ordinary/B2_10 | -15.29% | 14.31% | 33.96% | 16.89% | 33.499 | 867.945 |
| ordinary/VOL_05 | -14.14% | 15.93% | 29.84% | 15.94% | 5.73932 | 98.0562 |
| ordinary/VOL_10 | -14.61% | 16.56% | 32.70% | 16.57% | 3.8374 | 65.5761 |
| stressed/B2_05 | -17.26% | 15.72% | 36.69% | 18.94% | 53.6351 | 1831.46 |
| stressed/B2_10 | -15.70% | 14.29% | 33.96% | 17.24% | 33.5432 | 1325.11 |
| stressed/VOL_05 | -14.21% | 15.93% | 29.85% | 15.97% | 5.7428 | 178.068 |
| stressed/VOL_10 | -14.66% | 16.56% | 32.70% | 16.58% | 3.8424 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.35% | 0.0416571 |
| calibrated | 73.51% | 0.0477055 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3717 | 2068 | 1649 | 48.26% |
| 60m | perp_synchronized_clock | 3717 | 2068 | 1649 | 48.26% |
| 60m | combined_synchronized_clock | 3717 | 2020 | 1697 | 49.01% |
| 15m | perp_original_clock | 3717 | 2068 | 1649 | 48.02% |
| 15m | perp_synchronized_clock | 3717 | 2068 | 1649 | 48.02% |
| 15m | combined_synchronized_clock | 3717 | 2020 | 1697 | 47.28% |

## Data usability pilots

- Options: 1458 captures; usable 7d RR25 in 1273, usable 30d RR25 in 601; 1145 valid hourly changes.
- Liquidations: 2720 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3715}`.
- Exchange stress: 2917/2917 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1865}`. Ratings: `{"low": 1865}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
