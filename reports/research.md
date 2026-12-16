# Research evidence

Generated 2026-12-16T08:49Z (input cutoff 2026-12-16T08:45Z). All times are UTC. lab-2.2-2026-09-24; code 6885e925f0d4; commit 625a0cb6af7b33401fb481c0b20e1bf90b4eade3; cost model costs-1 (assumed fees). Refreshed by the Research lab workflow every 6 hours; anything older is stale.

## At a glance

| Signal | State |
|---|---|
| Workflow | this report was written by the research-lab run at 2026-12-16T08:49Z; whether that run and the collector succeeded is on the repository's Actions tab |
| Data freshness | input cutoff 2026-12-16T08:45Z (4 min before this report); collection health and data age per dataset: [latest.md](latest.md) |
| Research integrity (latest attempt) | 3 not required (bar-based) · 2 passed |
| Evidence maturity | 1 exploratory · 4 under prospective evaluation; no design is supported |
| Publication | 5 valid · 0 BLOCKED · 0 proposal-eligible ([skill_proposals.md](skill_proposals.md)) |

> Workflow success, fresh data and passed integrity checks are not evidence of a trading edge. Intervals are descriptive; decisions are as-of replays by a 6-hourly lab, not live executions.

## Designs

Signals are kept apart: **Data** is the state of this design's inputs (collection health is in [latest.md](latest.md)); **Integrity** is whether the required inputs of this attempt validated (hourly controls: policy conflicts, stored = labelled); **Publication** is whether this attempt may stand as the current result and, if supported, feed a proposal. `—` = not yet computable (not enough data).

| Module | Design @ version | Status | Evaluation retained / blocks (primary h) | Adjusted diff | Baseline residual diff (adj.) | Data | Integrity | Publication |
|---|---|---|---|---|---|---|---|---|
| flow_absorption | A1-flow-absorption @ ev-c368833b5ae6 | under prospective evaluation | 12/100 ; 11 | [-98.9 bp, +27.4 bp] | [-107.3 bp, +25.8 bp] | available | not required (bar-based) | valid |
| liq_exposure | C1-liquidation-cluster @ ev-eb20553bce1c | under prospective evaluation | 16/100 ; 11 | [-313.1 bp, +25.2 bp] | [-334.0 bp, +55.8 bp] | available | passed | valid |
| options_disagreement | F1-options-perp-disagreement @ ev-1c53cfe81c9f | under prospective evaluation | 2/100 ; 2 | [-142.4 bp, +2.8 bp] | [-145.2 bp, -6.5 bp] | available | passed | valid |
| cross_asset | G1-alt-stress-propagation @ ev-5cbc55c34b6d | under prospective evaluation | 22/100 ; 19 | [-40.4 bp, +40.1 bp] | [-39.5 bp, +44.7 bp] | available | not required (bar-based) | valid |
| deleveraging | H1-deleveraging-stress @ ev-02fcecefd1bf | exploratory | 0/100 ; 0 | — | — | available | not required (bar-based) | valid |

## Per design

