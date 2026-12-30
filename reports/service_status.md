# Service status

Generated 2026-12-30T08:37:26Z by service-status-1.0.0. 1 stopped; 1 unknown; 1 degraded; 15 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| options capture | stopped | 2026-12-30T05:14:56Z | 2026-12-30T05:14:56Z | 20/23 | 2 opportunities in a row missed | desk: open the Market studies runs in GitHub Actions and read the first failed step |
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| data collector | ok |  | 2026-12-30T08:35:45Z | 95/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-30T08:27:01Z |  | last arrival 10 min ago; 97 of 97 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-30T08:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-30T08:00:00Z |  | newest forecast is for 2026-12-30T08:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| turnover study | ok |  | 2026-12-30T04:23:51Z | 5/5 | 5 of 5 in the last 24 h |  |
| range calibration study | ok |  | 2026-12-30T04:23:33Z | 4/5 | 4 of 5 in the last 24 h |  |
| state v2 study | ok |  | 2026-12-30T07:03:40Z | 23/23 | 23 of 23 in the last 24 h |  |
| paired flow study | ok |  | 2026-12-30T07:48:33Z | 94/94 | 94 of 94 in the last 24 h |  |
| exchange stress capture | ok |  | 2026-12-30T07:34:40Z | 47/47 | 47 of 47 in the last 24 h |  |
| liquidation revision capture | ok |  | 2026-12-30T07:03:59Z | 92/92 | 92 of 92 in the last 24 h |  |
| B1 companion benchmark | ok |  | 2026-12-30T08:00:00Z | 6/6 | 6 of 6 decisions registered in time in 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-30T04:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | ok |  |  | 15/23 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 237/400 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 237/400 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 213/400 | at least 420 | 2027-04-24T04:19:34Z | 488 | reachable |
| state v1 (legacy) | 519/1599 | at least 1680 | 2027-04-22T21:12:41Z | 1568 | reachable |
| paired flow | 4276/6394 | at least 6720 | 2027-04-22T18:31:17Z | 8450 | reachable |
| state v2 | 1030/1545 | at least 1680 | 2027-04-25T00:00:00Z | 2125 | reachable |
| PS1 paper sizing, C2 | 464/531 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 371 | reachable |
| B1 companion, 4h interval | 245/498 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
