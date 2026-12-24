# Market studies

Generated 2026-12-24T20:23:44.127Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 367 | 204 | 204 |
| range | collecting (descriptive) | 367 | 193 | 187 |
| state | collecting (descriptive) | 1467 | 451 | 448 |
| paired | collecting (descriptive) | 5866 | 3754 | 3749 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.226467 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00406127 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00137462 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00293412 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.59% | 15.95% | 36.63% | 18.38% | 53.3246 | 1103.04 |
| ordinary/B2_10 | -15.03% | 14.63% | 33.91% | 16.89% | 33.9418 | 878.107 |
| ordinary/VOL_05 | -14.12% | 16.07% | 29.79% | 15.94% | 5.7122 | 98.0562 |
| ordinary/VOL_10 | -14.59% | 16.77% | 32.65% | 16.57% | 3.81952 | 65.5761 |
| stressed/B2_05 | -17.24% | 15.95% | 36.63% | 18.94% | 53.3893 | 1831.46 |
| stressed/B2_10 | -15.45% | 14.61% | 33.92% | 17.24% | 33.985 | 1343.5 |
| stressed/VOL_05 | -14.19% | 16.06% | 29.80% | 15.97% | 5.71567 | 178.068 |
| stressed/VOL_10 | -14.64% | 16.76% | 32.66% | 16.58% | 3.8245 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.66% | 0.0419218 |
| calibrated | 73.80% | 0.0479391 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3749 | 2079 | 1670 | 48.24% |
| 60m | perp_synchronized_clock | 3749 | 2079 | 1670 | 48.24% |
| 60m | combined_synchronized_clock | 3749 | 2031 | 1718 | 48.99% |
| 15m | perp_original_clock | 3749 | 2079 | 1670 | 47.96% |
| 15m | perp_synchronized_clock | 3749 | 2079 | 1670 | 47.96% |
| 15m | combined_synchronized_clock | 3749 | 2031 | 1718 | 47.22% |

## Data usability pilots

- Options: 1466 captures; usable 7d RR25 in 1277, usable 30d RR25 in 605; 1147 valid hourly changes.
- Liquidations: 2744 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3747}`.
- Exchange stress: 2933/2933 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1881}`. Ratings: `{"low": 1881}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
