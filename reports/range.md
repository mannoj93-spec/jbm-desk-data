# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-18T00:02:57.823Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-18T00:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261217T2000Z | 2026-12-17T20:25:00Z → 2026-12-18T00:25:00Z | 2026-12-18T00:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261217T2000Z | 2026-12-17T20:25:00Z → 2026-12-18T20:25:00Z | 2026-12-18T01:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261217T2000Z | 2026-12-17T20:25:00Z → 2026-12-20T20:25:00Z | 2026-12-18T01:15:00Z | eligible and current |

Current decision 2026-12-18T00:00:00Z: not-started (no run has recorded anything for this decision yet). Due production decisions: 497; outcomes: failed 36, missing 5, registered-pending 18, scored 434, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 451 | 0.40183 | 0.49504 | 18.8% | -0.09321 | -0.06255 | 270/0/181 | 80% / 76% | 1.245 / 1.4452 | 10 | [-0.13784, -0.04908] | 4h windows, one per 4H decision; actual registered [start, end) windows: 94 of 451 overlap another, largest disjoint subset 404 |
| 24h | 446 | 0.37392 | 0.45481 | 17.8% | -0.08089 | -0.05784 | 276/0/170 | 80% / 74% | 1.114 / 1.3051 | 10 | [-0.1298, -0.01502] | 24h windows, one per 4H decision; actual registered [start, end) windows: 446 of 446 overlap another, largest disjoint subset 75 |
| 72h | 434 | 0.35069 | 0.37751 | 7.1% | -0.02682 | -0.02472 | 245/0/189 | 79% / 80% | 1.0367 / 1.1934 | 10 | [-0.06265, 0.00947] | 72h windows, one per 4H decision; actual registered [start, end) windows: 434 of 434 overlap another, largest disjoint subset 25 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 1 | 0 | 0 | 0 | 451 | 0 |
| 24h | 6 | 0 | 0 | 0 | 446 | 0 |
| 72h | 18 | 0 | 0 | 0 | 434 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-15T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-15T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-15T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-15T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-15T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-15T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-16T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-17T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T20:00:00Z | registered-pending | eligible; 0/3 scored |
