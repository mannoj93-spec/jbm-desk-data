"""Read-only operational diagnostics for market studies; never changes its frozen research identity.

report writes health reports and a separate source-quality incident journal; check recomputes on the current
clock without writing. Operational alerts are not research admission or promotion criteria.
"""
import argparse
import copy
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import statistics
import time

from desk import stream_util as U
from research_tools.market_studies import core as K, experiments as X

ROOT = Path(__file__).resolve().parent
SCHEMA = 'market-study-health/1'
GRACE = 5 * K.MIN             # allow final evidence persistence before declaring a missed deadline
STALE = 45 * K.MIN


def distribution(xs):
    xs = sorted(x for x in xs if x is not None)
    return {'n': len(xs), 'min': min(xs) if xs else None, 'median': statistics.median(xs) if xs else None,
            'p90': xs[min(len(xs)-1, int(.9*(len(xs)-1)))] if xs else None, 'max': max(xs) if xs else None}


def coverage(opportunities):
    counts = Counter(x['state'] for x in opportunities)
    good = [x for x in opportunities if x['state'] == 'ok']
    streak = 0
    for x in reversed(opportunities):
        if x['state'] == 'ok':
            break
        streak += 1
    n = len(opportunities)
    return {'due': n, 'successful': len(good), 'coverage': len(good)/n if n else None,
            'states': dict(counts), 'consecutive_misses': streak,
            'last_success_ms': max((x['success_ms'] for x in good), default=None)}


def period_coverage(closed, pending, since):
    """Keep the closed denominator; a verified newer success can clear the current miss alarm."""
    closed = [x for x in closed if x['slot'] >= since]
    pending = [x for x in pending if x['slot'] >= since and x['state'] == 'ok']
    out = coverage(closed)
    recovered = bool(pending and out['consecutive_misses'] and
                     max(x['slot'] for x in pending) > max(x['slot'] for x in closed))
    out.update(pending_successful=len(pending), recovered_before_close=recovered,
               active_consecutive_misses=0 if recovered else out['consecutive_misses'])
    return out


def capture_coverage(closed, pending, since, grouped=False):
    out = period_coverage(closed, pending, since)
    if grouped:
        by_time = defaultdict(list)
        for x in closed:
            if x['slot'] >= since:
                by_time[x['slot']].append(x)
        # Four liquidation vintages at one capture time are one opportunity for the continuity alarm.
        times = [{'state': 'ok' if any(x['state'] == 'ok' for x in xs) else 'missed', 'success_ms': t}
                 for t, xs in sorted(by_time.items())]
        out['consecutive_misses'] = coverage(times)['consecutive_misses']
        out['recovered_before_close'] = bool(out['recovered_before_close'] and out['consecutive_misses'])
        out['active_consecutive_misses'] = 0 if out['recovered_before_close'] else out['consecutive_misses']
    return out


def study_coverage(closed, pending, since):
    out = period_coverage(closed, pending, since)
    rows = [r for r in closed if r['slot'] >= since]
    recorded = sum(bool(r['recorded']) for r in rows)
    abstained = sum(r['forecast_state'] == 'abstained' for r in rows)
    out.update(recorded=recorded, eligible_forecasts=sum(r['eligible_forecast'] for r in rows),
               recorded_on_time=sum(r.get('recorded_on_time') is True for r in rows), scheduled=len(rows),
               abstained=abstained, abstention_rate=abstained / recorded if recorded else None)
    return out


def abstention_warning(out, kind, summary):
    # A usability warning, not an outage, research threshold, or reason to relax eligibility.
    if summary['recorded'] >= 6 and summary['abstention_rate'] > .2:
        out['warnings'].append(f'{kind}: {summary["abstained"]}/{summary["recorded"]} recorded closed '
                               'opportunities abstained in 24h (>20%; operational warning only)')


def state_v2_eligible_slots(base):
    """Hours for which the separately registered state-v2 published an eligible forecast (repo 2.31.0; first
    proposed in draft PR #69). None - never an empty set standing for "no hours" - when v2 is not registered, not
    activated, paused or unreadable: an unreadable v2 never excuses a v1 miss."""
    from research_tools.state_v2 import core as V
    from research_tools.state_v2.__main__ import paused
    try:
        if not (base / V.STREAM / 'registration.jsonl').exists() or not V.activation(base) or paused(base):
            return None
        return {f['data']['slot'] for f, c in V.verified(base) if c and c['data']['eligible']}
    except Exception:                                       # unreadable v2 records never excuse a v1 miss
        return None


def state_v1_superseded(missed, v2_slots):
    """True only when EVERY trailing missed state-v1 opportunity was a documented abstention (v1 ran, recorded the
    abstention, and recorded it by its deadline) for an hour in which state-v2 made an eligible forecast in that
    exact slot (repo 2.31.0; Nov 29 review D3). A missing or late v1 record, an unreadable v2 (None), or v2 missing
    even one of those slots keeps the alert. v1's threshold is not widened and no v2 forecast is credited to v1."""
    if not missed or v2_slots is None:
        return False
    return all(x['recorded'] and x.get('recorded_on_time') is True and x['forecast_state'] == 'abstained'
               and x['slot'] in v2_slots for x in missed)


