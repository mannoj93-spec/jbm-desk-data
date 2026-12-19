# Operational health

Generated 2026-12-19T21:51:18Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-19T21:49:27Z (1.9 min); 15 silence(s) over 90 min in the last 72 h, longest 494 min. Native starts per closed day: 2026-12-16 3 of 97 automated runs; 2026-12-17 5 of 99 automated runs; 2026-12-18 4 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-19T21:49:27Z (1.9 min); last automated activity 2026-12-19T21:49:27Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 6, recovery 94; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 22.7 min.

**Range decisions:** 12-18T16:00 published; 12-18T20:00 published; 12-19T00:00 published; 12-19T04:00 published; 12-19T08:00 published; 12-19T12:00 published; 12-19T16:00 published; 12-19T20:00 published.

**PS1 decisions:** 12-18T16:00 executed; 12-18T20:00 executed; 12-19T00:00 executed; 12-19T04:00 executed; 12-19T08:00 executed; 12-19T12:00 executed; 12-19T16:00 executed; 12-19T20:00 no-rebalance.

**PS1 report coverage:** 0.8697 as of 2026-12-19T20:28:20.045Z; due since and not covered: 12-19T20:00 no-rebalance.

**Range availability:** status within expiry (expires 2026-12-20T00:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** fresh (GitHub Actions API, scheduled runs); watchdog.yml heartbeat fresh (last run 2026-12-19T20:33:02Z: success; last success 2026-12-19T20:32:48Z); range-monitor.yml heartbeat fresh (last run 2026-12-19T20:35:52Z: success; last success 2026-12-19T20:35:22Z); range-readiness.yml heartbeat fresh (last run 2026-12-19T01:38:50Z: success; last success 2026-12-19T01:38:25Z); newest scheduled start of any workflow 2026-12-19T21:42:55Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-19T21:42:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-19T21:44:21Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-19T21:44:56Z.