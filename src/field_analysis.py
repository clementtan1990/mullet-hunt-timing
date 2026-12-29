"""Analyse prospective field sessions (including blanks).

  python src/field_analysis.py                 # print summary to stdout
  python src/field_analysis.py --out reports/field_summary.md

Inputs
  data/sessions.csv      one row per fishing session (blank sessions included)
  data/observations.csv  ~30-minute interval observations within a session
  data/catches.csv       landed fish; rows whose session_id matches a session are linked

Tide context comes from the same forecast sources as the dashboard (published
MSS/NEA cache first). Sessions on dates without complete predictions are
reported as "no tide data", never estimated.

This is effort-aware: rates are per rod-hour and per observation interval, so
blank sessions count. Sessions, not intervals, are the independent unit:
interval-level summaries are descriptive only.
"""
import re
import argparse
import csv
import datetime as d
from collections import defaultdict
from pathlib import Path

from tidelib import DATA, H, TZ, Series, first_available, load_rules, load_series

SESSION_FIELDS = ['session_id', 'date', 'angler', 'location', 'start_sgt', 'end_sgt', 'rods', 'target',
                  'bait', 'rig', 'chum', 'spot_detail', 'wind', 'sea_state', 'adult_dsm_seen',
                  'milkfish_seen', 'halfbeak_level', 'bites', 'hookups', 'landed_dsm',
                  'landed_milkfish', 'lost_fish', 'protocol', 'notes']
OBS_FIELDS = ['session_id', 'time_sgt', 'adult_dsm', 'juvenile_mullet', 'milkfish', 'halfbeak',
              'chum_response', 'bites', 'hookups', 'landed', 'wind', 'drift', 'notes']


def read(name):
    p = DATA / name
    if not p.exists():
        return []
    with p.open() as f:
        return list(csv.DictReader(f))


def count(v):
    """Session count, or None when the field was left blank (unknown, not zero)."""
    return None if v is None or str(v).strip() == '' else int(num(v))


def show(v):
    return '?' if v is None else v


