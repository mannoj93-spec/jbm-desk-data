# JBM desk report — 2026-12-19 05:48Z
Window 2026-12-12 05:48Z → 2026-12-19 05:48Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-19 05:48Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-19 05:30Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-19 05:42Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-19 05:30Z | 18 min |
| snapshots | 2026-12-19 05:29Z | 19 min |
| 1-minute prices (BTC perp) | 2026-12-19 05:30Z | 18 min |
| Deribit options | 2026-12-19 05:29Z | 19 min |
| Hyperliquid account sample | 2026-12-19 05:30Z | 18 min |
| Hyperliquid enrichment | 2026-12-19 05:30Z | 18 min |
| OKX insurance fund | 2026-12-18 08:01Z | 1307 min |
| OKX liquidation orders | 2026-12-19 05:29Z | 19 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-19 05:42Z | 6 min |

## 1. Collection health
677 routine runs in window, by trigger: schedule 18, workflow_dispatch 659.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-12 05:48Z → 2026-12-19 05:48Z | `7,22,37,52 * * * *` | 671 | 18 (3%) | 669/670 slot intervals; 1 not yet assessed (after the input cutoff) | 3/677 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-19 05:28Z; report clock 2026-12-19 05:48Z: wall-clock lag 19 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 407.1, p90 928.4, max 1285.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.5, max 25.7.
Runtime per routine run (s): median 108, p90 118, max 154; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3048 across 677 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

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
| deribit | 674/677 | ok |
| dydx | 677/677 | ok |
| gate | 677/677 | ok |
| hl_predicted_fundings | 677/677 | ok |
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
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-19 00:00Z | 532 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-19 00:00Z | 532 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-19 05:00Z | 2843 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-19 05:20Z | 34113 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-19 05:00Z | 2841 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-19 05:20Z | 34097 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-19 04:00Z | 2843 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-19 05:20Z | 34113 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-19 05:00Z | 2843 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-19 05:20Z | 34113 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-19 05:00Z | 2843 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-19 05:20Z | 34112 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-19 04:00Z | 2818 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-19 00:00Z | 540 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-19 04:00Z | 4978 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-19 04:00Z | 4978 | 0 | 0 |

## 3. Forced-flow retention and revision
296587 distinct liquidation observations; 91 retained boundary probes.
- 2026-12-15 00:13Z: 1.0 days, 40 pages (observed source boundary).
- 2026-12-16 00:13Z: 0.97 days, 63 pages (observed source boundary).
- 2026-12-17 00:13Z: 1.0 days, 58 pages (observed source boundary).
- 2026-12-18 00:13Z: 1.0 days, 47 pages (observed source boundary).
- 2026-12-19 00:15Z: 0.99 days, 45 pages (observed source boundary).
Observed later revision after first live capture: n=77 active hours; mean 8.6%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 674 stored snapshots in 169 distinct hours from 2026-12-12 05:58Z to 2026-12-19 05:28Z; latest 904 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 677 stored snapshots in 169 distinct hours from 2026-12-12 05:58Z to 2026-12-19 05:28Z; latest 20 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10059 bars 2026-12-12 05:49Z → 2026-12-19 05:27Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10059 bars 2026-12-12 05:49Z → 2026-12-19 05:27Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10059 bars 2026-12-12 05:49Z → 2026-12-19 05:27Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10059 bars 2026-12-12 05:49Z → 2026-12-19 05:27Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10059 bars 2026-12-12 05:49Z → 2026-12-19 05:27Z; 0 missing minutes inside the span.
- Deribit options schema 2: 674 runs; latest 904 with OI, 110 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 677 snapshots; account checks by state ok_btc 16072, ok_flat 103227, ok_other 9331; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 396, ledger ok 1073, twap not_attempted 3, twap ok 5298.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 14 runs in window; latest 2026-12-19 05:42Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-14.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.99 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-19 02:33Z, over 90 minutes before this report.
- history deribit_dvol_1h: 677/677 routine run(s), 2026-12-12 05:58Z → 2026-12-19 05:28Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 674/677 routine run(s), 2026-12-12 05:58Z → 2026-12-19 05:28Z; latest: 5 rate-limited response(s)
- snapshot deribit: 3/677 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- forward book deribit_options: 3/677 routine run(s), 2026-12-15 09:14Z → 2026-12-15 09:43Z; latest: RuntimeError: HTTP 503; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
