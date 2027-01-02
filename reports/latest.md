# JBM desk report — 2027-01-02 07:10Z
Window 2026-12-26 07:10Z → 2027-01-02 07:10Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2027-01-02 07:10Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2027-01-02 06:45Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2027-01-02 07:01Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2027-01-02 06:45Z | 25 min |
| snapshots | 2027-01-02 06:44Z | 26 min |
| 1-minute prices (BTC perp) | 2027-01-02 06:45Z | 25 min |
| Deribit options | 2027-01-02 06:44Z | 26 min |
| Hyperliquid account sample | 2027-01-02 06:45Z | 25 min |
| Hyperliquid enrichment | 2027-01-02 06:45Z | 25 min |
| OKX insurance fund | 2027-01-01 08:00Z | 1390 min |
| OKX liquidation orders | 2027-01-02 06:44Z | 26 min |
| research lab (lab-2.2-2026-09-24) | 2027-01-02 07:01Z | 9 min |

## 1. Collection health
662 routine runs in window, by trigger: schedule 27, workflow_dispatch 635.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-26 07:10Z → 2027-01-02 07:10Z | `7,22,37,52 * * * *` | 670 | 27 (4%) | 658/669 slot intervals; 2 not yet assessed (after the input cutoff) | 1/662 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2027-01-02 06:44Z; report clock 2027-01-02 07:10Z: wall-clock lag 27 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 389.1, p90 498.2, max 629.9.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 19.3, max 42.6.
Runtime per routine run (s): median 107, p90 116, max 146; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3034, api.hyperliquid.xyz 14 across 662 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 662/662 | ok |
| binance_BTCUSDC | 662/662 | ok |
| binance_BTCUSDT | 662/662 | ok |
| binance_BTCUSD_PERP | 662/662 | ok |
| binance_coinm_prem | 662/662 | ok |
| binance_usdc_prem | 662/662 | ok |
| binance_usdt_prem | 662/662 | ok |
| bingx | 662/662 | ok |
| bitfinex_margin | 662/662 | ok |
| bitget_USDC | 662/662 | ok |
| bitget_USDT | 662/662 | ok |
| cross_binance_ETHUSDT | 662/662 | ok |
| cross_binance_SOLUSDT | 662/662 | ok |
| cross_hl_ETH | 661/662 | ok |
| cross_hl_SOL | 661/662 | ok |
| depth_binance_usdt | 662/662 | ok |
| depth_okx_usdt_swap | 662/662 | ok |
| deribit | 662/662 | ok |
| dydx | 662/662 | ok |
| gate | 662/662 | ok |
| hl_predicted_fundings | 662/662 | ok |
| htx | 662/662 | ok |
| hyperliquid | 661/662 | ok |
| kraken | 662/662 | ok |
| kucoin | 662/662 | ok |
| okx_BTC-USD-SWAP | 662/662 | ok |
| okx_BTC-USDT-SWAP | 662/662 | ok |
| paradex | 662/662 | ok |
| premium_parts | 662/662 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2027-01-02 00:00Z | 574 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2027-01-02 00:00Z | 574 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2027-01-02 06:00Z | 3180 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2027-01-02 06:35Z | 38160 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2027-01-02 06:00Z | 3178 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2027-01-02 06:35Z | 38143 | 17 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2027-01-02 05:00Z | 3180 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2027-01-02 06:35Z | 38160 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2027-01-02 06:00Z | 3180 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2027-01-02 06:35Z | 38160 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2027-01-02 06:00Z | 3180 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2027-01-02 06:35Z | 38159 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2027-01-02 05:00Z | 3155 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2027-01-02 00:00Z | 582 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2027-01-02 05:00Z | 5315 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2027-01-02 05:00Z | 5315 | 0 | 0 |

## 3. Forced-flow retention and revision
337363 distinct liquidation observations; 105 retained boundary probes.
- 2026-12-29 00:13Z: 0.97 days, 29 pages (observed source boundary).
- 2026-12-30 00:14Z: 0.97 days, 22 pages (observed source boundary).
- 2026-12-31 00:14Z: 0.94 days, 27 pages (observed source boundary).
- 2027-01-01 00:14Z: 1.0 days, 39 pages (observed source boundary).
- 2027-01-02 00:14Z: 0.98 days, 27 pages (observed source boundary).
Observed later revision after first live capture: n=49 active hours; mean 7.5%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 662 stored snapshots in 168 distinct hours from 2026-12-26 07:13Z to 2027-01-02 06:44Z; latest 827 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 662 stored snapshots in 168 distinct hours from 2026-12-26 07:13Z to 2027-01-02 06:44Z; latest 25 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10053 bars 2026-12-26 07:11Z → 2027-01-02 06:43Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10053 bars 2026-12-26 07:11Z → 2027-01-02 06:43Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10053 bars 2026-12-26 07:11Z → 2027-01-02 06:43Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10053 bars 2026-12-26 07:11Z → 2027-01-02 06:43Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10053 bars 2026-12-26 07:11Z → 2027-01-02 06:43Z; 0 missing minutes inside the span.
- Deribit options schema 2: 662 runs; latest 827 with OI, 171 zero OI, 0 absent, 0 past expiry; panel 8/12 tickers; 4 failed or out of time; metadata cached.
- Deribit hourly quote records: 168.
- Hyperliquid sample v2: 662 snapshots; account checks by state ok_btc 15268, ok_flat 101498, ok_other 9014; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 307, ledger ok 969, twap failed 3, twap not_attempted 2, twap ok 5339.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 16 runs in window; latest 2027-01-02 07:01Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-28.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.98 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2027-01-02 02:19Z, over 90 minutes before this report.
- history deribit_dvol_1h: 662/662 routine run(s), 2026-12-26 07:13Z → 2027-01-02 06:44Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 661/662 routine run(s), 2026-12-26 07:13Z → 2027-01-02 06:44Z; latest: 4 rate-limited response(s)
- rate limit api.hyperliquid.xyz: 2/662 routine run(s), 2026-12-27 13:44Z → 2026-12-30 13:44Z; latest: 5 rate-limited response(s); absent from the latest run
- run gap_binance_openInterestHist_5m: 1/662 routine run(s), 2026-12-29 04:13Z; latest: 1 absent intervals in source response; retained rows, review report and retry --backfill; absent from the latest run
- snapshot hyperliquid: 1/662 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: HTTP 429; deadline reached; absent from the latest run
- snapshot cross_hl_ETH: 1/662 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- snapshot cross_hl_SOL: 1/662 routine run(s), 2026-12-27 13:44Z; latest: RuntimeError: Hyperliquid metaAndAssetCtxs unavailable in this run; absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 17 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
