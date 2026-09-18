#!/usr/bin/env python3
"""Generate and validate the complete 2026 BDBV forecast set.

All outbreak anchors and recent surveillance arithmetic are read from the
repository inputs.  The forecast parameters are explicit, population-level
scenario assumptions documented in reasoning/2026-09-15_all-forecast-full.md.
"""
from __future__ import annotations

import csv
import datetime as dt
import math
from pathlib import Path


ROOT = Path('/work')
FORECAST_DATE = dt.date(2026, 9, 15)
FORECAST_DATE_STR = FORECAST_DATE.isoformat()
SOURCE_COUNTRIES = 'DRC;Uganda'
NEIGHBOURS = [
    'Republic of the Congo', 'Central African Republic', 'South Sudan',
    'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya',
]


def read_csv(path: Path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def parse_drc_anchor():
    rows = read_csv(ROOT / 'data/processed/DRC_numerical_data_daily.csv')
    row = rows[-1]
    return {
        'date': dt.date.fromisoformat(row['date']),
        'cases': int(row['national_cumulative_confirmed_cases']),
        'deaths': int(row['national_cumulative_confirmed_deaths']),
        'rows': rows,
    }


def parse_uganda_anchor():
    cases = read_csv(ROOT / 'data/processed/uganda/numerical_data_uganda_cases.csv')
    values = read_csv(ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv')
    case_row = cases[-1]
    value_row = values[-1]
    return {
        'date': dt.date.fromisoformat(case_row['date']),
        'cases': int(case_row['cumulative_confirmed_cases']),
        'deaths': int(value_row['cumulative_deaths']),
        'rows': cases,
    }


def sunday_on_or_after(day: dt.date) -> dt.date:
    # Python Monday=0, Sunday=6.
    return day + dt.timedelta(days=(6 - day.weekday()) % 7)


def qrow(median, lo50, hi50, lo90, hi90):
    return {'median': median, 'lo50': lo50, 'hi50': hi50, 'lo90': lo90, 'hi90': hi90}


def fmt_num(x):
    return str(int(round(x)))


def fmt_rate(x):
    return f'{x:.3f}'


def fmt_factor(x):
    return f'{x:.2f}'


def choose_path(base: Path):
    target = base / f'{FORECAST_DATE_STR}_full.csv'
    if not target.exists():
        return target
    n = 2
    while True:
        candidate = base / f'{FORECAST_DATE_STR}_full_v{n}.csv'
        if not candidate.exists():
            return candidate
        n += 1


def write_rows(folder: str, header, rows):
    outdir = ROOT / 'forecasts/all' / folder
    outdir.mkdir(parents=True, exist_ok=True)
    path = choose_path(outdir)
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=header, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    return path


def recent_sunday_increments(drc_rows):
    """Use last observation on or before each Sunday, preserving truncation."""
    parsed = [(dt.date.fromisoformat(r['date']), int(r['national_cumulative_confirmed_cases']),
               int(r['national_cumulative_confirmed_deaths'])) for r in drc_rows]
    start = dt.date(2026, 8, 2)
    result = []
    for i in range(7):
        end = start + dt.timedelta(days=7 * i)
        prev = end - dt.timedelta(days=7)
        a = max((r for r in parsed if r[0] <= prev), default=None)
        b = max((r for r in parsed if r[0] <= end), default=None)
        if a and b:
            result.append((end, b[0], b[1] - a[1], b[2] - a[2]))
    return result


def build_numbers(anchors, horizon_dates):
    header = 'forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90'.split(',')
    rows = []
    # Reported confirmed counts. DRC central paths reflect the stable-to-rising
    # recent level; Uganda preserves a zero median with nonzero upper tails.
    specs = {
        'DRC': {
            'cases': [qrow(620,470,780,290,1150), qrow(640,450,830,230,1350), qrow(660,430,900,170,1600), qrow(680,410,980,120,1900)],
            'deaths': [qrow(300,200,410,100,650), qrow(310,195,440,80,760), qrow(320,190,480,65,900), qrow(330,185,520,50,1050)],
        },
        'Uganda': {
            'cases': [qrow(0,0,1,0,4), qrow(0,0,1,0,5), qrow(0,0,2,0,6), qrow(0,0,2,0,7)],
            'deaths': [qrow(0,0,1,0,2), qrow(0,0,1,0,2), qrow(0,0,1,0,3), qrow(0,0,1,0,3)],
        },
    }
    for country in ['DRC', 'Uganda']:
        anchor = anchors[country]
        days = [(d - anchor['date']).days for d in horizon_dates]
        for metric in ['cases', 'deaths']:
            path = specs[country][metric]
            for h, q in enumerate(path, 1):
                rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchor['date'].isoformat(),
                                 days_from_anchor=days[h-1], country=country, metric=metric, type='new',
                                 horizon=f'+{h}', horizon_date=horizon_dates[h-1].isoformat(),
                                 **{k: fmt_num(q[k]) for k in ['median','lo50','hi50','lo90','hi90']}))
            running = {k: 0 for k in ['median','lo50','hi50','lo90','hi90']}
            for h, q in enumerate(path, 1):
                for k in running:
                    running[k] += q[k]
                rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchor['date'].isoformat(),
                                 days_from_anchor=days[h-1], country=country, metric=metric, type='cumulative',
                                 horizon=f'+{h}', horizon_date=horizon_dates[h-1].isoformat(),
                                 **{k: fmt_num(anchor[metric] + running[k]) for k in running}))
    return header, rows, specs


