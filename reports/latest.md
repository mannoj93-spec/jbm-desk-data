# JBM desk report — 2026-12-26 06:45Z
Window 2026-12-19 06:45Z → 2026-12-26 06:45Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-26 06:45Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-26 06:30Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-26 06:34Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-26 06:30Z | 15 min |
| snapshots | 2026-12-26 06:29Z | 16 min |
| 1-minute prices (BTC perp) | 2026-12-26 06:30Z | 15 min |
| Deribit options | 2026-12-26 06:29Z | 16 min |
| Hyperliquid account sample | 2026-12-26 06:30Z | 15 min |
| Hyperliquid enrichment | 2026-12-26 06:30Z | 15 min |
| OKX insurance fund | 2026-12-25 08:00Z | 1365 min |
| OKX liquidation orders | 2026-12-26 05:17Z | 89 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-26 06:34Z | 11 min |

## 1. Collection health
675 routine runs in window, by trigger: schedule 31, workflow_dispatch 644.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-19 06:45Z → 2026-12-26 06:45Z | `7,22,37,52 * * * *` | 671 | 31 (5%) | 664/670 slot intervals; 1 not yet assessed (after the input cutoff) | 2/675 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-26 06:29Z; report clock 2026-12-26 06:45Z: wall-clock lag 17 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 339.8, p90 461.0, max 579.3.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 17.4, max 29.6.
Runtime per routine run (s): median 107, p90 116, max 148; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3089, api.hyperliquid.xyz 5 across 675 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 0.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 675/675 | ok |
| binance_BTCUSDC | 675/675 | ok |
| binance_BTCUSDT | 675/675 | ok |
| binance_BTCUSD_PERP | 675/675 | ok |
| binance_coinm_prem | 675/675 | ok |
| binance_usdc_prem | 675/675 | ok |
| binance_usdt_prem | 675/675 | ok |
| bingx | 675/675 | ok |
| bitfinex_margin | 675/675 | ok |
| bitget_USDC | 675/675 | ok |
| bitget_USDT | 675/675 | ok |
| cross_binance_ETHUSDT | 675/675 | ok |
| cross_binance_SOLUSDT | 675/675 | ok |
| cross_hl_ETH | 675/675 | ok |
| cross_hl_SOL | 675/675 | ok |
| depth_binance_usdt | 675/675 | ok |
| depth_okx_usdt_swap | 675/675 | ok |
| deribit | 675/675 | ok |
| dydx | 675/675 | ok |
| gate | 675/675 | ok |
| hl_predicted_fundings | 675/675 | ok |
| htx | 673/675 | ok |
| hyperliquid | 675/675 | ok |
| kraken | 675/675 | ok |
| kucoin | 675/675 | ok |
| okx_BTC-USD-SWAP | 675/675 | ok |
| okx_BTC-USDT-SWAP | 675/675 | ok |
| paradex | 675/675 | ok |
| premium_parts | 671/675 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-26 00:00Z | 553 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-26 00:00Z | 553 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-26 06:00Z | 3012 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-26 06:20Z | 36141 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-26 06:00Z | 3010 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-26 06:20Z | 36125 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-26 05:00Z | 3012 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-26 06:20Z | 36141 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-26 06:00Z | 3012 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-26 06:20Z | 36141 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-26 06:00Z | 3012 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-26 06:20Z | 36140 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-26 05:00Z | 2987 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-26 00:00Z | 561 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-26 05:00Z | 5147 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-26 05:00Z | 5147 | 0 | 0 |

## 3. Forced-flow retention and revision
319370 distinct liquidation observations; 98 retained boundary probes.
- 2026-12-22 00:07Z: 0.99 days, 28 pages (observed source boundary).
- 2026-12-23 00:14Z: 0.99 days, 51 pages (observed source boundary).
- 2026-12-24 00:12Z: 1.0 days, 28 pages (observed source boundary).
- 2026-12-25 00:13Z: 0.97 days, 44 pages (observed source boundary).
- 2026-12-26 00:17Z: 0.98 days, 28 pages (observed source boundary).
Observed later revision after first live capture: n=63 active hours; mean 9.6%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 675 stored snapshots in 169 distinct hours from 2026-12-19 06:59Z to 2026-12-26 06:29Z; latest 819 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 675 stored snapshots in 169 distinct hours from 2026-12-19 06:59Z to 2026-12-26 06:29Z; latest 25 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10063 bars 2026-12-19 06:46Z → 2026-12-26 06:28Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10063 bars 2026-12-19 06:46Z → 2026-12-26 06:28Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10063 bars 2026-12-19 06:46Z → 2026-12-26 06:28Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10063 bars 2026-12-19 06:46Z → 2026-12-26 06:28Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10063 bars 2026-12-19 06:46Z → 2026-12-26 06:28Z; 0 missing minutes inside the span.
- Deribit options schema 2: 675 runs; latest 819 with OI, 143 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata refreshed.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 675 snapshots; account checks by state ok_btc 15950, ok_flat 103127, ok_other 9173; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 360, ledger ok 1035, twap not_attempted 3, twap ok 5352.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 19 runs in window; latest 2026-12-26 06:34Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-21.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.98 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-26 02:23Z, over 90 minutes before this report.
- history deribit_dvol_1h: 675/675 routine run(s), 2026-12-19 06:59Z → 2026-12-26 06:29Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 675/675 routine run(s), 2026-12-19 06:59Z → 2026-12-26 06:29Z; latest: 5 rate-limited response(s)
- snapshot htx: 2/675 routine run(s), 2026-12-22 22:44Z → 2026-12-24 16:58Z; latest: RuntimeError: TimeoutError: request not complete by the deadline (connect, headers or body); d; absent from the latest run
- rate limit api.hyperliquid.xyz: 2/675 routine run(s), 2026-12-21 20:59Z → 2026-12-23 03:44Z; latest: 1 rate-limited response(s); absent from the latest run
- snapshot premium_parts: 4/675 routine run(s), 2026-12-19 16:28Z → 2026-12-19 17:14Z; latest: RuntimeError: HTTP 503; deadline reached; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
