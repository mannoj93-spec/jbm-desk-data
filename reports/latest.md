# JBM desk report — 2026-12-03 08:15Z
Window 2026-11-26 08:15Z → 2026-12-03 08:15Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-03 08:15Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-03 08:00Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-03 08:09Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-03 08:00Z | 14 min |
| snapshots | 2026-12-03 07:59Z | 15 min |
| 1-minute prices (BTC perp) | 2026-12-03 08:00Z | 15 min |
| Deribit options | 2026-12-03 07:59Z | 15 min |
| Hyperliquid account sample | 2026-12-03 08:00Z | 15 min |
| Hyperliquid enrichment | 2026-12-03 08:00Z | 15 min |
| OKX insurance fund | 2026-12-03 08:00Z | 14 min |
| OKX liquidation orders | 2026-12-03 07:59Z | 16 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-03 08:09Z | 6 min |

## 1. Collection health
674 routine runs in window, by trigger: schedule 17, workflow_dispatch 657.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-11-26 08:15Z → 2026-12-03 08:15Z | `7,22,37,52 * * * *` | 671 | 17 (3%) | 669/670 slot intervals; 1 not yet assessed (after the input cutoff) | 3/674 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-03 07:58Z; report clock 2026-12-03 08:15Z: wall-clock lag 17 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 525.2, p90 1124.0, max 1136.9.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.5, max 30.4.
Runtime per routine run (s): median 105, p90 117, max 170; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3069, api.hyperliquid.xyz 7 across 674 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 1.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 674/674 | ok |
| binance_BTCUSDC | 674/674 | ok |
| binance_BTCUSDT | 674/674 | ok |
| binance_BTCUSD_PERP | 674/674 | ok |
| binance_coinm_prem | 674/674 | ok |
| binance_usdc_prem | 674/674 | ok |
| binance_usdt_prem | 674/674 | ok |
| bingx | 674/674 | ok |
| bitfinex_margin | 673/674 | ok |
| bitget_USDC | 673/674 | ok |
| bitget_USDT | 673/674 | ok |
| cross_binance_ETHUSDT | 674/674 | ok |
| cross_binance_SOLUSDT | 674/674 | ok |
| cross_hl_ETH | 674/674 | ok |
| cross_hl_SOL | 674/674 | ok |
| depth_binance_usdt | 674/674 | ok |
| depth_okx_usdt_swap | 674/674 | ok |
| deribit | 672/674 | ok |
| dydx | 674/674 | ok |
| gate | 674/674 | ok |
| hl_predicted_fundings | 674/674 | ok |
| htx | 674/674 | ok |
| hyperliquid | 674/674 | ok |
| kraken | 674/674 | ok |
| kucoin | 674/674 | ok |
| okx_BTC-USD-SWAP | 674/674 | ok |
| okx_BTC-USDT-SWAP | 674/674 | ok |
| paradex | 674/674 | ok |
| premium_parts | 673/674 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-03 00:00Z | 484 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-03 00:00Z | 484 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-03 07:00Z | 2461 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-03 07:50Z | 29535 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-03 07:00Z | 2459 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-03 07:50Z | 29519 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-03 06:00Z | 2461 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-03 07:50Z | 29535 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-03 07:00Z | 2461 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-03 07:50Z | 29535 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-03 07:00Z | 2461 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-03 07:50Z | 29534 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-03 06:00Z | 2436 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-03 00:00Z | 492 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-03 06:00Z | 4596 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-03 06:00Z | 4596 | 0 | 0 |

## 3. Forced-flow retention and revision
181000 distinct liquidation observations; 76 retained boundary probes.
- 2026-11-29 00:13Z: 0.96 days, 12 pages (observed source boundary).
- 2026-11-30 00:13Z: 0.95 days, 27 pages (observed source boundary).
- 2026-12-01 00:13Z: 0.97 days, 38 pages (observed source boundary).
- 2026-12-02 00:29Z: 1.0 days, 30 pages (observed source boundary).
- 2026-12-03 00:13Z: 0.98 days, 22 pages (observed source boundary).
Observed later revision after first live capture: n=40 active hours; mean 12.0%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 672 stored snapshots in 168 distinct hours from 2026-11-26 08:28Z to 2026-12-03 07:58Z; latest 793 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 674 stored snapshots in 168 distinct hours from 2026-11-26 08:28Z to 2026-12-03 07:58Z; latest 23 BTC positions in top 190; 1 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10062 bars 2026-11-26 08:16Z → 2026-12-03 07:57Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10062 bars 2026-11-26 08:16Z → 2026-12-03 07:57Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10062 bars 2026-11-26 08:16Z → 2026-12-03 07:57Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10062 bars 2026-11-26 08:16Z → 2026-12-03 07:57Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10062 bars 2026-11-26 08:16Z → 2026-12-03 07:57Z; 0 missing minutes inside the span.
- Deribit options schema 2: 672 runs; latest 793 with OI, 151 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 167.
- Hyperliquid sample v2: 674 snapshots; account checks by state failed 1, ok_btc 13721, ok_flat 104427, ok_other 9911; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 371, ledger ok 1045, twap not_attempted 19, twap ok 5305.
- OKX insurance fund rows: liquidation_balance_deposit 7, regular_update 482.
- Research lab: 12 runs in window; latest 2026-12-03 08:09Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-11-30.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.98 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-02 18:35Z, over 90 minutes before this report.
- history deribit_dvol_1h: 674/674 routine run(s), 2026-11-26 08:28Z → 2026-12-03 07:58Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 672/674 routine run(s), 2026-11-26 08:28Z → 2026-12-03 07:58Z; latest: 5 rate-limited response(s)
- snapshot bitfinex_margin: 1/674 routine run(s), 2026-12-02 04:13Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot bitget_USDC: 1/674 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- snapshot bitget_USDT: 1/674 routine run(s), 2026-12-01 11:28Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- snapshot premium_parts: 1/674 routine run(s), 2026-11-28 04:13Z; latest: RuntimeError: deadline reached; absent from the latest run
- forward book hl_positions: 1/674 routine run(s), 2026-11-27 17:13Z; latest: degraded: 1/190 accounts failed, malformed or not attempted; absent from the latest run
- rate limit api.hyperliquid.xyz: 1/674 routine run(s), 2026-11-27 17:13Z; latest: 7 rate-limited response(s); absent from the latest run
- snapshot deribit: 2/674 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 2/674 routine run(s), 2026-11-27 09:13Z → 2026-11-27 09:28Z; latest: RuntimeError: HTTP 503; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
