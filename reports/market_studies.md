# Market studies

Generated 2026-12-23T04:25:21.717Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 357 | 194 | 194 |
| range | collecting (descriptive) | 357 | 184 | 178 |
| state | collecting (descriptive) | 1427 | 426 | 421 |
| paired | collecting (descriptive) | 5706 | 3594 | 3588 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.00988772 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480915 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00235159 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.18% | 15.87% | 37.04% | 18.38% | 53.2926 | 1082.26 |
| ordinary/B2_10 | -15.92% | 14.43% | 34.24% | 16.89% | 33.474 | 857.11 |
| ordinary/VOL_05 | -14.60% | 16.16% | 30.06% | 15.94% | 5.8478 | 98.0562 |
| ordinary/VOL_10 | -15.15% | 16.77% | 32.89% | 16.57% | 3.90867 | 65.5761 |
| stressed/B2_05 | -17.80% | 15.87% | 37.04% | 18.94% | 53.3548 | 1793.96 |
| stressed/B2_10 | -16.32% | 14.41% | 34.25% | 17.24% | 33.5178 | 1305.5 |
| stressed/VOL_05 | -14.67% | 16.15% | 30.06% | 15.97% | 5.85131 | 178.068 |
| stressed/VOL_10 | -15.20% | 16.76% | 32.90% | 16.58% | 3.91375 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.47% | 0.0406498 |
| calibrated | 74.72% | 0.0467685 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3588 | 2005 | 1583 | 48.58% |
| 60m | perp_synchronized_clock | 3588 | 2005 | 1583 | 48.58% |
| 60m | combined_synchronized_clock | 3588 | 1962 | 1626 | 49.13% |
| 15m | perp_original_clock | 3588 | 2005 | 1583 | 48.28% |
| 15m | perp_synchronized_clock | 3588 | 2005 | 1583 | 48.28% |
| 15m | combined_synchronized_clock | 3588 | 1962 | 1626 | 47.45% |

## Data usability pilots

- Options: 1426 captures; usable 7d RR25 in 1253, usable 30d RR25 in 569; 1127 valid hourly changes.
- Liquidations: 2624 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3587}`.
- Exchange stress: 2853/2853 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1801}`. Ratings: `{"low": 1801}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
