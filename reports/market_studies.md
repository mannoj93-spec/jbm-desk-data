# Market studies

Generated 2027-01-01T02:33:26.880Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 410 | 247 | 247 |
| range | collecting (descriptive) | 410 | 229 | 223 |
| state | collecting (descriptive) | 1641 | 547 | 544 |
| paired | collecting (descriptive) | 6563 | 4450 | 4445 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.408039 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00483488 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00119302 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00223566 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.27% | 15.62% | 35.59% | 18.38% | 52.8577 | 1184.59 |
| ordinary/B2_10 | -14.62% | 14.66% | 33.31% | 16.89% | 33.1477 | 934.11 |
| ordinary/VOL_05 | -13.56% | 15.71% | 29.09% | 15.94% | 5.58843 | 105.785 |
| ordinary/VOL_10 | -14.14% | 16.22% | 31.81% | 16.57% | 3.46753 | 65.5761 |
| stressed/B2_05 | -16.99% | 15.63% | 35.59% | 18.94% | 52.9305 | 1978.5 |
| stressed/B2_10 | -15.08% | 14.65% | 33.32% | 17.24% | 33.1925 | 1435.1 |
| stressed/VOL_05 | -13.64% | 15.71% | 29.10% | 15.97% | 5.59196 | 192.112 |
| stressed/VOL_10 | -14.19% | 16.21% | 31.82% | 16.58% | 3.47207 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.99% | 0.0432926 |
| calibrated | 75.78% | 0.0494772 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4445 | 2420 | 2025 | 48.68% |
| 60m | perp_synchronized_clock | 4445 | 2420 | 2025 | 48.68% |
| 60m | combined_synchronized_clock | 4445 | 2361 | 2084 | 49.17% |
| 15m | perp_original_clock | 4445 | 2420 | 2025 | 47.98% |
| 15m | perp_synchronized_clock | 4445 | 2420 | 2025 | 47.98% |
| 15m | combined_synchronized_clock | 4445 | 2361 | 2084 | 47.14% |

## Data usability pilots

- Options: 1640 captures; usable 7d RR25 in 1422, usable 30d RR25 in 717; 1259 valid hourly changes.
- Liquidations: 3266 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4443}`.
- Exchange stress: 3282/3282 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2230}`. Ratings: `{"low": 2230}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