def timer_credential(base, now_ms):
    """The primary external timer's credential: recorded expiry state and rotation check, from the timer
    declaration - status only, never the credential. Unrecorded stays 'unknown' (repo 2.31.0; review D3)."""
    import datetime as _dt
    import health as Hh
    t = Hh.timer_token(base, _dt.datetime.fromtimestamp(now_ms / 1000, _dt.timezone.utc))
    decl = Hh.jload(Path(base) / Hh.TIMER_DECLARATION, {}) or {}
    tok = decl.get('token') if isinstance(decl.get('token'), dict) else {}
    rc = tok.get('rotation_checked_utc')
    return {'expiry_state': 'unknown' if t['state'] == 'unrecorded' else t['state'],
            'expires_utc': t.get('expires_utc'), 'days_left': t.get('days_left'),
            'rotation_checked_utc': rc if isinstance(rc, str) and rc else None,
            'rotation_check': 'recorded' if isinstance(rc, str) and rc else 'unknown',
            'source': Hh.TIMER_DECLARATION}


def state_v2_health(base, now, out):
    from research_tools.state_v2 import core as V
    from research_tools.state_v2.__main__ import paused
    if not (base / V.STREAM / 'registration.jsonl').exists():
        out['warnings'].append('State v2 awaiting separate registration and activation')
        return
    if not V.Journal(base, 'registration').get('state-v2'):
        raise ValueError('State v2 registration record missing')
    a = V.activation(base)             # file exists: integrity validation, no reader registration
    if not a:
        out['warnings'].append('State v2 registered but not activated')
        reg = V.Journal(base, 'registration').get('state-v2')
        if now - reg['data']['created_ms'] > STALE:
            out['alerts'].append('State v2 registration unconfirmed for more than 45 minutes')
        return
    rows = V.verified(base)
    byslot = {f['data']['slot']: (f, c) for f, c in rows}
    from state_score_verifier import verify
    scores = verify(base, rows, now)
    out['state_v2_verification'] = {'state': 'verified', 'scores': len(scores)}
    cfg = V.protocol()['state']
    required = cfg['bootstrap_block_observations'] * cfg['minimum_blocks']
    out['state_v2_progress'] = {'scored': len(scores), 'minimum_scored_for_interval': required,
        'remaining_scored_for_interval': max(0, required-len(scores)),
        'block_observations': cfg['bootstrap_block_observations'],
        'complete_block_equivalents': len(scores) // cfg['bootstrap_block_observations'],
        'minimum_blocks': cfg['minimum_blocks'],
        'review_due_ms': a['first_slot'] + cfg['review_days'] * K.DAY,
        'interpretation': 'Block equivalents are not independent samples. Frozen interval and review rules; no automatic promotion.'}
    closed, pending = [], []
    pending_outcomes = overdue = 0
    for f, c in rows:
        if c and c['data']['eligible'] and f['id'] not in scores:
            if now > f['data']['end_ms'] + 2 * K.HOUR:
                overdue += 1
            else:
                pending_outcomes += 1
    for slot in V.slots(max(a['first_slot'], now - K.DAY), now, K.HOUR):
        f, c = byslot.get(slot, (None, None))
        d = f['data'] if f else {}
        ok = bool(c and c['data']['eligible'])
        state = 'ok' if ok else d.get('state', 'no-run')
        if state == 'ready':
            state = 'late-publication' if c else 'unconfirmed'
        detail = {'slot': slot, 'state': state, 'recorded': f is not None,
                  'eligible_forecast': ok, 'forecast_state': d.get('state'),
                  'success_ms': c['data']['confirmed_ms'] if ok else None,
                  'reasons': d.get('reasons') or [d.get('reason', '')]}
        (closed if now >= slot + 25 * K.MIN + GRACE else pending).append(detail)
    summary = study_coverage(closed, pending, now - K.DAY)
    summary.update(first_slot=a['first_slot'], paused=paused(base), opportunities=closed,
                   pending_outcomes=pending_outcomes, overdue_scores=overdue)
    out['studies']['state_v2'] = summary
    out['depth_diagnostics']['state_v2_last_24h'] = depth_diagnostics(rows, now - K.DAY, now)
    abstention_warning(out, 'state_v2', summary)
    runs = [r['data']['ended_ms'] for r in V.Journal(base, 'runs').rows
            if r['data']['stage'] == 'prepare' and r['data']['state'] == 'completed']
    if not summary['paused']:
        if now >= a['first_slot'] + STALE and (not runs or now - max(runs) > STALE):
            out['alerts'].append('No successful state-v2 preparation in 45 minutes')
        if summary['active_consecutive_misses'] >= 2:
            out['alerts'].append('State v2: consecutive closed opportunities not eligible')
    if overdue:
        out['alerts'].append(f'State v2: {overdue} scores overdue by more than two hours')


