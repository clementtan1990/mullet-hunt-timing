"""Shared tide helpers for the guide tools (trip_plan.py, field_analysis.py).

Mirrors the dashboard logic in docs/index.html (feature/getDay/timing) so that
the command-line trip plan and the public Forecast tab agree. If you change the
window logic here, change it in docs/index.html too (and vice versa).

Series format: {iso_timestamp_sgt: [height_m, 'H'|'L']} as used in
data/official_mss_cache.json and docs/data.json.
"""
import datetime as d
import json
import math
from bisect import bisect_right
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
TZ = d.timezone(d.timedelta(hours=8))
H = d.timedelta(hours=1)
CALC_REPORT = {}  # validation report of the calculated (harmonic) series, if loaded

DEFAULT_RULES = {
    'anchors': [
        {'range': 1.6, 'from': 0.5, 'to': 3.5},
        {'range': 2.2, 'from': 1.0, 'to': 3.5},
        {'range': 3.0, 'from': 2.0, 'to': 3.5},
    ],
    'regime_thresholds': {'neap_below': 2.0, 'spring_from': 2.5},
    'planning_hours': {'mode': 'daylight', 'from': 7, 'to': 19, 'min_window_h': 0.5},
}


def load_rules():
    p = DATA / 'model_rules.json'
    if p.exists():
        try:
            return {**DEFAULT_RULES, **json.loads(p.read_text())}
        except ValueError:
            pass
    return DEFAULT_RULES


def parse(s):
    t = d.datetime.fromisoformat(s)
    return t.replace(tzinfo=TZ) if t.tzinfo is None else t.astimezone(TZ)


def load_series(dates=()):
    """Return list of (label, series) in the same priority order as the dashboard.

    1. Published MSS/NEA predictions (cached monthly; reference location unconfirmed).
    2. Calculated TICON-4 harmonic proxy, only if pyTMD is installed and pilot
       validation passes. Covers the current month to early January two years
       ahead, plus any earlier `dates` passed (e.g. historical sessions).
    Supplied historical screenshots are deliberately NOT forecast sources.
    """
    out = []
    cache = DATA / 'official_mss_cache.json'
    if cache.exists():
        out.append(('Published weather service tides (reference location unconfirmed)',
                    json.loads(cache.read_text())))
    try:
        import contextlib, io
        from tide_engine import generate  # noqa: needs pyTMD + numpy; no network
        with contextlib.redirect_stdout(io.StringIO()):
            series, report = generate(d.datetime.now(TZ).date(), list(dates))
        out.append(('Calculated tides (Tanjong Pagar proxy)', series))
        CALC_REPORT.update(report)
    except Exception as e:  # pyTMD missing or pilot validation failed
        CALC_REPORT['unavailable'] = f'{type(e).__name__}: {e}'
    return out


class Series:
    def __init__(self, raw):
        items = sorted((parse(k), float(v[0]), v[1]) for k, v in raw.items())
        self.events = items
        self.ts = [e[0] for e in items]

    def feature(self, t):
        """Cosine interpolation between bracketing high/low; None if unsafe."""
        i = bisect_right(self.ts, t)
        if not 0 < i < len(self.ts):
            return None
        (a, h0, c0), (b, h1, c1) = self.events[i - 1], self.events[i]
        span = (b - a) / H
        if not 2 <= span <= 12 or c0 == c1:
            return None
        u = (t - a) / (b - a)
        h = h0 + (h1 - h0) * (1 - math.cos(math.pi * u)) / 2
        return {
            'h': h,
            'stage': ('Early ' if u < .5 else 'Late ') + ('flood' if c0 == 'L' else 'ebb'),
            'rate': (h1 - h0) * math.pi * math.sin(math.pi * u) / (2 * span),
            'after_high_h': (t - a) / H if c0 == 'H' else None,
            'before_high_h': (b - t) / H if c1 == 'H' else None,
            'prev': (a, h0, c0), 'next': (b, h1, c1),
            # 0 = at the adjacent low, 1 = at the adjacent high
            'relative': (h - min(h0, h1)) / abs(h1 - h0) if h1 != h0 else None,
        }

    def nearest_high(self, t, within_h=9):
        best = None
        for (et, eh, ec) in self.events:
            if ec != 'H':
                continue
            dh = (t - et) / H
            if abs(dh) <= within_h and (best is None or abs(dh) < abs(best[0])):
                best = (dh, et, eh)
        return best


LAT, LON = 1.29, 103.85  # Singapore


