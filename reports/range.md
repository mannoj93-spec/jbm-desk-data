# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-27T08:03:21.669Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-27T08:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261227T0400Z | 2026-12-27T04:25:00Z → 2026-12-27T08:25:00Z | 2026-12-27T08:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261227T0400Z | 2026-12-27T04:25:00Z → 2026-12-28T04:25:00Z | 2026-12-27T09:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261227T0400Z | 2026-12-27T04:25:00Z → 2026-12-30T04:25:00Z | 2026-12-27T09:15:00Z | eligible and current |

Current decision 2026-12-27T08:00:00Z: not-started (no run has recorded anything for this decision yet). Due production decisions: 553; outcomes: failed 36, missing 5, registered-pending 18, scored 490, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 507 | 0.4049 | 0.49031 | 17.4% | -0.08541 | -0.05202 | 300/0/207 | 79% / 77% | 1.2451 / 1.4453 | 12 | [-0.12753, -0.04666] | 4h windows, one per 4H decision; actual registered [start, end) windows: 118 of 507 overlap another, largest disjoint subset 448 |
| 24h | 502 | 0.36288 | 0.44092 | 17.7% | -0.07804 | -0.0534 | 312/0/190 | 80% / 76% | 1.1143 / 1.3055 | 11 | [-0.12874, -0.02549] | 24h windows, one per 4H decision; actual registered [start, end) windows: 502 of 502 overlap another, largest disjoint subset 84 |
| 72h | 490 | 0.32774 | 0.36024 | 9.0% | -0.0325 | -0.03468 | 279/0/211 | 81% / 82% | 1.0366 / 1.1936 | 11 | [-0.06171, 0.00378] | 72h windows, one per 4H decision; actual registered [start, end) windows: 490 of 490 overlap another, largest disjoint subset 28 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 1 | 0 | 0 | 0 | 507 | 0 |
| 24h | 6 | 0 | 0 | 0 | 502 | 0 |
| 72h | 18 | 0 | 0 | 0 | 490 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-24T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-24T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-25T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-26T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-26T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-26T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-26T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-26T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-26T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-27T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-27T04:00:00Z | registered-pending | eligible; 0/3 scored |