def depth_diagnostics(rows, since, now):
    records, reasons, ages = [], Counter(), []
    for f, _ in rows:
        d = f['data']
        if d['study'] != 'state' or not since <= d['slot'] <= now:
            continue
        depth = d.get('row', {}).get('inputs', {}).get('sources', {}).get('depth', {})
        age = depth.get('age_s')
        if age is not None:
            ages.append(age / 60)
        why = d.get('reasons') or ([d['reason']] if d.get('reason') else [])
        if d['state'] == 'abstained':
            reasons.update(why or ['unspecified abstention'])
        records.append({'slot': d['slot'], 'state': d['state'], 'depth_state': depth.get('state', 'unavailable'),
                        'depth_age_minutes': age / 60 if age is not None else None, 'reasons': why})
    return {'forecasts': len(records), 'abstained': sum(x['state'] == 'abstained' for x in records),
            'missing_depth_age': sum(x['depth_age_minutes'] is None for x in records),
            'depth_age_minutes': distribution(ages), 'abstention_reasons': dict(reasons), 'records': records,
            'interpretation': 'Recorded as-of depth ages; unavailable ages are not zero. No feature reselection or threshold changes.'}


def selected_options(d, legs, horizon):
    """Resolve only the immutable strikes/expiries used by this RR25 horizon; never reselect."""
    rr = d[horizon]
    if rr['state'] != 'ok':
        return []
    selected = []
    if not rr.get('expiries'):
        raise ValueError('Usable RR25 has no selected expiries')
    for expiry in dict.fromkeys(rr['expiries']):
        info = d['expiries'][expiry]
        if info['state'] != 'ok':
            raise ValueError('Selected options expiry is not usable')
        for side, key in [('C', 'call_K'), ('P', 'put_K')]:
            matches = []
            for leg in legs:
                parts = (leg.get('instrument') or '').split('-')
                if len(parts) != 4 or parts[0] != 'BTC' or parts[1] != expiry or parts[3] != side:
                    continue
                if float(parts[2]) == info['pair'][key]:
                    matches.append(leg)
            if len(matches) != 1:
                raise ValueError('Selected options leg missing or ambiguous')
            selected.append(matches[0])
    return selected


def bound_scores(base, forecasts):
    out = []
    for r in K.Journal(base, 'scores').rows:
        f, c = forecasts.get(r['id'], (None, None))
        d = r['data']
        if not f or not c or not c['data']['eligible'] or d['forecast_sha'] != f['sha256'] or d['confirmation_sha'] != c['sha256']:
            raise ValueError('Unbound operational score')
        out.append((f['data'], d))
    return out


def paired_diagnostics(pairs):
    groups = defaultdict(list)
    for f, s in pairs:
        if f['study'] == 'paired':
            groups[f['entries']['combined_synchronized_clock']].append((f, s))
    means = [statistics.mean(s['primary_difference'] for _, s in rows) for rows in groups.values()]
    clocks = [f['entries']['perp_original_clock'] == f['entries']['perp_synchronized_clock']
              for rows in groups.values() for f, _ in rows]
    entries = sorted(groups)
    # Distinct entry windows can still overlap. No count here is an effective sample size.
    disjoint, end = 0, None
    for t in entries:
        if end is None or t >= end:
            disjoint += 1
            end = t + K.HOUR
    return {'scored_forecasts': len(clocks), 'unique_entries': len(groups),
            'repeated_entry_groups': sum(len(v) > 1 for v in groups.values()),
            'largest_disjoint_60m_subset': disjoint,
            'equal_entry_clock_share': statistics.mean(clocks) if clocks else None,
            'entry_grouped_mean_difference': statistics.mean(means) if means else None,
            'interpretation': 'Sensitivity only: average within each shared entry, then across entries. '
                              'Overlapping windows remain dependent; no new primary, interval or support claim. '
                              'Equal minute entry clocks cannot establish a subminute execution or latency advantage.'}


def options_diagnostics(base, rows):
    ages, spreads, delta = [], [], []
    rejected, sizes, signatures, switches = Counter(), Counter(), {}, Counter()
    expiry_sets, rolls, count = {}, 0, 0
    last_usable, transitions = {}, Counter()
    selected = {h: [] for h in ('rr25_7d', 'rr25_30d')}
    usable = Counter()
    for r in rows:
        d = r['data']
        path = (Path(base) / d['legs_file']).resolve()
        if not path.is_relative_to((Path(base) / K.STREAM / 'option_legs').resolve()):
            raise ValueError('Options evidence path outside study directory')
        raw = gzip.decompress(path.read_bytes())
        if hashlib.sha256(raw).hexdigest() != d['legs_sha']:
            raise ValueError('Options leg evidence hash mismatch')
        legs = json.loads(raw)
        for horizon in selected:
            chosen = selected_options(d, legs, horizon)
            selected[horizon].extend(chosen)
            usable[horizon] += bool(chosen)
        for leg in legs:
            count += 1
            rejected.update(set(leg['reasons']))
            sizes[leg['size_state']] += 1
            ages.append(leg['quote_age_ms'])
            spreads.append(leg['relative_spread'])
            delta.append(leg['delta_distance'])
        # Strike changes within the same expiry are distinct from changes of interpolation expiries.
        for expiry, info in d['expiries'].items():
            if info['state'] == 'ok':
                sig = (info['pair']['call_K'], info['pair']['put_K'])
                if expiry in signatures and signatures[expiry] != sig:
                    switches[expiry] += 1
                signatures[expiry] = sig
        for horizon in ('rr25_7d', 'rr25_30d'):
            current = tuple(d[horizon].get('expiries', [])) if d[horizon]['state'] == 'ok' else None
            is_usable = current is not None
            if horizon in last_usable and last_usable[horizon] != is_usable:
                transitions[horizon] += 1
            last_usable[horizon] = is_usable
            if current:
                if horizon in expiry_sets and current != expiry_sets[horizon]:
                    rolls += 1
                expiry_sets[horizon] = current
    return {'captures': len(rows), 'legs': count, 'rejection_counts': dict(rejected),
            'size_states': dict(sizes), 'quote_age_ms': distribution(ages),
            'relative_spread': distribution(spreads), 'delta_distance': distribution(delta),
            'eligibility_transitions_by_horizon': dict(transitions),
            'selected_strike_changes_by_expiry': dict(switches), 'bracketing_expiry_changes': rolls,
            'selected_by_horizon': {h: {'usable_captures': usable[h], 'legs': len(ls),
                'quote_age_ms': distribution([l['quote_age_ms'] for l in ls]),
                'relative_spread': distribution([l['relative_spread'] for l in ls]),
                'delta_distance': distribution([l['delta_distance'] for l in ls]),
                'size_states': dict(Counter(l['size_state'] for l in ls)),
                'diagnostic_reasons': dict(Counter(reason for l in ls for reason in set(l['reasons'])))}
                for h, ls in selected.items()},
            'selected_interpretation': 'Only call/put legs at the recorded interpolation expiries, separately per horizon. '
                'Shared legs count once per capture within each horizon; repeated captures and horizons are dependent. '
                'Diagnostic reasons describe the retained selection and never replace its frozen eligibility.',
            'interpretation': 'All observed legs, not independent samples. Rejection reasons overlap. '
                              'No filter change or predictive admission; quote size stays unavailable when absent.'}


