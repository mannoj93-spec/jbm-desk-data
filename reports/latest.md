# JBM desk report — 2026-12-13 22:17Z
Window 2026-12-06 22:17Z → 2026-12-13 22:17Z. report-2.6.2-2026-10-19.
Stored observations are research inputs. Missing observations never count as a failed forecast.

Generated 2026-12-13 22:17Z by report-2.6.2-2026-10-19 (coverage refresh; desk range forecasts are scored hourly (range-score.yml, reports/range.md), research designs run in the 6-hourly lab (reports/research.md), other registered forecasts are scored in the weekly report). Input cutoff: 2026-12-13 22:00Z (latest collector run written, collector-2.8-2026-10-04). Research lab: last run 2026-12-13 22:11Z, lab-2.2-2026-09-24. This file is refreshed every 6 hours by the Research lab workflow; if the generation time is older than that, the refresh has stopped.

| Dataset | Latest observation written | Age |
|---|---|---:|
| collector runs | 2026-12-13 22:00Z | 17 min |
| snapshots | 2026-12-13 21:59Z | 18 min |
| 1-minute prices (BTC perp) | 2026-12-13 22:00Z | 17 min |
| Deribit options | 2026-12-13 21:59Z | 18 min |
| Hyperliquid account sample | 2026-12-13 22:00Z | 17 min |
| Hyperliquid enrichment | 2026-12-13 22:00Z | 17 min |
| OKX insurance fund | 2026-12-13 08:00Z | 857 min |
| OKX liquidation orders | 2026-12-13 21:59Z | 18 min |
| research lab (lab-2.2-2026-09-24) | 2026-12-13 22:11Z | 6 min |

## 1. Collection health
672 routine runs in window, by trigger: schedule 13, workflow_dispatch 659.

| Cadence period (UTC) | Schedule | Nominal slots | Scheduled starts | Snapshot coverage | Degraded snapshots |
|---|---|---:|---|---|---:|
| 2026-12-06 22:17Z → 2026-12-13 22:17Z | `7,22,37,52 * * * *` | 671 | 13 (2%) | 666/670 slot intervals; 1 not yet assessed (after the input cutoff) | 1/672 |
Starts are counted, never matched to slots: GitHub starts scheduled runs late by an unrecorded amount and can drop them, so a start time does not identify its slot (edges can shift a count by one). Slots in the last 20 minutes are not yet due. Manual runs never count as scheduled starts; they do count toward snapshot coverage, which measures data held rather than scheduler behaviour.
Input cutoff 2026-12-13 21:58Z; report clock 2026-12-13 22:17Z: wall-clock lag 19 min. Lag is not a collection gap; intervals after the cutoff are not yet assessed (refresh the inputs to assess them).
Actual interval between scheduled starts under the current 15-minute cadence (min): median 796.1, p90 936.6, max 1025.0.
Actual interval between stored snapshots, all triggers (min): median 15.0, p90 15.4, max 44.5.
Runtime per routine run (s): median 108, p90 120, max 146; 0 run(s) reached the network budget.
Rate-limit incidents: www.deribit.com 3062, api.hyperliquid.xyz 10 across 672 run(s) that record them (2.6+); Hyperliquid accounts retried after a 429: 2.

| Source | OK / observed | Latest status |
|---|---:|---|
| backpack | 672/672 | ok |
| binance_BTCUSDC | 672/672 | ok |
| binance_BTCUSDT | 672/672 | ok |
| binance_BTCUSD_PERP | 672/672 | ok |
| binance_coinm_prem | 672/672 | ok |
| binance_usdc_prem | 672/672 | ok |
| binance_usdt_prem | 672/672 | ok |
| bingx | 672/672 | ok |
| bitfinex_margin | 672/672 | ok |
| bitget_USDC | 671/672 | ok |
| bitget_USDT | 672/672 | ok |
| cross_binance_ETHUSDT | 672/672 | ok |
| cross_binance_SOLUSDT | 672/672 | ok |
| cross_hl_ETH | 672/672 | ok |
| cross_hl_SOL | 672/672 | ok |
| depth_binance_usdt | 672/672 | ok |
| depth_okx_usdt_swap | 672/672 | ok |
| deribit | 672/672 | ok |
| dydx | 672/672 | ok |
| gate | 672/672 | ok |
| hl_predicted_fundings | 671/672 | ok |
| htx | 672/672 | ok |
| hyperliquid | 672/672 | ok |
| kraken | 672/672 | ok |
| kucoin | 672/672 | ok |
| okx_BTC-USD-SWAP | 672/672 | ok |
| okx_BTC-USDT-SWAP | 672/672 | ok |
| paradex | 672/672 | ok |
| premium_parts | 672/672 | ok |

