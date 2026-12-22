# Market study operational health

Generated 2026-12-22T00:05:35.472Z. Integrity: ok.

Operational diagnostics only; frozen study results and launch clocks are unchanged.
Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.

Paused: False

## Alerts
- turnover: 5 consecutive closed opportunities missed
- range: 5 consecutive closed opportunities missed
- state: 23 consecutive closed opportunities missed
- v1 verification: ok
- state_v2 verification: ok
- options_expiry verification: ok
- options_30d verification: ok
- immediate_books verification: ok
- source_quality verification: ok
- report_freshness verification: ok
- v1 published report: fresh; last successful refresh: 2026-12-22T00:05:03.880Z
- state_v2 published report: fresh; last successful refresh: 2026-12-22T00:05:15.307Z
- options_expiry published report: fresh; last successful refresh: 2026-12-22T00:05:16.004Z
- options_30d published report: fresh; last successful refresh: 2026-12-22T00:05:28.873Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 0/5 | 0.0% | 5 |
| range | 0/5 | 0.0% | 5 |
| state | 0/23 | 0.0% | 23 |
| paired | 0/94 | 0.0% | 94 |
| state_v2 | 0/23 | 0.0% | 23 |
| stress | 0/47 | 0.0% | 47 |
| liquidations | 0/92 | 0.0% | 23 |
| options capture | 23/23 | 100.0% | 0 |
| options usability rr25_7d | 23/23 | 100.0% | 0 |
| options usability rr25_30d | 23/23 | 100.0% | 0 |

turnover: scheduled 5; recorded 5; recorded on time 0; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 5; recorded 5; recorded on time 0; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 23; recorded 23; recorded on time 0; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 94; recorded 94; recorded on time 1; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 23; recorded 23; recorded on time 0; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: newer verified success; the current miss alert is cleared. Historical misses remain.

state_v2: newer verified success; the current miss alert is cleared. Historical misses remain.

stress: newer verified success; the current miss alert is cleared. Historical misses remain.

liquidations: newer verified success; the current miss alert is cleared. Historical misses remain.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 180/341 | 0 |
| range | 177/341 | 0 |
| state | 409/1367 | 0 |
| paired | 3439/5467 | 2 |
| stress | 1721/2734 | 1 |
| liquidations | 3434/5468 | 4 |
| options | 458/1367 | 0 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- turnover: last-24h operational coverage below 80% (not a research threshold)
- range: last-24h operational coverage below 80% (not a research threshold)
- state: last-24h operational coverage below 80% (not a research threshold)
- paired: last-24h operational coverage below 80% (not a research threshold)
- 3 retained source-quality incidents; affected score windows are listed without changing results

Paired study: 3479 scored forecasts; 3024 unique entries; 772 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 24 forecasts, 0 abstentions; 23 unavailable depth ages. Median/max age in minutes: 30.216666666666665 / 30.216666666666665.

State depth (since_deployment): 1368 forecasts, 454 abstentions; 506 unavailable depth ages. Median/max age in minutes: 30.3 / 45.85.
- 21: flow_per_depth: stale-depth: measured 31 min before T (limit 30)
- 427: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 2: ret_15m_bp: stale-inputs: latest perp bar closed 47 min before T
- 2: rv_1h_bp: incomplete-or-stale
- 2: flow_per_depth: stale-inputs: latest perp bar closed 47 min before T
- 2: d_oi_1h_pct: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: oi_x_ret: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 1: flow_per_depth: stale-depth: measured 45 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 40 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 32 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 33 min before T (limit 30)

State depth (state_v2_last_24h): 24 forecasts, 0 abstentions; 23 unavailable depth ages. Median/max age in minutes: 15.033333333333333 / 15.033333333333333.

Selected rr25_7d legs: 24 usable captures, 96 leg observations. Quote age median (ms): 4635.0; relative spread median: 0.05643879173290943. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 24 usable captures, 96 leg observations. Quote age median (ms): 4636.0; relative spread median: 0.0354010025062657. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 836 scores reproduced.

State v2 evidence: 836/1680 scored observations for the frozen minimum interval threshold; 4/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 14 usable / 192 attempted / 192 selected in 24h; median/p90 source lag (ms): 399.5 / 599.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