def build_turning_points(anchors, horizon_dates):
    header = 'forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability'.split(',')
    rows = []
    # The three non-continuation regimes sum to any_substantial_change.
    regimes = {
        'DRC': {
            'cases': [(0.63,0.14,0.06,0.17), (0.59,0.15,0.08,0.18), (0.56,0.16,0.09,0.19), (0.58,0.16,0.09,0.17)],
            'deaths': [(0.68,0.14,0.06,0.12), (0.65,0.15,0.07,0.13), (0.62,0.16,0.08,0.14), (0.64,0.16,0.08,0.12)],
        },
        'Uganda': {
            'cases': [(0.83,0.08,0.04,0.05), (0.82,0.08,0.05,0.05), (0.81,0.09,0.05,0.05), (0.82,0.08,0.05,0.05)],
            'deaths': [(0.88,0.05,0.03,0.04), (0.87,0.05,0.04,0.04), (0.86,0.06,0.04,0.04), (0.87,0.05,0.04,0.04)],
        },
    }
    for country in ['DRC', 'Uganda']:
        anchor = anchors[country]
        for metric in ['cases', 'deaths']:
            for h, (continued, plateau, decline, rebound) in enumerate(regimes[country][metric], 1):
                any_change = plateau + decline + rebound
                vals = [('continued_trend', continued), ('any_substantial_change', any_change),
                        ('plateau', plateau), ('peak_decline', decline), ('reacceleration', rebound)]
                for event, probability in vals:
                    rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchor['date'].isoformat(),
                                     days_from_anchor=(horizon_dates[h-1] - anchor['date']).days,
                                     country=country, metric=metric, event=event, horizon=f'+{h}',
                                     horizon_date=horizon_dates[h-1].isoformat(), probability=f'{probability:.2f}'))
    return header, rows, regimes


def build_spread(drc_anchor, horizon_dates):
    header = 'forecast_date,anchor_date,source_countries,neighbour_country,event,horizon,horizon_date,probability'.split(',')
    imported = {
        'Republic of the Congo': [0.002,0.004,0.006,0.009],
        'Central African Republic': [0.003,0.006,0.010,0.015],
        'South Sudan': [0.020,0.050,0.085,0.125],
        'Rwanda': [0.012,0.022,0.032,0.045],
        'Burundi': [0.010,0.018,0.026,0.035],
        'Tanzania': [0.008,0.015,0.023,0.032],
        'Zambia': [0.002,0.004,0.007,0.010],
        'Angola': [0.001,0.002,0.004,0.006],
        'Kenya': [0.010,0.018,0.028,0.040],
    }
    local = {
        'Republic of the Congo': [0.001,0.001,0.002,0.003],
        'Central African Republic': [0.001,0.002,0.003,0.005],
        'South Sudan': [0.004,0.010,0.018,0.028],
        'Rwanda': [0.003,0.005,0.008,0.012],
        'Burundi': [0.002,0.004,0.007,0.010],
        'Tanzania': [0.002,0.004,0.006,0.009],
        'Zambia': [0.001,0.001,0.002,0.003],
        'Angola': [0.001,0.001,0.001,0.002],
        'Kenya': [0.003,0.005,0.008,0.012],
    }
    rows = []
    for event, spec in [('imported_case', imported), ('local_transmission', local)]:
        for h in range(4):
            vals = [spec[n][h] for n in NEIGHBOURS]
            for n in NEIGHBOURS:
                rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=drc_anchor['date'].isoformat(),
                                 source_countries=SOURCE_COUNTRIES, neighbour_country=n, event=event,
                                 horizon=f'+{h+1}', horizon_date=horizon_dates[h].isoformat(),
                                 probability=f'{spec[n][h]:.3f}'))
            any_p = 1 - math.prod(1 - p for p in vals)
            rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=drc_anchor['date'].isoformat(),
                             source_countries=SOURCE_COUNTRIES, neighbour_country='ANY_NEIGHBOUR', event=event,
                             horizon=f'+{h+1}', horizon_date=horizon_dates[h].isoformat(),
                             probability=f'{any_p:.3f}'))
    return header, rows, imported, local


