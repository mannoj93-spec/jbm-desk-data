# Market studies

Generated 2026-12-23T03:19:09.365Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 356 | 193 | 193 |
| range | collecting (descriptive) | 356 | 183 | 178 |
| state | collecting (descriptive) | 1426 | 425 | 421 |
| paired | collecting (descriptive) | 5702 | 3590 | 3585 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.0142423 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00480915 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00181959 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00235356 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.03% | 15.90% | 37.10% | 18.38% | 52.862 | 1073.14 |
| ordinary/B2_10 | -15.72% | 14.45% | 34.29% | 16.89% | 33.5542 | 857.11 |
| ordinary/VOL_05 | -14.37% | 16.18% | 30.09% | 15.94% | 5.86184 | 98.0562 |
| ordinary/VOL_10 | -14.88% | 16.79% | 32.92% | 16.57% | 3.9179 | 65.5761 |
| stressed/B2_05 | -17.65% | 15.91% | 37.11% | 18.94% | 52.9256 | 1777.51 |
| stressed/B2_10 | -16.12% | 14.43% | 34.30% | 17.24% | 33.5979 | 1305.5 |
| stressed/VOL_05 | -14.44% | 16.18% | 30.09% | 15.97% | 5.86536 | 178.068 |
| stressed/VOL_10 | -14.93% | 16.78% | 32.92% | 16.58% | 3.92299 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.47% | 0.0406498 |
| calibrated | 74.72% | 0.0467685 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3585 | 2005 | 1580 | 48.58% |
| 60m | perp_synchronized_clock | 3585 | 2005 | 1580 | 48.58% |
| 60m | combined_synchronized_clock | 3585 | 1962 | 1623 | 49.13% |
| 15m | perp_original_clock | 3585 | 2005 | 1580 | 48.28% |
| 15m | perp_synchronized_clock | 3585 | 2005 | 1580 | 48.28% |
| 15m | combined_synchronized_clock | 3585 | 1962 | 1623 | 47.45% |

## Data usability pilots

- Options: 1425 captures; usable 7d RR25 in 1252, usable 30d RR25 in 568; 1127 valid hourly changes.
- Liquidations: 2621 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3583}`.
- Exchange stress: 2851/2851 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1799}`. Ratings: `{"low": 1799}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
