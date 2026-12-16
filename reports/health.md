# Operational health

Generated 2026-12-16T02:30:35Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-15T08:04:31Z (1106.1 min); 5 silence(s) over 90 min in the last 72 h, longest 1285 min. Native starts per closed day: 2026-12-13 2 of 97 automated runs; 2026-12-14 1 of 95 automated runs; 2026-12-15 1 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-16T02:28:42Z (1.9 min); last automated activity 2026-12-16T02:28:42Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 1, recovery 96; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 17.8 min.

**Range decisions:** 12-14T20:00 published; 12-15T00:00 published; 12-15T04:00 published; 12-15T08:00 published; 12-15T12:00 published; 12-15T16:00 published; 12-15T20:00 published; 12-16T00:00 published.

**PS1 decisions:** 12-14T20:00 executed; 12-15T00:00 executed; 12-15T04:00 executed; 12-15T08:00 executed; 12-15T12:00 executed; 12-15T16:00 executed; 12-15T20:00 executed; 12-16T00:00 executed.

**PS1 report coverage:** 0.8652 as of 2026-12-16T00:26:21.030Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-16T04:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-15T11:28:21Z: success; last success 2026-12-15T11:28:11Z); range-monitor.yml heartbeat stale (last run 2026-12-15T13:29:34Z: success; last success 2026-12-15T13:29:18Z); range-readiness.yml heartbeat fresh (last run 2026-12-15T16:13:03Z: success; last success 2026-12-15T16:12:44Z); newest scheduled start of any workflow 2026-12-15T19:52:13Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-16T02:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-16T02:27:14Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-16T02:29:03Z.