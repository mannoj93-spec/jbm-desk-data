# Market studies

Generated 2027-01-01T00:43:54.328Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 410 | 247 | 247 |
| range | collecting (descriptive) | 410 | 229 | 222 |
| state | collecting (descriptive) | 1639 | 545 | 543 |
| paired | collecting (descriptive) | 6555 | 4442 | 4437 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.408039 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00482075 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121319 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00216926 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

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
| control | 73.87% | 0.0432174 |
| calibrated | 75.68% | 0.0493939 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4437 | 2416 | 2021 | 48.76% |
| 60m | perp_synchronized_clock | 4437 | 2416 | 2021 | 48.76% |
| 60m | combined_synchronized_clock | 4437 | 2358 | 2079 | 49.24% |
| 15m | perp_original_clock | 4437 | 2416 | 2021 | 48.01% |
| 15m | perp_synchronized_clock | 4437 | 2416 | 2021 | 48.01% |
| 15m | combined_synchronized_clock | 4437 | 2358 | 2079 | 47.16% |

## Data usability pilots

- Options: 1638 captures; usable 7d RR25 in 1420, usable 30d RR25 in 717; 1259 valid hourly changes.
- Liquidations: 3260 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4435}`.
- Exchange stress: 3278/3278 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2226}`. Ratings: `{"low": 2226}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
