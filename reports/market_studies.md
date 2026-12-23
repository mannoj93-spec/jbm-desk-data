# Market studies

Generated 2026-12-23T08:26:49.503Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 358 | 195 | 195 |
| range | collecting (descriptive) | 358 | 185 | 179 |
| state | collecting (descriptive) | 1431 | 429 | 425 |
| paired | collecting (descriptive) | 5722 | 3610 | 3605 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.00203164 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00429713 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00227032 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00253121 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.13% | 15.83% | 36.97% | 18.38% | 53.1725 | 1082.26 |
| ordinary/B2_10 | -15.86% | 14.39% | 34.20% | 16.89% | 33.3964 | 857.11 |
| ordinary/VOL_05 | -14.53% | 16.12% | 30.03% | 15.94% | 5.83419 | 98.0562 |
| ordinary/VOL_10 | -15.07% | 16.73% | 32.87% | 16.57% | 3.89974 | 65.5761 |
| stressed/B2_05 | -17.76% | 15.84% | 36.97% | 18.94% | 53.2352 | 1793.96 |
| stressed/B2_10 | -16.26% | 14.37% | 34.21% | 17.24% | 33.4402 | 1305.5 |
| stressed/VOL_05 | -14.60% | 16.12% | 30.04% | 15.97% | 5.83771 | 178.068 |
| stressed/VOL_10 | -15.12% | 16.72% | 32.87% | 16.58% | 3.90482 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.07% | 0.0407832 |
| calibrated | 74.30% | 0.0468962 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3605 | 2011 | 1594 | 48.53% |
| 60m | perp_synchronized_clock | 3605 | 2011 | 1594 | 48.53% |
| 60m | combined_synchronized_clock | 3605 | 1969 | 1636 | 49.16% |
| 15m | perp_original_clock | 3605 | 2011 | 1594 | 48.28% |
| 15m | perp_synchronized_clock | 3605 | 2011 | 1594 | 48.28% |
| 15m | combined_synchronized_clock | 3605 | 1969 | 1636 | 47.49% |

## Data usability pilots

- Options: 1430 captures; usable 7d RR25 in 1257, usable 30d RR25 in 573; 1131 valid hourly changes.
- Liquidations: 2636 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3603}`.
- Exchange stress: 2861/2861 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1809}`. Ratings: `{"low": 1809}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
