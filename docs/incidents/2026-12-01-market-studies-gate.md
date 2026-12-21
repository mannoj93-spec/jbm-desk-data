# Market studies stopped for three weeks at the December month boundary

Recorded 2026-12-21 from the repository's own reports, the GitHub Actions run history and job log
[50911617632](https://github.com/mannoj93-spec/jbm-desk-data/actions/runs/50911617632). Resumption is not recorded
here: it is observed only after the fix is on `main` and a study run has completed.

## What happened

From run [46543239076](https://github.com/mannoj93-spec/jbm-desk-data/actions/runs/46543239076) (created
2026-12-01T00:12:21Z) every run of `market-studies.yml` failed: 2,251 failures by 2026-12-21T22:12Z, no success. The
last successful run was created 2026-11-30T23:57:18Z; the last study records are from 2026-12-01T00:04Z.

The job starts with a set of tests. Two of them, `SourceRepair.test_preparation_is_idempotent_and_preserves_prior_fits`
and `SourceRepair.test_registered_repair_reproduces_the_delta_on_main_and_pins_its_evidence`, check the November repair
of the range job's price history, and assumed November's refit file would stay the newest. The range job committed
December's at 2026-12-01T00:19:48Z (`71a943e6`), as designed. The tests failed, and every step after them was skipped.

The two tests have nothing to do with the studies. They were added to that gate with the November repair (PR #62).

## Why it lasted three weeks

- The repository reported it throughout: `reports/market_study_health.md` listed 18 alerts and the recovery
  dispatcher's `study-watch` job failed every 15 minutes (2,092 failed dispatcher runs).
- Pull request #75, opened 2026-12-03, contained the test fix and said that three tests "were already failing on
  `main`". It did not say that two of them were stopping production, so nothing marked it as urgent.
- The desk's reads checked the range forecasts, which were healthy, and never opened the study report.

## Consequences

Every missed opportunity stays missed; nothing is backfilled and no protocol, registration or clock changes.

| program | state at the stop | consequence |
|---|---|---|
| turnover (4H) | 186 of 224 decisions on time | about 126 more missed by 2026-12-21T20:00Z: 186 of 350 (53%). Its first support review needs 80% execution coverage at 365 days, so at most about 274 further misses are affordable out of about 1,840 remaining decisions |
| range calibration (4H) | 177 of 224 on time | the same 126 decisions missed |
| state v2 (hourly) | 836 of 841 eligible | about 500 hourly opportunities missed; its 1,680-observation floor and 2027-04-25 review date are unchanged |
| paired flow (15 min) | 3,479 of 3,577 on time | about 2,000 missed |
| stress, liquidation-revision, options captures and both options pilots | collecting | not captured for the period and not recoverable: they record live books and first-capture values |

Not affected: the collector, range forecasts and their scoring, PS1 and the B1 companion ran throughout.

## Changes (repo 2.32.1, with the test fix of 2.32.0)

- The studies' gate runs only tests of the code the studies run. `SourceRepair` stays in the pull-request suite.
- `scripts/rehearse_month_boundary.py` runs every production test command, read from the workflow files, against a
  copy of the repository holding next month's refit, fit and operations files. It runs on every pull request, with a
  planted test that must fail. With this revision all 12 commands pass against January 2027.
- The desk package (12.4.28) reads both health reports at the start of a thread and prints what has stopped first.

## Not established

- Resumption. After the merge: one successful `market-studies.yml` run, new rows dated after it, and
  `study-watch` green.
- Whether other date-dependent assumptions exist outside the production gates; the pull-request suite runs against
  today's files only.
