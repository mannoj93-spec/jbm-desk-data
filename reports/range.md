# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-17T20:19:18.739Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-17T20:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261217T1600Z | 2026-12-17T16:25:00Z → 2026-12-17T20:25:00Z | 2026-12-17T20:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261217T1600Z | 2026-12-17T16:25:00Z → 2026-12-18T16:25:00Z | 2026-12-17T21:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261217T1600Z | 2026-12-17T16:25:00Z → 2026-12-20T16:25:00Z | 2026-12-17T21:15:00Z | eligible and current |

Current decision 2026-12-17T20:00:00Z: registered-pending (frozen; publication confirmation pending). Due production decisions: 496; outcomes: failed 36, missing 5, registered-pending 18, scored 433, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 450 | 0.4027 | 0.49594 | 18.8% | -0.09324 | -0.06168 | 269/0/181 | 80% / 76% | 1.245 / 1.4452 | 10 | [-0.13632, -0.04966] | 4h windows, one per 4H decision; actual registered [start, end) windows: 94 of 450 overlap another, largest disjoint subset 403 |
| 24h | 445 | 0.37475 | 0.45528 | 17.7% | -0.08054 | -0.05505 | 275/0/170 | 80% / 74% | 1.114 / 1.3051 | 10 | [-0.12899, -0.01709] | 24h windows, one per 4H decision; actual registered [start, end) windows: 445 of 445 overlap another, largest disjoint subset 74 |
| 72h | 433 | 0.35133 | 0.37825 | 7.1% | -0.02693 | -0.02509 | 245/0/188 | 79% / 80% | 1.0367 / 1.1934 | 10 | [-0.06277, 0.01005] | 72h windows, one per 4H decision; actual registered [start, end) windows: 433 of 433 overlap another, largest disjoint subset 25 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 2 | 0 | 0 | 0 | 450 | 0 |
| 24h | 7 | 0 | 0 | 0 | 445 | 0 |
| 72h | 19 | 0 | 0 | 0 | 433 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-14T20:00:00Z | registered-pending | eligible; 2/3 scored |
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
| 2026-12-16T20:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-17T16:00:00Z | registered-pending | eligible; 0/3 scored |
