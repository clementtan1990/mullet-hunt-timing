"""Trip planner for the guide agent.

Examples
  python src/trip_plan.py 2026-12-20            # one day, with 30-min field-protocol schedule
  python src/trip_plan.py --outlook 14          # next 14 days from today
  python src/trip_plan.py --outlook 30 --regime Spring-like   # find spring-like test days
  python src/trip_plan.py 2026-12-20 --protocol 1 4  # schedule HW+1 h to HW+4 h

Uses the same sources and provisional rules as the public Forecast tab.
Water levels are estimates at an unconfirmed reference location, not at the
fishing spot, and m/h is NOT tidal-current speed.
"""
import argparse
import datetime as d
import sys

from tidelib import CALC_REPORT, H, TZ, first_available, load_rules, load_series

clock = lambda t: t.strftime('%H:%M')


def schedule(series, hw, frm, to, windows, step=0.5):
    rows = []
    k = frm
    while k <= to + 1e-9:
        t = hw + k * H
        f = series.feature(t)
        inside = any(w['start'] <= t < w['end'] for w in windows)
        rows.append((t, k, f, inside))
        k += step
    return rows


def plan_day(date, sources, rules, proto):
    label, s, x = first_available(date, sources, rules)
    print(f'\n=== {date:%a %d %b %Y} ===')
    if not x:
        print('No complete tide predictions for this date (greyed out on the dashboard).')
        print('Do not guess: check the official MSS/NEA monthly table or MPA Singapore Tide Tables.')
        return
    print(f'Source: {label}')
    if label.startswith('Calculated') and CALC_REPORT.get('holdout_2021'):
        v = CALC_REPORT['holdout_2021']
        print(f"  (check vs published 2021 table: avg timing error {v['time_mae_min']} min, avg height error {v['height_mae_m']} m)")
    print('High/low tides: ' + ', '.join(f"{clock(t)} {c} {h:.1f} m" for t, h, c in x['events']))
    print(f"Daylight: sunrise {clock(x['sun'][0])}, sunset {clock(x['sun'][1])}")
    print(f"Daily range {x['range']:.1f} m ({x['low']:.1f} to {x['high']:.1f} m) -> {x['regime']}")
    print(f"Provisional rule: start HW+{x['rule']['from']:.1f} h, end HW+{x['rule']['to']:.1f} h "
          f"(clipped to {'daylight' if rules['planning_hours'].get('mode') == 'daylight' else 'planning hours'} and next low)")
    if not x['windows']:
        print('Suggested window: none inside daylight planning hours.')
    for w in x['windows']:
        print(f"Suggested test window: {clock(w['start'])}-{clock(w['end'])}  "
              f"({w['h_start']:.2f} -> {w['h_end']:.2f} m, falling {abs(w['rate']):.2f} m/h)  "
              f"after {clock(w['high_time'])} HW {w['high_h']:.1f} m; next LW {clock(w['low_time'])} {w['low_h']:.1f} m")
    if proto:
        daytime_highs = [(t, h) for t, h, c in x['events'] if c == 'H' and 5 <= t.hour <= 17]
        for hw, hh in daytime_highs:
            print(f"\nField protocol schedule (HW {clock(hw)} {hh:.1f} m): record every 30 min")
            print('  time   HW+h  level  m/h    stage        window')
            for t, k, f, inside in schedule(s, hw, proto[0], proto[1], x['windows']):
                if not f:
                    print(f'  {clock(t)}  {k:+.1f}  (no data)')
                    continue
                print(f"  {clock(t)}  {k:+.1f}  {f['h']:.2f}  {f['rate']:+.2f}  {f['stage']:<12} {'IN' if inside else '-'}")
    print('Reminder: provisional, hypothesis-driven window; not a catch probability.')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('date', nargs='?', help='YYYY-MM-DD (default today SGT)')
    p.add_argument('--outlook', type=int, help='summarise N days from date')
    p.add_argument('--regime', choices=['Spring-like', 'Intermediate', 'Neap-like'])
    p.add_argument('--protocol', nargs=2, type=float, metavar=('FROM_H', 'TO_H'),
                   help='print 30-min schedule relative to daytime high water')
    a = p.parse_args()
    rules = load_rules()
    day = d.date.fromisoformat(a.date) if a.date else d.datetime.now(TZ).date()
    sources = load_series([day])
    if not sources:
        sys.exit('No tide sources available (data/official_mss_cache.json missing).')
    if 'unavailable' in CALC_REPORT:
        print('Note: calculated tides unavailable (' + CALC_REPORT['unavailable'] + '); install with pip install -r requirements.txt', file=sys.stderr)
    if a.outlook:
        print(f'{"date":<16}{"regime":<14}{"range":>6}  windows')
        for i in range(a.outlook):
            dd = day + d.timedelta(days=i)
            _, _, x = first_available(dd, sources, rules)
            if not x:
                print(f'{dd:%a %d %b %Y}  unavailable')
                continue
            if a.regime and x['regime'] != a.regime:
                continue
            ws = ', '.join(f"{clock(w['start'])}-{clock(w['end'])} (HW {clock(w['high_time'])})" for w in x['windows']) or 'none in planning hours'
            print(f"{dd:%a %d %b %Y}  {x['regime']:<13}{x['range']:>5.1f}m  {ws}")
        return
    plan_day(day, sources, rules, a.protocol or (-0.5, 4.5))


if __name__ == '__main__':
    main()
