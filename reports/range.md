# Range forecasts - status

[![Range forecasts](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range.yml) [![Range scoring](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-score.yml) [![Range monitor](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml/badge.svg)](https://github.com/mannoj93-spec/jbm-desk-data/actions/workflows/range-monitor.yml)

Badges show the latest workflow run (recent operation), not what is current: current availability is the table below, on your own clock.

Generated 2026-12-31T00:08:40.354Z by reader-12.4.6; contract `RC1D/contract-12.0.0/175a4dd4c6c0`. **Expires 2026-12-31T00:25:00Z**: after that this page cannot say what is current; before then re-check each row's valid-until on your own clock. Machine-readable twin: `reports/range_status.json`. Scores: `registry/scores.jsonl` (scored hourly by `range-score.yml`; the weekly report only summarises).

## Current availability

| horizon | state | id | window | valid until | reason |
|---|---|---|---|---|---|
| 4h | valid-current | range-rc1d-4h-20261230T2000Z | 2026-12-30T20:25:00Z → 2026-12-31T00:25:00Z | 2026-12-31T00:25:00Z | eligible and current |
| 24h | valid-current | range-rc1d-24h-20261230T2000Z | 2026-12-30T20:25:00Z → 2026-12-31T20:25:00Z | 2026-12-31T01:15:00Z | eligible and current |
| 72h | valid-current | range-rc1d-72h-20261230T2000Z | 2026-12-30T20:25:00Z → 2027-01-02T20:25:00Z | 2026-12-31T01:15:00Z | eligible and current |

Current decision 2026-12-31T00:00:00Z: not-started (no run has recorded anything for this decision yet). Due production decisions: 575; outcomes: failed 36, missing 5, registered-pending 18, scored 512, skipped 4.
Non-production attempts (tests, local runs): 0. Orphan source files: 0. Integrity failures: 0. Legacy 2.14 registrations (q50-scored, pre-contract): 0.
Valid-current rows are current only until their valid_until_utc (see the JSON twin).

Provenance correction (2.19): `package` recorded as "crypto-desk 12.2" should read "crypto-desk 12.3" for every RC1D forecast whose code_version ends with 'range-job-12.3.0' (the 2.18 job); the rule, not the list, defines the set, so forecasts the 2.18 job writes after this row are covered until 2.19 is deployed. Frozen records are unchanged; see `desk/provenance_corrections.jsonl`.

## Evidence (descriptive)

Mean absolute error of the ln-range forecast, B2 against B0 persistence, on scored eligible windows (not price error, direction or return). Method `rc1d-eval-1 (2026-09-30)`: paired differences d = B2 − B0 (negative favours B2); uncertainty only with ≥10 complete blocks of 42 decisions. Descriptive. Overlapping windows are dependent; the count of non-overlapping windows is not an effective sample size. No support claim; promotion criteria unchanged (queue.md section 0).

| horizon | n | MAE B2 | MAE B0 | reduction | mean d | median d | B2 better/tie/worse | coverage B2 / B0 | mean 10–90 width B2 / B0 (log) | blocks | 95% interval of mean d | overlap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4h | 529 | 0.39861 | 0.47999 | 17.0% | -0.08139 | -0.0494 | 310/0/219 | 80% / 78% | 1.2451 / 1.4454 | 12 | [-0.1228, -0.0441] | 4h windows, one per 4H decision; actual registered [start, end) windows: 131 of 529 overlap another, largest disjoint subset 464 |
| 24h | 524 | 0.36137 | 0.43819 | 17.5% | -0.07682 | -0.05001 | 321/0/203 | 81% / 77% | 1.1144 / 1.3057 | 12 | [-0.12737, -0.02377] | 24h windows, one per 4H decision; actual registered [start, end) windows: 524 of 524 overlap another, largest disjoint subset 87 |
| 72h | 512 | 0.32419 | 0.37079 | 12.6% | -0.04659 | -0.04109 | 301/0/211 | 82% / 80% | 1.0366 / 1.1937 | 12 | [-0.06844, -0.00129] | 72h windows, one per 4H decision; actual registered [start, end) windows: 512 of 512 overlap another, largest disjoint subset 29 |

## Scoring pipeline (RC1D)

Waiting maturity and ready (the next hourly scorer takes it) are normal; overdue and scoring failed are operational problems.

| horizon | waiting maturity | ready | overdue | scoring failed | scored | ineligible |
|---|---|---|---|---|---|---|
| 4h | 1 | 0 | 0 | 0 | 529 | 0 |
| 24h | 6 | 0 | 0 | 0 | 524 | 0 |
| 72h | 18 | 0 | 0 | 0 | 512 | 0 |

## Recent decisions (history)

| decision | outcome | reason |
|---|---|---|
| 2026-12-28T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-28T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-28T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-28T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-28T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-28T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T00:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T04:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T08:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T12:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T16:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-29T20:00:00Z | registered-pending | eligible; 2/3 scored |
| 2026-12-30T00:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-30T04:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-30T08:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-30T12:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-30T16:00:00Z | registered-pending | eligible; 1/3 scored |
| 2026-12-30T20:00:00Z | registered-pending | eligible; 0/3 scored |
