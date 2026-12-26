# Operational health

Generated 2026-12-26T22:05:17Z by health-1.5.0 (runner UTC clock at the check (time.time)). this report is written by the collector run; older than 90 min means no collector run has persisted a newer report - the scheduler may have been silent, the run may not have executed (no runner), may have failed, or may have failed to persist; its contents are not current.

**Native collector schedule (secondary trigger):** last scheduled collector run 2026-12-26T19:37:43Z (147.6 min); 14 silence(s) over 90 min in the last 72 h, longest 461 min. Native starts per closed day: 2026-12-23 4 of 97 automated runs; 2026-12-24 5 of 96 automated runs; 2026-12-25 4 of 96 automated runs. Each silence is in reports/health.json; incidents carry one summary row per day.

**Service continuity:** healthy; last persisted critical success 2026-12-26T22:03:30Z (1.8 min); last automated activity 2026-12-26T22:03:30Z (critical success, recovery). 45-min acceptance target met now. Last 24 h: 96 slots; runs by source native-schedule 5, recovery 89; 92 of 95 slot intervals hold an automated critical success (92 hold any automated activity); longest gap between successes 42.6 min.

**Range decisions:** 12-25T16:00 published; 12-25T20:00 published; 12-26T00:00 published; 12-26T04:00 published; 12-26T08:00 published; 12-26T12:00 published; 12-26T16:00 published; 12-26T20:00 published.

**PS1 decisions:** 12-25T16:00 no-rebalance; 12-25T20:00 executed; 12-26T00:00 executed; 12-26T04:00 executed; 12-26T08:00 executed; 12-26T12:00 executed; 12-26T16:00 executed; 12-26T20:00 executed.

**PS1 report coverage:** 0.8706 as of 2026-12-26T21:08:18.218Z; due since and not covered: none.

**Range availability:** status within expiry (expires 2026-12-27T00:40:00Z); 24h valid-current; 4h valid-current; 72h valid-current.

**Scoring backlog:** none.

**Native scheduled monitors:** stale (GitHub Actions API, scheduled runs); watchdog.yml heartbeat stale (last run 2026-12-26T19:43:55Z: success; last success 2026-12-26T19:43:29Z); range-monitor.yml heartbeat fresh (last run 2026-12-26T21:06:06Z: failure, found a problem: actions: range.yml run 52000583917 (2026-12-26T19:57:52Z) concluded cancelled with no record in the repository (no later scheduled run has succeeded); last success 2026-12-26T15:55:55Z); range-readiness.yml heartbeat fresh (last run 2026-12-26T02:37:06Z: success; last success 2026-12-26T02:36:36Z); newest scheduled start of any workflow 2026-12-26T21:05:52Z.

**External timer (primary trigger):** arriving; 96 of 96 opportunities on time in 24 h, 0 delayed, absent none; last arrival 2026-12-26T21:57:01Z. Arrivals only: whether each request was sent needs the provider's history.

**External timer token:** expiry not recorded - record token.expires_utc in docs/acceptance/timer.json; an expired token stops the primary trigger.

**Record integrity:** no malformed lines in the files read.

Recovery service-watch: fresh; passed; last check completion 2026-12-26T21:57:12Z.
Recovery study-watch: fresh; check failed; last check completion 2026-12-26T21:59:34Z.