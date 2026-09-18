#!/usr/bin/env python3
"""Generate the reconciled 2026-07-27 all-data/full forecast set and validate it."""
from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path('/work')
DATE = '2026-07-27'
HORIZONS = ['+1', '+2', '+3', '+4']
H_DATES = ['2026-08-02', '2026-08-09', '2026-08-16', '2026-08-23']
FRAME = {
    'DRC': {'anchor_date': '2026-07-25', 'days': [8, 15, 22, 29], 'cases': 3200, 'deaths': 1405},
    'Uganda': {'anchor_date': '2026-07-21', 'days': [12, 19, 26, 33], 'cases': 20, 'deaths': 2},
}
NEIGHBOURS = ['Republic of the Congo', 'Central African Republic', 'South Sudan', 'Rwanda',
              'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya']

def mkdir(path: Path):
    path.mkdir(parents=True, exist_ok=True)

def out_path(folder: str) -> Path:
    base = ROOT / 'forecasts' / 'all' / folder / f'{DATE}_full.csv'
    mkdir(base.parent)
    if not base.exists():
        return base
    n = 2
    while True:
        candidate = base.with_name(f'{DATE}_full_v{n}.csv')
        if not candidate.exists():
            return candidate
        n += 1

def write_csv(path: Path, header, rows):
    with path.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def qrow(vals):
    """Take [median, lo50, hi50, lo90, hi90], output forecast schema order."""
    median, lo50, hi50, lo90, hi90 = vals
    assert lo90 <= lo50 <= median <= hi50 <= hi90, vals
    return [median, lo50, hi50, lo90, hi90]

# Each weekly tuple is median, lo50, hi50, lo90, hi90. Cumulative bands sum
# increments at the same quantile, preserving the anchor and CFR coherence.
NUMBERS = {
 'DRC': {
  'cases': [[1000,800,1250,600,1600], [1200,900,1550,650,2100],
            [1450,1050,1900,700,2700], [1700,1200,2300,750,3500]],
  'deaths': [[470,370,600,280,780], [570,430,730,300,950],
             [690,510,900,340,1200], [820,600,1100,390,1500]],
 },
 'Uganda': {
  'cases': [[0,0,1,0,2], [0,0,1,0,3], [0,0,1,0,4], [0,0,1,0,5]],
  'deaths': [[0,0,0,0,1], [0,0,0,0,1], [0,0,1,0,2], [0,0,1,0,3]],
 }
}

def make_numbers():
    rows = []
    for country, frame in FRAME.items():
        for metric in ['cases', 'deaths']:
            weekly = NUMBERS[country][metric]
            cumulative = [0, 0, 0, 0, 0]
            for i, vals in enumerate(weekly):
                median, lo50, hi50, lo90, hi90 = qrow(vals)
                rows.append([DATE, frame['anchor_date'], frame['days'][i], country, metric, 'new', HORIZONS[i], H_DATES[i], median, lo50, hi50, lo90, hi90])
                for j, x in enumerate([median, lo50, hi50, lo90, hi90]): cumulative[j] += x
                a = frame[metric]
                cm, cl50, ch50, cl90, ch90 = [a + x for x in cumulative]
                assert cl90 <= cl50 <= cm <= ch50 <= ch90 and cl90 >= a
                rows.append([DATE, frame['anchor_date'], frame['days'][i], country, metric, 'cumulative', HORIZONS[i], H_DATES[i], cm, cl50, ch50, cl90, ch90])
    path = out_path('numbers')
    write_csv(path, ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], rows)
    return path

# Five probabilities are continued, any, plateau, peak, reacceleration. Any
# is explicitly the sum of its three component change regimes.
TP = {
 'DRC': {
  'cases': [[.60,.40,.14,.09,.17], [.55,.45,.15,.11,.19], [.51,.49,.15,.12,.22], [.48,.52,.15,.13,.24]],
  'deaths': [[.64,.36,.14,.08,.14], [.59,.41,.15,.10,.16], [.55,.45,.15,.12,.18], [.52,.48,.15,.13,.20]],
 },
 'Uganda': {
  'cases': [[.66,.34,.16,.04,.14], [.61,.39,.16,.05,.18], [.57,.43,.17,.05,.21], [.54,.46,.17,.04,.25]],
  'deaths': [[.70,.30,.16,.04,.10], [.66,.34,.16,.05,.13], [.62,.38,.17,.05,.16], [.58,.42,.17,.04,.21]],
 }
}

