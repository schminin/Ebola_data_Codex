"""Structural and cross-deliverable checks for the newest forecast stem."""
from __future__ import annotations
import csv
import glob
import math
from pathlib import Path

ROOT = Path('/work')
QCOLS = ['lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10','median',
         'hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90']
NUM_HEAD = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + QCOLS
TP_HEAD = ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability']
SP_HEAD = ['forecast_date','anchor_date','source_countries','neighbour_country','event','horizon','horizon_date','probability']
UR_HEAD = ['forecast_date','anchor_date','country','metric','quantity'] + QCOLS
FR_HEAD = ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending'] + QCOLS


def read(kind, stem):
    p = ROOT / f'forecasts/all/{kind}/{stem}.csv'
    with p.open(newline='') as f:
        r = csv.DictReader(f)
        return p, r.fieldnames, list(r)


def vals(r): return [float(r[x]) for x in QCOLS]


def newest_stem():
    paths = glob.glob(str(ROOT / 'forecasts/all/numbers/2026-10-13_full*.csv'))
    if not paths: raise AssertionError('no forecast output')
    return Path(max(paths, key=lambda x: Path(x).stat().st_mtime)).stem


def main():
    stem = newest_stem()
    npath, nh, nr = read('numbers', stem)
    _, th, tr = read('turning_points', stem)
    _, sh, sr = read('spread', stem)
    _, uh, ur = read('underreporting', stem)
    _, fh, fr = read('future_underreporting', stem)
    assert nh == NUM_HEAD and th == TP_HEAD and sh == SP_HEAD and uh == UR_HEAD and fh == FR_HEAD
    assert len(nr) == 16 and len(tr) == 40 and len(sr) == 80 and len(ur) == 6 and len(fr) == 18

    # Shared frame.
    all_frame = {(r['forecast_date'], r['anchor_date']) for r in nr+tr+sr+ur+fr}
    assert all_frame == {('2026-10-13','2026-10-10')}
    for r in nr+tr:
        assert int(r['days_from_anchor']) == (int(r['horizon'][1:]) * 7 + 1)
    assert {r['current_week_ending'] for r in fr} == {'2026-10-11'}
    assert all(r['source_countries'] == 'DRC' for r in sr)

    # All central intervals are ordered and nonnegative where required.
    for r in nr:
        v = vals(r); assert all(v[i] <= v[i+1] + 1e-9 for i in range(18))
        assert all(x >= 0 for x in v)
    for r in ur+fr:
        v = vals(r); assert all(v[i] <= v[i+1] + 0.002 for i in range(18))
        assert all(0 <= x for x in v)
    for r in tr:
        x = float(r['probability']); assert 0 <= x <= 1

    # Numbers: cumulative properties and the +1 bridge identity.
    anchor = {'cases': 8978, 'deaths': 4336}
    for metric in ('cases','deaths'):
        new = {r['horizon']: vals(r) for r in nr if r['metric']==metric and r['type']=='new'}
        cum = {r['horizon']: vals(r) for r in nr if r['metric']==metric and r['type']=='cumulative'}
        for h in ('+1','+2','+3','+4'):
            assert all(x >= anchor[metric] for x in cum[h])
        for i in range(1,4):
            assert all(cum[f'+{i}'][j] <= cum[f'+{i+1}'][j] + 1 for j in range(19))
        assert all(abs(cum['+1'][j] - (anchor[metric] + new['+1'][j])) <= 1 for j in range(19))

    # Turning points: regime identities and exact event family.
    for metric in ('cases','deaths'):
        for h in ('+1','+2','+3','+4'):
            d = {r['event']: float(r['probability']) for r in tr if r['metric']==metric and r['horizon']==h}
            assert set(d) == {'continued_trend','any_substantial_change','plateau','peak_decline','reacceleration'}
            assert abs(d['continued_trend'] + d['any_substantial_change'] - 1) <= .011
            assert abs(d['any_substantial_change'] - d['plateau'] - d['peak_decline'] - d['reacceleration']) <= .011

    # Spillover monotonicity, local <= imported, and union bounds.
    countries = sorted({r['neighbour_country'] for r in sr if r['neighbour_country'] != 'ANY_NEIGHBOUR'})
    assert len(countries) == 9
    for c in countries + ['ANY_NEIGHBOUR']:
        for ev in ('imported_case','local_transmission'):
            x = [float(r['probability']) for r in sr if r['neighbour_country']==c and r['event']==ev]
            assert all(x[i] <= x[i+1] + .001 for i in range(3))
    for h in ('+1','+2','+3','+4'):
        imp = {r['neighbour_country']: float(r['probability']) for r in sr if r['event']=='imported_case' and r['horizon']==h}
        loc = {r['neighbour_country']: float(r['probability']) for r in sr if r['event']=='local_transmission' and r['horizon']==h}
        assert all(loc[c] <= imp[c] + .001 for c in countries)
        assert max(imp[c] for c in countries) - .001 <= imp['ANY_NEIGHBOUR'] <= min(1, sum(imp[c] for c in countries)) + .001
        assert max(loc[c] for c in countries) - .001 <= loc['ANY_NEIGHBOUR'] <= min(1, sum(loc[c] for c in countries)) + .001

    # Underreporting transforms (allowing for displayed rounding).
    for metric in ('cases','deaths'):
        d = {r['quantity']: vals(r) for r in ur if r['metric']==metric}
        assert all(abs(d['underreporting_rate'][i] - (1-d['reporting_rate'][18-i])) < .004 for i in range(19))
        assert all(abs(d['underreporting_factor'][i] - 1/d['reporting_rate'][18-i]) < .06 for i in range(19))

    # Late reporting: present row bounds and non-increasing still-unreported.
    for metric in ('cases','deaths'):
        u = vals(next(r for r in fr if r['metric']==metric and r['quantity']=='unreported_this_week'))
        still = [vals(next(r for r in fr if r['metric']==metric and r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{k}')) for k in range(1,5)]
        assert all(all(still[k][j] <= still[k-1][j] + .003 for j in range(19)) for k in range(1,4))
        assert all(all(still[k][j] <= u[j] + .003 for j in range(19)) for k in range(4))
    print('PASS', stem, 'rows', len(nr), len(tr), len(sr), len(ur), len(fr))


if __name__ == '__main__': main()