def empty_report(base, now):
    base = Path(base)
    out = {'schema': SCHEMA, 'generated_utc': U.iso_ms(now), 'generated_ms': now, 'window_start_ms': now-K.DAY,
           'stale_after_minutes': STALE//K.MIN, 'paused': (base/K.STREAM/'paused.json').exists(),
           'studies': {}, 'pilots': {}, 'alerts': [], 'warnings': [], 'integrity': 'ok'}
    return out


def v1_health(base, now, out):
    base = Path(base)
    if not (base/K.STREAM/'registration.jsonl').exists():
        out['alerts'].append('Market studies are not registered; launch state is unknown')
        return out
    # Existing registration is checked, never created by this reader.
    a = K.activation(base)
    if not a:
        out['alerts'].append('Registration exists but activation is not confirmed')
        return out
    first, since = a['first_slot'], now-K.DAY
    config = base / 'market_study_ops.json'
    deployment = json.loads(config.read_text()) if config.exists() else None
    deployment_start = None
    if deployment:
        if deployment['schema'] != 'market-study-operations/1':
            raise ValueError('Invalid operational deployment schema')
        deployment = deployment['deployment']
        deployment_start = U.ms(U.parse(deployment['started_utc']))
        if len(deployment['commit']) != 40 or any(c not in '0123456789abcdef' for c in deployment['commit']):
            raise ValueError('Invalid operational deployment commit')
        out['deployment'] = {**deployment, 'started_ms': deployment_start, 'studies': {}, 'pilots': {}}
    collection_start = min(since, deployment_start) if deployment_start is not None else since
    rows = K.verified(base)
    forecasts = {r['id']: (r, c) for r, c in rows}
    _, executions = X.turnover_chain(base)
    executed = {e['id']: e['data'] for e in executions}
    pairs = bound_scores(base, forecasts)
    scored = {f['study']+'-'+str(f['slot']): s for f, s in pairs}
    runs = [r['data'] for r in K.Journal(base, 'runs').rows if r['data']['stage'] == 'prepare' and r['data']['state'] == 'completed']
    last_run = max((r['ended_ms'] for r in runs), default=None)
    out['last_prepare_ms'] = last_run
    if not out['paused'] and now >= first + STALE and (last_run is None or now-last_run > STALE):
        out['alerts'].append('No successful study preparation in 45 minutes')
    for kind, step, delay in [('turnover', 4*K.HOUR, 90*K.MIN), ('range', 4*K.HOUR, 25*K.MIN),
                              ('state', K.HOUR, 25*K.MIN), ('paired', 15*K.MIN, 30*K.MIN)]:
        opportunities, pending_successes = [], []
        delays = []
        pending = overdue = 0
        # Backlogs do not disappear when the originating opportunity leaves the rolling coverage window.
        for f, c in rows:
            d = f['data']
            if d['study'] != kind or kind == 'turnover' or not c or not c['data']['eligible'] or f['id'] in scored:
                continue
            end = d.get('end_ms', max(d.get('entries', {}).values(), default=d['slot'])+K.HOUR)
            if now <= end+2*K.HOUR:
                pending += 1
            else:
                overdue += 1
        for slot in K.slots(max(first, collection_start), now, step):
            fid = kind+'-'+str(slot)
            r, c = forecasts.get(fid, (None, None))
            d = r['data'] if r else None
            deadline = max(slot+delay, d['deadline_ms']) if d else slot+delay
            ok = bool(c and c['data']['eligible'])
            state = 'ok' if ok else (d['state'] if d else 'no-run')
            if d and d['state'] == 'ready' and not ok:
                state = 'late-publication' if c else 'unconfirmed'
            success = c['data']['confirmed_ms'] if ok else None
            if ok:
                if slot >= since and now >= deadline + GRACE:
                    delays.append((success-slot)/K.MIN)
                if kind == 'turnover':
                    ok = fid in executed
                    state = 'ok' if ok else 'no-execution'
                    success = executed[fid]['quote']['t_received_ms'] if ok else None
            prepared = d.get('prepared_ms') if d else None
            detail = {'slot': slot, 'state': state, 'success_ms': success,
                      'recorded': r is not None, 'forecast_state': d['state'] if d else None,
                      'recorded_on_time': (isinstance(prepared, int) and prepared <= deadline) if d else None,
                      'eligible_forecast': bool(c and c['data']['eligible']),
                      'reason': d.get('reason') if d else 'No opportunity record'}
            if now < deadline + GRACE:
                if ok:
                    pending_successes.append(detail)
                continue
            if kind == 'range' and not ok:
                try:
                    fid_source = 'range-rc1d-24h-'+U.iso_ms(slot).replace('-', '').replace(':', '')[:13]+'Z'
                    doc, _, pub = U.rc1d_record(base, fid_source)
                    detail['source_confirmed_ms'] = pub['confirmed'] if pub and pub.get('eligible') else None
                    detail['source_window_start_ms'] = U.ms(U.parse(doc['start_utc']))
                except (ValueError, KeyError, FileNotFoundError):
                    detail['source_confirmed_ms'] = None
            opportunities.append(detail)
        summary = study_coverage(opportunities, pending_successes, since)
        summary.update(pending_outcomes=pending, overdue_scores=overdue,
                       publication_delay_minutes=distribution(delays), opportunities=[x for x in opportunities if x['slot'] >= since])
        out['studies'][kind] = summary
        if deployment_start is not None:
            out['deployment']['studies'][kind] = study_coverage(opportunities, pending_successes, deployment_start)
        if not out['paused'] and summary['active_consecutive_misses'] >= 2:
            n = summary['active_consecutive_misses']
            # Repo 2.31.0 (review D3; first proposed in draft #69): state v1 abstains when its depth observation is
            # at its frozen 30-minute limit, the selection defect state-v2 was registered to correct. Only when every
            # affected v1 slot is a documented, on-time abstention AND state-v2 made an eligible forecast in that
            # exact slot is the run a warning; anything else about state v1 still alerts.
            if kind == 'state' and state_v1_superseded(summary['opportunities'][-n:], state_v2_eligible_slots(base)):
                out['warnings'].append(f'state: {n} consecutive closed opportunities abstained on time in v1 while '
                                       'state-v2 made an eligible forecast in each of those slots (v1 depth selection; '
                                       'warning, not an alert; nothing is credited to v1)')
            else:
                out['alerts'].append(f'{kind}: {n} consecutive closed opportunities missed')
        if overdue:
            out['alerts'].append(f'{kind}: {overdue} scores overdue by more than two hours')
        abstention_warning(out, kind, summary)
        if summary['coverage'] is not None and summary['coverage'] < .8:
            out['warnings'].append(f'{kind}: last-24h operational coverage below 80% (not a research threshold)')
    for kind, step in [('stress', 30*K.MIN), ('liquidations', K.HOUR), ('options', K.HOUR)]:
        journal = K.Journal(base, kind).rows
        byslot = {}
        for r in journal:
            d = r['data']
            if kind == 'liquidations':
                byslot[(d['end'], d['vintage_hours'])] = d
            elif kind == 'options':
                byslot[d['observed_at']//K.HOUR*K.HOUR] = d
            else:
                byslot[d['slot']] = d
        opportunities, pending_successes = [], []
        captured, capture_pending = [], []
        starts = K.slots(first+K.HOUR if kind == 'liquidations' else first, now, step)
        for slot in starts:
            for vintage in ([0, 1, 6, 18] if kind == 'liquidations' else [0]):
                due = slot+vintage*K.HOUR
                # Options arrive from the existing hourly capture, with a full hour to persist.
                grace = K.HOUR if kind == 'options' else 30*K.MIN
                if due < collection_start or due > now:
                    continue
                d = byslot.get((slot, vintage) if kind == 'liquidations' else slot)
                state = d.get('state', 'ok') if d else 'no-run'
                if kind == 'options' and d:
                    state = 'ok' if all(d[k]['state'] == 'ok' for k in ('rr25_7d', 'rr25_30d')) else 'unusable'
                success = (d.get('received_ms') or d.get('observed_at') or max((x['received_ms'] for x in d.get('raw', [])), default=None)) if d and state == 'ok' else None
                detail = {'slot': due, 'state': state, 'success_ms': success, 'vintage_hours': vintage}
                if kind == 'options':
                    capture = dict(detail, state='ok' if d else 'no-run', success_ms=d['observed_at'] if d else None)
                    (capture_pending if due+grace+GRACE > now else captured).append(capture)
                    detail['success_ms'] = d['observed_at'] if d else None
                    detail['horizons'] = {h: d[h]['state'] if d else 'no-run' for h in ('rr25_7d','rr25_30d')}
                if due+grace+GRACE > now:
                    if state == 'ok':
                        pending_successes.append(detail)
                else:
                    opportunities.append(detail)
        opportunities.sort(key=lambda x: (x['slot'], x['vintage_hours']))
        summary = capture_coverage(opportunities, pending_successes, since, grouped=kind == 'liquidations')
        if deployment_start is not None:
            out['deployment']['pilots'][kind] = capture_coverage(opportunities, pending_successes, deployment_start,
                                                               grouped=kind == 'liquidations')
        opportunities = [x for x in opportunities if x['slot'] >= since]
        if kind == 'liquidations':
            summary['by_vintage'] = {str(v): coverage([x for x in opportunities if x['vintage_hours'] == v]) for v in [0, 1, 6, 18]}
        out['pilots'][kind] = summary
        alarm = summary
        if kind == 'options':
            summary['capture'] = capture_coverage(captured, capture_pending, since)
            summary['horizons'] = {}
            alarm = summary['capture']
            for horizon in ('rr25_7d','rr25_30d'):
                hs = coverage([dict(x, state='ok' if x['horizons'][horizon] == 'ok' else x['horizons'][horizon]) for x in opportunities])
                summary['horizons'][horizon] = hs
                if hs['due'] >= 6 and hs['coverage'] < .8:
                    out['warnings'].append(f'options {horizon}: {hs["successful"]}/{hs["due"]} closed opportunities usable (<80%; quality warning, not a collection outage)')
        if not out['paused'] and alarm['active_consecutive_misses'] >= 2:
            out['alerts'].append(f'{kind}: consecutive capture opportunities missed or unusable')
    out['paired_diagnostics'] = paired_diagnostics(pairs)
    out['depth_diagnostics'] = {'last_24h': depth_diagnostics(rows, since, now)}
    if deployment_start is not None:
        out['depth_diagnostics']['since_deployment'] = depth_diagnostics(rows, deployment_start, now)
    opts = [r for r in K.Journal(base, 'options').rows if since <= r['data']['observed_at'] <= now]
    out['options_quality'] = options_diagnostics(base, opts)
    fits = K.Journal(base, 'fits').rows
    out['training'] = {k: {'state': r['data']['state'], 'members': len(r['data']['members']), 'cutoff_ms': r['data']['cutoff']}
                       for k in ('range', 'state') for r in fits if r['id'] == f'{k}-{now//K.DAY*K.DAY}'}
    return out


def source_health(base, now, out):
    import source_quality
    out['source_quality'] = source_quality.build(base, now)
    if out['source_quality']['unresolved']:
        out['alerts'].append('Unresolved flat zero-trade market data; inspect source-quality incidents')
    if out['source_quality']['incidents']:
        out['warnings'].append(f'{len(out["source_quality"]["incidents"])} retained source-quality incidents; affected score windows are listed without changing results')


def report_freshness(base, now, out):
    out['report_freshness'] = {}
    for name, path, field in [('v1', 'market_studies.json', 'generated_ms'),
                              ('state_v2', 'market_state_v2.json', 'generated_utc'),
                              ('options_expiry', 'options_expiry_pilot.json', 'generated_ms'),
                              ('options_30d', 'options_30d_pilot.json', 'generated_ms')]:
        file = base / 'reports' / path
        try:
            report = json.loads(file.read_text())
            stamp = report[field]
            stamp = U.ms(U.parse(stamp)) if isinstance(stamp, str) else stamp
            if type(stamp) is not int or stamp > now:
                raise ValueError('invalid report clock')
            age = now - stamp
            out['report_freshness'][name] = {'state': 'stale' if age > STALE else 'fresh',
                                           'last_success_ms': stamp, 'age_minutes': age / K.MIN}
            if age > STALE:
                out['warnings'].append(f'{name} published report stale: last successful refresh {U.iso_ms(stamp)}')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            out['report_freshness'][name] = {'state': 'unavailable', 'last_success_ms': None,
                                            'reason': type(exc).__name__}


def build(base, now):
    base = Path(base)
    out = empty_report(base, now)
    out.update(components={}, depth_diagnostics={})
    # Commit each component's results only after its own verification succeeds.
    # A damaged component remains red while independent programs and incidents refresh.
    for name, fn in [('v1', v1_health), ('state_v2', state_v2_health),
                     ('options_expiry', options_pilot_health), ('options_30d', maturity_health),
                     ('immediate_books', immediate_book_health), ('source_quality', source_health),
                     ('report_freshness', report_freshness)]:
        candidate = copy.deepcopy(out)
        try:
            fn(base, now, candidate)
        except Exception as exc:
            error = f'{type(exc).__name__}: {exc}'
            out['components'][name] = {'integrity': 'failed', 'error': error}
            out['integrity'] = 'failed'
            out['alerts'].append(f'{name} integrity or diagnostics failure: {error}')
        else:
            out = candidate
            out['components'][name] = {'integrity': 'ok', 'verified_ms': now}
    try:
        out['timer_credential'] = timer_credential(base, now)
    except Exception as exc:                                # status unavailable, never "ok"
        out['timer_credential'] = {'expiry_state': 'unknown', 'rotation_check': 'unknown',
                                   'error': f'{type(exc).__name__}', 'source': 'docs/acceptance/timer.json'}
    return out


def safe_build(base, now):
    return build(base, now)


def options_pilot_health(base, now, out):
    from research_tools.options_pilot import core as P
    import options_pilot_report as study
    from research_tools.options_pilot.__main__ import paused
    if not (base / P.STREAM / 'registration.jsonl').exists():
        out['options_expiry_pilot'] = {'state': 'awaiting-registration'}
        return
    reg = P.Journal(base, 'registration').get('options-v2')
    if not reg:
        raise ValueError('Options pilot registration missing')
    a = P.activation(base)
    out['options_expiry_pilot'] = study.report(base, now)
    if paused(base):
        out['options_expiry_pilot']['state'] = 'paused'
        return
    if not a:
        if now - reg['data']['created_ms'] > STALE:
            out['alerts'].append('Options pilot registration unconfirmed for more than 45 minutes')
        return
    runs = [r['data'] for r in P.Journal(base, 'runs').rows if r['data']['stage'] == 'collect'
            and r['data']['state'] == 'completed']
    last = max((r['ended_ms'] for r in runs), default=a['confirmed_ms'])
    if now - last > STALE:
        out['alerts'].append('Options pilot collection heartbeat older than 45 minutes')
    rows = {r['data']['slot']: r['data'] for r in P.Journal(base, 'observations').rows}
    closed = list(range(a['first_slot'], (now - GRACE) // K.HOUR * K.HOUR, K.HOUR))
    recent = closed[-2:]
    if len(recent) == 2 and all(rows.get(t, {}).get('state') != 'captured' for t in recent):
        out['alerts'].append('Options pilot missed two consecutive closed captures')



def maturity_health(base, now, out):
    from research_tools.options_30d import core as P, study
    from research_tools.options_30d.__main__ import paused
    if not (base / P.STREAM / 'registration.jsonl').exists():
        out['options_30d_pilot'] = {'state': 'awaiting-registration'}
        return
    reg = P.Journal(base, 'registration').get('options-30d-v1')
    if not reg:
        raise ValueError('30-day pilot registration missing')
    a = P.activation(base)
    out['options_30d_pilot'] = study.report(base, now)
    if paused(base):
        out['options_30d_pilot']['state'] = 'paused'
        return
    if not a:
        if now-reg['data']['created_ms'] > STALE:
            out['alerts'].append('30-day pilot registration unconfirmed for more than 45 minutes')
        return
    runs = [r['data']['ended_ms'] for r in P.Journal(base, 'runs').rows
            if r['data']['stage'] == 'collect' and r['data']['state'] == 'completed']
    if now - max(runs, default=a['confirmed_ms']) > STALE:
        out['alerts'].append('30-day pilot collection heartbeat older than 45 minutes')
    rows = {r['data']['slot']: r['data'] for r in P.Journal(base, 'observations').rows}
    closed = list(range(a['first_slot'], (now-GRACE)//K.HOUR*K.HOUR, K.HOUR))[-2:]
    if len(closed) == 2 and all(rows.get(t, {}).get('state') != 'captured' for t in closed):
        out['alerts'].append('30-day pilot missed two consecutive closed captures')


def immediate_book_health(base, now, out):
    import options_capture_timing
    out['immediate_books'] = options_capture_timing.report(base, now)


def markdown(out):
    lines = ['# Market study operational health', '', f'Generated {out["generated_utc"]}. Integrity: {out["integrity"]}.',
             '', 'Operational diagnostics only; frozen study results and launch clocks are unchanged.',
             'Rolling 24-hour counts include closed deadlines plus five minutes for persistence. Pending outcomes are separate.',
             '', 'Paused: '+str(out['paused']), '', '## Alerts']
    lines += ['- '+x for x in out['alerts']] or ['None.']
    for name, component in out.get('components', {}).items():
        lines += [f"- {name} verification: {component['integrity']}"]
    for name, status in out.get('report_freshness', {}).items():
        lines += [f"- {name} published report: {status['state']}; last successful refresh: {U.iso_ms(status['last_success_ms']) if status.get('last_success_ms') is not None else 'unavailable'}"]
    lines += ['', '## Coverage', '', '| Program | Successful / due | Coverage | Consecutive misses |', '|---|---:|---:|---:|']
    summaries = {**out['studies'], **out['pilots']}
    options = out['pilots'].get('options', {})
    if 'capture' in options:
        summaries.pop('options', None)
        summaries['options capture'] = options['capture']
        summaries.update({'options usability ' + k: v for k, v in options['horizons'].items()})
    for name, v in summaries.items():
        pct = f'{100*v["coverage"]:.1f}%' if v['coverage'] is not None else '—'
        lines.append(f'| {name} | {v["successful"]}/{v["due"]} | {pct} | {v["consecutive_misses"]} |')
    for name, v in out['studies'].items():
        if 'recorded' in v:
            lines += ['', f'{name}: scheduled {v.get("scheduled", v["due"])}; recorded {v["recorded"]}; recorded on time '
                      f'{v.get("recorded_on_time", "unavailable")}; abstained {v["abstained"]}; eligible '
                      f'{v["eligible_forecasts"]}. Abstention rate uses recorded closed opportunities; scheduled research '
                      'denominators are unchanged.']
    for name, v in {**out['studies'], **out['pilots']}.items():
        if v.get('recovered_before_close'):
            lines += ['', f'{name}: newer verified success; the current miss alert is cleared. Historical misses remain.']
    deployment = out.get('deployment')
    if deployment:
        lines += ['', '## Since recovery deployment', '',
                  f'{deployment["label"]}, {deployment["started_utc"]}; commit `{deployment["commit"]}`.',
                  'Fixed operational comparison by opportunity time, not a reset of research history.', '',
                  '| Program | Successful / closed | Additional successes awaiting closure |', '|---|---:|---:|']
        for name, v in {**deployment['studies'], **deployment['pilots']}.items():
            lines.append(f'| {name} | {v["successful"]}/{v["due"]} | {v["pending_successful"]} |')
    tc = out.get('timer_credential')
    if tc:
        lines += ['', f'Primary external timer credential: expiry {tc["expiry_state"]}'
                  + (f' ({tc["expires_utc"]}, {tc["days_left"]} days)' if tc.get('expires_utc') else '')
                  + f'; rotation check {tc["rotation_check"]}' + (f' ({tc["rotation_checked_utc"]})' if tc.get('rotation_checked_utc') else '')
                  + f'. Status only, from {tc["source"]}; the credential is never read here.']
    lines += ['', '## Diagnostics', '', 'Training readiness, per-opportunity reasons and source confirmations, publication delays, '
              'pending/overdue scores, per-vintage collection, paired unique-entry sensitivity and options quality are in '
              '[the JSON report](market_study_health.json).', '', 'Warnings:']
    lines += ['- '+x for x in out['warnings']] or ['None.']
    if out.get('paired_diagnostics'):
        p = out['paired_diagnostics']
        lines += ['', f'Paired study: {p["scored_forecasts"]} scored forecasts; {p["unique_entries"]} unique entries; '
                  f'{p["largest_disjoint_60m_subset"]} windows in the largest disjoint subset. These are not independent-sample counts.',
                  p['interpretation']]
    for period, d in out.get('depth_diagnostics', {}).items():
        lines += ['', f'State depth ({period}): {d["forecasts"]} forecasts, {d["abstained"]} abstentions; '
                  f'{d["missing_depth_age"]} unavailable depth ages. Median/max age in minutes: '
                  f'{d["depth_age_minutes"]["median"]} / {d["depth_age_minutes"]["max"]}.']
        lines += [f'- {n}: {reason}' for reason, n in d['abstention_reasons'].items()]
    for horizon, d in out.get('options_quality', {}).get('selected_by_horizon', {}).items():
        lines += ['', f'Selected {horizon} legs: {d["usable_captures"]} usable captures, {d["legs"]} leg observations. '
                  f'Quote age median (ms): {d["quote_age_ms"]["median"]}; relative spread median: '
                  f'{d["relative_spread"]["median"]}. Repeated legs and horizons are dependent; missing sizes stay unavailable.']
    v = out.get('state_v2_verification')
    if v:
        lines += ['', f"State v2 numerical replay: {v['state']}, {v['scores']} scores reproduced."]
    progress = out.get('state_v2_progress')
    if progress:
        lines += ['', f"State v2 evidence: {progress['scored']}/{progress['minimum_scored_for_interval']} scored observations for the frozen minimum interval threshold; "
                  f"{progress['complete_block_equivalents']}/{progress['minimum_blocks']} block equivalents. "
                  f"Scheduled review: {U.iso_ms(progress['review_due_ms'])}. {progress['interpretation']}"]
    timing = out.get('immediate_books')
    if timing:
        lines += ['', f"Immediate selected books: {timing['usable']} usable / {timing['attempted']} attempted / {timing['expected']} selected in 24h; "
                  f"median/p90 source lag (ms): {timing['source_to_book_ms']['median']} / {timing['source_to_book_ms']['p90']}.", timing['interpretation']]
    q = out.get('source_quality', {})
    if q:
        lines += ['', '## Source quality', '', q['interpretation']]
        for incident in q['incidents']:
            lines += [f"- {incident['series']}: {incident['minutes']} flat zero-trade minutes; {incident['state']}; "
                      f"{len(incident['affected_score_windows'])} overlapping score windows (including dependent arms). "
                      f"Incident {incident['id']}; cross-feed differences in bp: {incident['cross_feed_bp']}."]
    p = out.get('options_expiry_pilot', {})
    lines += ['', f"Separate options expiry pilot: {p.get('state', 'unknown')}. "
              '[Prospective feasibility report](options_expiry_pilot.md).']
    lines += ['', f"Separate 30-day maturity pilot: {out.get('options_30d_pilot', {}).get('state', 'unverified')}. [Report](options_30d_pilot.md)."]
    return '\n'.join(lines)+'\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command', choices=['check', 'report'])
    args = ap.parse_args()
    out = safe_build(ROOT, int(time.time()*1000))
    print(markdown(out))
    if args.command == 'report':
        if out['components']['source_quality']['integrity'] == 'ok':
            import source_quality
            source_quality.persist(ROOT, out['source_quality'])
        K.atomic(ROOT/'reports/market_study_health.json', (json.dumps(out, indent=2, allow_nan=False)+'\n').encode())
        K.atomic(ROOT/'reports/market_study_health.md', markdown(out).encode())
    return int(bool(out['alerts'])) if args.command == 'check' else int(out['integrity'] != 'ok')


if __name__ == '__main__':
    raise SystemExit(main())
