# Operational health

Generated 2026-12-16T14:52:08Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-16T14:50:10Z (2.0 min); 5 silence(s) over 90 min in the last 72 h, longest 1285 min. Native starts per closed day: 2026-12-13 2 of 97 automated runs; 2026-12-14 1 of 95 automated runs; 2026-12-15 1 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-16T14:50:10Z (2.0 min); last automated activity 2026-12-16T14:50:10Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 2, recovery 95; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 18.6 min.

**Range decisions:** 12-15T08:00 published; 12-15T12:00 published; 12-15T16:00 published; 12-15T20:00 published; 12-16T00:00 published; 12-16T04:00 published; 12-16T08:00 published; 12-16T12:00 published.

**PS1 decisions:** 12-15T08:00 executed; 12-15T12:00 executed; 12-15T16:00 executed; 12-15T20:00 executed; 12-16T00:00 executed; 12-16T04:00 executed; 12-16T08:00 executed; 12-16T12:00 executed.

**PS1 report coverage:** 0.8661 as of 2026-12-16T12:25:56.591Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-16T16:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-16T05:14:34Z: success; last success 2026-12-16T05:14:21Z); range-monitor.yml heartbeat fresh (last run 2026-12-16T06:48:29Z: success; last success 2026-12-16T06:48:18Z); range-readiness.yml heartbeat fresh (last run 2026-12-16T09:57:16Z: success; last success 2026-12-16T09:56:55Z); newest scheduled start of any workflow 2026-12-16T14:51:30Z.

**External timer (primary trigger):** arriving; 97 of 97 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-16T14:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-16T14:42:11Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-16T14:44:39Z.