def build_underreporting(anchors):
    header = 'forecast_date,anchor_date,country,metric,quantity,median,lo50,hi50,lo90,hi90'.split(',')
    # Each tuple is reporting-rate quantiles (lo90, lo50, median, hi50, hi90).
    rates = {
        'DRC': {'cases': (0.12,0.22,0.30,0.40,0.52), 'deaths': (0.10,0.19,0.27,0.37,0.50)},
        'Uganda': {'cases': (0.70,0.84,0.90,0.95,0.985), 'deaths': (0.45,0.68,0.82,0.92,0.98)},
    }
    rows = []
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            lo90, lo50, med, hi50, hi90 = rates[country][metric]
            rate_q = [lo90, lo50, med, hi50, hi90]
            under_q = [1-hi90, 1-hi50, 1-med, 1-lo50, 1-lo90]
            factor_q = [1/hi90, 1/hi50, 1/med, 1/lo50, 1/lo90]
            for quantity, q, formatter in [('reporting_rate', rate_q, fmt_rate),
                                             ('underreporting_rate', under_q, fmt_rate),
                                             ('underreporting_factor', factor_q, fmt_factor)]:
                rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchors[country]['date'].isoformat(),
                                 country=country, metric=metric, quantity=quantity,
                                 median=formatter(q[2]), lo50=formatter(q[1]), hi50=formatter(q[3]),
                                 lo90=formatter(q[0]), hi90=formatter(q[4])))
    return header, rows, rates