def make_tp():
    rows = []
    for country, frame in FRAME.items():
        for metric in ['cases', 'deaths']:
            for i, v in enumerate(TP[country][metric]):
                cont, any_change, plateau, decline, reac = v
                assert round(cont + any_change, 8) == 1 and round(plateau + decline + reac, 8) == round(any_change, 8)
                for event, p in [('continued_trend', cont), ('any_substantial_change', any_change), ('plateau', plateau), ('peak_decline', decline), ('reacceleration', reac)]:
                    rows.append([DATE, frame['anchor_date'], frame['days'][i], country, metric, event, HORIZONS[i], H_DATES[i], f'{p:.2f}'])
    for country in FRAME:
        for i in range(4):
            assert TP[country]['deaths'][i][1] <= TP[country]['cases'][i][1]
    path = out_path('turning_points')
    write_csv(path, ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'], rows)
    return path

# Cumulative importation probabilities. They are structural scenario priors
# modified by documented active border corridors, realised DRC->Uganda spread,
# and preparedness; local transmission is conditionally smaller throughout.
IMPORT = {
 'Republic of the Congo': [.020,.034,.048,.060],
 'Central African Republic': [.040,.067,.095,.120],
 'South Sudan': [.080,.130,.180,.220],
 'Rwanda': [.040,.070,.100,.130],
 'Burundi': [.025,.043,.062,.080],
 'Tanzania': [.040,.070,.100,.130],
 'Zambia': [.020,.035,.052,.070],
 'Angola': [.012,.022,.031,.040],
 'Kenya': [.055,.095,.140,.180],
}
LOCAL = {
 'Republic of the Congo': [.003,.006,.010,.013],
 'Central African Republic': [.007,.013,.021,.030],
 'South Sudan': [.015,.028,.045,.060],
 'Rwanda': [.007,.014,.022,.032],
 'Burundi': [.004,.008,.013,.018],
 'Tanzania': [.008,.015,.025,.035],
 'Zambia': [.003,.006,.010,.015],
 'Angola': [.002,.003,.005,.007],
 'Kenya': [.010,.020,.035,.050],
}

def make_spread():
    rows = []
    for neighbour in NEIGHBOURS:
        for event, values in [('imported_case', IMPORT[neighbour]), ('local_transmission', LOCAL[neighbour])]:
            for i, p in enumerate(values):
                rows.append([DATE, '2026-07-25', [8,15,22,29][i], 'DRC;Uganda', neighbour, event, HORIZONS[i], H_DATES[i], f'{p:.2f}'])
    for event, table in [('imported_case', IMPORT), ('local_transmission', LOCAL)]:
        agg = [1 - math.prod(1 - table[n][i] for n in NEIGHBOURS) for i in range(4)]
        for i, p in enumerate(agg):
            assert max(table[n][i] for n in NEIGHBOURS) <= p <= sum(table[n][i] for n in NEIGHBOURS)
            rows.append([DATE, '2026-07-25', [8,15,22,29][i], 'DRC;Uganda', 'ANY_NEIGHBOUR', event, HORIZONS[i], H_DATES[i], f'{p:.2f}'])
    path = out_path('spread')
    write_csv(path, ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'], rows)
    return path

# Reporting-rate quantiles: [median, lo50, hi50, lo90, hi90]. Remaining
# quantities are exact monotone transforms at the corresponding quantile.
REPORTING = {
 'DRC': {'cases': [.42,.32,.53,.25,.65], 'deaths': [.58,.45,.70,.34,.82]},
 'Uganda': {'cases': [.82,.70,.90,.60,.96], 'deaths': [.88,.76,.95,.66,.99]},
}

def transformed(rate):
    m,l50,h50,l90,h90 = rate
    return {
      'reporting_rate': [m,l50,h50,l90,h90],
      'underreporting_rate': [1-m,1-h50,1-l50,1-h90,1-l90],
      'underreporting_factor': [1/m,1/h50,1/l50,1/h90,1/l90],
    }

def make_under():
    rows = []
    for country, frame in FRAME.items():
        for metric in ['cases','deaths']:
            for quantity, values in transformed(REPORTING[country][metric]).items():
                m,l50,h50,l90,h90 = qrow(values)
                if quantity == 'underreporting_factor':
                    fmt = lambda x: f'{x:.2f}'
                else:
                    fmt = lambda x: f'{x:.3f}'
                rows.append([DATE, frame['anchor_date'], country, metric, quantity, fmt(m),fmt(l50),fmt(h50),fmt(l90),fmt(h90)])
    path = out_path('underreporting')
    write_csv(path, ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'], rows)
    return path

# Each value is a five-quantile vector (median, lo50, hi50, lo90, hi90).
# Scenario-wise identity is exact: baseline unreported = four delayed reports
# + residual permanently/unobservably unreported after the four-week window.
LATE = {
 'DRC': {
  'cases': {
   'base': [.760,.660,.840,.550,.920],
   'late': [[.070,.050,.090,.030,.120],[.040,.025,.060,.015,.080],[.030,.015,.040,.010,.060],[.020,.010,.030,.005,.040]],
  },
  'deaths': {
   'base': [.640,.540,.740,.430,.850],
   'late': [[.080,.055,.110,.030,.150],[.050,.030,.075,.015,.100],[.040,.020,.060,.010,.080],[.030,.015,.045,.005,.060]],
  },
 },
 'Uganda': {
  'cases': {
   'base': [.330,.230,.450,.140,.600],
   'late': [[.060,.035,.090,.015,.140],[.030,.015,.050,.005,.080],[.020,.010,.035,.003,.060],[.020,.005,.030,.002,.050]],
  },
  'deaths': {
   'base': [.250,.160,.360,.090,.520],
   'late': [[.050,.025,.080,.010,.120],[.030,.015,.050,.005,.080],[.020,.008,.035,.003,.060],[.020,.005,.030,.002,.050]],
  },
 }
}

def sub(a,b): return [round(x-y, 6) for x,y in zip(a,b)]

def make_late():
    rows = []
    for country, frame in FRAME.items():
        for metric in ['cases','deaths']:
            spec = LATE[country][metric]
            base = spec['base']
            m,l50,h50,l90,h90 = qrow(base)
            rows.append([DATE,frame['anchor_date'],'2026-07-26',country,metric,'unreported_this_week','0','2026-07-26',*(f'{x:.3f}' for x in [m,l50,h50,l90,h90])])
            remaining = base[:]
            prior = 0
            for i, late in enumerate(spec['late']):
                lm,ll50,lh50,ll90,lh90 = qrow(late)
                rows.append([DATE,frame['anchor_date'],'2026-07-26',country,metric,'late_report_fraction',HORIZONS[i],H_DATES[i],*(f'{x:.3f}' for x in [lm,ll50,lh50,ll90,lh90])])
                remaining = sub(remaining, late)
                rm,rl50,rh50,rl90,rh90 = qrow(remaining)
                assert rm <= prior + 1e-9 or i == 0
                prior = rm
                rows.append([DATE,frame['anchor_date'],'2026-07-26',country,metric,'still_unreported_fraction',HORIZONS[i],H_DATES[i],*(f'{x:.3f}' for x in [rm,rl50,rh50,rl90,rh90])])
    path = out_path('future_underreporting')
    write_csv(path, ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'], rows)
    return path

def check(paths):
    expected = {'numbers':32, 'turning_points':80, 'spread':80, 'underreporting':12, 'future_underreporting':36}
    for name, path in paths.items():
        with path.open() as f: n = sum(1 for _ in f)-1
        assert n == expected[name], (name,n)
    # The late matrix must be exact at each published quantile, before display rounding.
    for country in FRAME:
        for metric in ['cases','deaths']:
            b = LATE[country][metric]['base']
            late = LATE[country][metric]['late']
            residual = b[:]
            for item in late: residual = sub(residual,item)
            assert all(abs(b[j] - sum(x[j] for x in late) - residual[j]) < 1e-8 for j in range(5))
    print('VALIDATED', *(f'{k}={v}' for k,v in paths.items()))

if __name__ == '__main__':
    if '--validate-existing' in sys.argv:
        paths = {name: ROOT / 'forecasts' / 'all' / name / f'{DATE}_full.csv' for name in ['numbers','turning_points','spread','underreporting','future_underreporting']}
    else:
        paths = {'numbers': make_numbers(), 'turning_points': make_tp(), 'spread': make_spread(), 'underreporting': make_under(), 'future_underreporting': make_late()}
    check(paths)
