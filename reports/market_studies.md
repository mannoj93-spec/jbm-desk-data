# Market studies

Generated 2026-12-30T16:42:15.251Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 402 | 239 | 239 |
| range | collecting (descriptive) | 402 | 221 | 214 |
| state | collecting (descriptive) | 1607 | 527 | 525 |
| paired | collecting (descriptive) | 6427 | 4314 | 4309 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.247929 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00496032 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00121194 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00237874 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -16.55% | 15.29% | 35.84% | 18.38% | 52.8399 | 1167.35 |
| ordinary/B2_10 | -15.15% | 14.23% | 33.52% | 16.89% | 33.1752 | 923.702 |
| ordinary/VOL_05 | -13.90% | 15.23% | 29.09% | 15.94% | 5.68899 | 105.785 |
| ordinary/VOL_10 | -14.43% | 15.97% | 31.95% | 16.57% | 3.52902 | 65.5761 |
| stressed/B2_05 | -17.25% | 15.29% | 35.84% | 18.94% | 52.9121 | 1947.43 |
| stressed/B2_10 | -15.60% | 14.22% | 33.53% | 17.24% | 33.2204 | 1416.28 |
| stressed/VOL_05 | -13.98% | 15.22% | 29.09% | 15.97% | 5.69255 | 192.112 |
| stressed/VOL_10 | -14.48% | 15.97% | 31.95% | 16.58% | 3.53363 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 73.83% | 0.0429411 |
| calibrated | 74.77% | 0.0490717 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 4309 | 2352 | 1957 | 48.43% |
| 60m | perp_synchronized_clock | 4309 | 2352 | 1957 | 48.43% |
| 60m | combined_synchronized_clock | 4309 | 2300 | 2009 | 49.00% |
| 15m | perp_original_clock | 4309 | 2352 | 1957 | 47.83% |
| 15m | perp_synchronized_clock | 4309 | 2352 | 1957 | 47.83% |
| 15m | combined_synchronized_clock | 4309 | 2300 | 2009 | 47.13% |

## Data usability pilots

- Options: 1606 captures; usable 7d RR25 in 1411, usable 30d RR25 in 717; 1254 valid hourly changes.
- Liquidations: 3164 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 4307}`.
- Exchange stress: 3214/3214 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 2162}`. Ratings: `{"low": 2162}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
