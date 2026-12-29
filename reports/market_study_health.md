# Market study operational health

Generated 2026-12-29T17:24:25.946Z. Integrity: ok.

Operational diagnostics only; frozen study results and launch clocks are unchanged.
Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.

Paused: False

## Alerts
None.
- v1 verification: ok
- state_v2 verification: ok
- options_expiry verification: ok
- options_30d verification: ok
- immediate_books verification: ok
- source_quality verification: ok
- report_freshness verification: ok
- v1 published report: fresh; last successful refresh: 2026-12-29T17:23:39.140Z
- state_v2 published report: fresh; last successful refresh: 2026-12-29T17:23:55.153Z
- options_expiry published report: fresh; last successful refresh: 2026-12-29T17:23:56.262Z
- options_30d published report: fresh; last successful refresh: 2026-12-29T17:24:15.419Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 5/5 | 100.0% | 0 |
| range | 3/6 | 50.0% | 0 |
| state | 13/23 | 56.5% | 1 |
| paired | 93/94 | 98.9% | 0 |
| state_v2 | 22/23 | 95.7% | 0 |
| stress | 47/47 | 100.0% | 0 |
| liquidations | 92/92 | 100.0% | 0 |
| options capture | 23/23 | 100.0% | 0 |
| options usability rr25_7d | 22/23 | 95.7% | 1 |
| options usability rr25_30d | 23/23 | 100.0% | 0 |

turnover: scheduled 5; recorded 5; recorded on time 5; abstained 0; eligible 5. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 6; recorded 6; recorded on time 4; abstained 0; eligible 3. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 23; recorded 23; recorded on time 22; abstained 9; eligible 13. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 94; recorded 94; recorded on time 94; abstained 0; eligible 93. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 23; recorded 23; recorded on time 0; abstained 0; eligible 22. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: newer verified success; the current miss alert is cleared. Historical misses remain.

options: newer verified success; the current miss alert is cleared. Historical misses remain.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 226/387 | 1 |
| range | 215/388 | 0 |
| state | 500/1552 | 1 |
| paired | 4179/6208 | 2 |
| stress | 2091/3104 | 1 |
| liquidations | 4174/6208 | 4 |
| options | 601/1552 | 1 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- range: last-24h operational coverage below 80% (not a research threshold)
- state: 9/23 recorded closed opportunities abstained in 24h (>20%; operational warning only)
- state: last-24h operational coverage below 80% (not a research threshold)
- 3 retained source-quality incidents; affected score windows are listed without changing results

Paired study: 4216 scored forecasts; 3650 unique entries; 929 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 24 forecasts, 9 abstentions; 1 unavailable depth ages. Median/max age in minutes: 29.866666666666667 / 45.18333333333333.
- 8: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 45 min before T (limit 30)

State depth (since_deployment): 1553 forecasts, 523 abstentions; 507 unavailable depth ages. Median/max age in minutes: 30.025 / 45.85.
- 22: flow_per_depth: stale-depth: measured 31 min before T (limit 30)
- 493: flow_per_depth: stale-depth: measured 30 min before T (limit 30)
- 2: ret_15m_bp: stale-inputs: latest perp bar closed 47 min before T
- 2: rv_1h_bp: incomplete-or-stale
- 2: flow_per_depth: stale-inputs: latest perp bar closed 47 min before T
- 2: d_oi_1h_pct: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: oi_x_ret: stale-oi: newest usable OI stamp 55 min before T (limit 45)
- 2: flow_per_depth: stale-depth: measured 45 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 40 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 32 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 33 min before T (limit 30)
- 1: flow_per_depth: stale-depth: measured 44 min before T (limit 30)

State depth (state_v2_last_24h): 24 forecasts, 0 abstentions; 1 unavailable depth ages. Median/max age in minutes: 15.166666666666666 / 29.966666666666665.

Selected rr25_7d legs: 23 usable captures, 92 leg observations. Quote age median (ms): 4381.0; relative spread median: 0.0714285714285715. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 24 usable captures, 96 leg observations. Quote age median (ms): 4458.0; relative spread median: 0.04255319148936174. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 1015 scores reproduced.

State v2 evidence: 1015/1680 scored observations for the frozen minimum interval threshold; 6/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 12 usable / 192 attempted / 192 selected in 24h; median/p90 source lag (ms): 525.0 / 626.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
