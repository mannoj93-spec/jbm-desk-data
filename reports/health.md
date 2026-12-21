# Operational health

Generated 2026-12-21T01:15:47Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-20T22:54:07Z (141.7 min); 16 silence(s) over 90 min in the last 72 h, longest 494 min. Native starts per closed day: 2026-12-18 4 of 96 automated runs; 2026-12-19 5 of 100 automated runs; 2026-12-20 6 of 97 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-21T01:13:54Z (1.9 min); last automated activity 2026-12-21T01:13:54Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 90; 92 of 95 slot intervals hold an automated critical success (92 hold any automated activity); longest gap between successes 29.6 min.

**Range decisions:** 12-19T20:00 published; 12-20T00:00 published; 12-20T04:00 published; 12-20T08:00 published; 12-20T12:00 published; 12-20T16:00 published; 12-20T20:00 published; 12-21T00:00 published.

**PS1 decisions:** 12-19T20:00 no-rebalance; 12-20T00:00 executed; 12-20T04:00 executed; 12-20T08:00 executed; 12-20T12:00 executed; 12-20T16:00 executed; 12-20T20:00 executed; 12-21T00:00 no-rebalance.

**PS1 report coverage:** 0.8695 as of 2026-12-21T00:28:02.574Z; due since and not covered: 12-21T00:00 no-rebalance.

**Range availability:** status within expiry (expires 2026-12-21T04:25:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-20T22:52:21Z: success; last success 2026-12-20T22:52:04Z); range-monitor.yml heartbeat fresh (last run 2026-12-21T00:46:01Z: success; last success 2026-12-21T00:45:50Z); range-readiness.yml heartbeat fresh (last run 2026-12-20T01:24:34Z: success; last success 2026-12-20T01:24:11Z); newest scheduled start of any workflow 2026-12-21T00:45:50Z.

**External timer (primary trigger):** gaps; 95 of 96 opportunities on time in 24 h, 0 delayed, absent 2026-12-21T00:57:00Z; last arrival 2026-12-21T01:12:02Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-21T01:12:18Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-21T01:14:14Z.