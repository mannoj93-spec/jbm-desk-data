# B1 companions late since November

Recorded 2026-12-22 from the repository's ledgers (`scripts/companion_diagnostics.py --end 2026-12-22T00:00:00Z`) and
GitHub's job timings for the decisions named below. Nothing here re-opens a missed companion.

## What happened

B1 (the range model without implied volatility) is worth something only on decisions where it was registered before the
same window as RC1D.

| month | decisions attempted | RC1D confirmed | B1 registered | B1 late | closed before RC1D existed or no RC1D |
|---|---:|---:|---:|---:|---:|
| October | 180 | 178 | 165 | 6 | 9 |
| November | 180 | 145 | 21 | 116 | 43 |
| December 1-21 | 126 | 126 | 11 | 111 | 4 |

November's 43 include Nov 1-6, when RC1D itself was down. Of December's 111 late attempts 98 came after the window had
opened.

## Why

B1 ran in its own job, started when the range job ended. Seconds after the 4-hour close (GitHub API, job and step
times; the queue wait is job start minus creation):

| decision | range job runs | B1 job created | B1 job starts | checkout | tests | B1 reaches its check | window opens | result |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Dec 20 04:00Z | before 555 (scheduled) | 555 | 563 | 83 | 37 | 687 | 900 | registered |
| Dec 21 20:00Z | 1011-1207 | 1204 | 1489 | 108 | 25 | 1625 | 1500 | 125 s late |
| Dec 22 00:00Z | 889-1143 | 1140 | 1651 | 83 | 37 | 1774 | 1500 | late |

1. **The queue.** Every writer holds one lock (`repo-write`). On Oct 26 the range job began starting the market studies
   first, so one or two study runs stand in front of B1 (285 s and 511 s of waiting above). B1's on-time share fell from
   that week on, long before RC1E went live.
2. **The checkout.** Each job copies the whole repository. That took 16 s on Oct 7, 39 s on Oct 25, 63 s on Nov 24 and
   80 s on Dec 16 (collector job, one run each); the tree is now 1.8 GB.
3. **Order.** When a streams run came before the range run, the job found no RC1D forecast and closed the decision for
   good: 13 decisions (12 since Nov 8) whose RC1D forecast was published on time minutes later.

Not measured: GitHub's own queue inside "created to started" is not separable from the lock's.

## The change (2.33.0)

B1 now runs inside the range job, after RC1D is published, confirmed and persisted. The job code, the 120-second margin,
the window and the confirmation rule are the registered ones (`companion-1.3.0`, unchanged). The separate job stays as
a second chance and waits for RC1D instead of closing the decision (`scripts/companion_when_ready.py`).

| | confirmed decisions, Oct 1 - Dec 21 | B1 in time |
|---|---:|---:|
| as it happened | 449 | 197 |
| timing replay of the change | 449 | 449 |

The replay is an expectation: RC1D's confirmation came 295 s or more before the window in all 449, and B1 needs 120 s
plus about a second of work. **Realized results start after the merge and are counted separately.**

RC1D is not slowed: every step before its confirmation is unchanged or gone. RC1E used to run between RC1D's forecast and
its publication, with a limit of 300 s; at some phases that alone could have carried RC1D past its window
(`regression/test_companion_placement.py`). It now runs after RC1D is persisted, on its own clock, as its contract says.

## What the 197 pairs are

They are not a fair sample of the decisions. The median persistence range (known before the decision) was 0.85% on paired
decisions and 1.83% on missed ones: 1.8 standard deviations apart in logs, because the pairs are mostly October. Releases
inside the window: 3 of 197 paired, 7 of 252 missed. Hours are even. So "B2 is 1.32% better than B1 at 4 hours" describes
a quiet month. It is not evidence about implied volatility's contribution in general, and is not promoted.
