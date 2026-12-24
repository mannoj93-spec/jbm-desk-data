# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-24T00:10:04.682Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-24T00:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261223T2000Z | 2026-12-23T20:25:00Z → 2026-12-24T00:25:00Z | 2026-12-24T00:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261223T2000Z | 2026-12-23T20:25:00Z → 2026-12-24T20:25:00Z | 2026-12-24T01:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261223T2000Z | 2026-12-23T20:25:00Z → 2026-12-26T20:25:00Z | 2026-12-24T01:15:00Z | eligible and current |

Current decision 2026-12-24T00:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 533; outcomes: failed 36, missing 5, registered-pending 18, scored 470, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 487 | 0.40273 | 0.49009 | 17.8% | -0.08736 | -0.05202 | 289/0/198 | 80% / 77% | 1.2451 / 1.4453 | 11 | [-0.13298, -0.05163] | 4h windows, one per 4H decision; actual registered [start, end) windows: 108 of 487 overlap another, largest disjoint subset 433 |
| 24h | 482 | 0.36879 | 0.4475 | 17.6% | -0.07871 | -0.05473 | 300/0/182 | 80% / 76% | 1.1142 / 1.3054 | 11 | [-0.13248, -0.0212] | 24h windows, one per 4H decision; actual registered [start, end) windows: 482 of 482 overlap another, largest disjoint subset 80 |
| 72h | 470 | 0.33456 | 0.36865 | 9.2% | -0.03409 | -0.03731 | 271/0/199 | 80% / 81% | 1.0366 / 1.1935 | 11 | [-0.06428, 0.00519] | 72h windows, one per 4H decision; actual registered [start, end) windows: 470 of 470 overlap another, largest disjoint subset 27 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 487 | 0 |
| 24h | 7 | 0 | 0 | 0 | 482 | 0 |
| 72h | 19 | 0 | 0 | 0 | 470 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-21T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-21T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-21T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-21T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-21T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-21T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-22T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-23T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-23T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-23T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-23T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-23T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-23T20:00:00Z | registered-pending | eligible; 0/3 scored |
