# Operational health

Generated 2026-12-23T10:30:43Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-23T06:36:36Z (234.1 min); 13 silence(s) over 90 min in the last 72 h, longest 579 min. Native starts per closed day: 2026-12-20 6 of 97 automated runs; 2026-12-21 3 of 94 automated runs; 2026-12-22 4 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-23T10:29:03Z (1.7 min); last automated activity 2026-12-23T10:29:03Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 94; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 21.5 min.

**Range decisions:** 12-22T04:00 published; 12-22T08:00 published; 12-22T12:00 published; 12-22T16:00 published; 12-22T20:00 published; 12-23T00:00 published; 12-23T04:00 published; 12-23T08:00 published.

**PS1 decisions:** 12-22T04:00 executed; 12-22T08:00 executed; 12-22T12:00 no-rebalance; 12-22T16:00 executed; 12-22T20:00 executed; 12-23T00:00 executed; 12-23T04:00 executed; 12-23T08:00 executed.

**PS1 report coverage:** 0.8712 as of 2026-12-23T08:30:42.593Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-23T12:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-23T07:54:54Z: success; last success 2026-12-23T07:54:33Z); range-monitor.yml heartbeat fresh (last run 2026-12-23T07:55:18Z: success; last success 2026-12-23T07:55:06Z); range-readiness.yml heartbeat fresh (last run 2026-12-23T02:52:40Z: success; last success 2026-12-23T02:52:14Z); newest scheduled start of any workflow 2026-12-23T08:42:26Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-23T10:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-23T10:27:13Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-23T10:29:24Z.