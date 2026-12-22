# Research evidence

Generated 2026-12-22T14:33Z (input cutoff 2026-12-22T14:30Z). All times are UTC. lab-2.2-2026-09-24; code 6885e925f0d4; commit d5679e54070f915a171566439b177614c43e261c; cost model costs-1 (assumed fees). Refreshed by the Research lab workflow every 6 hours; anything older is stale.

## At a glance

| Signal | State |
|---|---|
| Workflow | this report was written by the research-lab run at 2026-12-22T14:33Z; whether that run and the collector succeeded is on the repository's Actions tab |
| Data freshness | input cutoff 2026-12-22T14:30Z (3 min before this report); collection health and data age per dataset: [latest.md](latest.md) |
| Research integrity (latest attempt) | 3 not required (bar-based) · 2 passed |
| Evidence maturity | 1 exploratory · 4 under prospective evaluation; no design is supported |
| Publication | 5 valid · 0 BLOCKED · 0 proposal-eligible ([skill_proposals.md](skill_proposals.md)) |

> Workflow success, fresh data and passed integrity checks are not evidence of a trading edge. Intervals are descriptive; decisions are as-of replays by a 6-hourly lab, not live executions.

## Designs

Signals are kept apart: **Data** is the state of this design's inputs (collection health is in [latest.md](latest.md)); **Integrity** is whether the required inputs of this attempt validated (hourly controls: policy conflicts, stored = labelled); **Publication** is whether this attempt may stand as the current result and, if supported, feed a proposal. `—` = not yet computable (not enough data).

| Module | Design @ version | Status | Evaluation retained / blocks (primary h) | Adjusted diff | Baseline residual diff (adj.) | Data | Integrity | Publication |
|---|---|---|---|---|---|---|---|---|
| flow_absorption | A1-flow-absorption @ ev-c368833b5ae6 | under prospective evaluation | 13/100 ; 12 | [-78.9 bp, +22.2 bp] | [-86.2 bp, +18.7 bp] | available | not required (bar-based) | valid |
| liq_exposure | C1-liquidation-cluster @ ev-eb20553bce1c | under prospective evaluation | 18/100 ; 12 | [-299.2 bp, +21.9 bp] | [-294.0 bp, +32.3 bp] | available | passed | valid |
| options_disagreement | F1-options-perp-disagreement @ ev-1c53cfe81c9f | under prospective evaluation | 2/100 ; 2 | [-142.4 bp, +2.8 bp] | [-145.2 bp, -6.5 bp] | available | passed | valid |
| cross_asset | G1-alt-stress-propagation @ ev-5cbc55c34b6d | under prospective evaluation | 24/100 ; 20 | [-35.9 bp, +39.9 bp] | [-35.4 bp, +44.5 bp] | available | not required (bar-based) | valid |
| deleveraging | H1-deleveraging-stress @ ev-02fcecefd1bf | exploratory | 0/100 ; 0 | — | — | available | not required (bar-based) | valid |

## Per design

