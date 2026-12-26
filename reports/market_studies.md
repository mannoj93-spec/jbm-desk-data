# Market studies

Generated 2026-12-26T00:26:07.109Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 374 | 211 | 211 |
| range | collecting (descriptive) | 374 | 199 | 193 |
| state | collecting (descriptive) | 1495 | 463 | 461 |
| paired | collecting (descriptive) | 5978 | 3866 | 3861 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.242112 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00412915 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00150719 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00276807 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.07% | 15.81% | 36.33% | 18.38% | 53.3638 | 1118.23 |
| ordinary/B2_10 | -14.54% | 14.53% | 33.65% | 16.89% | 33.3848 | 878.107 |
| ordinary/VOL_05 | -13.61% | 15.94% | 29.63% | 15.94% | 5.6191 | 98.0562 |
| ordinary/VOL_10 | -13.98% | 16.67% | 32.50% | 16.57% | 3.75806 | 65.5761 |
| stressed/B2_05 | -16.74% | 15.81% | 36.33% | 18.94% | 53.43 | 1858.86 |
| stressed/B2_10 | -14.96% | 14.51% | 33.66% | 17.24% | 33.4289 | 1343.5 |
| stressed/VOL_05 | -13.68% | 15.93% | 29.63% | 15.97% | 5.62253 | 178.068 |
| stressed/VOL_10 | -14.03% | 16.66% | 32.51% | 16.58% | 3.76296 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.54% | 0.0424641 |
| calibrated | 74.61% | 0.0484885 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3861 | 2126 | 1735 | 48.07% |
| 60m | perp_synchronized_clock | 3861 | 2126 | 1735 | 48.07% |
| 60m | combined_synchronized_clock | 3861 | 2079 | 1782 | 48.77% |
| 15m | perp_original_clock | 3861 | 2126 | 1735 | 47.74% |
| 15m | perp_synchronized_clock | 3861 | 2126 | 1735 | 47.74% |
| 15m | combined_synchronized_clock | 3861 | 2079 | 1782 | 46.95% |

## Data usability pilots

- Options: 1494 captures; usable 7d RR25 in 1305, usable 30d RR25 in 614; 1173 valid hourly changes.
- Liquidations: 2828 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3859}`.
- Exchange stress: 2989/2989 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1937}`. Ratings: `{"low": 1937}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
