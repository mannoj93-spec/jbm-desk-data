# Market study operational health

Generated 2026-12-22T19:50:09.352Z. Integrity: ok.

Operational diagnostics only; frozen study results and launch clocks are unchanged.
Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.

Paused: False

## Alerts
- state: 24 consecutive closed opportunities missed
- v1 verification: ok
- state_v2 verification: ok
- options_expiry verification: ok
- options_30d verification: ok
- immediate_books verification: ok
- source_quality verification: ok
- report_freshness verification: ok
- v1 published report: fresh; last successful refresh: 2026-12-22T19:49:33.120Z
- state_v2 published report: fresh; last successful refresh: 2026-12-22T19:49:46.009Z
- options_expiry published report: fresh; last successful refresh: 2026-12-22T19:49:46.799Z
- options_30d published report: fresh; last successful refresh: 2026-12-22T19:50:01.605Z

## Coverage

| Program | Successful / due | Coverage | Consecutive misses |
|---|---:|---:|---:|
| turnover | 5/6 | 83.3% | 0 |
| range | 4/6 | 66.7% | 0 |
| state | 0/24 | 0.0% | 24 |
| paired | 79/94 | 84.0% | 0 |
| state_v2 | 20/24 | 83.3% | 0 |
| stress | 39/47 | 83.0% | 0 |
| liquidations | 80/96 | 83.3% | 0 |
| options capture | 23/23 | 100.0% | 0 |
| options usability rr25_7d | 21/23 | 91.3% | 1 |
| options usability rr25_30d | 23/23 | 100.0% | 0 |

turnover: scheduled 6; recorded 6; recorded on time 5; abstained 0; eligible 5. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

range: scheduled 6; recorded 6; recorded on time 4; abstained 0; eligible 4. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state: scheduled 24; recorded 24; recorded on time 20; abstained 0; eligible 0. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

paired: scheduled 94; recorded 94; recorded on time 80; abstained 0; eligible 79. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

state_v2: scheduled 24; recorded 24; recorded on time 0; abstained 0; eligible 20. Abstention rate uses recorded closed opportunities; scheduled research denominators are unchanged.

options: newer verified success; the current miss alert is cleared. Historical misses remain.

## Since recovery deployment

Study recovery deployment (PR #53), 2026-10-26T00:58:03Z; commit `d03301c59ec95502e716faf06502c875298a2866`.
Fixed operational comparison by opportunity time, not a reset of research history.

| Program | Successful / closed | Additional successes awaiting closure |
|---|---:|---:|
| turnover | 185/346 | 0 |
| range | 181/346 | 0 |
| state | 409/1387 | 0 |
| paired | 3518/5546 | 2 |
| stress | 1760/2773 | 1 |
| liquidations | 3514/5548 | 0 |
| options | 475/1386 | 1 |

Primary external timer credential: expiry unknown; rotation check unknown. Status only, from docs/acceptance/timer.json; the credential is never read here.

## Diagnostics

Training readiness, per-opportunity reasons and source confirmations, publication delays, pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in [the JSON report](market_study_health.json).

Warnings:
- range: last-24h operational coverage below 80% (not a research threshold)
- state: last-24h operational coverage below 80% (not a research threshold)
- 3 retained source-quality incidents; affected score windows are listed without changing results

Paired study: 3555 scored forecasts; 3089 unique entries; 789 windows in the largest disjoint subset. These are not independent-sample counts.
Sensitivity only: average within each shared entry, then across entries. Overlapping windows remain dependent; no new primary, interval or support claim. Equal minute entry clocks cannot establish a subminute execution or latency advantage.

State depth (last_24h): 24 forecasts, 0 abstentions; 4 unavailable depth ages. Median/max age in minutes: 30.008333333333333 / 30.283333333333335.

State depth (since_deployment): 1387 forecasts, 454 abstentions; 506 unavailable depth ages. Median/max age in minutes: 30.216666666666665 / 45.85.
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

State depth (state_v2_last_24h): 24 forecasts, 0 abstentions; 4 unavailable depth ages. Median/max age in minutes: 15.25 / 29.966666666666665.

Selected rr25_7d legs: 22 usable captures, 88 leg observations. Quote age median (ms): 4956.5; relative spread median: 0.06451612903225812. Repeated legs and horizons are dependent; missing sizes stay unavailable.

Selected rr25_30d legs: 24 usable captures, 96 leg observations. Quote age median (ms): 4956.5; relative spread median: 0.03703703703703707. Repeated legs and horizons are dependent; missing sizes stay unavailable.

State v2 numerical replay: verified, 852 scores reproduced.

State v2 evidence: 852/1680 scored observations for the frozen minimum interval threshold; 5/10 block equivalents. Scheduled review: 2027-04-25T00:00:00.000Z. Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.

Immediate selected books: 13 usable / 192 attempted / 192 selected in 24h; median/p90 source lag (ms): 445 / 594.
Immediate collector diagnostic, separate from both prospective pilots. Missing and budget-skipped captures are explicit; later sizes never replace original quotes.

## Source quality

Zero trades and a flat last price are a source-quality anomaly, not proof of an exchange outage. Overlapping windows are not independent. Frozen scores and input eligibility remain unchanged.
- binance_klines_1m_BTCUSDT_perp: 36 flat zero-trade minutes; recovered; 26 overlapping score windows (including dependent arms). Incident binance_klines_1m_BTCUSDT_perp-1793059320000; cross-feed differences in bp: {'spot': 27.71648511836311, 'mark': 23.96204444522043}.
- binance_klines_1m_ETHUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_ETHUSDT_perp-1793059320000; cross-feed differences in bp: {}.
- binance_klines_1m_SOLUSDT_perp: 36 flat zero-trade minutes; recovered; 0 overlapping score windows (including dependent arms). Incident binance_klines_1m_SOLUSDT_perp-1793059320000; cross-feed differences in bp: {}.

Separate options expiry pilot: active. [Prospective feasibility report](options_expiry_pilot.md).

Separate 30-day maturity pilot: active. [Report](options_30d_pilot.md).
