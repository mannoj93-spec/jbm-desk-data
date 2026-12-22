# Service status

Generated 2026-12-22T20:53:26Z by service-status-1.0.0. 1 unknown; 1 degraded; 1 recovering; 15 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| B1 companion benchmark | recovering |  | 2026-12-22T20:00:00Z | 4/6 | 4 of 6 decisions registered in time in 24 h |  |
| data collector | ok |  | 2026-12-22T20:51:24Z | 94/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-22T20:42:02Z |  | last arrival 11 min ago; 96 of 96 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-22T20:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-22T20:00:00Z |  | newest forecast is for 2026-12-22T20:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| turnover study | ok |  | 2026-12-22T16:22:54Z | 5/5 | 5 of 5 in the last 24 h |  |
| range calibration study | ok |  | 2026-12-22T20:23:03Z | 5/6 | 5 of 6 in the last 24 h |  |
| state v2 study | ok |  | 2026-12-22T20:03:56Z | 21/24 | 21 of 24 in the last 24 h |  |
| paired flow study | ok |  | 2026-12-22T20:03:55Z | 82/93 | 82 of 93 in the last 24 h |  |
| exchange stress capture | ok |  | 2026-12-22T20:04:11Z | 41/47 | 41 of 47 in the last 24 h |  |
| liquidation revision capture | ok |  | 2026-12-22T20:04:13Z | 84/96 | 84 of 96 in the last 24 h |  |
| options capture | ok |  | 2026-12-22T19:14:47Z | 21/23 | 21 of 23 in the last 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-22T16:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | stopped |  |  | 0/24 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 192/355 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 192/355 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 177/355 | at least 420 | 2027-04-24T04:19:34Z | 496 | reachable |
| state v1 (legacy) | 421/1419 | at least 1680 | 2027-04-22T21:12:41Z | 1646 | reachable |
| paired flow | 3559/5676 | at least 6720 | 2027-04-22T18:31:17Z | 8451 | reachable |
| state v2 | 853/1365 | at least 1680 | 2027-04-25T00:00:00Z | 2128 | reachable |
| PS1 paper sizing, C2 | 423/486 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 375 | reachable |
| B1 companion, 4h interval | 200/453 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
