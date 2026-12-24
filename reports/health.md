# Operational health

Generated 2026-12-24T19:41:51Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-24T19:40:15Z (1.6 min); 12 silence(s) over 90 min in the last 72 h, longest 469 min. Native starts per closed day: 2026-12-21 3 of 94 automated runs; 2026-12-22 4 of 97 automated runs; 2026-12-23 4 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-24T19:40:15Z (1.6 min); last automated activity 2026-12-24T19:40:15Z (critical success, native-schedule). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 92; 95 of 95 slot intervals hold an automated critical success (95 hold any automated activity); longest gap between successes 23.6 min.

**Range decisions:** 12-23T12:00 published; 12-23T16:00 published; 12-23T20:00 published; 12-24T00:00 published; 12-24T04:00 published; 12-24T08:00 published; 12-24T12:00 published; 12-24T16:00 published.

**PS1 decisions:** 12-23T12:00 executed; 12-23T16:00 no-rebalance; 12-23T20:00 executed; 12-24T00:00 executed; 12-24T04:00 executed; 12-24T08:00 executed; 12-24T12:00 executed; 12-24T16:00 no-rebalance.

**PS1 report coverage:** 0.8692 as of 2026-12-24T16:28:34.956Z; due since and not covered: 12-24T16:00 no-rebalance.

**Range availability:** status within expiry (expires 2026-12-24T20:30:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-24T16:31:21Z: success; last success 2026-12-24T16:31:02Z); range-monitor.yml heartbeat fresh (last run 2026-12-24T16:52:29Z: success; last success 2026-12-24T16:52:16Z); range-readiness.yml heartbeat fresh (last run 2026-12-24T02:54:35Z: success; last success 2026-12-24T02:54:11Z); newest scheduled start of any workflow 2026-12-24T19:38:26Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-24T19:27:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-24T19:27:15Z.
Recovery study-watch: fresh; passed; last check completion 2026-12-24T19:29:29Z.