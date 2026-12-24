# Service status

Generated 2026-12-24T12:34:33Z by service-status-1.0.0. 1 unknown; 1 degraded; 1 recovering; 15 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| options capture | recovering |  | 2026-12-24T11:15:26Z | 11/23 | running again; 11 of 23 in the last 24 h, older misses remain |  |
| data collector | ok |  | 2026-12-24T12:32:28Z | 95/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-24T12:27:01Z |  | last arrival 8 min ago; 96 of 96 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-24T12:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-24T12:00:00Z |  | newest forecast is for 2026-12-24T12:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| turnover study | ok |  | 2026-12-24T08:22:36Z | 5/5 | 5 of 5 in the last 24 h |  |
| range calibration study | ok |  | 2026-12-24T08:22:19Z | 4/5 | 4 of 5 in the last 24 h |  |
| state v2 study | ok |  | 2026-12-24T11:03:39Z | 23/23 | 23 of 23 in the last 24 h |  |
| paired flow study | ok |  | 2026-12-24T11:49:22Z | 94/94 | 94 of 94 in the last 24 h |  |
| exchange stress capture | ok |  | 2026-12-24T11:33:40Z | 47/47 | 47 of 47 in the last 24 h |  |
| liquidation revision capture | ok |  | 2026-12-24T11:03:54Z | 92/92 | 92 of 92 in the last 24 h |  |
| B1 companion benchmark | ok |  | 2026-12-24T12:00:00Z | 6/6 | 6 of 6 decisions registered in time in 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-24T08:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | stopped |  |  | 14/23 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 202/365 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 202/365 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 185/365 | at least 420 | 2027-04-24T04:19:34Z | 495 | reachable |
| state v1 (legacy) | 444/1459 | at least 1680 | 2027-04-22T21:12:41Z | 1631 | reachable |
| paired flow | 3717/5834 | at least 6720 | 2027-04-22T18:31:17Z | 8451 | reachable |
| state v2 | 892/1405 | at least 1680 | 2027-04-25T00:00:00Z | 2127 | reachable |
| PS1 paper sizing, C2 | 432/496 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 374 | reachable |
| B1 companion, 4h interval | 210/463 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
