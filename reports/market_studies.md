# Market studies

Generated 2026-12-24T08:03:57.341Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 364 | 200 | 200 |
| range | collecting (descriptive) | 364 | 189 | 184 |
| state | collecting (descriptive) | 1455 | 445 | 441 |
| paired | collecting (descriptive) | 5817 | 3705 | 3700 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | 0.0079352 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00407622 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00169368 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00288851 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -17.16% | 15.66% | 36.74% | 18.38% | 52.9955 | 1089.34 |
| ordinary/B2_10 | -15.88% | 14.24% | 33.98% | 16.89% | 33.0083 | 857.11 |
| ordinary/VOL_05 | -14.55% | 15.95% | 29.90% | 15.94% | 5.76624 | 98.0562 |
| ordinary/VOL_10 | -15.10% | 16.56% | 32.74% | 16.57% | 3.85511 | 65.5761 |
| stressed/B2_05 | -17.80% | 15.67% | 36.75% | 18.94% | 53.0601 | 1806.73 |
| stressed/B2_10 | -16.28% | 14.22% | 33.98% | 17.24% | 33.0527 | 1305.5 |
| stressed/VOL_05 | -14.62% | 15.94% | 29.90% | 15.97% | 5.76973 | 178.068 |
| stressed/VOL_10 | -15.14% | 16.56% | 32.75% | 16.58% | 3.86013 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 71.20% | 0.0415327 |
| calibrated | 73.37% | 0.0475969 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3700 | 2061 | 1639 | 48.33% |
| 60m | perp_synchronized_clock | 3700 | 2061 | 1639 | 48.33% |
| 60m | combined_synchronized_clock | 3700 | 2014 | 1686 | 49.06% |
| 15m | perp_original_clock | 3700 | 2061 | 1639 | 48.03% |
| 15m | perp_synchronized_clock | 3700 | 2061 | 1639 | 48.03% |
| 15m | combined_synchronized_clock | 3700 | 2014 | 1686 | 47.32% |

## Data usability pilots

- Options: 1453 captures; usable 7d RR25 in 1268, usable 30d RR25 in 596; 1141 valid hourly changes.
- Liquidations: 2708 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 2078, "ok": 3699}`.
- Exchange stress: 2909/2909 scheduled records. Capture states: `{"late-capture": 1, "missed": 1051, "ok": 1857}`. Ratings: `{"low": 1857}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