def build_late_reporting(anchors, current_week_ending, horizon_dates):
    header = 'forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,median,lo50,hi50,lo90,hi90'.split(',')
    # Values are fractions of the true cases/deaths in the current cohort.
    specs = {
        'DRC': {
            'cases': {
                'unreported_this_week': (0.82,0.72,0.90,0.55,0.99),
                'late_report_fraction': [(0.06,0.03,0.09,0.01,0.15),(0.04,0.02,0.06,0.01,0.10),(0.03,0.01,0.05,0.005,0.08),(0.02,0.005,0.04,0.002,0.06)],
                'still_unreported_fraction': [(0.76,0.66,0.84,0.39,0.98),(0.72,0.62,0.80,0.36,0.97),(0.69,0.59,0.77,0.33,0.96),(0.67,0.57,0.75,0.30,0.95)],
            },
            'deaths': {
                'unreported_this_week': (0.86,0.76,0.93,0.60,0.995),
                'late_report_fraction': [(0.06,0.03,0.09,0.01,0.15),(0.04,0.02,0.06,0.01,0.10),(0.03,0.01,0.05,0.005,0.08),(0.02,0.005,0.04,0.002,0.06)],
                'still_unreported_fraction': [(0.80,0.69,0.87,0.44,0.99),(0.76,0.65,0.83,0.41,0.98),(0.73,0.62,0.80,0.38,0.97),(0.71,0.60,0.78,0.35,0.96)],
            },
        },
        'Uganda': {
            'cases': {
                'unreported_this_week': (0.13,0.08,0.18,0.03,0.28),
                'late_report_fraction': [(0.02,0.01,0.04,0.002,0.08),(0.01,0.005,0.03,0.001,0.05),(0.00,0.00,0.02,0.00,0.04),(0.00,0.00,0.02,0.00,0.03)],
                'still_unreported_fraction': [(0.11,0.06,0.16,0.02,0.26),(0.10,0.05,0.14,0.01,0.24),(0.10,0.04,0.12,0.01,0.22),(0.10,0.04,0.10,0.01,0.20)],
            },
            'deaths': {
                'unreported_this_week': (0.21,0.12,0.30,0.04,0.45),
                'late_report_fraction': [(0.02,0.01,0.04,0.002,0.08),(0.01,0.005,0.03,0.001,0.05),(0.00,0.00,0.02,0.00,0.04),(0.00,0.00,0.02,0.00,0.03)],
                'still_unreported_fraction': [(0.19,0.10,0.28,0.03,0.43),(0.18,0.09,0.26,0.02,0.42),(0.18,0.08,0.24,0.02,0.40),(0.18,0.08,0.18,0.02,0.38)],
            },
        },
    }
    rows = []
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            for quantity in ['unreported_this_week','late_report_fraction','still_unreported_fraction']:
                if quantity == 'unreported_this_week':
                    q = specs[country][metric][quantity]
                    rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchors[country]['date'].isoformat(),
                                     current_week_ending=current_week_ending.isoformat(), country=country, metric=metric,
                                     quantity=quantity, horizon='0', horizon_week_ending=current_week_ending.isoformat(),
                                     **{k: fmt_rate(q[i]) for i,k in enumerate(['median','lo50','hi50','lo90','hi90'])}))
                else:
                    for h in range(4):
                        q = specs[country][metric][quantity][h]
                        rows.append(dict(forecast_date=FORECAST_DATE_STR, anchor_date=anchors[country]['date'].isoformat(),
                                         current_week_ending=current_week_ending.isoformat(), country=country, metric=metric,
                                         quantity=quantity, horizon=f'+{h+1}', horizon_week_ending=horizon_dates[h].isoformat(),
                                         **{k: fmt_rate(q[i]) for i,k in enumerate(['median','lo50','hi50','lo90','hi90'])}))
    return header, rows