### A1-flow-absorption @ ev-c368833b5ae6 - under prospective evaluation
Do weak-response heavy-flow windows differ from strong-response ones in subsequent flow-direction net return? Status: 13/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 13/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2085/2084/2084/2083/2084, reanalysis 46/46/46/46/46; 60m* eval 2085/2084/2084/1661/2084, reanalysis 46/46/46/28/46; 240m eval 2085/2081/2081/489/2081, reanalysis 46/46/46/11/46; 480m eval 2085/2077/2077/254/2077, reanalysis 46/46/46/6/46
- decision timing: 188 frozen events; lab persisted them 292.1 min (median, max 1356.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 18, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 18, episodes 13, scorable 13, retained 13 in 12 blocks; reference retained 138; test mean -25.2 bp vs reference -2.4 bp; 90% [-50.6 bp, +4.9 bp].
- frozen decisions: {'frozen_used': 249, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- variants tried in family A-flow: 15

### C1-liquidation-cluster @ ev-eb20553bce1c - under prospective evaluation
When sampled long liquidation exposure within 2% of mark is large, does BTC fall more than at scheduled times? Status: 18/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 18/100 retained test observations known
- horizons: primary 240 min (decides status and proposals); secondary 30, 60, 480 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T20:00Z to 2026-12-22T14:33Z; 2154 closed hours + 1 partial; 2131 hours with eligible candidates; 2131 selected (2117 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 1.9 min after the hour (median, range 0.0-57.0)
- selections: 14 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 206cc9addde33547; equal to the stored selections: True
- labelled controls = stored selections: 2131 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2085/2084/2084/2082/2084, reanalysis 46/46/46/46/46; 60m eval 2085/2084/2084/1669/2084, reanalysis 46/46/46/28/46; 240m* eval 2085/2081/2081/490/2081, reanalysis 46/46/46/11/46; 480m eval 2085/2077/2077/253/2077, reanalysis 46/46/46/6/46
- decision timing: 25 frozen events; lab persisted them 280.9 min (median, max 2402.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 32, episodes 1, scorable 1, retained 1 in 1 blocks; reference retained 11; test mean -4.0 bp vs reference +7.1 bp; 90% —.
- prospective/evaluation: test firings 32, episodes 24, scorable 24, retained 18 in 12 blocks; reference retained 490; test mean -79.2 bp vs reference -4.1 bp; 90% [-166.9 bp, -13.5 bp].
- frozen decisions: {'frozen_used': 32, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): d2_5m / prospective / evaluation / 240m: 90% interval [-166.9 bp, -13.5 bp] lies on the opposite side of zero
- variants tried in family C-liquidation: 18

### F1-options-perp-disagreement @ ev-1c53cfe81c9f - under prospective evaluation
When 7-day risk reversal and perp funding disagree at extremes, does BTC follow the options side more than scheduled entries do? Status: 2/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 2/100 retained test observations known
- horizons: primary 480 min (decides status and proposals); secondary 30, 60, 240 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T00:00Z to 2026-12-22T14:33Z; 2174 closed hours + 1 partial; 2151 hours with eligible candidates; 2151 selected (2137 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 14.3 min after the hour (median, range 0.0-59.7)
- selections: 14 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 1281f90cb7cc9cc0; equal to the stored selections: True
- labelled controls = stored selections: 2151 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2085/2084/2084/2081/2084, reanalysis 66/66/66/66/45; 60m eval 2085/2084/2084/1639/2084, reanalysis 66/66/66/42/45; 240m eval 2085/2081/2081/489/2081, reanalysis 66/66/66/15/45; 480m* eval 2085/2077/2077/254/2077, reanalysis 66/66/66/8/45
- decision timing: 5 frozen events; lab persisted them 514.2 min (median, max 558.4) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 9, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 8; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 9, episodes 2, scorable 2, retained 2 in 2 blocks; reference retained 254; test mean -81.8 bp vs reference -12.0 bp; 90% [-142.4 bp, +2.8 bp].
- frozen decisions: {'frozen_used': 37, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): z2 / prospective / evaluation / 240m: 90% interval [-107.3 bp, -4.5 bp] lies on the opposite side of zero
- variants tried in family F-options: 23

### G1-alt-stress-propagation @ ev-5cbc55c34b6d - under prospective evaluation
After an ETH/SOL 5-minute shock with BTC calm, does BTC follow the alt more than scheduled entries do? Status: 24/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 24/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2085/2084/2084/2083/2084, reanalysis 46/46/46/46/46; 60m* eval 2085/2084/2084/1653/2084, reanalysis 46/46/46/28/46; 240m eval 2085/2081/2081/490/2081, reanalysis 46/46/46/11/46; 480m eval 2085/2077/2077/254/2077, reanalysis 46/46/46/6/46
- decision timing: 24 frozen events; lab persisted them 273.3 min (median, max 704.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 24, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 28; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 24, episodes 24, scorable 24, retained 24 in 20 blocks; reference retained 1653; test mean -7.0 bp vs reference -12.0 bp; 90% [-14.1 bp, +22.7 bp].
- frozen decisions: {'frozen_used': 24, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): k3 / prospective / evaluation / 60m: chronological halves disagree (+17.2 bp vs -19.5 bp)
- variants tried in family G-cross: 15

### H1-deleveraging-stress @ ev-02fcecefd1bf - exploratory
Do OKX liquidation bursts accompanied by insurance-fund loss or ADL rows continue further than plain bursts? Status: no evaluation observations yet.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 0/100 retained test observations known
- horizons: primary 30 min (decides status and proposals); secondary 60, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m* eval 2109/2108/2108/2083/2108, reanalysis 70/70/70/46/70; 60m eval 2109/2108/2108/1661/2108, reanalysis 70/70/70/28/70; 240m eval 2109/2105/2105/489/2105, reanalysis 70/70/70/11/70; 480m eval 2109/2101/2101/254/2101, reanalysis 70/70/70/6/70
- decision timing: 232 frozen events; lab persisted them 253.4 min (median, max 1342.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 220; test mean — vs reference -8.0 bp; 90% —.
- frozen decisions: {'frozen_used': 336, 'revised_since_frozen': 136, 'not_reproduced': 0, 'late_replay': 0, 'new': 2}
- variants tried in family H-deleveraging: 5

