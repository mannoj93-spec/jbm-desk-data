# Market studies

Generated 2027-01-01T14:03:41.456Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 413 | 250 | 250 |
| range | collecting (descriptive) | 413 | 232 | 226 |
| state | collecting (descriptive) | 1653 | 552 | 549 |
| paired | collecting (descriptive) | 6609 | 4496 | 4490 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.421775 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00487653 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00119783 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00215757 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.28% | 15.54% | 35.54% | 18.38% | 53.1346 | 1196.05 |
| ordinary/B2_10 | -14.59% | 14.58% | 33.26% | 16.89% | 33.4418 | 943.695 |
| ordinary/VOL_05 | -13.56% | 15.62% | 29.09% | 15.94% | 5.55198 | 105.785 |
| ordinary/VOL_10 | -14.14% | 16.12% | 31.76% | 16.57% | 3.44521 | 65.5761 |
| stressed/B2_05 | -17.00% | 15.54% | 35.54% | 18.94% | 53.2073 | 1999.16 |
| stressed/B2_10 | -15.06% | 14.57% | 33.27% | 17.24% | 33.4865 | 1452.44 |
| stressed/VOL_05 | -13.64% | 15.62% | 29.10% | 15.97% | 5.55549 | 192.112 |
| stressed/VOL_10 | -14.19% | 16.12% | 31.77% | 16.58% | 3.44972 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 74.34% | 0.0434604 |
| calibrated | 76.11% | 0.0496687 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4490 | 2445 | 2045 | 48.67% |
| 60m | perp_synchronized_clock | 4490 | 2445 | 2045 | 48.67% |
| 60m | combined_synchronized_clock | 4490 | 2382 | 2108 | 49.12% |
| 15m | perp_original_clock | 4490 | 2445 | 2045 | 48.02% |
| 15m | perp_synchronized_clock | 4490 | 2445 | 2045 | 48.02% |
| 15m | combined_synchronized_clock | 4490 | 2382 | 2108 | 47.10% |

## Data usability pilots

- Options: 1651 captures; usable 7d RR25 in 1433, usable 30d RR25 in 717; 1267 valid hourly changes.
- Liquidations: 3302 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4491}`.
- Exchange stress: 3305/3305 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2253}`. Ratings: `{"low": 2253}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
