# Research evidence

Generated 2026-12-23T23:29Z (input cutoff 2026-12-23T23:15Z). All times are UTC. lab-2.2-2026-09-24; code 6885e925f0d4; commit c9edac732fac292cb9ed2635c80165b5ca2f6b6c; cost model costs-1 (assumed fees). Refreshed by the Research lab workflow every 6 hours; anything older is stale.

## At a glance

| Signal | State |
|---|---|
| Workflow | this report was written by the research-lab run at 2026-12-23T23:29Z; whether that run and the collector succeeded is on the repository's Actions tab |
| Data freshness | input cutoff 2026-12-23T23:15Z (14 min before this report); collection health and data age per dataset: [latest.md](latest.md) |
| Research integrity (latest attempt) | 3 not required (bar-based) · 2 passed |
| Evidence maturity | 1 exploratory · 4 under prospective evaluation; no design is supported |
| Publication | 5 valid · 0 BLOCKED · 0 proposal-eligible ([skill_proposals.md](skill_proposals.md)) |

> Workflow success, fresh data and passed integrity checks are not evidence of a trading edge. Intervals are descriptive; decisions are as-of replays by a 6-hourly lab, not live executions.

## Designs

Signals are kept apart: **Data** is the state of this design's inputs (collection health is in [latest.md](latest.md)); **Integrity** is whether the required inputs of this attempt validated (hourly controls: policy conflicts, stored = labelled); **Publication** is whether this attempt may stand as the current result and, if supported, feed a proposal. `—` = not yet computable (not enough data).

| Module | Design @ version | Status | Evaluation retained / blocks (primary h) | Adjusted diff | Baseline residual diff (adj.) | Data | Integrity | Publication |
|---|---|---|---|---|---|---|---|---|
| flow_absorption | A1-flow-absorption @ ev-c368833b5ae6 | under prospective evaluation | 13/100 ; 12 | [-79.3 bp, +20.4 bp] | [-86.6 bp, +18.9 bp] | available | not required (bar-based) | valid |
| liq_exposure | C1-liquidation-cluster @ ev-eb20553bce1c | under prospective evaluation | 18/100 ; 12 | [-287.4 bp, +28.7 bp] | [-256.5 bp, +36.4 bp] | available | passed | valid |
| options_disagreement | F1-options-perp-disagreement @ ev-1c53cfe81c9f | under prospective evaluation | 2/100 ; 2 | [-142.4 bp, +2.8 bp] | [-145.2 bp, -6.5 bp] | available | passed | valid |
| cross_asset | G1-alt-stress-propagation @ ev-5cbc55c34b6d | under prospective evaluation | 24/100 ; 20 | [-34.2 bp, +41.0 bp] | [-33.7 bp, +45.0 bp] | available | not required (bar-based) | valid |
| deleveraging | H1-deleveraging-stress @ ev-02fcecefd1bf | exploratory | 0/100 ; 0 | — | — | available | not required (bar-based) | valid |

## Per design

