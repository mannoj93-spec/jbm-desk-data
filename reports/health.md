# Operational health

Generated 2026-12-11T10:09:06Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-11T10:07:14Z (1.9 min); 6 silence(s) over 90 min in the last 72 h, longest 937 min. Native starts per closed day: 2026-12-08 2 of 97 automated runs; 2026-12-09 2 of 97 automated runs; 2026-12-10 2 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-11T10:07:14Z (1.9 min); last automated activity 2026-12-11T10:07:14Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 2, recovery 95; 94 of 95 slot intervals hold an automated critical success (94 hold any automated activity); longest gap between successes 29.4 min.

**Range decisions:** 12-10T04:00 published; 12-10T08:00 published; 12-10T12:00 published; 12-10T16:00 published; 12-10T20:00 published; 12-11T00:00 published; 12-11T04:00 published; 12-11T08:00 published.

**PS1 decisions:** 12-10T04:00 executed; 12-10T08:00 executed; 12-10T12:00 executed; 12-10T16:00 executed; 12-10T20:00 executed; 12-11T00:00 executed; 12-11T04:00 executed; 12-11T08:00 executed.

**PS1 report coverage:** 0.8585 as of 2026-12-11T08:25:28.981Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-11T12:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** fresh (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2026-12-11T09:53:03Z: success; last success 2026-12-11T09:52:51Z); range-monitor.yml heartbeat fresh (last run 2026-12-11T06:50:25Z: success; last success 2026-12-11T06:50:15Z); range-readiness.yml heartbeat fresh (last run 2026-12-10T10:45:37Z: success; last success 2026-12-10T10:45:15Z); newest scheduled start of any workflow 2026-12-11T10:03:52Z.

**External timer (primary trigger):** gaps; 95 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-10T23:57:00Z; last arrival 2026-12-11T09:57:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-11T09:57:12Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-11T09:58:56Z.