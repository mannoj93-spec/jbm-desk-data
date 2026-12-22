# Operational health

Generated 2026-12-22T17:30:55Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-22T14:56:30Z (154.4 min); 15 silence(s) over 90 min in the last 72 h, longest 579 min. Native starts per closed day: 2026-12-19 5 of 100 automated runs; 2026-12-20 6 of 97 automated runs; 2026-12-21 3 of 94 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-22T17:29:00Z (1.9 min); last automated activity 2026-12-22T17:29:00Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 4, recovery 92; 94 of 95 slot intervals hold an automated critical success (94 hold any automated activity); longest gap between successes 23.7 min.

**Range decisions:** 12-21T12:00 published; 12-21T16:00 published; 12-21T20:00 published; 12-22T00:00 published; 12-22T04:00 published; 12-22T08:00 published; 12-22T12:00 published; 12-22T16:00 published.

**PS1 decisions:** 12-21T12:00 executed; 12-21T16:00 executed; 12-21T20:00 executed; 12-22T00:00 executed; 12-22T04:00 executed; 12-22T08:00 executed; 12-22T12:00 no-rebalance; 12-22T16:00 executed.

**PS1 report coverage:** 0.8701 as of 2026-12-22T16:27:42.993Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-22T20:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-22T15:53:56Z: success; last success 2026-12-22T15:53:26Z); range-monitor.yml heartbeat fresh (last run 2026-12-22T12:59:50Z: success; last success 2026-12-22T12:59:32Z); range-readiness.yml heartbeat fresh (last run 2026-12-22T03:29:30Z: success; last success 2026-12-22T03:29:04Z); newest scheduled start of any workflow 2026-12-22T17:14:10Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-22T17:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-22T17:27:16Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-22T17:29:31Z.