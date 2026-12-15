# Research evidence

Generated 2026-12-15T14:23Z (input cutoff 2026-12-15T14:15Z). All times are UTC. lab-2.2-2026-09-24; code 6885e925f0d4; commit 5eb511171d503e94f094546f815824e9311a8f5b; cost model costs-1 (assumed fees). Refreshed by the Research lab workflow every 6 hours; anything older is stale.

## At a glance

| Signal | State |
|---|---|
| Workflow | this report was written by the research-lab run at 2026-12-15T14:23Z; whether that run and the collector succeeded is on the repository's Actions tab |
| Data freshness | input cutoff 2026-12-15T14:15Z (8 min before this report); collection health and data age per dataset: [latest.md](latest.md) |
| Research integrity (latest attempt) | 3 not required (bar-based) · 2 passed |
| Evidence maturity | 1 exploratory · 4 under prospective evaluation; no design is supported |
| Publication | 5 valid · 0 BLOCKED · 0 proposal-eligible ([skill_proposals.md](skill_proposals.md)) |

> Workflow success, fresh data and passed integrity checks are not evidence of a trading edge. Intervals are descriptive; decisions are as-of replays by a 6-hourly lab, not live executions.

## Designs

Signals are kept apart: **Data** is the state of this design's inputs (collection health is in [latest.md](latest.md)); **Integrity** is whether the required inputs of this attempt validated (hourly controls: policy conflicts, stored = labelled); **Publication** is whether this attempt may stand as the current result and, if supported, feed a proposal. `—` = not yet computable (not enough data).

| Module | Design @ version | Status | Evaluation retained / blocks (primary h) | Adjusted diff | Baseline residual diff (adj.) | Data | Integrity | Publication |
|---|---|---|---|---|---|---|---|---|
| flow_absorption | A1-flow-absorption @ ev-c368833b5ae6 | under prospective evaluation | 12/100 ; 11 | [-100.3 bp, +26.0 bp] | [-108.7 bp, +25.3 bp] | available | not required (bar-based) | valid |
| liq_exposure | C1-liquidation-cluster @ ev-eb20553bce1c | under prospective evaluation | 16/100 ; 11 | [-291.4 bp, +31.7 bp] | [-332.6 bp, +59.1 bp] | available | passed | valid |
| options_disagreement | F1-options-perp-disagreement @ ev-1c53cfe81c9f | under prospective evaluation | 2/100 ; 2 | [-142.4 bp, +2.8 bp] | [-145.2 bp, -6.5 bp] | available | passed | valid |
| cross_asset | G1-alt-stress-propagation @ ev-5cbc55c34b6d | under prospective evaluation | 22/100 ; 19 | [-39.4 bp, +38.0 bp] | [-38.0 bp, +43.0 bp] | available | not required (bar-based) | valid |
| deleveraging | H1-deleveraging-stress @ ev-02fcecefd1bf | exploratory | 0/100 ; 0 | — | — | available | not required (bar-based) | valid |

## Per design

