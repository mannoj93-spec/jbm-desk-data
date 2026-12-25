# Market studies

Generated 2026-12-25T17:18:35.837Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 372 | 209 | 209 |
| range | collecting (descriptive) | 372 | 197 | 192 |
| state | collecting (descriptive) | 1488 | 460 | 457 |
| paired | collecting (descriptive) | 5950 | 3838 | 3833 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.265345 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.0041149 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00117483 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00275567 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.27% | 15.86% | 36.39% | 18.38% | 53.0338 | 1108.45 |
| ordinary/B2_10 | -14.68% | 14.58% | 33.72% | 16.89% | 33.542 | 878.107 |
| ordinary/VOL_05 | -13.75% | 16.00% | 29.67% | 15.94% | 5.64538 | 98.0562 |
| ordinary/VOL_10 | -14.15% | 16.73% | 32.54% | 16.57% | 3.77541 | 65.5761 |
| stressed/B2_05 | -16.92% | 15.86% | 36.39% | 18.94% | 53.1001 | 1841.21 |
| stressed/B2_10 | -15.10% | 14.56% | 33.73% | 17.24% | 33.5859 | 1343.5 |
| stressed/VOL_05 | -13.82% | 15.99% | 29.68% | 15.97% | 5.64882 | 178.068 |
| stressed/VOL_10 | -14.20% | 16.72% | 32.55% | 16.58% | 3.78033 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.40% | 0.0423407 |
| calibrated | 74.48% | 0.0483607 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3833 | 2108 | 1725 | 48.06% |
| 60m | perp_synchronized_clock | 3833 | 2108 | 1725 | 48.06% |
| 60m | combined_synchronized_clock | 3833 | 2063 | 1770 | 48.76% |
| 15m | perp_original_clock | 3833 | 2108 | 1725 | 47.82% |
| 15m | perp_synchronized_clock | 3833 | 2108 | 1725 | 47.82% |
| 15m | combined_synchronized_clock | 3833 | 2063 | 1770 | 47.12% |

## Data usability pilots

- Options: 1487 captures; usable 7d RR25 in 1298, usable 30d RR25 in 607; 1167 valid hourly changes.
- Liquidations: 2807 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3831}`.
- Exchange stress: 2975/2975 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1923}`. Ratings: `{"low": 1923}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
