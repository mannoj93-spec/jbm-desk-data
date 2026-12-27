# Operational health

Generated 2026-12-27T09:25:50Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-27T09:24:12Z (1.6 min); 14 silence(s) over 90 min in the last 72 h, longest 461 min. Native starts per closed day: 2026-12-24 5 of 96 automated runs; 2026-12-25 4 of 96 automated runs; 2026-12-26 5 of 94 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-27T09:24:12Z (1.6 min); last automated activity 2026-12-27T09:24:12Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 90; 92 of 95 slot intervals hold an automated critical success (92 hold any automated activity); longest gap between successes 42.6 min.

**Range decisions:** 12-26T04:00 published; 12-26T08:00 published; 12-26T12:00 published; 12-26T16:00 published; 12-26T20:00 published; 12-27T00:00 published; 12-27T04:00 published; 12-27T08:00 published.

**PS1 decisions:** 12-26T04:00 executed; 12-26T08:00 executed; 12-26T12:00 executed; 12-26T16:00 executed; 12-26T20:00 executed; 12-27T00:00 no-rebalance; 12-27T04:00 executed; 12-27T08:00 executed.

**PS1 report coverage:** 0.8694 as of 2026-12-27T08:31:06.097Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-27T12:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-27T02:35:29Z: success; last success 2026-12-27T02:35:09Z); range-monitor.yml heartbeat fresh (last run 2026-12-27T07:50:26Z: failure, found a problem: actions: range.yml run 52000583917 (2026-12-26T19:57:52Z) concluded cancelled with no record in the repository; last success 2026-12-26T15:55:55Z); range-readiness.yml heartbeat fresh (last run 2026-12-27T01:52:44Z: success; last success 2026-12-27T01:52:20Z); newest scheduled start of any workflow 2026-12-27T09:24:43Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-27T09:12:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-27T09:12:23Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-27T09:14:27Z.