### A1-flow-absorption @ ev-c368833b5ae6 - under prospective evaluation
Do weak-response heavy-flow windows differ from strong-response ones in subsequent flow-direction net return? Status: 12/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 12/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1917/1916/1916/1915/1916, reanalysis 46/46/46/46/46; 60m* eval 1917/1915/1915/1524/1915, reanalysis 46/46/46/28/46; 240m eval 1917/1912/1912/449/1912, reanalysis 46/46/46/11/46; 480m eval 1917/1908/1908/233/1908, reanalysis 46/46/46/6/46
- decision timing: 167 frozen events; lab persisted them 284.0 min (median, max 1356.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 17, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 17, episodes 12, scorable 12, retained 12 in 11 blocks; reference retained 121; test mean -25.2 bp vs reference +0.6 bp; 90% [-55.6 bp, +4.6 bp].
- frozen decisions: {'frozen_used': 218, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 8}
- variants tried in family A-flow: 15

### C1-liquidation-cluster @ ev-eb20553bce1c - under prospective evaluation
When sampled long liquidation exposure within 2% of mark is large, does BTC fall more than at scheduled times? Status: 16/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 16/100 retained test observations known
- horizons: primary 240 min (decides status and proposals); secondary 30, 60, 480 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T20:00Z to 2026-12-15T14:23Z; 1986 closed hours + 1 partial; 1963 hours with eligible candidates; 1963 selected (1939 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 2.4 min after the hour (median, range 0.0-57.0)
- selections: 24 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 984479d8946acb94; equal to the stored selections: True
- labelled controls = stored selections: 1963 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1917/1916/1916/1914/1916, reanalysis 46/46/46/46/46; 60m eval 1917/1916/1916/1525/1916, reanalysis 46/46/46/28/46; 240m* eval 1917/1913/1913/449/1913, reanalysis 46/46/46/11/46; 480m eval 1917/1909/1909/232/1909, reanalysis 46/46/46/6/46
- decision timing: 22 frozen events; lab persisted them 292.2 min (median, max 2402.7) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 29, episodes 1, scorable 1, retained 1 in 1 blocks; reference retained 11; test mean -4.0 bp vs reference +7.1 bp; 90% —.
- prospective/evaluation: test firings 29, episodes 21, scorable 21, retained 16 in 11 blocks; reference retained 449; test mean -89.1 bp vs reference -4.0 bp; 90% [-185.8 bp, -12.2 bp].
- frozen decisions: {'frozen_used': 29, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 0}
- contradictory evidence (2): d2_5m / prospective / evaluation / 60m: 90% interval [-78.1 bp, -2.4 bp] lies on the opposite side of zero
- variants tried in family C-liquidation: 18

### F1-options-perp-disagreement @ ev-1c53cfe81c9f - under prospective evaluation
When 7-day risk reversal and perp funding disagree at extremes, does BTC follow the options side more than scheduled entries do? Status: 2/100 retained test observations before checkpoint 1.
- research integrity: passed; publication: valid
- checkpoint 1 pending: 2/100 retained test observations known
- horizons: primary 480 min (decides status and proposals); secondary 30, 60, 240 min (descriptive only)
- comparison coverage (hourly-first-available-2): 2026-09-23T00:00Z to 2026-12-15T14:23Z; 2006 closed hours + 1 partial; 1983 hours with eligible candidates; 1983 selected (1959 frozen earlier); 24 closed hours without a control (e.g. 12:00: missing collection: no record with required inputs available in this hour); availability 14.2 min after the hour (median, range 0.0-59.7)
- selections: 24 accepted this run, 0 proposals superseded by stored winners, 0 hours pending processing (decision after the cutoff), 0 stored records withheld at this cutoff
- controls used: sha256 5acfdb3686e4450c; equal to the stored selections: True
- labelled controls = stored selections: 1983 checked, 0 mismatches
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1917/1916/1916/1913/1916, reanalysis 66/66/66/66/45; 60m eval 1917/1915/1915/1517/1915, reanalysis 66/66/66/42/45; 240m eval 1917/1912/1912/451/1912, reanalysis 66/66/66/15/45; 480m* eval 1917/1908/1908/234/1908, reanalysis 66/66/66/8/45
- decision timing: 4 frozen events; lab persisted them 514.2 min (median, max 518.1) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 9, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 8; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 9, episodes 2, scorable 2, retained 2 in 2 blocks; reference retained 234; test mean -81.8 bp vs reference -12.0 bp; 90% [-142.4 bp, +2.8 bp].
- frozen decisions: {'frozen_used': 20, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 16}
- contradictory evidence (1): z2 / prospective / evaluation / 240m: 90% interval [-107.3 bp, -4.5 bp] lies on the opposite side of zero
- variants tried in family F-options: 23

### G1-alt-stress-propagation @ ev-5cbc55c34b6d - under prospective evaluation
After an ETH/SOL 5-minute shock with BTC calm, does BTC follow the alt more than scheduled entries do? Status: 22/100 retained test observations before checkpoint 1.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 22/100 retained test observations known
- horizons: primary 60 min (decides status and proposals); secondary 30, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m eval 1917/1916/1916/1915/1916, reanalysis 46/46/46/46/46; 60m* eval 1917/1915/1915/1520/1915, reanalysis 46/46/46/28/46; 240m eval 1917/1912/1912/450/1912, reanalysis 46/46/46/11/46; 480m eval 1917/1908/1908/233/1908, reanalysis 46/46/46/6/46
- decision timing: 22 frozen events; lab persisted them 268.9 min (median, max 704.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 22, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 28; test mean — vs reference -12.0 bp; 90% —.
- prospective/evaluation: test firings 22, episodes 22, scorable 22, retained 22 in 19 blocks; reference retained 1520; test mean -11.8 bp vs reference -12.0 bp; 90% [-18.9 bp, +18.5 bp].
- frozen decisions: {'frozen_used': 21, 'revised_since_frozen': 0, 'not_reproduced': 0, 'late_replay': 0, 'new': 1}
- contradictory evidence (1): k3 / prospective / evaluation / 60m: chronological halves disagree (+14.0 bp vs -19.5 bp)
- variants tried in family G-cross: 15

### H1-deleveraging-stress @ ev-02fcecefd1bf - exploratory
Do OKX liquidation bursts accompanied by insurance-fund loss or ADL rows continue further than plain bursts? Status: no evaluation observations yet.
- research integrity: not required (bar-based); publication: valid
- checkpoint 1 pending: 0/100 retained test observations known
- horizons: primary 30 min (decides status and proposals); secondary 60, 240, 480 min (descriptive only)
- comparison coverage: hourly controls at each whole-hour bar close whose bar is stored (bar-based; not affected by the collection-time policy)
- controls selected/mature/scorable/retained/baseline-usable (* primary): 30m* eval 1941/1940/1940/1915/1940, reanalysis 70/70/70/46/70; 60m eval 1941/1939/1939/1524/1939, reanalysis 70/70/70/28/70; 240m eval 1941/1936/1936/449/1936, reanalysis 70/70/70/11/70; 480m eval 1941/1932/1932/233/1932, reanalysis 70/70/70/6/70
- decision timing: 213 frozen events; lab persisted them 245.9 min (median, max 1342.5) after the assumed decision time (inputs + 60 s); as-of replay, not live execution
- prospective/reanalysis: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 0; test mean — vs reference —; 90% —.
- prospective/evaluation: test firings 0, episodes 0, scorable 0, retained 0 in 0 blocks; reference retained 201; test mean — vs reference -7.4 bp; 90% —.
- frozen decisions: {'frozen_used': 306, 'revised_since_frozen': 125, 'not_reproduced': 0, 'late_replay': 0, 'new': 8}
- variants tried in family H-deleveraging: 5

