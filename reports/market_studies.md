# Market studies

Generated 2026-12-31T05:42:38.331Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 405 | 242 | 242 |
| range | collecting (descriptive) | 405 | 224 | 218 |
| state | collecting (descriptive) | 1620 | 539 | 535 |
| paired | collecting (descriptive) | 6479 | 4366 | 4361 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.376512 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00477855 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00126775 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00212107 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -15.49% | 15.64% | 35.76% | 18.38% | 52.8892 | 1174.54 |
| ordinary/B2_10 | -13.98% | 14.72% | 33.47% | 16.89% | 33.5204 | 934.11 |
| ordinary/VOL_05 | -12.61% | 15.67% | 29.09% | 15.94% | 5.65128 | 105.785 |
| ordinary/VOL_10 | -13.34% | 16.25% | 31.89% | 16.57% | 3.50594 | 65.5761 |
| stressed/B2_05 | -16.20% | 15.65% | 35.76% | 18.94% | 52.9614 | 1960.37 |
| stressed/B2_10 | -14.44% | 14.71% | 33.48% | 17.24% | 33.5647 | 1435.1 |
| stressed/VOL_05 | -12.69% | 15.67% | 29.09% | 15.97% | 5.65482 | 192.112 |
| stressed/VOL_10 | -13.39% | 16.24% | 31.90% | 16.58% | 3.51052 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.85% | 0.0430845 |
| calibrated | 75.23% | 0.0492352 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4361 | 2380 | 1981 | 48.53% |
| 60m | perp_synchronized_clock | 4361 | 2380 | 1981 | 48.53% |
| 60m | combined_synchronized_clock | 4361 | 2328 | 2033 | 49.01% |
| 15m | perp_original_clock | 4361 | 2380 | 1981 | 47.82% |
| 15m | perp_synchronized_clock | 4361 | 2380 | 1981 | 47.82% |
| 15m | combined_synchronized_clock | 4361 | 2328 | 2033 | 47.08% |

## Data usability pilots

- Options: 1619 captures; usable 7d RR25 in 1414, usable 30d RR25 in 717; 1256 valid hourly changes.
- Liquidations: 3203 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4359}`.
- Exchange stress: 3240/3240 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2188}`. Ratings: `{"low": 2188}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
