# Operational health

Generated 2026-12-13T07:39:53Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-13T07:38:18Z (1.6 min); 5 silence(s) over 90 min in the last 72 h, longest 1025 min. Native starts per closed day: 2026-12-10 2 of 96 automated runs; 2026-12-11 1 of 96 automated runs; 2026-12-12 2 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-13T07:38:18Z (1.6 min); last automated activity 2026-12-13T07:38:18Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 2, recovery 95; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 21.3 min.

**Range decisions:** 12-12T00:00 published; 12-12T04:00 published; 12-12T08:00 published; 12-12T12:00 published; 12-12T16:00 published; 12-12T20:00 published; 12-13T00:00 published; 12-13T04:00 published.

**PS1 decisions:** 12-12T00:00 executed; 12-12T04:00 executed; 12-12T08:00 executed; 12-12T12:00 executed; 12-12T16:00 executed; 12-12T20:00 executed; 12-13T00:00 executed; 12-13T04:00 executed.

**PS1 report coverage:** 0.8621 as of 2026-12-13T04:25:58.612Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-13T08:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-12T18:57:47Z: success; last success 2026-12-12T18:57:33Z); range-monitor.yml heartbeat stale (last run 2026-12-12T21:05:49Z: success; last success 2026-12-12T21:05:32Z); range-readiness.yml heartbeat fresh (last run 2026-12-12T11:57:45Z: success; last success 2026-12-12T11:57:27Z); newest scheduled start of any workflow 2026-12-13T07:37:00Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-13T07:27:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-13T07:27:10Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-13T07:28:56Z.