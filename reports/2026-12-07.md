# JBM desk report — 2026-12-07 08:49Z
Window 2026-11-30 08:49Z → 2026-12-07 08:49Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-07 08:49Z by report-2.6.2-2026-10-19 (weekly report; desk range forecasts are scored hourly by range-score.yml and only summarised here). Input cutoff: 2026-12-07 08:45Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-06 20:54Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-07 08:45Z | 4 min |
| snapshots | 2026-12-07 08:44Z | 5 min |
| 1-minute prices (BTC perp) | 2026-12-07 08:45Z | 4 min |
| Deribit options | 2026-12-07 08:44Z | 5 min |
| Hyperliquid account sample | 2026-12-07 08:45Z | 4 min |
| Hyperliquid enrichment | 2026-12-07 08:45Z | 4 min |
| OKX insurance fund | 2026-12-07 08:30Z | 19 min |
| OKX liquidation orders | 2026-12-07 08:44Z | 5 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-06 20:54Z | 716 min |

## 1. Collection health
676 routine runs in window, by trigger: schedule 15, workflow_dispatch 661.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-11-30 08:49Z → 2026-12-07 08:49Z | `7,22,37,52 * * * *` | 671 | 15 (2%) | 670/671 slot intervals | 1/676 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-07 08:43Z; report clock 2026-12-07 08:49Z: wall-clock lag 6 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 532.5, p90 1136.9, max 1518.2.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.4, max 30.4.
Runtime per routine run (s): median 116, p90 194, max 207; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3061 across 676 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 676/676 | ok |
| binance_BTCUSDC | 676/676 | ok |
| binance_BTCUSDT | 676/676 | ok |
| binance_BTCUSD_PERP | 676/676 | ok |
| binance_coinm_prem | 676/676 | ok |
| binance_usdc_prem | 676/676 | ok |
| binance_usdt_prem | 676/676 | ok |
| bingx | 676/676 | ok |
| bitfinex_margin | 675/676 | ok |
| bitget_USDC | 675/676 | ok |
| bitget_USDT | 675/676 | ok |
| cross_binance_ETHUSDT | 676/676 | ok |
| cross_binance_SOLUSDT | 676/676 | ok |
| cross_hl_ETH | 676/676 | ok |
| cross_hl_SOL | 676/676 | ok |
| depth_binance_usdt | 676/676 | ok |
| depth_okx_usdt_swap | 676/676 | ok |
| deribit | 676/676 | ok |
| dydx | 676/676 | ok |
| gate | 676/676 | ok |
| hl_predicted_fundings | 676/676 | ok |
| htx | 676/676 | ok |
| hyperliquid | 676/676 | ok |
| kraken | 676/676 | ok |
| kucoin | 676/676 | ok |
| okx_BTC-USD-SWAP | 676/676 | ok |
| okx_BTC-USDT-SWAP | 676/676 | ok |
| paradex | 676/676 | ok |
| premium_parts | 676/676 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-07 08:00Z | 497 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-07 08:00Z | 497 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-07 08:00Z | 2558 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-07 08:35Z | 30696 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-07 08:00Z | 2556 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-07 08:35Z | 30680 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-07 07:00Z | 2558 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-07 08:35Z | 30696 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-07 08:00Z | 2558 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-07 08:35Z | 30696 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-07 08:00Z | 2558 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-07 08:35Z | 30695 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-07 07:00Z | 2533 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-07 08:00Z | 505 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-07 07:00Z | 4693 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-07 07:00Z | 4693 | 0 | 0 |

