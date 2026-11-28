# Market studies

Generated 2026-11-28T20:21:18.714Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 211 | 174 | 174 |
| range | collecting (descriptive) | 211 | 166 | 159 |
| state | collecting (descriptive) | 843 | 407 | 406 |
| paired | collecting (descriptive) | 3370 | 3272 | 3267 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.357797 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00370994 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00137994 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00185568 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.38% | 15.73% | 44.02% | 13.92% | 85.9043 | 1045.52 |
| ordinary/B2_10 | -11.98% | 14.38% | 42.64% | 13.13% | 54.2809 | 836.707 |
| ordinary/VOL_05 | -10.14% | 16.36% | 34.61% | 11.99% | 9.8512 | 98.0562 |
| ordinary/VOL_10 | -9.89% | 16.76% | 36.51% | 11.91% | 6.58224 | 65.5761 |
| stressed/B2_05 | -13.01% | 15.74% | 44.03% | 14.39% | 85.9961 | 1727.65 |
| stressed/B2_10 | -12.38% | 14.36% | 42.65% | 13.45% | 54.3503 | 1268.57 |
| stressed/VOL_05 | -10.21% | 16.35% | 34.61% | 12.02% | 9.85699 | 178.068 |
| stressed/VOL_10 | -9.94% | 16.75% | 36.52% | 11.93% | 6.59078 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 69.81% | 0.0404876 |
| calibrated | 72.33% | 0.0450853 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3267 | 1841 | 1426 | 48.51% |
| 60m | perp_synchronized_clock | 3267 | 1841 | 1426 | 48.51% |
| 60m | combined_synchronized_clock | 3267 | 1804 | 1463 | 48.89% |
| 15m | perp_original_clock | 3267 | 1841 | 1426 | 48.72% |
| 15m | perp_synchronized_clock | 3267 | 1841 | 1426 | 48.72% |
| 15m | combined_synchronized_clock | 3267 | 1804 | 1463 | 47.73% |

## Data usability pilots

- Options: 842 captures; usable 7d RR25 in 731, usable 30d RR25 in 413; 666 valid hourly changes.
- Liquidations: 2406 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3263}`.
- Exchange stress: 1685/1685 scheduled records. Capture states: `{"missed": 45, "ok": 1640}`. Ratings: `{"low": 1640}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
