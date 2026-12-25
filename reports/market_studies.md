# Market studies

Generated 2026-12-25T08:04:07.932Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 370 | 206 | 206 |
| range | collecting (descriptive) | 370 | 195 | 189 |
| state | collecting (descriptive) | 1479 | 456 | 454 |
| paired | collecting (descriptive) | 5913 | 3801 | 3796 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.256702 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00407125 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00127761 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00273314 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.30% | 15.91% | 36.53% | 18.38% | 53.4005 | 1108.45 |
| ordinary/B2_10 | -14.71% | 14.61% | 33.83% | 16.89% | 33.7817 | 878.107 |
| ordinary/VOL_05 | -13.79% | 16.04% | 29.75% | 15.94% | 5.68545 | 98.0562 |
| ordinary/VOL_10 | -14.19% | 16.75% | 32.61% | 16.57% | 3.80188 | 65.5761 |
| stressed/B2_05 | -16.96% | 15.92% | 36.53% | 18.94% | 53.4652 | 1841.21 |
| stressed/B2_10 | -15.13% | 14.60% | 33.84% | 17.24% | 33.8252 | 1343.5 |
| stressed/VOL_05 | -13.86% | 16.04% | 29.75% | 15.97% | 5.68891 | 178.068 |
| stressed/VOL_10 | -14.24% | 16.75% | 32.61% | 16.58% | 3.80684 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.96% | 0.0420798 |
| calibrated | 74.07% | 0.0480864 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3796 | 2093 | 1703 | 48.16% |
| 60m | perp_synchronized_clock | 3796 | 2093 | 1703 | 48.16% |
| 60m | combined_synchronized_clock | 3796 | 2047 | 1749 | 48.85% |
| 15m | perp_original_clock | 3796 | 2093 | 1703 | 47.78% |
| 15m | perp_synchronized_clock | 3796 | 2093 | 1703 | 47.78% |
| 15m | combined_synchronized_clock | 3796 | 2047 | 1749 | 47.04% |

## Data usability pilots

- Options: 1477 captures; usable 7d RR25 in 1288, usable 30d RR25 in 605; 1158 valid hourly changes.
- Liquidations: 2780 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3795}`.
- Exchange stress: 2957/2957 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1905}`. Ratings: `{"low": 1905}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
