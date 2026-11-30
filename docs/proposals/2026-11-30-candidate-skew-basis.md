# Candidate C-SKEW-BASIS-1: options skew change signed by the perp-spot basis

Status: **prepared for review; not registered, not launched.** Module `research_tools/candidate_skew_basis.py`
(candidate-skew-basis-0.1.0, spec sha256 `977a7af2a42caaf14cee5b0b0d48fe9931bdd6c9b4b4af4a099c44306f83bffc`). Nov 29 2026
review item E. Registering it is the operator's decision; nothing runs on a schedule.

## Hypothesis and mechanism

When the 30-day 25-delta risk reversal moves over four hours in the same direction as the perpetual's premium to spot,
the next 24h BTC perp return leans that way; when they disagree, it does not. Continuous: x = d_rr25 (vol points per
4h) x sign(basis). The mechanism (options and perp demand agreeing as the cleaner positioning signal) is a hypothesis,
not evidence; the desk has no prospectively supported directional finding (package `cases.md` section 5).

## Why this one (variants considered and rejected before any outcome was computed)

| Variant | Rejected because | Outcome viewed? |
|---|---|---|
| OI change conditional on price and volume | overlaps O42, whose retrospective primary was not supported (F24); a new variant on the same mechanism invites a garden of forking paths | no |
| Signed aggressive flow relative to contemporaneous depth | the depth input is 30 min old at hourly decisions (DIR1 shadow, Nov 30: 24 of 24 hours inputs-unavailable on `flow_per_depth`); not plausible coverage until depth is captured closer to the decision | no |
| 7-day skew (research_tools/options_skew.py, F1 lab design F-3) | the 7-day rr25 is usable on 0 of 23 recent hours under the legacy filter (market-study health, Nov 30); F1 already registers a rare-event threshold form | no |
| **30-day skew x basis sign (this)** | coverage: the registered 30-day pilot found an eligible bracket on 567 of 572 closed hours (211 gained, 0 lost vs the 45-day rule) | **no** |

No outcome, return, hit rate or slope has been computed on real data with any variant. The tests use synthetic inputs.

## Protocol (frozen in `SPEC`)

- Decisions: every 4H close; evaluation uses the 00:00 UTC decisions only, so 24h outcomes never overlap.
- Sources and ages: rr25 30d from the options_30d pilot captures (at or before the decision, at most 30 min old, a
  pair 3h50m-4h10m apart, both eligible); basis from the Binance perp and spot 1m closes of the minute ending at the
  decision; outcome from the perp 1m close 24h later.
- Missing data: every listed abstention is recorded with its reason; nothing is filled or carried forward.
- Transforms: standardization mean and sd from the training window only; z clipped at +-4.
- Position and costs: w = clip(z/2, -1, 1), 6 bp per unit turnover (12 bp stressed).
- Benchmark: zero exposure (primary contrast) and drift-only.
- Splits: train = the first 8 weeks of eligible decisions after registration; test = later; weekly blocks.
- Evaluation: weekly block bootstrap (2,000 resamples, fixed seed), 90% interval of the mean net return per decision.
- Looks: 12, 24 and 52 test weeks; only the registered primary is read at each.
- Multiplicity: joins the market-study family (proposal of Nov 11; not adopted) as a fifth primary, Bonferroni 0.10/5,
  alpha spent across the three looks.
- Promotion: interval excludes 0, both cost scenarios positive, at least 100 independent test decisions.
- Retirement: not supported at 52 weeks, or the stressed interval wholly below 0 at any look; never re-thresholded.

## Inputs that remain unavailable or unverified

- The rr25 30d series is computed by the pilot's own study code; a per-capture export for this candidate has not been
  built (the module takes the values as inputs). Until it exists the candidate cannot be run.
- Deribit quotes carry no venue greeks in the all-instrument capture; delta is model-derived (options_skew notes).
- BEA releases are on no calendar; windows with BEA prints are not excluded.
