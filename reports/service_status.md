# Service status

Generated 2026-12-30T22:52:26Z by service-status-1.0.0. 1 stopped; 1 unknown; 1 degraded; 15 verified running.

Stopped: its newest opportunities fail; recovering: the newest succeeded and older misses remain in 24 h; unknown is never healthy; legacy is listed apart; missed opportunities stay missed.

| Service | State | Since | Last success | Last 24 h | Detail | Next action |
|---|---|---|---|---|---|---|
| options capture | stopped | 2026-12-30T05:14:56Z | 2026-12-30T05:14:56Z | 7/23 | 16 opportunities in a row missed | desk: open the Market studies runs in GitHub Actions and read the first failed step |
| timer credential | unknown |  |  |  | its expiry was never recorded; it could be as early as 2027-01-03T00:00:00Z | operator: read the expiry in GitHub (Settings > Developer settings > Fine-grained tokens) and record it in docs/acceptance/timer.json; never paste the token |
| scheduled monitors | degraded |  |  |  | not running: native monitors | desk: run the named workflow by hand in GitHub Actions |
| data collector | ok |  | 2026-12-30T22:50:26Z | 94/95 | last critical success 2 min ago |  |
| external timer | ok |  | 2026-12-30T22:42:02Z |  | last arrival 10 min ago; 97 of 97 on time in 24 h |  |
| range forecasts (RC1D) | ok |  | 2026-12-30T20:00:00Z |  | all three horizons current |  |
| range scoring | ok |  |  |  | no backlog |  |
| range forecasts with calendar (RC1E) | ok |  | 2026-12-30T20:00:00Z |  | newest forecast is for 2026-12-30T20:00:00Z |  |
| release calendar | ok |  | 2026-12-21T11:01:00Z |  | usable until 2027-01-25T11:01:00Z |  |
| turnover study | ok |  | 2026-12-30T20:22:59Z | 6/6 | 6 of 6 in the last 24 h |  |
| range calibration study | ok |  | 2026-12-30T20:22:43Z | 6/6 | 6 of 6 in the last 24 h |  |
| state v2 study | ok |  | 2026-12-30T22:04:38Z | 24/24 | 24 of 24 in the last 24 h |  |
| paired flow study | ok |  | 2026-12-30T22:04:36Z | 94/94 | 94 of 94 in the last 24 h |  |
| exchange stress capture | ok |  | 2026-12-30T22:04:50Z | 47/47 | 47 of 47 in the last 24 h |  |
| liquidation revision capture | ok |  | 2026-12-30T22:04:53Z | 96/96 | 96 of 96 in the last 24 h |  |
| B1 companion benchmark | ok |  | 2026-12-30T20:00:00Z | 6/6 | 6 of 6 decisions registered in time in 24 h |  |
| paper sizing (PS1) | ok |  | 2026-12-30T20:00:00Z | 6/6 | 6 of 6 decisions handled in 24 h |  |
| stored records | ok |  |  |  | no malformed lines |  |
| state v1 (legacy) | ok |  |  | 18/24 | superseded by state v2; its misses are excused only for hours in which v2 made an eligible forecast (2.31.0), so an outage of both keeps it listed for 24 h |  |

## What each registered review still needs

| Program | Done / scheduled | Needed at review | Review | Misses it can still afford | State |
|---|---:|---|---|---:|---|
| turnover, 180-day review | 240/403 | at least 421 | 2027-04-22T21:12:42Z | 497 | reachable |
| turnover, 365-day review | 240/403 | 80% of 2191 = 1753 and at least 841 | 2027-10-24T21:12:42Z | 275 | reachable |
| range calibration | 216/403 | at least 420 | 2027-04-24T04:19:34Z | 488 | reachable |
| state v1 (legacy) | 528/1613 | at least 1680 | 2027-04-22T21:12:41Z | 1564 | reachable |
| paired flow | 4333/6451 | at least 6720 | 2027-04-22T18:31:17Z | 8450 | reachable |
| state v2 | 1044/1559 | at least 1680 | 2027-04-25T00:00:00Z | 2125 | reachable |
| PS1 paper sizing, C2 | 466/534 | 80% of 2190 = 1752 and at least 841 | 2027-10-03T00:00:00Z | 370 | reachable |
| B1 companion, 4h interval | 249/502 | at least 420 | no date |  | reachable |

Cumulative research coverage, counted from each program's registered start. It is not the 24-hour service column above, and it never changes a target.
