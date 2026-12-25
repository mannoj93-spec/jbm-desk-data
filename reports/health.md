# Operational health

Generated 2026-12-25T16:45:47Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-25T11:07:03Z (338.7 min); 13 silence(s) over 90 min in the last 72 h, longest 465 min. Native starts per closed day: 2026-12-22 4 of 97 automated runs; 2026-12-23 4 of 97 automated runs; 2026-12-24 5 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-25T16:44:13Z (1.6 min); last automated activity 2026-12-25T16:44:13Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 91; 94 of 95 slot intervals hold an automated critical success (94 hold any automated activity); longest gap between successes 24.0 min.

**Range decisions:** 12-24T08:00 published; 12-24T12:00 published; 12-24T16:00 published; 12-24T20:00 published; 12-25T00:00 published; 12-25T04:00 published; 12-25T08:00 published; 12-25T12:00 published.

**PS1 decisions:** 12-24T12:00 executed; 12-24T16:00 no-rebalance; 12-24T20:00 executed; 12-25T00:00 executed; 12-25T04:00 executed; 12-25T08:00 executed; 12-25T12:00 executed; 12-25T16:00 no-rebalance.

**PS1 report coverage:** 0.8688 as of 2026-12-25T16:32:24.283Z; due since and not covered: 12-25T16:00 no-rebalance.

**Range availability:** status within expiry (expires 2026-12-25T20:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2026-12-25T16:36:51Z: success; last success 2026-12-25T16:36:27Z); range-monitor.yml heartbeat stale (last run 2026-12-25T08:11:21Z: success; last success 2026-12-25T08:11:04Z); range-readiness.yml heartbeat fresh (last run 2026-12-25T02:44:59Z: success; last success 2026-12-25T02:44:35Z); newest scheduled start of any workflow 2026-12-25T16:36:27Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-25T16:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-25T16:42:17Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-25T16:44:46Z.