def validate(numbers, turning, spread, under, late, anchors, horizon_dates, current_week_ending):
    def floats(row, keys): return [float(row[k]) for k in keys]
    qs = ['lo90','lo50','median','hi50','hi90']
    assert len(numbers) == 32
    assert len(turning) == 80
    assert len(spread) == 80
    assert len(under) == 12
    assert len(late) == 36
    for r in numbers:
        assert r['forecast_date'] == FORECAST_DATE_STR
        assert r['anchor_date'] == anchors[r['country']]['date'].isoformat()
        assert floats(r, qs) == sorted(floats(r, qs))
        assert int(r['median']) >= 0
        if r['type'] == 'cumulative':
            assert int(r['median']) >= anchors[r['country']][r['metric']]
    # Cumulative medians equal anchor plus running sums of weekly-new medians.
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            new = [int(r['median']) for r in numbers if r['country']==country and r['metric']==metric and r['type']=='new']
            cum = [int(r['median']) for r in numbers if r['country']==country and r['metric']==metric and r['type']=='cumulative']
            run = anchors[country][metric]
            for x,y in zip(new,cum):
                run += x; assert y == run
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            for h in range(1,5):
                rs = [r for r in turning if r['country']==country and r['metric']==metric and r['horizon']==f'+{h}']
                vals = {r['event']:float(r['probability']) for r in rs}
                assert abs(sum(vals[e] for e in ['continued_trend','plateau','peak_decline','reacceleration'])-1) < 1e-9
                assert abs(vals['continued_trend']+vals['any_substantial_change']-1) < 1e-9
                if metric == 'deaths':
                    case_rs = [r for r in turning if r['country']==country and r['metric']=='cases' and r['horizon']==f'+{h}']
                    case_any = float([r for r in case_rs if r['event']=='any_substantial_change'][0]['probability'])
                    assert vals['any_substantial_change'] <= case_any
    for event in ['imported_case','local_transmission']:
        for n in NEIGHBOURS:
            vals = [float(r['probability']) for r in spread if r['event']==event and r['neighbour_country']==n]
            assert vals == sorted(vals)
        anys = [float(r['probability']) for r in spread if r['event']==event and r['neighbour_country']=='ANY_NEIGHBOUR']
        assert anys == sorted(anys)
    for h in range(1,5):
        imp = {r['neighbour_country']:float(r['probability']) for r in spread if r['event']=='imported_case' and r['horizon']==f'+{h}' and r['neighbour_country'] != 'ANY_NEIGHBOUR'}
        loc = {r['neighbour_country']:float(r['probability']) for r in spread if r['event']=='local_transmission' and r['horizon']==f'+{h}' and r['neighbour_country'] != 'ANY_NEIGHBOUR'}
        any_imp = float([r for r in spread if r['event']=='imported_case' and r['horizon']==f'+{h}' and r['neighbour_country']=='ANY_NEIGHBOUR'][0]['probability'])
        any_loc = float([r for r in spread if r['event']=='local_transmission' and r['horizon']==f'+{h}' and r['neighbour_country']=='ANY_NEIGHBOUR'][0]['probability'])
        assert all(loc[n] <= imp[n] for n in NEIGHBOURS)
        assert max(imp.values()) <= any_imp <= sum(imp.values())
        assert max(loc.values()) <= any_loc <= sum(loc.values())
        assert any_loc <= any_imp
    for r in under:
        assert floats(r, qs) == sorted(floats(r, qs))
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            rr = next(r for r in under if r['country']==country and r['metric']==metric and r['quantity']=='reporting_rate')
            ur = next(r for r in under if r['country']==country and r['metric']==metric and r['quantity']=='underreporting_rate')
            fr = next(r for r in under if r['country']==country and r['metric']==metric and r['quantity']=='underreporting_factor')
            for a,b in zip(qs, ['hi90','hi50','median','lo50','lo90']):
                assert abs(float(ur[a]) - (1-float(rr[b]))) < 0.002
            assert abs(float(fr['median']) - 1/float(rr['median'])) < 0.02
    for r in late:
        assert r['current_week_ending'] == current_week_ending.isoformat()
        assert floats(r, qs) == sorted(floats(r, qs))
    for country in ['DRC','Uganda']:
        for metric in ['cases','deaths']:
            u = float(next(r for r in late if r['country']==country and r['metric']==metric and r['quantity']=='unreported_this_week')['median'])
            l = [float(next(r for r in late if r['country']==country and r['metric']==metric and r['quantity']=='late_report_fraction' and r['horizon']==f'+{h}')['median']) for h in range(1,5)]
            s = [float(next(r for r in late if r['country']==country and r['metric']==metric and r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{h}')['median']) for h in range(1,5)]
            assert abs(u - sum(l) - s[-1]) <= 0.001
            assert all(s[i] >= s[i+1] for i in range(3))


def main():
    drc = parse_drc_anchor()
    uganda = parse_uganda_anchor()
    anchors = {'DRC': drc, 'Uganda': uganda}
    first_sunday = sunday_on_or_after(FORECAST_DATE)
    horizon_dates = [first_sunday + dt.timedelta(days=7*i) for i in range(4)]
    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)

    nh, nr, _, = build_numbers(anchors, horizon_dates)
    th, tr, _ = build_turning_points(anchors, horizon_dates)
    sh, sr, _, _ = build_spread(drc, horizon_dates)
    uh, ur, _ = build_underreporting(anchors)
    lh, lr = build_late_reporting(anchors, current_week_ending, horizon_dates)
    validate(nr, tr, sr, ur, lr, anchors, horizon_dates, current_week_ending)
    paths = [write_rows('numbers', nh, nr), write_rows('turning_points', th, tr), write_rows('spread', sh, sr),
             write_rows('underreporting', uh, ur), write_rows('future_underreporting', lh, lr)]
    print('forecast_date', FORECAST_DATE_STR)
    print('horizons', ','.join(d.isoformat() for d in horizon_dates))
    print('current_week_ending', current_week_ending.isoformat())
    print('anchors', {k:(v['date'].isoformat(),v['cases'],v['deaths']) for k,v in anchors.items()})
    print('recent_sunday_increments', recent_sunday_increments(drc['rows']))
    for p in paths: print(p)
    print('validated')


if __name__ == '__main__':
    main()
