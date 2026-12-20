# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-20T16:11:57.113Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-20T16:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261220T1200Z | 2026-12-20T12:25:00Z → 2026-12-20T16:25:00Z | 2026-12-20T16:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261220T1200Z | 2026-12-20T12:25:00Z → 2026-12-21T12:25:00Z | 2026-12-20T17:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261220T1200Z | 2026-12-20T12:25:00Z → 2026-12-23T12:25:00Z | 2026-12-20T17:15:00Z | eligible and current |

Current decision 2026-12-20T16:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 513; outcomes: failed 36, missing 5, registered-pending 18, scored 450, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 467 | 0.40071 | 0.49442 | 18.9% | -0.09371 | -0.06081 | 281/0/186 | 80% / 76% | 1.245 / 1.4452 | 11 | [-0.13617, -0.05147] | 4h windows, one per 4H decision; actual registered [start, end) windows: 100 of 467 overlap another, largest disjoint subset 417 |
| 24h | 462 | 0.36936 | 0.44874 | 17.7% | -0.07939 | -0.05784 | 284/0/178 | 80% / 75% | 1.1141 / 1.3052 | 11 | [-0.13469, -0.02189] | 24h windows, one per 4H decision; actual registered [start, end) windows: 462 of 462 overlap another, largest disjoint subset 77 |
| 72h | 450 | 0.34196 | 0.37083 | 7.8% | -0.02888 | -0.03188 | 257/0/193 | 80% / 81% | 1.0367 / 1.1934 | 10 | [-0.06251, 0.00883] | 72h windows, one per 4H decision; actual registered [start, end) windows: 450 of 450 overlap another, largest disjoint subset 26 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 467 | 0 |
| 24h | 7 | 0 | 0 | 0 | 462 | 0 |
| 72h | 19 | 0 | 0 | 0 | 450 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-17T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-17T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-18T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-19T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-19T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-19T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-19T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-19T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-19T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-20T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-20T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-20T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-20T12:00:00Z | registered-pending | eligible; 0/3 scored |