def sun_times(date):
    """Sunrise/sunset (SGT datetimes) by the sunrise equation; mirrors sunTimes() in docs/index.html."""
    t0 = d.datetime.combine(date, d.time(), TZ)
    jd = t0.timestamp() / 86400 + 2440587.5
    n = math.ceil(jd - 2451545 + .0008)
    js = n - LON / 360
    M = (357.5291 + .98560028 * js) % 360
    r = math.radians
    C = 1.9148 * math.sin(r(M)) + .02 * math.sin(r(2 * M)) + .0003 * math.sin(r(3 * M))
    L = (M + C + 180 + 102.9372) % 360
    jt = 2451545 + js + .0053 * math.sin(r(M)) - .0069 * math.sin(r(2 * L))
    dec = math.asin(math.sin(r(L)) * math.sin(r(23.4397)))
    w = math.degrees(math.acos((math.sin(r(-.833)) - math.sin(r(LAT)) * math.sin(dec)) / (math.cos(r(LAT)) * math.cos(dec))))
    at = lambda j: d.datetime.fromtimestamp((j - 2440587.5) * 86400, TZ)
    return at(jt - w / 360), at(jt + w / 360)


def plan_bounds(date, rules):
    ph = rules['planning_hours']
    if ph.get('mode') == 'daylight':
        return sun_times(date)
    t0 = d.datetime.combine(date, d.time(), TZ)
    return t0 + ph['from'] * H, t0 + ph['to'] * H


def regime(r, rules):
    th = rules['regime_thresholds']
    return 'Neap-like' if r < th['neap_below'] else 'Intermediate' if r < th['spring_from'] else 'Spring-like'


def timing(r, rules):
    A = rules['anchors']
    if r <= A[0]['range']:
        return {'from': A[0]['from'], 'to': A[0]['to']}
    for a, b in zip(A, A[1:]):
        if r <= b['range']:
            u = (r - a['range']) / (b['range'] - a['range'])
            return {'from': a['from'] + u * (b['from'] - a['from']), 'to': a['to'] + u * (b['to'] - a['to'])}
    return {'from': A[-1]['from'], 'to': A[-1]['to']}


def _round5(t, up):
    m = t.minute % 5
    base = t.replace(second=0, microsecond=0)
    if m == 0 and t.second == 0 and t.microsecond == 0:
        return base
    return base + d.timedelta(minutes=(5 - m) if up else -m)


def day_summary(date, series, rules=None):
    """Python equivalent of getDay() in docs/index.html. None if incomplete."""
    rules = rules or load_rules()
    t0 = d.datetime.combine(date, d.time(), TZ)
    pts = [series.feature(t0 + i * H / 4) for i in range(97)]
    if not all(pts):
        return None
    events = [e for e in series.events if t0 - 12 * H <= e[0] <= t0 + 36 * H]
    daily = [e for e in events if t0 <= e[0] < t0 + 24 * H]
    levels = [pts[0]['h'], pts[96]['h'], *[e[1] for e in daily]]
    low, high = min(levels), max(levels)
    rng = high - low
    rule = timing(rng, rules)
    ph = rules['planning_hours']
    windows = []
    for e, nxt in zip(events, events[1:]):
        if e[2] != 'H' or nxt[2] != 'L' or e[0] < t0 - 4 * H or e[0] >= t0 + 24 * H:
            continue
        pa, pb = plan_bounds(date, rules)
        a = max(pa, e[0] + rule['from'] * H)
        b = min(pb, e[0] + rule['to'] * H, nxt[0])
        a, b = _round5(a, True), _round5(b, False)
        if (b - a) / H < ph['min_window_h']:
            continue
        p, q = series.feature(a), series.feature(b)
        if not p or not q:
            continue
        windows.append({'start': a, 'end': b, 'high_time': e[0], 'high_h': e[1],
                        'low_time': nxt[0], 'low_h': nxt[1],
                        'h_start': p['h'], 'h_end': q['h'],
                        'rate': (q['h'] - p['h']) / ((b - a) / H)})
    return {'date': date, 'sun': sun_times(date), 'events': daily, 'low': low, 'high': high, 'range': rng,
            'regime': regime(rng, rules), 'rule': rule, 'windows': windows, 'pts': pts}


def first_available(date, sources, rules=None):
    for label, raw in sources:
        s = Series(raw)
        x = day_summary(date, s, rules)
        if x:
            return label, s, x
    return None, None, None