## 3. Forced-flow retention and revision
235942 distinct liquidation observations; 79 retained boundary probes.
- 2026-12-02 00:29Z: 1.0 days, 30 pages (observed source boundary).
- 2026-12-03 00:13Z: 0.98 days, 22 pages (observed source boundary).
- 2026-12-04 12:58Z: 1.0 days, 173 pages (observed source boundary).
- 2026-12-06 05:58Z: 1.0 days, 178 pages (observed source boundary).
- 2026-12-07 00:14Z: 1.0 days, 89 pages (observed source boundary).
Observed later revision after first live capture: n=33 active hours; mean 11.6%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 676 stored snapshots in 169 distinct hours from 2026-11-30 08:58Z to 2026-12-07 08:43Z; latest 979 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 676 stored snapshots in 169 distinct hours from 2026-11-30 08:58Z to 2026-12-07 08:43Z; latest 26 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10073 bars 2026-11-30 08:50Z → 2026-12-07 08:42Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10073 bars 2026-11-30 08:50Z → 2026-12-07 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10073 bars 2026-11-30 08:50Z → 2026-12-07 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10073 bars 2026-11-30 08:50Z → 2026-12-07 08:42Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10073 bars 2026-11-30 08:50Z → 2026-12-07 08:42Z; 0 missing minutes inside the span.
- Deribit options schema 2: 676 runs; latest 979 with OI, 137 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata refreshed.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 676 snapshots; account checks by state ok_btc 14924, ok_flat 103979, ok_other 9537; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 414, ledger ok 1090, twap not_attempted 13, twap ok 5243.
- OKX insurance fund rows: liquidation_balance_deposit 7, regular_update 93.
- Research lab: 10 runs in window; latest 2026-12-06 20:54Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Scored: 1142 total; 3 this report. Pending/retryable: 25. Late registrations: 0.
- range-rc1d-24h-20261206T0800Z: scored; forecast SHA-256 e712925053d7779b699ae947cada6231e45091e8b3bb248ee4cd2ac5ee6e4f96.
  - B2 range model range-11.1.0: realized ln(H/L) 0.10441; inside q10-q90: True; pinball q10/q50/q90 0.00594/0.01533/0.00331; |q50 - realized| 0.02790; |ln q50 - ln realized| 0.3109 (E2 primary); QLIKE 0.2405.
  - B0 persistence baseline: realized ln(H/L) 0.10441; inside q10-q90: True; pinball q10/q50/q90 0.00629/0.01381/0.00494; |q50 - realized| 0.02547; |ln q50 - ln realized| 0.2797 (E2 primary); QLIKE 0.1902.
- range-rc1d-4h-20261207T0400Z: scored; forecast SHA-256 3871f994ff49ec4db99952531cc87d7653d2cdc2d223f791e98da4c8be98e89c.
  - B2 range model range-11.1.0: realized ln(H/L) 0.02631; inside q10-q90: True; pinball q10/q50/q90 0.00084/0.00224/0.00359; |q50 - realized| 0.00592; |ln q50 - ln realized| 0.2030 (E2 primary); QLIKE 0.0723.
  - B0 persistence baseline: realized ln(H/L) 0.02631; inside q10-q90: True; pinball q10/q50/q90 0.00108/0.00167/0.00396; |q50 - realized| 0.00459; |ln q50 - ln realized| 0.1607 (E2 primary); QLIKE 0.0466.
- range-rc1d-72h-20261204T0800Z: scored; forecast SHA-256 7946efc1a3b6f4c1be9f68ce7d8aac1f807d8c64f9fba38dc3d475e7a6559cbb.
  - B2 range model range-11.1.0: realized ln(H/L) 0.25743; inside q10-q90: False; pinball q10/q50/q90 0.01949/0.07984/0.07308; |q50 - realized| 0.15492; |ln q50 - ln realized| 0.9208 (E2 primary); QLIKE 3.4655.
  - B0 persistence baseline: realized ln(H/L) 0.25743; inside q10-q90: False; pinball q10/q50/q90 0.02009/0.08153/0.06346; |q50 - realized| 0.15842; |ln q50 - ln realized| 0.9556 (E2 primary); QLIKE 3.8498.

## 5. Pre-registered research tests
Post-registration labels describe timing only. Custom test code can bypass context helpers; leakage, episode independence and causal validity require review.
No research tests completed successfully.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 1.0 days. This is not a guarantee of future availability.
- Review newly scored forecasts and retained evidence. A small sample is not calibration.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-07 04:23Z, over 90 minutes before this report.
- history deribit_dvol_1h: 676/676 routine run(s), 2026-11-30 08:58Z → 2026-12-07 08:43Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 676/676 routine run(s), 2026-11-30 08:58Z → 2026-12-07 08:43Z; latest: 5 rate-limited response(s)
- liquidations: 237/676 routine run(s), 2026-12-03 09:43Z → 2026-12-06 05:43Z; latest: deadline reached; absent from the latest run
- history binance_openInterestHist_5m: 7/676 routine run(s), 2026-12-05 00:43Z → 2026-12-05 01:58Z; latest: history did not advance despite overdue intervals; absent from the latest run
- snapshot bitfinex_margin: 1/676 routine run(s), 2026-12-02 04:13Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot bitget_USDC: 1/676 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- snapshot bitget_USDT: 1/676 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
