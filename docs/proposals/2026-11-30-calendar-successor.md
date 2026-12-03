# Release calendar past December 2026: shadow evidence and the migration decision

Status: **decided Nov 30 2026 (operator-delegated): option 1, RC1E - implemented in repo 2.32.0 (`research_tools/range_rc1e.py`)**. Previously: proposed, not adopted. Repo 2.31.0, Nov 29 2026 review item D2. Nothing here changes a registered
forecast, the frozen calendar, the range job or any study identity.

## What uses which calendar

| Consumer | Calendar | Effect |
|---|---|---|
| Skill (package 12.4.27) | frozen CSV at its release hash, plus the dated current calendar while fresh (35 days) | the print flag for the operative sigma; unknown is reported, never "no print" |
| Range job, 4h / 24h / 72h | frozen CSV only (`desk/releases_2020_2026.csv`, sha256 `f7f1fd69…`) | release terms enter the B2 features of every horizon (`range_contract.decision_row`); past the last event the terms read as "no release" with a note |
| Market studies | the frozen CSV's bytes are inside their identity | unchanged |

Frozen coverage ends Dec 9 2026 (FOMC) and Dec 15 2026 (CPI, NFP, PPI). BEA prints (GDP, PCE) are on no calendar.

## Shadow evidence (`scripts/calendar_shadow.py`, consumer calendar-1.0.0)

- Every registered RC1D window from Oct 1 to Nov 30 2026 (963 windows): the shadow, at each forecast's own decision
  time, agrees with the job (0 disagreements, 0 blind windows). The current overlay is not admitted before its
  retrieval time, so no past decision is re-answered with later knowledge.
- The first window crossing a frozen family's coverage end is the 72h window decided Dec 7 2026 00:00Z (Dec 6, 7:00
  PM ET); it still contains the Dec 9 FOMC statement, so its release terms are unaffected.
- **The first window whose registered release terms would be wrong** is the 72h window decided Jan 5 2027 16:00Z
  (11:00 AM ET): it contains the Jan 8 NFP release (13:30Z), which the frozen calendar does not carry. From then on
  some 24h/72h forecasts each month carry a "no release" term where a scheduled release falls inside the window.
- The dated current calendar (retrieved Nov 30 2026) expires on Jan 4 2027 under the 35-day rule; it must be
  re-verified before it can answer anything after that.

## Why this is a successor, not a fix

The release terms are registered features of B2 under contract RC1D. Feeding a different calendar to the live job
changes those features for windows that the frozen calendar treats as empty, so it changes what the registered
contract computes. Under the evidence rules that is a new version with its own clock, never a retrospective
substitution and never an exemption for the frozen tests.

## Options for the operator (one decision)

1. **Successor contract (recommended for review).** Register RC1E: identical to RC1D except that the calendar is read
   through `research_tools/release_calendar` (frozen CSV at its hash, plus a dated current calendar per family,
   refreshed before its 35-day expiry). It starts its own clock on its activation date; RC1D continues unchanged and
   is scored as registered. The first window affected is Jan 5 2027, so registration is needed before then.
2. **Keep RC1D frozen and blind.** From Jan 5 2027 some windows carry "no release" terms beside a scheduled release;
   the forecasts are labelled by the shadow's comparison (this script) and analysed with that caveat.
3. **Pause RC1D windows that cross coverage.** Needs a range-job change (also a successor).

Any choice keeps the frozen calendar and its replay by hash unchanged.
