# JBM desk report — 2026-12-17 13:53Z
Window 2026-12-10 13:53Z → 2026-12-17 13:53Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-17 13:53Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-17 13:30Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-17 13:43Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-17 13:30Z | 23 min |
| snapshots | 2026-12-17 13:29Z | 24 min |
| 1-minute prices (BTC perp) | 2026-12-17 13:30Z | 23 min |
| Deribit options | 2026-12-17 13:29Z | 24 min |
| Hyperliquid account sample | 2026-12-17 13:30Z | 23 min |
| Hyperliquid enrichment | 2026-12-17 13:30Z | 23 min |
| OKX insurance fund | 2026-12-17 08:03Z | 350 min |
| OKX liquidation orders | 2026-12-17 13:29Z | 24 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-17 13:43Z | 10 min |

## 1. Collection health
674 routine runs in window, by trigger: schedule 13, workflow_dispatch 661.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-10 13:53Z → 2026-12-17 13:53Z | `7,22,37,52 * * * *` | 670 | 13 (2%) | 667/669 slot intervals; 2 not yet assessed (after the input cutoff) | 4/674 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-17 13:28Z; report clock 2026-12-17 13:53Z: wall-clock lag 25 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 842.1, p90 1178.0, max 1285.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.5, max 29.4.
Runtime per routine run (s): median 108, p90 118, max 154; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3045 across 674 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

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
| bitfinex_margin | 674/674 | ok |
| bitget_USDC | 673/674 | ok |
| bitget_USDT | 674/674 | ok |
| cross_binance_ETHUSDT | 674/674 | ok |
| cross_binance_SOLUSDT | 674/674 | ok |
| cross_hl_ETH | 674/674 | ok |
| cross_hl_SOL | 674/674 | ok |
| depth_binance_usdt | 674/674 | ok |
| depth_okx_usdt_swap | 674/674 | ok |
| deribit | 671/674 | ok |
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
| premium_parts | 674/674 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-17 08:00Z | 527 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-17 08:00Z | 527 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-17 13:00Z | 2803 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-17 13:20Z | 33633 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-17 13:00Z | 2801 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-17 13:20Z | 33617 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-17 12:00Z | 2803 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-17 13:20Z | 33633 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-17 13:00Z | 2803 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-17 13:20Z | 33633 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-17 13:00Z | 2803 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-17 13:20Z | 33632 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-17 12:00Z | 2778 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-17 08:00Z | 535 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-17 12:00Z | 4938 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-17 12:00Z | 4938 | 0 | 0 |

## 3. Forced-flow retention and revision
288098 distinct liquidation observations; 89 retained boundary probes.
- 2026-12-13 00:13Z: 0.98 days, 18 pages (observed source boundary).
- 2026-12-14 00:13Z: 1.0 days, 21 pages (observed source boundary).
- 2026-12-15 00:13Z: 1.0 days, 40 pages (observed source boundary).
- 2026-12-16 00:13Z: 0.97 days, 63 pages (observed source boundary).
- 2026-12-17 00:13Z: 1.0 days, 58 pages (observed source boundary).
Observed later revision after first live capture: n=71 active hours; mean 8.7%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 671 stored snapshots in 168 distinct hours from 2026-12-10 14:00Z to 2026-12-17 13:28Z; latest 908 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 674 stored snapshots in 168 distinct hours from 2026-12-10 14:00Z to 2026-12-17 13:28Z; latest 22 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10054 bars 2026-12-10 13:54Z → 2026-12-17 13:27Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10054 bars 2026-12-10 13:54Z → 2026-12-17 13:27Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10054 bars 2026-12-10 13:54Z → 2026-12-17 13:27Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10054 bars 2026-12-10 13:54Z → 2026-12-17 13:27Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10054 bars 2026-12-10 13:54Z → 2026-12-17 13:27Z; 0 missing minutes inside the span.
- Deribit options schema 2: 671 runs; latest 908 with OI, 146 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 674 snapshots; account checks by state ok_btc 15804, ok_flat 102924, ok_other 9332; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 365, ledger ok 1039, twap not_attempted 2, twap ok 5334.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 11 runs in window; latest 2026-12-17 13:43Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-14.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 1.0 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-17 08:56Z, over 90 minutes before this report.
- history deribit_dvol_1h: 674/674 routine run(s), 2026-12-10 14:00Z → 2026-12-17 13:28Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 671/674 routine run(s), 2026-12-10 14:00Z → 2026-12-17 13:28Z; latest: 5 rate-limited response(s)
- snapshot deribit: 3/674 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 3/674 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; absent from the latest run
- snapshot bitget_USDC: 1/674 routine run(s), 2026-12-11 00:58Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
