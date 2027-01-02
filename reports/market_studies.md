# Market studies

Generated 2027-01-02T16:27:56.961Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 420 | 257 | 257 |
| range | collecting (descriptive) | 420 | 239 | 232 |
| state | collecting (descriptive) | 1679 | 565 | 563 |
| paired | collecting (descriptive) | 6714 | 4601 | 4596 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.4092 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.0040924 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.000830539 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00243418 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.77% | 16.12% | 35.50% | 18.38% | 52.7244 | 1202.91 |
| ordinary/B2_10 | -15.99% | 15.12% | 33.20% | 16.89% | 32.9424 | 943.695 |
| ordinary/VOL_05 | -14.93% | 16.06% | 29.08% | 15.94% | 5.46933 | 105.785 |
| ordinary/VOL_10 | -15.30% | 16.35% | 31.63% | 16.57% | 3.39446 | 65.5761 |
| stressed/B2_05 | -18.49% | 16.12% | 35.51% | 18.94% | 52.7995 | 2011.51 |
| stressed/B2_10 | -16.45% | 15.10% | 33.20% | 17.24% | 32.9879 | 1452.44 |
| stressed/VOL_05 | -15.01% | 16.05% | 29.09% | 15.97% | 5.47281 | 192.112 |
| stressed/VOL_10 | -15.35% | 16.35% | 31.64% | 16.58% | 3.3989 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 72.84% | 0.0435518 |
| calibrated | 75.00% | 0.0498057 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4596 | 2494 | 2102 | 48.76% |
| 60m | perp_synchronized_clock | 4596 | 2494 | 2102 | 48.76% |
| 60m | combined_synchronized_clock | 4596 | 2431 | 2165 | 49.32% |
| 15m | perp_original_clock | 4596 | 2494 | 2102 | 47.87% |
| 15m | perp_synchronized_clock | 4596 | 2494 | 2102 | 47.87% |
| 15m | combined_synchronized_clock | 4596 | 2431 | 2165 | 47.02% |

## Data usability pilots

- Options: 1678 captures; usable 7d RR25 in 1460, usable 30d RR25 in 717; 1289 valid hourly changes.
- Liquidations: 3380 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4595}`.
- Exchange stress: 3357/3357 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2305}`. Ratings: `{"low": 2305}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