### A1-flow-absorption @ ev-c368833b5ae6 - under prospective evaluation
Do weak-response heavy-flow windows differ from strong-response ones in subsequent flow-direction net return? Status: 13/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 13/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2118/2117/2117/2116/2117, reanalysis 46/46/46/46/46; 60m* eval 2118/2116/2116/1686/2116, reanalysis 46/46/46/28/46; 240m eval 2118/2114/2114/497/2114, reanalysis 46/46/46/11/46; 480m eval 2118/2109/2109/257/2109, reanalysis 46/46/46/6/46
- decision timing: 192 frozen events; lab persisted them 287.5 min (median, max 1356.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 18, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 18, episodes 13, scorable 13, retained 13 in 12 blocks; reference retained 141; test mean -25.2 bp vs reference +0.3 bp; 90% [-53.7 bp, +1.5 bp].
- frozen decisions: {'frozen_used': 254, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- variants tried in family A-flow: 15

### C1-liquidation-cluster @ ev-eb20553bce1c - under prospective evaluation
When sampled long liquidation exposure within 2% of mark is large, does BTC fall more than at scheduled times? Status: 18/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 18/100 retained test observations known
- horizons: primary 240 min (decides status and proposals); secondary 30, 60, 480 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T20:00Z to 2026-12-23T23:29Z; 2187 closed hours + 1 partial; 2164 hours with eligible candidates; 2164 selected (2155 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 1.8 min after the hour (median, range 0.0-57.0)
- selections: 9 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 1dd18213803650f9; equal to the stored selections: True
- labelled controls = stored selections: 2164 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2118/2117/2117/2115/2117, reanalysis 46/46/46/46/46; 60m eval 2118/2117/2117/1692/2117, reanalysis 46/46/46/28/46; 240m* eval 2118/2114/2114/498/2114, reanalysis 46/46/46/11/46; 480m eval 2118/2110/2110/256/2110, reanalysis 46/46/46/6/46
- decision timing: 25 frozen events; lab persisted them 280.9 min (median, max 2402.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 32, episodes 1, scorable 1, retained 1 in 1 blocks; reference retained 11; test mean -4.0 bp vs reference +7.1 bp; 90% —.
- prospective/evaluation: test firings 32, episodes 24, scorable 24, retained 18 in 12 blocks; reference retained 498; test mean -79.2 bp vs reference -4.6 bp; 90% [-168.1 bp, -11.6 bp].
- frozen decisions: {'frozen_used': 32, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (2): d2_5m / prospective / evaluation / 60m: 90% interval [-67.6 bp, -0.6 bp] lies on the opposite side of zero
- variants tried in family C-liquidation: 18

### F1-options-perp-disagreement @ ev-1c53cfe81c9f - under prospective evaluation
When 7-day risk reversal and perp funding disagree at extremes, does BTC follow the options side more than scheduled entries do? Status: 2/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 2/100 retained test observations known
- horizons: primary 480 min (decides status and proposals); secondary 30, 60, 240 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T00:00Z to 2026-12-23T23:29Z; 2207 closed hours + 1 partial; 2184 hours with eligible candidates; 2184 selected (2175 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 14.3 min after the hour (median, range 0.0-59.7)
- selections: 9 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 bd88f93b1d8a6a46; equal to the stored selections: True
- labelled controls = stored selections: 2184 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2118/2117/2117/2114/2117, reanalysis 66/66/66/66/45; 60m eval 2118/2116/2116/1659/2116, reanalysis 66/66/66/42/45; 240m eval 2118/2114/2114/496/2114, reanalysis 66/66/66/15/45; 480m* eval 2118/2110/2110/258/2110, reanalysis 66/66/66/8/45
- decision timing: 5 frozen events; lab persisted them 514.2 min (median, max 558.4) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 9, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 8; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 9, episodes 2, scorable 2, retained 2 in 2 blocks; reference retained 258; test mean -81.8 bp vs reference -12.0 bp; 90% [-142.4 bp, +2.8 bp].
- frozen decisions: {'frozen_used': 37, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): z2 / prospective / evaluation / 240m: 90% interval [-107.3 bp, -4.5 bp] lies on the opposite side of zero
- variants tried in family F-options: 23

### G1-alt-stress-propagation @ ev-5cbc55c34b6d - under prospective evaluation
After an ETH/SOL 5-minute shock with BTC calm, does BTC follow the alt more than scheduled entries do? Status: 24/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 24/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 2118/2117/2117/2116/2117, reanalysis 46/46/46/46/46; 60m* eval 2118/2116/2116/1678/2116, reanalysis 46/46/46/28/46; 240m eval 2118/2114/2114/498/2114, reanalysis 46/46/46/11/46; 480m eval 2118/2109/2109/257/2109, reanalysis 46/46/46/6/46
- decision timing: 24 frozen events; lab persisted them 273.3 min (median, max 704.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 24, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 28; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 24, episodes 24, scorable 24, retained 24 in 20 blocks; reference retained 1678; test mean -7.0 bp vs reference -12.0 bp; 90% [-14.1 bp, +23.1 bp].
- frozen decisions: {'frozen_used': 24, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (1): k3 / prospective / evaluation / 60m: chronological halves disagree (+17.2 bp vs -19.5 bp)
- variants tried in family G-cross: 15

### H1-deleveraging-stress @ ev-02fcecefd1bf - exploratory
Do OKX liquidation bursts accompanied by insurance-fund loss or ADL rows continue further than plain bursts? Status: no evaluation observations yet.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 0/100 retained test observations known
- horizons: primary 30 min (decides status and proposals); secondary 60, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m* eval 2142/2141/2141/2116/2141, reanalysis 70/70/70/46/70; 60m eval 2142/2140/2140/1686/2140, reanalysis 70/70/70/28/70; 240m eval 2142/2138/2138/497/2138, reanalysis 70/70/70/11/70; 480m eval 2142/2133/2133/257/2133, reanalysis 70/70/70/6/70
- decision timing: 239 frozen events; lab persisted them 252.5 min (median, max 1342.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 226; test mean — vs reference -6.8 bp; 90% —.
- frozen decisions: {'frozen_used': 348, 'revised_since_frozen': 143, 'not_reproduced': 0, 'late_replay': 0, 'new': 2}
- variants tried in family H-deleveraging: 5

