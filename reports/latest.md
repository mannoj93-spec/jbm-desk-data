# JBM desk report — 2026-12-10 03:38Z
Window 2026-12-03 03:38Z → 2026-12-10 03:38Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-10 03:38Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-10 03:30Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-10 03:33Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-10 03:30Z | 8 min |
| snapshots | 2026-12-10 03:29Z | 9 min |
| 1-minute prices (BTC perp) | 2026-12-10 03:30Z | 8 min |
| Deribit options | 2026-12-10 03:29Z | 9 min |
| Hyperliquid account sample | 2026-12-10 03:30Z | 8 min |
| Hyperliquid enrichment | 2026-12-10 03:30Z | 8 min |
| OKX insurance fund | 2026-12-09 08:00Z | 1178 min |
| OKX liquidation orders | 2026-12-10 03:29Z | 9 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-10 03:33Z | 5 min |

## 1. Collection health
677 routine runs in window, by trigger: schedule 16, workflow_dispatch 661.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-03 03:38Z → 2026-12-10 03:38Z | `7,22,37,52 * * * *` | 670 | 16 (2%) | 667/670 slot intervals; 1 not yet assessed (after the input cutoff) | 0/677 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-10 03:28Z; report clock 2026-12-10 03:38Z: wall-clock lag 10 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 532.5, p90 781.0, max 862.1.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.4, max 44.5.
Runtime per routine run (s): median 119, p90 194, max 207; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3070, api.hyperliquid.xyz 10 across 677 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 677/677 | ok |
| binance_BTCUSDC | 677/677 | ok |
| binance_BTCUSDT | 677/677 | ok |
| binance_BTCUSD_PERP | 677/677 | ok |
| binance_coinm_prem | 677/677 | ok |
| binance_usdc_prem | 677/677 | ok |
| binance_usdt_prem | 677/677 | ok |
| bingx | 677/677 | ok |
| bitfinex_margin | 677/677 | ok |
| bitget_USDC | 677/677 | ok |
| bitget_USDT | 677/677 | ok |
| cross_binance_ETHUSDT | 677/677 | ok |
| cross_binance_SOLUSDT | 677/677 | ok |
| cross_hl_ETH | 677/677 | ok |
| cross_hl_SOL | 677/677 | ok |
| depth_binance_usdt | 677/677 | ok |
| depth_okx_usdt_swap | 677/677 | ok |
| deribit | 677/677 | ok |
| dydx | 677/677 | ok |
| gate | 677/677 | ok |
| hl_predicted_fundings | 676/677 | ok |
| htx | 677/677 | ok |
| hyperliquid | 677/677 | ok |
| kraken | 677/677 | ok |
| kucoin | 677/677 | ok |
| okx_BTC-USD-SWAP | 677/677 | ok |
| okx_BTC-USDT-SWAP | 677/677 | ok |
| paradex | 677/677 | ok |
| premium_parts | 677/677 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-10 00:00Z | 505 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-10 00:00Z | 505 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-10 03:00Z | 2625 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-10 03:20Z | 31497 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-10 03:00Z | 2623 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-10 03:20Z | 31481 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-10 02:00Z | 2625 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-10 03:20Z | 31497 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-10 03:00Z | 2625 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-10 03:20Z | 31497 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-10 03:00Z | 2625 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-10 03:20Z | 31496 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-10 02:00Z | 2600 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-10 00:00Z | 513 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-10 02:00Z | 4760 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-10 02:00Z | 4760 | 0 | 0 |

## 3. Forced-flow retention and revision
255237 distinct liquidation observations; 82 retained boundary probes.
- 2026-12-06 05:58Z: 1.0 days, 178 pages (observed source boundary).
- 2026-12-07 00:14Z: 1.0 days, 89 pages (observed source boundary).
- 2026-12-08 00:13Z: 0.99 days, 85 pages (observed source boundary).
- 2026-12-09 00:13Z: 1.0 days, 47 pages (observed source boundary).
- 2026-12-10 00:13Z: 0.98 days, 71 pages (observed source boundary).
Observed later revision after first live capture: n=57 active hours; mean 10.1%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 677 stored snapshots in 169 distinct hours from 2026-12-03 03:43Z to 2026-12-10 03:28Z; latest 974 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 677 stored snapshots in 169 distinct hours from 2026-12-03 03:43Z to 2026-12-10 03:28Z; latest 15 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10069 bars 2026-12-03 03:39Z → 2026-12-10 03:27Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10069 bars 2026-12-03 03:39Z → 2026-12-10 03:27Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10069 bars 2026-12-03 03:39Z → 2026-12-10 03:27Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10069 bars 2026-12-03 03:39Z → 2026-12-10 03:27Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10069 bars 2026-12-03 03:39Z → 2026-12-10 03:27Z; 0 missing minutes inside the span.
- Deribit options schema 2: 677 runs; latest 974 with OI, 112 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 677 snapshots; account checks by state ok_btc 16150, ok_flat 103194, ok_other 9286; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 402, ledger ok 1079, twap not_attempted 6, twap ok 5283.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 12 runs in window; latest 2026-12-10 03:33Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-07.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.98 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-09 13:28Z, over 90 minutes before this report.
- history deribit_dvol_1h: 677/677 routine run(s), 2026-12-03 03:43Z → 2026-12-10 03:28Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 677/677 routine run(s), 2026-12-03 03:43Z → 2026-12-10 03:28Z; latest: 4 rate-limited response(s)
- snapshot hl_predicted_fundings: 1/677 routine run(s), 2026-12-09 19:58Z; latest: RuntimeError: HTTP 429; deadline reached; absent from the latest run
- rate limit api.hyperliquid.xyz: 1/677 routine run(s), 2026-12-09 19:58Z; latest: 10 rate-limited response(s); absent from the latest run
- liquidations: 237/677 routine run(s), 2026-12-03 09:43Z → 2026-12-06 05:43Z; latest: deadline reached; absent from the latest run
- history binance_openInterestHist_5m: 7/677 routine run(s), 2026-12-05 00:43Z → 2026-12-05 01:58Z; latest: history did not advance despite overdue intervals; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
