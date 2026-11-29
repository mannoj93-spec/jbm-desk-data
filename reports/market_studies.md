# Market studies

Generated 2026-11-29T07:17:56.955Z. Paper research only. Missing outcomes are never zero.

| Study | Status | Scheduled | On-time published | Scored / executed |
|---|---|---:|---:|---:|
| turnover | collecting (descriptive) | 213 | 176 | 176 |
| range | collecting (descriptive) | 213 | 168 | 162 |
| state | collecting (descriptive) | 854 | 409 | 408 |
| paired | collecting (descriptive) | 3414 | 3316 | 3311 |

## Primary comparisons

Turnover: higher is better. Range and probability scores: lower is better. A dash means unavailable, not zero.

| Study | Paired difference | 90% block interval | First verified launch |
|---|---:|---|---|
| turnover | -0.355754 | — (insufficient blocks) | 2026-10-24T21:12:42.213Z |
| range | 0.00402973 | — (insufficient blocks) | 2026-10-26T04:19:34.052Z |
| state | 0.00156146 | — (insufficient blocks) | 2026-10-24T21:12:41.518Z |
| paired | -0.00188765 | — (insufficient blocks) | 2026-10-24T18:31:17.940Z |

## Turnover accounts

Returns, costs and turnover below cover closed intervals. Each latest trade opens a still-pending interval.

| Scenario / arm | Net return | Annualized risk | Exposure | Drawdown | Annual turnover | Costs (USDT) |
|---|---:|---:|---:|---:|---:|---:|
| ordinary/B2_05 | -12.38% | 15.65% | 44.03% | 13.92% | 85.1502 | 1045.52 |
| ordinary/B2_10 | -11.97% | 14.30% | 42.65% | 13.13% | 53.8018 | 836.707 |
| ordinary/VOL_05 | -10.14% | 16.27% | 34.51% | 11.99% | 9.76352 | 98.0562 |
| ordinary/VOL_10 | -9.89% | 16.66% | 36.43% | 11.91% | 6.52367 | 65.5761 |
| stressed/B2_05 | -13.01% | 15.65% | 44.04% | 14.39% | 85.2438 | 1727.65 |
| stressed/B2_10 | -12.37% | 14.28% | 42.65% | 13.45% | 53.8713 | 1268.57 |
| stressed/VOL_05 | -10.21% | 16.26% | 34.52% | 12.02% | 9.76927 | 178.068 |
| stressed/VOL_10 | -9.94% | 16.66% | 36.44% | 11.93% | 6.53213 | 119.284 |

## Range calibration

| Arm | 80% interval coverage | Mean interval width (ln H/L) |
|---|---:|---:|
| control | 70.37% | 0.0402401 |
| calibrated | 72.84% | 0.0451412 |

## Paired-flow direction checks

Conditional hit rates exclude neutral signals. Scored and neutral counts stay visible; scheduled coverage is above.

| Horizon | Arm | Scored | Directional | Neutral | Conditional hit rate |
|---|---|---:|---:|---:|---:|
| 60m | perp_original_clock | 3311 | 1867 | 1444 | 48.47% |
| 60m | perp_synchronized_clock | 3311 | 1867 | 1444 | 48.47% |
| 60m | combined_synchronized_clock | 3311 | 1831 | 1480 | 48.88% |
| 15m | perp_original_clock | 3311 | 1867 | 1444 | 48.69% |
| 15m | perp_synchronized_clock | 3311 | 1867 | 1444 | 48.69% |
| 15m | combined_synchronized_clock | 3311 | 1831 | 1480 | 47.62% |

## Data usability pilots

- Options: 853 captures; usable 7d RR25 in 742, usable 30d RR25 in 413; 677 valid hourly changes.
- Liquidations: 2439 comparable first/later vintage pairs; 0 direction changes. Capture states: `{"coverage-unknown": 14, "missed": 66, "ok": 3307}`.
- Exchange stress: 1707/1707 scheduled records. Capture states: `{"missed": 45, "ok": 1662}`. Ratings: `{"low": 1662}`.

These pilots measure availability and revisions; they are not predictive evidence. Unknown source coverage is never zero activity.

The JSON companion retains all exclusions, model comparisons, clock comparisons, insurance variation and per-expiry detail.
A registration is not a launch. Launch dates require verified on-time forecasts or a verified paper execution.
No study is promoted automatically. See [the frozen rules and checkpoints](../docs/MARKET_STUDIES.md).
