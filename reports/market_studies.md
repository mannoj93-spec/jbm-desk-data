# Market studies

Generated 2026-12-31T17:49:10.866Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 408 | 245 | 245 |
| range | collecting (descriptive) | 408 | 227 | 221 |
| state | collecting (descriptive) | 1632 | 542 | 542 |
| paired | collecting (descriptive) | 6528 | 4415 | 4410 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.405242 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480824 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121325 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00223923 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.25% | 15.69% | 35.67% | 18.38% | 52.8163 | 1179.5 |
| ordinary/B2_10 | -14.60% | 14.72% | 33.38% | 16.89% | 33.2984 | 934.11 |
| ordinary/VOL_05 | -13.54% | 15.77% | 29.09% | 15.94% | 5.61377 | 105.785 |
| ordinary/VOL_10 | -14.12% | 16.28% | 31.85% | 16.57% | 3.48305 | 65.5761 |
| stressed/B2_05 | -16.96% | 15.69% | 35.67% | 18.94% | 52.8893 | 1969.33 |
| stressed/B2_10 | -15.06% | 14.71% | 33.38% | 17.24% | 33.3431 | 1435.1 |
| stressed/VOL_05 | -13.61% | 15.76% | 29.10% | 15.97% | 5.6173 | 192.112 |
| stressed/VOL_10 | -14.17% | 16.28% | 31.85% | 16.58% | 3.4876 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.76% | 0.0431826 |
| calibrated | 75.57% | 0.0493527 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4410 | 2402 | 2008 | 48.63% |
| 60m | perp_synchronized_clock | 4410 | 2402 | 2008 | 48.63% |
| 60m | combined_synchronized_clock | 4410 | 2348 | 2062 | 49.15% |
| 15m | perp_original_clock | 4410 | 2402 | 2008 | 47.96% |
| 15m | perp_synchronized_clock | 4410 | 2402 | 2008 | 47.96% |
| 15m | combined_synchronized_clock | 4410 | 2348 | 2062 | 47.15% |

## Data usability pilots

- Options: 1631 captures; usable 7d RR25 in 1419, usable 30d RR25 in 717; 1259 valid hourly changes.
- Liquidations: 3239 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4407}`.
- Exchange stress: 3264/3264 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2212}`. Ratings: `{"low": 2212}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
