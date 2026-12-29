# Market studies

Generated 2026-12-29T21:34:18.787Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 397 | 234 | 234 |
| range | collecting (descriptive) | 397 | 216 | 212 |
| state | collecting (descriptive) | 1588 | 514 | 512 |
| paired | collecting (descriptive) | 6351 | 4238 | 4232 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.20726 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480791 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00114612 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00234818 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.93% | 15.40% | 35.95% | 18.38% | 53.4148 | 1167.35 |
| ordinary/B2_10 | -15.59% | 14.31% | 33.56% | 16.89% | 33.5445 | 923.702 |
| ordinary/VOL_05 | -14.29% | 15.34% | 29.11% | 15.94% | 5.33134 | 98.0562 |
| ordinary/VOL_10 | -14.78% | 16.10% | 32.04% | 16.57% | 3.56785 | 65.5761 |
| stressed/B2_05 | -17.63% | 15.40% | 35.95% | 18.94% | 53.4845 | 1947.43 |
| stressed/B2_10 | -16.03% | 14.30% | 33.57% | 17.24% | 33.5892 | 1416.28 |
| stressed/VOL_05 | -14.36% | 15.33% | 29.12% | 15.97% | 5.33465 | 178.068 |
| stressed/VOL_10 | -14.83% | 16.10% | 32.05% | 16.58% | 3.57252 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.06% | 0.0428436 |
| calibrated | 75.00% | 0.0489673 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4232 | 2315 | 1917 | 48.47% |
| 60m | perp_synchronized_clock | 4232 | 2315 | 1917 | 48.47% |
| 60m | combined_synchronized_clock | 4232 | 2264 | 1968 | 49.03% |
| 15m | perp_original_clock | 4232 | 2315 | 1917 | 47.82% |
| 15m | perp_synchronized_clock | 4232 | 2315 | 1917 | 47.82% |
| 15m | combined_synchronized_clock | 4232 | 2264 | 1968 | 47.08% |

## Data usability pilots

- Options: 1587 captures; usable 7d RR25 in 1397, usable 30d RR25 in 707; 1241 valid hourly changes.
- Liquidations: 3107 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4231}`.
- Exchange stress: 3176/3176 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2124}`. Ratings: `{"low": 2124}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