## 2. History held
Counts are unique timestamps per instrument; gaps are not independent research samples.

| Series / instrument | First | Last | Unique rows | Missing intervals | Duplicate rows |
|---|---|---|---:|---:|---:|
| binance_funding_settled / BTCUSDC | 2026-06-25 00:00Z | 2026-12-13 16:00Z | 516 | variable cadence | 0 |
| binance_funding_settled / BTCUSDT | 2026-06-25 00:00Z | 2026-12-13 16:00Z | 516 | variable cadence | 0 |
| binance_globalLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-13 21:00Z | 2715 | 0 | 0 |
| binance_globalLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-13 21:50Z | 32583 | 0 | 0 |
| binance_openInterestHist_1h | 2026-08-22 19:00Z | 2026-12-13 21:00Z | 2713 | 2 | 0 |
| binance_openInterestHist_5m | 2026-08-22 18:40Z | 2026-12-13 21:50Z | 32567 | 16 | 0 |
| binance_takerlongshortRatio_1h | 2026-08-22 18:00Z | 2026-12-13 20:00Z | 2715 | 0 | 0 |
| binance_takerlongshortRatio_5m | 2026-08-22 18:40Z | 2026-12-13 21:50Z | 32583 | 0 | 0 |
| binance_topLongShortAccountRatio_1h | 2026-08-22 19:00Z | 2026-12-13 21:00Z | 2715 | 0 | 0 |
| binance_topLongShortAccountRatio_5m | 2026-08-22 18:40Z | 2026-12-13 21:50Z | 32583 | 0 | 0 |
| binance_topLongShortPositionRatio_1h | 2026-08-22 19:00Z | 2026-12-13 21:00Z | 2715 | 0 | 0 |
| binance_topLongShortPositionRatio_5m | 2026-08-22 18:45Z | 2026-12-13 21:50Z | 32582 | 0 | 0 |
| deribit_dvol_1h | 2026-05-25 18:00Z | 2026-11-20 18:00Z | 4297 | 0 | 3 |
| okx_acct_ratio_1h | 2026-08-23 19:00Z | 2026-12-13 20:00Z | 2690 | 0 | 0 |
| okx_funding_settled | 2026-06-22 08:00Z | 2026-12-13 16:00Z | 524 | variable cadence | 0 |
| okx_index_1h | 2026-05-25 19:00Z | 2026-12-13 20:00Z | 4850 | 0 | 0 |
| okx_mark_1h | 2026-05-25 19:00Z | 2026-12-13 20:00Z | 4850 | 0 | 0 |

## 3. Forced-flow retention and revision
268756 distinct liquidation observations; 85 retained boundary probes.
- 2026-12-09 00:13Z: 1.0 days, 47 pages (observed source boundary).
- 2026-12-10 00:13Z: 0.98 days, 71 pages (observed source boundary).
- 2026-12-11 00:13Z: 1.0 days, 57 pages (observed source boundary).
- 2026-12-12 00:13Z: 0.99 days, 45 pages (observed source boundary).
- 2026-12-13 00:13Z: 0.98 days, 18 pages (observed source boundary).
Observed later revision after first live capture: n=77 active hours; mean 9.0%. Requires a covering follow-up at least six hours after close; latest stored totals are not guaranteed final.

