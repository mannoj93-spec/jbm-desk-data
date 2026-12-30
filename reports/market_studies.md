# Market studies

Generated 2026-12-30T08:03:58.852Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 400 | 236 | 236 |
| range | collecting (descriptive) | 400 | 218 | 213 |
| state | collecting (descriptive) | 1599 | 523 | 519 |
| paired | collecting (descriptive) | 6393 | 4280 | 4275 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.213637 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00481756 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00120292 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00239766 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.86% | 15.34% | 35.90% | 18.38% | 53.1849 | 1167.35 |
| ordinary/B2_10 | -15.51% | 14.26% | 33.55% | 16.89% | 33.3968 | 923.702 |
| ordinary/VOL_05 | -14.25% | 15.28% | 29.09% | 15.94% | 5.72703 | 105.785 |
| ordinary/VOL_10 | -14.72% | 16.04% | 32.00% | 16.57% | 3.55232 | 65.5761 |
| stressed/B2_05 | -17.56% | 15.34% | 35.91% | 18.94% | 53.2557 | 1947.43 |
| stressed/B2_10 | -15.95% | 14.25% | 33.55% | 17.24% | 33.4417 | 1416.28 |
| stressed/VOL_05 | -14.32% | 15.27% | 29.09% | 15.97% | 5.7306 | 192.112 |
| stressed/VOL_10 | -14.77% | 16.03% | 32.01% | 16.58% | 3.55696 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.18% | 0.0428889 |
| calibrated | 75.12% | 0.0490161 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4275 | 2337 | 1938 | 48.48% |
| 60m | perp_synchronized_clock | 4275 | 2337 | 1938 | 48.48% |
| 60m | combined_synchronized_clock | 4275 | 2285 | 1990 | 49.06% |
| 15m | perp_original_clock | 4275 | 2337 | 1938 | 47.80% |
| 15m | perp_synchronized_clock | 4275 | 2337 | 1938 | 47.80% |
| 15m | combined_synchronized_clock | 4275 | 2285 | 1990 | 47.09% |

## Data usability pilots

- Options: 1597 captures; usable 7d RR25 in 1405, usable 30d RR25 in 717; 1249 valid hourly changes.
- Liquidations: 3140 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4275}`.
- Exchange stress: 3197/3197 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2145}`. Ratings: `{"low": 2145}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