### A1-flow-absorption @ ev-c368833b5ae6 - under prospective evaluation
Do weak-response heavy-flow windows differ from strong-response ones in subsequent flow-direction net return? Status: 12/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 12/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1935/1934/1934/1933/1934, reanalysis 46/46/46/46/46; 60m* eval 1935/1934/1934/1541/1934, reanalysis 46/46/46/28/46; 240m eval 1935/1931/1931/453/1931, reanalysis 46/46/46/11/46; 480m eval 1935/1927/1927/235/1927, reanalysis 46/46/46/6/46
- decision timing: 168 frozen events; lab persisted them 286.0 min (median, max 1356.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 17, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 17, episodes 12, scorable 12, retained 12 in 11 blocks; reference retained 122; test mean -25.2 bp vs reference -0.3 bp; 90% [-54.7 bp, +5.3 bp].
- frozen decisions: {'frozen_used': 226, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- variants tried in family A-flow: 15

### C1-liquidation-cluster @ ev-eb20553bce1c - under prospective evaluation
When sampled long liquidation exposure within 2% of mark is large, does BTC fall more than at scheduled times? Status: 16/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 16/100 retained test observations known
- horizons: primary 240 min (decides status and proposals); secondary 30, 60, 480 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T20:00Z to 2026-12-16T08:49Z; 2004 closed hours + 1 partial; 1981 hours with eligible candidates; 1981 selected (1963 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 2.3 min after the hour (median, range 0.0-57.0)
- selections: 18 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 a5c6fc396ca02a49; equal to the stored selections: True
- labelled controls = stored selections: 1981 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1935/1935/1935/1933/1935, reanalysis 46/46/46/46/46; 60m eval 1935/1934/1934/1542/1934, reanalysis 46/46/46/28/46; 240m* eval 1935/1931/1931/454/1931, reanalysis 46/46/46/11/46; 480m eval 1935/1927/1927/234/1927, reanalysis 46/46/46/6/46
- decision timing: 22 frozen events; lab persisted them 292.2 min (median, max 2402.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 29, episodes 1, scorable 1, retained 1 in 1 blocks; reference retained 11; test mean -4.0 bp vs reference +7.1 bp; 90% —.
- prospective/evaluation: test firings 29, episodes 21, scorable 21, retained 16 in 11 blocks; reference retained 454; test mean -89.1 bp vs reference -3.7 bp; 90% [-180.7 bp, -13.4 bp].
- frozen decisions: {'frozen_used': 29, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (2): d2_5m / prospective / evaluation / 60m: 90% interval [-77.5 bp, -1.9 bp] lies on the opposite side of zero
- variants tried in family C-liquidation: 18

### F1-options-perp-disagreement @ ev-1c53cfe81c9f - under prospective evaluation
When 7-day risk reversal and perp funding disagree at extremes, does BTC follow the options side more than scheduled entries do? Status: 2/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 2/100 retained test observations known
- horizons: primary 480 min (decides status and proposals); secondary 30, 60, 240 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T00:00Z to 2026-12-16T08:49Z; 2024 closed hours + 1 partial; 2001 hours with eligible candidates; 2001 selected (1983 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 14.2 min after the hour (median, range 0.0-59.7)
- selections: 18 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 3865033d3d68331d; equal to the stored selections: True
- labelled controls = stored selections: 2001 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1935/1934/1934/1931/1934, reanalysis 66/66/66/66/45; 60m eval 1935/1934/1934/1533/1934, reanalysis 66/66/66/42/45; 240m eval 1935/1931/1931/455/1931, reanalysis 66/66/66/15/45; 480m* eval 1935/1927/1927/236/1927, reanalysis 66/66/66/8/45
- decision timing: 5 frozen events; lab persisted them 514.2 min (median, max 558.4) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 9, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 8; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 9, episodes 2, scorable 2, retained 2 in 2 blocks; reference retained 236; test mean -81.8 bp vs reference -12.0 bp; 90% [-142.4 bp, +2.8 bp].
- frozen decisions: {'frozen_used': 36, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- contradictory evidence (1): z2 / prospective / evaluation / 240m: 90% interval [-107.3 bp, -4.5 bp] lies on the opposite side of zero
- variants tried in family F-options: 23

### G1-alt-stress-propagation @ ev-5cbc55c34b6d - under prospective evaluation
After an ETH/SOL 5-minute shock with BTC calm, does BTC follow the alt more than scheduled entries do? Status: 22/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 22/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1935/1934/1934/1933/1934, reanalysis 46/46/46/46/46; 60m* eval 1935/1934/1934/1536/1934, reanalysis 46/46/46/28/46; 240m eval 1935/1931/1931/454/1931, reanalysis 46/46/46/11/46; 480m eval 1935/1927/1927/235/1927, reanalysis 46/46/46/6/46
- decision timing: 22 frozen events; lab persisted them 268.9 min (median, max 704.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 22, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 28; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 22, episodes 22, scorable 22, retained 22 in 19 blocks; reference retained 1536; test mean -11.8 bp vs reference -12.0 bp; 90% [-18.5 bp, +19.3 bp].
- frozen decisions: {'frozen_used': 22, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): k3 / prospective / evaluation / 60m: chronological halves disagree (+20.6 bp vs -43.3 bp)
- variants tried in family G-cross: 15

### H1-deleveraging-stress @ ev-02fcecefd1bf - exploratory
Do OKX liquidation bursts accompanied by insurance-fund loss or ADL rows continue further than plain bursts? Status: no evaluation observations yet.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 0/100 retained test observations known
- horizons: primary 30 min (decides status and proposals); secondary 60, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m* eval 1959/1958/1958/1933/1958, reanalysis 70/70/70/46/70; 60m eval 1959/1958/1958/1541/1958, reanalysis 70/70/70/28/70; 240m eval 1959/1955/1955/453/1955, reanalysis 70/70/70/11/70; 480m eval 1959/1951/1951/235/1951, reanalysis 70/70/70/6/70
- decision timing: 214 frozen events; lab persisted them 245.9 min (median, max 1342.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 202; test mean — vs reference -7.8 bp; 90% —.
- frozen decisions: {'frozen_used': 314, 'revised_since_frozen': 126, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- variants tried in family H-deleveraging: 5