## 3b. Forward-only books (requirement 50)
Value starts on the first stored run; no source retains these books.
- Deribit BTC options, per-strike OI: 672 stored snapshots in 168 distinct hours from 2026-12-06 22:28Z to 2026-12-13 21:58Z; latest 902 strikes with OI; 0 degraded snapshot(s).
- Hyperliquid BTC position map: 672 stored snapshots in 168 distinct hours from 2026-12-06 22:28Z to 2026-12-13 21:58Z; latest 22 BTC positions in top 190; 0 degraded snapshot(s).

## 3c. Research datasets (collector 2.7)
Coverage of stored inputs only. These are samples and summaries, not trading results.
- binance_klines_1m_BTCUSDT_perp: 10060 bars 2026-12-06 22:18Z → 2026-12-13 21:57Z; 0 missing minutes inside the span.
- binance_markklines_1m_BTCUSDT_perp: 10060 bars 2026-12-06 22:18Z → 2026-12-13 21:57Z; 0 missing minutes inside the span.
- binance_klines_1m_BTCUSDT_spot: 10060 bars 2026-12-06 22:18Z → 2026-12-13 21:57Z; 0 missing minutes inside the span.
- binance_klines_1m_ETHUSDT_perp: 10060 bars 2026-12-06 22:18Z → 2026-12-13 21:57Z; 0 missing minutes inside the span.
- binance_klines_1m_SOLUSDT_perp: 10060 bars 2026-12-06 22:18Z → 2026-12-13 21:57Z; 0 missing minutes inside the span.
- Deribit options schema 2: 672 runs; latest 902 with OI, 132 zero OI, 0 absent, 0 past expiry; panel 7/12 tickers; 5 failed or out of time; metadata cached.
- Deribit hourly quote records: 167.
- Hyperliquid sample v2: 672 snapshots; account checks by state ok_btc 15898, ok_flat 102287, ok_other 9495; fixed cohort F-hl-sample-v2-1790195337162 (100), rotating 90 per run.
- Hyperliquid enrichment requests: fills ok 346, ledger ok 1018, twap not_attempted 5, twap ok 5351.
- OKX insurance fund rows: liquidation_balance_deposit 7.
- Research lab: 10 runs in window; latest 2026-12-13 22:11Z: exploratory 1, under prospective evaluation 4 (statuses per design; see reports/research.md).

## 4. Forecast registry
Not run in the coverage refresh (scoring writes evidence); see the weekly report reports/2026-12-07.md.

## 5. Pre-registered research tests
Not run in the coverage refresh; see the weekly report.

## 6. Fold candidates
Human review required before changing the skill package.
- Review measured liquidation retention: latest probe 0.98 days. This is not a guarantee of future availability.

## 7. Alerts
- Collector stale: last scheduled run 2026-12-13 07:38Z, over 90 minutes before this report.
- history deribit_dvol_1h: 672/672 routine run(s), 2026-12-06 22:28Z → 2026-12-13 21:58Z; latest: DVOL: incomplete DVOL day; checkpoint retained
- rate limit www.deribit.com: 672/672 routine run(s), 2026-12-06 22:28Z → 2026-12-13 21:58Z; latest: 5 rate-limited response(s)
- snapshot bitget_USDC: 1/672 routine run(s), 2026-12-11 00:58Z; latest: RuntimeError: circuit open: api.bitget.com failed earlier in this stage (TimeoutError: request; absent from the latest run
- snapshot hl_predicted_fundings: 1/672 routine run(s), 2026-12-09 19:58Z; latest: RuntimeError: HTTP 429; deadline reached; absent from the latest run
- rate limit api.hyperliquid.xyz: 1/672 routine run(s), 2026-12-09 19:58Z; latest: 10 rate-limited response(s); absent from the latest run
- binance_openInterestHist_1h: 2 missing intervals; retry backfill while source retention permits.
- binance_openInterestHist_5m: 16 missing intervals; retry backfill while source retention permits.
- deribit_dvol_1h: 3 legacy duplicate rows; storage bytes preserved, counts deduplicated.
- deribit_dvol_1h: stale; last observation 2026-11-20 18:00Z