def num(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def at(date, hhmm):
    return d.datetime.combine(d.date.fromisoformat(date), d.time.fromisoformat(hhmm), TZ)


def validate(sessions, obs):
    problems = []
    ids = set()
    for s in sessions:
        sid = s.get('session_id', '')
        if not sid:
            problems.append('session without session_id')
        if sid in ids:
            problems.append(f'duplicate session_id {sid}')
        ids.add(sid)
        if not re.fullmatch(r'C|M|O\d+', s.get('angler') or ''):
            problems.append(f'{sid}: angler must be C, M or O1, O2, ... (other anglers)')
        try:
            d.date.fromisoformat(s.get('date', ''))
        except ValueError:
            problems.append(f'{sid}: bad date (use YYYY-MM-DD)')
            continue
        if not s.get('start_sgt') or not s.get('end_sgt'):
            problems.append(f'{sid}: start/end fishing time not recorded (effort unknown; excluded from rod-hour rates)')
            continue
        try:
            if at(s['date'], s['end_sgt']) <= at(s['date'], s['start_sgt']):
                problems.append(f'{sid}: end before start')
        except (ValueError, TypeError):
            problems.append(f'{sid}: bad start/end (use HH:MM)')
    for o in obs:
        if o.get('session_id') not in ids:
            problems.append(f"observation {o.get('time_sgt')} refers to unknown session {o.get('session_id')}")
    return problems


def hw_bin(k):
    # half-hour bins relative to high water, labelled by lower edge
    import math
    return math.floor(k * 2) / 2


def analyse(sessions, obs, catches, sources, rules):
    by_session = defaultdict(list)
    for o in obs:
        by_session[o['session_id']].append(o)
    landed = defaultdict(list)
    for c in catches:
        if c.get('session_id'):
            landed[c['session_id']].append(c)

    rows = []
    bins = defaultdict(lambda: defaultdict(lambda: {'n': 0, 'dsm_seen': 0, 'bites': 0, 'hookups': 0, 'landed': 0, 'sessions': set()}))
    for s in sessions:
        sid = s['session_id']
        try:
            date = d.date.fromisoformat(s['date'])
        except (ValueError, TypeError):
            continue
        try:
            t0, t1 = at(s['date'], s['start_sgt']), at(s['date'], s['end_sgt'])
            hours = (t1 - t0) / H
        except (ValueError, TypeError):
            t0 = t1 = None  # effort unknown: session still counts as evidence
            hours = None
        rods = max(1.0, num(s.get('rods'), 1))
        label, series, day = first_available(date, sources, rules)
        mid = t0 + (t1 - t0) / 2 if t0 else d.datetime.combine(date, d.time(12), TZ)
        hw = series.nearest_high(mid) if series else None
        n_dsm = count(s.get('landed_dsm')) or sum(c['species'] == 'DSM' for c in landed[sid]) or count(s.get('landed_dsm'))
        n_mf = count(s.get('landed_milkfish')) or sum(c['species'] == 'Milkfish' for c in landed[sid]) or count(s.get('landed_milkfish'))
        row = {
            'session': sid, 'date': s['date'], 'location': s['location'], 'angler': s['angler'],
            'start': s['start_sgt'], 'end': s['end_sgt'], 'hours': hours, 'rod_hours': hours * rods if hours is not None else None,
            'regime': day['regime'] if day else 'no tide data', 'range': day['range'] if day else None,
            'hw': hw[1].strftime('%H:%M') if hw else '', 'hw_rel': (((t0 - hw[1]) / H), ((t1 - hw[1]) / H)) if hw and t0 else None,
            'landed_dsm': n_dsm, 'landed_mf': n_mf, 'bites': count(s.get('bites')), 'hookups': count(s.get('hookups')),
            'dsm_seen': s.get('adult_dsm_seen', ''), 'halfbeak': s.get('halfbeak_level', ''),
            'windows': day['windows'] if day else [], 'source': label or '',
        }
        rows.append(row)
        if series and hw:
            for o in by_session[sid]:
                try:
                    t = at(s['date'], o['time_sgt'])
                except (ValueError, TypeError):
                    continue
                h = series.nearest_high(t)
                if not h:
                    continue
                b = bins[row['regime']][hw_bin((t - h[1]) / H)]
                b['n'] += 1
                b['dsm_seen'] += num(o.get('adult_dsm')) > 0
                b['bites'] += num(o.get('bites'))
                b['hookups'] += num(o.get('hookups'))
                b['landed'] += num(o.get('landed'))
                b['sessions'].add(sid)
    return rows, bins


def report(rows, bins, problems):
    out = ['# Field session summary', '',
           f'Generated {d.datetime.now(TZ):%Y-%m-%d %H:%M} SGT. Effort-aware; blank sessions included. '
           'Water levels are reference-station estimates, not at the fishing spot.', '']
    if problems:
        out += ['## Data problems (fix in the CSVs)', ''] + [f'- {p}' for p in problems] + ['']
    if not rows:
        out += ['No field sessions logged yet. Add rows to data/sessions.csv and data/observations.csv '
                '(see field_notes/README.md).']
        return '\n'.join(out)
    out += ['## Sessions', '',
            '| Session | Location | Regime (range) | HW | Fished (HW-rel h) | Rod-h | Bites | Hookups | DSM | Milkfish | DSM seen | Halfbeak |',
            '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        rel = f"{r['hw_rel'][0]:+.1f} to {r['hw_rel'][1]:+.1f}" if r['hw_rel'] else '—'
        rng = f" ({r['range']:.1f} m)" if r['range'] is not None else ''
        rh = f"{r['rod_hours']:.1f}" if r['rod_hours'] is not None else '?'
        out.append(f"| {r['session']} | {r['location']} | {r['regime']}{rng} | {r['hw'] or '—'} | {rel} | {rh} | "
                   f"{show(r['bites'])} | {show(r['hookups'])} | {show(r['landed_dsm'])} | {show(r['landed_mf'])} | {r['dsm_seen'] or '—'} | {r['halfbeak'] or '—'} |")
    out += ['', '## Totals by regime', '', '| Regime | Sessions | Blank sessions | Rod-hours (known) | DSM landed | DSM per rod-hour (known effort only) |', '|---|---|---|---|---|---|']
    agg = defaultdict(lambda: [0, 0, 0.0, 0, 0])
    for r in rows:
        a = agg[r['regime']]
        a[0] += 1; a[1] += r['landed_dsm'] == 0 and not r['landed_mf']; a[2] += r['rod_hours'] or 0; a[3] += r['landed_dsm'] or 0
        if r['rod_hours'] is not None: a[4] += r['landed_dsm'] or 0
    for k, (n, blank, rh, dsm, dsm_known) in agg.items():
        out.append(f"| {k} | {n} | {blank} | {rh:.1f} | {dsm} | {f'{dsm_known / rh:.2f}' if rh else '—'} |")
    for reg, b in bins.items():
        out += ['', f'## {reg}: observations relative to high water', '',
                '| HW + h | Intervals | Sessions | Adult DSM seen (share of intervals) | Bites | Hookups | Landed |', '|---|---|---|---|---|---|---|']
        for k in sorted(b):
            v = b[k]
            out.append(f"| {k:+.1f} to {k + .5:+.1f} | {v['n']} | {len(v['sessions'])} | {v['dsm_seen'] / v['n']:.0%} | {v['bites']:.0f} | {v['hookups']:.0f} | {v['landed']:.0f} |")
    out += ['', '_Interpretation guardrail: with few sessions these are descriptive counts, not catch probabilities. '
            'Compare against the hypotheses in knowledge/hypotheses.md and record conclusions there._']
    return '\n'.join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out')
    a = p.parse_args()
    sessions, obs, catches = read('sessions.csv'), read('observations.csv'), read('catches.csv')
    problems = validate(sessions, obs)
    dates = []
    for s in sessions:
        try:
            dates.append(d.date.fromisoformat(s['date']))
        except (KeyError, ValueError):
            pass
    rows, bins = analyse(sessions, obs, catches, load_series(dates), load_rules())
    text = report(rows, bins, problems)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(text + '\n')
        print('Wrote', a.out)
    else:
        print(text)


if __name__ == '__main__':
    main()
