#!/usr/bin/env python3
"""Structural and cross-deliverable checks for the generated forecast set."""
import csv
import datetime as dt
from pathlib import Path

ROOT = Path('/work')
DATE = '2026-10-20'
STEM = DATE + '_full'
QCOLS = ['lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10',
         'median','hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90']


def read(rel):
    with (ROOT / rel).open(newline='') as f:
        return list(csv.DictReader(f))


def check_interval(rows):
    for r in rows:
        vals = [float(r[c]) for c in QCOLS]
        assert all(vals[i] <= vals[i+1] for i in range(len(vals)-1)), r


def main():
    n = read(f'forecasts/all/numbers/{STEM}.csv')
    t = read(f'forecasts/all/turning_points/{STEM}.csv')
    s = read(f'forecasts/all/spread/{STEM}.csv')
    u = read(f'forecasts/all/underreporting/{STEM}.csv')
    f = read(f'forecasts/all/future_underreporting/{STEM}.csv')
    assert len(n) == 16 and len(t) == 40 and len(s) == 80 and len(u) == 6 and len(f) == 18
    for rows in (n, u, f): check_interval(rows)
    assert all(0 <= float(r['probability']) <= 1 for r in s)

    hdates = ['2026-10-25','2026-11-01','2026-11-08','2026-11-15']
    days = ['7','14','21','28']
    for rows in (n, t, s, f):
        assert {r['forecast_date'] for r in rows} == {DATE}
        assert {r['anchor_date'] for r in rows} == {'2026-10-18'}
    assert {r['horizon_date'] for r in n+t+s} == set(hdates)
    assert {r['days_from_anchor'] for r in n+t+s} == set(days)
    assert {r['current_week_ending'] for r in f} == {'2026-10-18'}
    assert {r['horizon_week_ending'] for r in f} == {'2026-10-18','2026-10-25','2026-11-01','2026-11-08','2026-11-15'}

    # Numbers: cumulative is pathwise generated; these are the visible
    # properties that can be checked from marginal quantiles.
    for metric in ('cases','deaths'):
        new = {(r['horizon'], c): int(r[c]) for r in n if r['metric']==metric and r['type']=='new' for c in QCOLS}
        cum = {(r['horizon'], c): int(r[c]) for r in n if r['metric']==metric and r['type']=='cumulative' for c in QCOLS}
        anchor = 9552 if metric == 'cases' else 4602
        for h in ('+1','+2','+3','+4'):
            for c in QCOLS:
                assert cum[h,c] >= anchor
        for c in QCOLS:
            assert cum['+1',c] == anchor + new['+1',c]
        for h1,h2 in zip(('+1','+2','+3'),('+2','+3','+4')):
            for c in QCOLS: assert cum[h2,c] >= cum[h1,c]

    # Turning points: display-rounded identities.
    for metric in ('cases','deaths'):
        for h in ('+1','+2','+3','+4'):
            d = {(r['event']): float(r['probability']) for r in t if r['metric']==metric and r['horizon']==h}
            assert round(d['continued_trend'] + d['any_substantial_change'], 2) == 1.0
            assert round(d['plateau'] + d['peak_decline'] + d['reacceleration'], 2) == d['any_substantial_change']

    # Spillover: non-decreasing, local <= imported, and union bounds.
    for country in {r['neighbour_country'] for r in s}:
        for event in ('imported_case','local_transmission'):
            rows = [r for r in s if r['neighbour_country']==country and r['event']==event]
            vals = [float(r['probability']) for r in sorted(rows, key=lambda r: r['horizon'])]
            assert all(a <= b for a,b in zip(vals, vals[1:]))
        if country != 'ANY_NEIGHBOUR':
            for h in ('+1','+2','+3','+4'):
                pi = float(next(r['probability'] for r in s if r['neighbour_country']==country and r['event']=='imported_case' and r['horizon']==h))
                pl = float(next(r['probability'] for r in s if r['neighbour_country']==country and r['event']=='local_transmission' and r['horizon']==h))
                assert pl <= pi + 1e-9
    for event in ('imported_case','local_transmission'):
        for h in ('+1','+2','+3','+4'):
            anyp = float(next(r['probability'] for r in s if r['neighbour_country']=='ANY_NEIGHBOUR' and r['event']==event and r['horizon']==h))
            ps = [float(r['probability']) for r in s if r['neighbour_country']!='ANY_NEIGHBOUR' and r['event']==event and r['horizon']==h]
            assert max(ps) - 0.001 <= anyp <= min(1.0, sum(ps)) + 0.001

    # Underreporting transforms and direction of uncertainty.
    for metric in ('cases','deaths'):
        rows = {r['quantity']: r for r in u if r['metric']==metric}
        for i, c in enumerate(QCOLS):
            mirror = QCOLS[-1-i]
            rr = float(rows['reporting_rate'][mirror])
            ur = float(rows['underreporting_rate'][c])
            fac = float(rows['underreporting_factor'][c])
            assert abs(ur - (1-rr)) <= 0.002
            assert abs(fac - 1/rr) <= 0.03
        assert float(rows['reporting_rate']['median']) > 0

    # Late-reporting monotonicity; identities are exact in the underlying
    # path simulation and are checked approximately here after marginalisation.
    for metric in ('cases','deaths'):
        rows = {(r['quantity'], r['horizon']): r for r in f if r['metric']==metric}
        for c in QCOLS:
            still = [float(rows[('still_unreported_fraction', f'+{k}')][c]) for k in range(1,5)]
            assert all(a >= b for a,b in zip(still, still[1:]))
            assert all(x <= float(rows[('unreported_this_week','0')][c]) + 0.002 for x in still)
        for k in range(1,5):
            assert rows[('late_report_fraction', f'+{k}')]['horizon_week_ending'] == hdates[k-1]

    print('validation passed:', len(n), len(t), len(s), len(u), len(f), 'rows')


if __name__ == '__main__':
    main()
