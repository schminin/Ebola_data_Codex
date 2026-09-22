#!/usr/bin/env python3
"""Generate and validate the one-pass 2026 BDBV full forecast set.

This script uses repository outbreak observations for anchors and recent trend
descriptors.  The forecast distributions are deliberately population-level
and non-actionable; structural priors are explicit in the reasoning note.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
from pathlib import Path


ROOT = Path('/work')
FORECAST_DATE = dt.date(2026, 9, 22)
NEIGHBOURS = [
    'Republic of the Congo', 'Central African Republic', 'South Sudan',
    'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya',
]
COUNTRIES = ['DRC', 'Uganda']
HORIZONS = [1, 2, 3, 4]
WEEKDAYSUNDAY = 6


def read_csv(path: Path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def date(v: str) -> dt.date:
    return dt.date.fromisoformat(v)


def latest_nonempty(rows, field):
    usable = [r for r in rows if r.get(field, '') not in ('', None)]
    return max(usable, key=lambda r: date(r['date']))


def sunday_on_or_after(d):
    return d + dt.timedelta(days=(WEEKDAYSUNDAY - d.weekday()) % 7)


def horizon_dates():
    first = sunday_on_or_after(FORECAST_DATE)
    # The issue date itself is a Tuesday, so the first Sunday is +1.
    return {k: first + dt.timedelta(days=7 * (k - 1)) for k in HORIZONS}


def fmt(v, decimals):
    return f'{v:.{decimals}f}'


def choose_output(base: Path):
    if not base.exists():
        return base, ''
    n = 2
    while True:
        candidate = base.with_name(f'{base.stem}_v{n}{base.suffix}')
        if not candidate.exists():
            return candidate, f'_v{n}'
        n += 1


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def interval(row):
    return [float(row[x]) for x in ('lo90', 'lo50', 'median', 'hi50', 'hi90')]


def assert_order(rows, label):
    for i, row in enumerate(rows):
        q = interval(row)
        assert q == sorted(q), f'{label} interval {i}: {q}'


def main():
    drc = read_csv(ROOT / 'data/processed/DRC_numerical_data_daily.csv')
    ug_cases = read_csv(ROOT / 'data/processed/uganda/numerical_data_uganda_cases.csv')
    ug_values = read_csv(ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv')
    # Load the repository summaries once as the qualitative evidence bundle;
    # the numerical outputs below do not substitute web figures for anchors.
    summaries = {}
    for name in ('context', 'spread', 'npi', 'pharma'):
        summaries[name] = json.loads((ROOT / f'data/{name}-summaries/{name}_summary.json').read_text())
    _ = summaries

    drc_anchor_row = latest_nonempty(drc, 'national_cumulative_confirmed_cases')
    drc_death_row = latest_nonempty(drc, 'national_cumulative_confirmed_deaths')
    assert drc_anchor_row['date'] == drc_death_row['date'] == '2026-09-19'
    drc_anchor = {
        'date': date(drc_anchor_row['date']),
        'cases': int(drc_anchor_row['national_cumulative_confirmed_cases']),
        'deaths': int(drc_death_row['national_cumulative_confirmed_deaths']),
    }
    ug_case = max(ug_cases, key=lambda r: date(r['date']))
    ug_value = max(ug_values, key=lambda r: date(r['date']))
    assert ug_case['date'] == ug_value['date'] == '2026-07-28'
    anchors = {
        'DRC': drc_anchor,
        'Uganda': {
            'date': date(ug_case['date']),
            'cases': int(ug_case['cumulative_confirmed_cases']),
            'deaths': int(ug_value['cumulative_deaths']),
        },
    }
    hdates = horizon_dates()
    current_week_ending = sunday_on_or_after(max(date(d['date']) for d in drc))
    assert current_week_ending == dt.date(2026, 9, 20)

    # Each entry is (median, lo50, hi50, lo90, hi90).  Weekly-new counts are
    # reported-confirmed counts; cumulative bands add increment bands to the
    # country anchor, preserving the lower cumulative bound.
    weekly = {
        'DRC': {
            'cases': [(590, 420, 760, 220, 1100), (610, 430, 800, 180, 1250),
                      (630, 440, 840, 160, 1450), (650, 450, 900, 150, 1700)],
            'deaths': [(295, 190, 390, 90, 600), (305, 180, 430, 80, 700),
                       (315, 180, 460, 70, 800), (325, 180, 500, 60, 900)],
        },
        'Uganda': {
            'cases': [(0, 0, 1, 0, 4), (0, 0, 1, 0, 6),
                      (0, 0, 2, 0, 9), (0, 0, 3, 0, 12)],
            'deaths': [(0, 0, 1, 0, 2), (0, 0, 1, 0, 3),
                       (0, 0, 1, 0, 4), (0, 0, 2, 0, 5)],
        },
    }

    out_base = ROOT / 'forecasts/all'
    output_paths = {}
    for folder, filename in (
        ('numbers', f'{FORECAST_DATE}_full.csv'),
        ('turning_points', f'{FORECAST_DATE}_full.csv'),
        ('spread', f'{FORECAST_DATE}_full.csv'),
        ('underreporting', f'{FORECAST_DATE}_full.csv'),
        ('future_underreporting', f'{FORECAST_DATE}_full.csv'),
    ):
        output_paths[folder], _ = choose_output(out_base / folder / filename)

    # 3.1 Numbers
    number_header = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country',
                     'metric', 'type', 'horizon', 'horizon_date', 'median',
                     'lo50', 'hi50', 'lo90', 'hi90']
    number_rows = []
    for country in COUNTRIES:
        anchor = anchors[country]
        for metric in ('cases', 'deaths'):
            bands = weekly[country][metric]
            cum = [0, 0, 0, 0, 0]
            for k, band in enumerate(bands, 1):
                for j, value in enumerate((band[0], band[1], band[2], band[3], band[4])):
                    cum[j] += value
                for typ, values in (('new', band), ('cumulative', tuple(anchor[metric] + x for x in cum))):
                    number_rows.append({
                        'forecast_date': FORECAST_DATE.isoformat(),
                        'anchor_date': anchor['date'].isoformat(),
                        'days_from_anchor': (hdates[k] - anchor['date']).days,
                        'country': country, 'metric': metric, 'type': typ,
                        'horizon': f'+{k}', 'horizon_date': hdates[k].isoformat(),
                        'median': int(values[0]), 'lo50': int(values[1]),
                        'hi50': int(values[2]), 'lo90': int(values[3]),
                        'hi90': int(values[4]),
                    })
    write_csv(output_paths['numbers'], number_header, number_rows)

    # 3.2 Turning points.  Regimes are endpoint classifications; the death
    # change mass is constrained below the same-horizon case change mass.
    regime = {
        'DRC': {
            'cases': [(0.57, 0.17, 0.08, 0.18), (0.54, 0.17, 0.09, 0.20),
                      (0.52, 0.18, 0.09, 0.21), (0.55, 0.18, 0.10, 0.17)],
            'deaths': [(0.68, 0.16, 0.06, 0.10), (0.65, 0.15, 0.08, 0.12),
                       (0.63, 0.15, 0.09, 0.13), (0.66, 0.15, 0.09, 0.10)],
        },
        'Uganda': {
            'cases': [(0.84, 0.10, 0.04, 0.02), (0.82, 0.11, 0.05, 0.02),
                      (0.80, 0.12, 0.06, 0.02), (0.81, 0.11, 0.06, 0.02)],
            'deaths': [(0.88, 0.07, 0.04, 0.01), (0.86, 0.08, 0.05, 0.01),
                       (0.84, 0.09, 0.06, 0.01), (0.85, 0.08, 0.06, 0.01)],
        },
    }
    tp_header = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country',
                 'metric', 'event', 'horizon', 'horizon_date', 'probability']
    tp_rows = []
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            for k, (continued, plateau, decline, rebound) in enumerate(regime[country][metric], 1):
                vals = [('continued_trend', continued), ('any_substantial_change', 1 - continued),
                        ('plateau', plateau), ('peak_decline', decline), ('reacceleration', rebound)]
                for event, probability in vals:
                    tp_rows.append({
                        'forecast_date': FORECAST_DATE.isoformat(),
                        'anchor_date': anchors[country]['date'].isoformat(),
                        'days_from_anchor': (hdates[k] - anchors[country]['date']).days,
                        'country': country, 'metric': metric, 'event': event,
                        'horizon': f'+{k}', 'horizon_date': hdates[k].isoformat(),
                        'probability': fmt(probability, 2),
                    })
    write_csv(output_paths['turning_points'], tp_header, tp_rows)

    # 3.3 Spillover.  These are rare-event structural probabilities, ordered
    # by border proximity/corridor evidence and not by an assumed mechanism.
    imp = {
        'Republic of the Congo': [0.003, 0.007, 0.011, 0.015],
        'Central African Republic': [0.006, 0.012, 0.019, 0.025],
        'South Sudan': [0.035, 0.060, 0.085, 0.115],
        'Rwanda': [0.020, 0.038, 0.057, 0.075],
        'Burundi': [0.015, 0.032, 0.049, 0.065],
        'Tanzania': [0.013, 0.027, 0.041, 0.055],
        'Zambia': [0.004, 0.008, 0.013, 0.018],
        'Angola': [0.002, 0.005, 0.008, 0.010],
        'Kenya': [0.012, 0.025, 0.038, 0.050],
    }
    local = {
        'Republic of the Congo': [0.001, 0.002, 0.003, 0.004],
        'Central African Republic': [0.001, 0.002, 0.004, 0.006],
        'South Sudan': [0.008, 0.015, 0.022, 0.029],
        'Rwanda': [0.004, 0.008, 0.013, 0.017],
        'Burundi': [0.003, 0.007, 0.011, 0.015],
        'Tanzania': [0.003, 0.006, 0.009, 0.012],
        'Zambia': [0.001, 0.002, 0.003, 0.004],
        'Angola': [0.001, 0.001, 0.002, 0.003],
        'Kenya': [0.002, 0.005, 0.008, 0.010],
    }
    spread_header = ['forecast_date', 'anchor_date', 'source_countries',
                     'neighbour_country', 'event', 'horizon', 'horizon_date', 'probability']
    spread_rows = []
    source = ';'.join(COUNTRIES)
    for event, table in (('imported_case', imp), ('local_transmission', local)):
        for neighbour in NEIGHBOURS:
            for k, probability in enumerate(table[neighbour], 1):
                spread_rows.append({
                    'forecast_date': FORECAST_DATE.isoformat(),
                    'anchor_date': drc_anchor['date'].isoformat(),
                    'source_countries': source, 'neighbour_country': neighbour,
                    'event': event, 'horizon': f'+{k}',
                    'horizon_date': hdates[k].isoformat(), 'probability': fmt(probability, 3),
                })
        for k in range(4):
            p = 1 - math.prod(1 - table[n][k] for n in NEIGHBOURS)
            spread_rows.append({
                'forecast_date': FORECAST_DATE.isoformat(),
                'anchor_date': drc_anchor['date'].isoformat(),
                'source_countries': source, 'neighbour_country': 'ANY_NEIGHBOUR',
                'event': event, 'horizon': f'+{k + 1}',
                'horizon_date': hdates[k + 1].isoformat(), 'probability': fmt(p, 3),
            })
    write_csv(output_paths['spread'], spread_header, spread_rows)

    # 3.4 Present-state reporting-rate distributions.  All three quantities
    # are transformed from the same reporting-rate quantiles.
    rate_dist = {
        'DRC': {
            'cases': (0.30, 0.20, 0.43, 0.10, 0.62),
            'deaths': (0.26, 0.16, 0.38, 0.07, 0.58),
        },
        'Uganda': {
            'cases': (0.86, 0.74, 0.94, 0.50, 0.99),
            'deaths': (0.80, 0.65, 0.93, 0.40, 0.98),
        },
    }
    ur_header = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity',
                 'median', 'lo50', 'hi50', 'lo90', 'hi90']
    ur_rows = []
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            med, lo50, hi50, lo90, hi90 = rate_dist[country][metric]
            rate_q = [lo90, lo50, med, hi50, hi90]
            under_q = [1 - hi90, 1 - hi50, 1 - med, 1 - lo50, 1 - lo90]
            factor_q = [1 / hi90, 1 / hi50, 1 / med, 1 / lo50, 1 / lo90]
            for quantity, q, decimals in (
                ('reporting_rate', rate_q, 3), ('underreporting_rate', under_q, 3),
                ('underreporting_factor', factor_q, 2),
            ):
                ur_rows.append({
                    'forecast_date': FORECAST_DATE.isoformat(),
                    'anchor_date': anchors[country]['date'].isoformat(),
                    'country': country, 'metric': metric, 'quantity': quantity,
                    'median': fmt(q[2], decimals), 'lo50': fmt(q[1], decimals),
                    'hi50': fmt(q[3], decimals), 'lo90': fmt(q[0], decimals),
                    'hi90': fmt(q[4], decimals),
                })
    write_csv(output_paths['underreporting'], ur_header, ur_rows)

    # 3.5 Recoverable late reporting for the current Sunday cohort.  Median
    # identities are exact at three decimals; intervals are deliberately broad.
    late = {
        'DRC': {
            'cases': {
                'unreported_this_week': (0.840, 0.720, 0.920, 0.450, 0.980),
                'late_report_fraction': [(0.060, 0.020, 0.100, 0.000, 0.250),
                                         (0.040, 0.010, 0.080, 0.000, 0.200),
                                         (0.030, 0.005, 0.060, 0.000, 0.150),
                                         (0.020, 0.005, 0.050, 0.000, 0.120)],
                'still_unreported_fraction': [(0.780, 0.620, 0.860, 0.350, 0.950),
                                              (0.740, 0.580, 0.840, 0.300, 0.940),
                                              (0.710, 0.550, 0.820, 0.250, 0.930),
                                              (0.690, 0.520, 0.800, 0.200, 0.920)],
            },
            'deaths': {
                'unreported_this_week': (0.880, 0.750, 0.950, 0.500, 0.990),
                'late_report_fraction': [(0.060, 0.020, 0.100, 0.000, 0.250),
                                         (0.040, 0.010, 0.080, 0.000, 0.200),
                                         (0.030, 0.005, 0.060, 0.000, 0.150),
                                         (0.020, 0.005, 0.050, 0.000, 0.120)],
                'still_unreported_fraction': [(0.820, 0.650, 0.900, 0.400, 0.970),
                                              (0.780, 0.610, 0.880, 0.350, 0.960),
                                              (0.750, 0.580, 0.850, 0.300, 0.950),
                                              (0.730, 0.550, 0.830, 0.250, 0.940)],
            },
        },
        'Uganda': {
            'cases': {
                'unreported_this_week': (0.200, 0.080, 0.350, 0.010, 0.700),
                'late_report_fraction': [(0.020, 0.005, 0.060, 0.000, 0.180),
                                         (0.015, 0.003, 0.050, 0.000, 0.150),
                                         (0.010, 0.002, 0.040, 0.000, 0.120),
                                         (0.005, 0.001, 0.030, 0.000, 0.100)],
                'still_unreported_fraction': [(0.180, 0.060, 0.300, 0.005, 0.600),
                                              (0.165, 0.050, 0.260, 0.004, 0.550),
                                              (0.155, 0.045, 0.230, 0.003, 0.500),
                                              (0.150, 0.040, 0.200, 0.002, 0.450)],
            },
            'deaths': {
                'unreported_this_week': (0.250, 0.100, 0.450, 0.020, 0.800),
                'late_report_fraction': [(0.020, 0.005, 0.060, 0.000, 0.200),
                                         (0.015, 0.003, 0.050, 0.000, 0.160),
                                         (0.010, 0.002, 0.040, 0.000, 0.130),
                                         (0.005, 0.001, 0.030, 0.000, 0.100)],
                'still_unreported_fraction': [(0.230, 0.080, 0.390, 0.015, 0.720),
                                              (0.215, 0.070, 0.330, 0.012, 0.650),
                                              (0.205, 0.060, 0.290, 0.010, 0.590),
                                              (0.200, 0.050, 0.250, 0.008, 0.530)],
            },
        },
    }
    fur_header = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
                  'metric', 'quantity', 'horizon', 'horizon_week_ending',
                  'median', 'lo50', 'hi50', 'lo90', 'hi90']
    fur_rows = []
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            spec = late[country][metric]
            items = [('unreported_this_week', 0, spec['unreported_this_week'])]
            items += [('late_report_fraction', k, spec['late_report_fraction'][k - 1]) for k in HORIZONS]
            items += [('still_unreported_fraction', k, spec['still_unreported_fraction'][k - 1]) for k in HORIZONS]
            for quantity, k, q in items:
                week_end = current_week_ending + dt.timedelta(days=7 * k)
                fur_rows.append({
                    'forecast_date': FORECAST_DATE.isoformat(),
                    'anchor_date': anchors[country]['date'].isoformat(),
                    'current_week_ending': current_week_ending.isoformat(),
                    'country': country, 'metric': metric, 'quantity': quantity,
                    'horizon': '0' if k == 0 else f'+{k}',
                    'horizon_week_ending': week_end.isoformat(),
                    'median': fmt(q[0], 3), 'lo50': fmt(q[1], 3),
                    'hi50': fmt(q[2], 3), 'lo90': fmt(q[3], 3),
                    'hi90': fmt(q[4], 3),
                })
    write_csv(output_paths['future_underreporting'], fur_header, fur_rows)

    validate(output_paths, anchors, hdates, current_week_ending, number_rows, tp_rows, spread_rows, ur_rows, fur_rows)
    print(json.dumps({
        'outputs': {k: str(v) for k, v in output_paths.items()},
        'anchors': {k: {'date': v['date'].isoformat(), 'cases': v['cases'], 'deaths': v['deaths']} for k, v in anchors.items()},
        'horizon_dates': {f'+{k}': v.isoformat() for k, v in hdates.items()},
        'current_week_ending': current_week_ending.isoformat(),
        'rows': {k: sum(1 for _ in read_csv(v)) for k, v in output_paths.items()},
    }, indent=2))


def validate(paths, anchors, hdates, current_week_ending, number_rows, tp_rows, spread_rows, ur_rows, fur_rows):
    assert len(number_rows) == 32 and len(tp_rows) == 80 and len(spread_rows) == 80
    assert len(ur_rows) == 12 and len(fur_rows) == 36
    for rows, label in ((number_rows, 'numbers'), (ur_rows, 'underreporting'), (fur_rows, 'late')):
        assert_order(rows, label)
    # Numbers: 16 rows per country, cumulative medians are anchor plus new sums.
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            new = [r for r in number_rows if r['country'] == country and r['metric'] == metric and r['type'] == 'new']
            cum = [r for r in number_rows if r['country'] == country and r['metric'] == metric and r['type'] == 'cumulative']
            running = anchors[country][metric]
            for n, c in zip(new, cum):
                running += int(n['median'])
                assert int(c['median']) == running
                assert int(c['median']) >= anchors[country][metric]
    # Turning points: four regimes sum to one and any-change complements trend.
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            for k in HORIZONS:
                rr = [r for r in tp_rows if r['country'] == country and r['metric'] == metric and r['horizon'] == f'+{k}']
                regime_sum = sum(float(r['probability']) for r in rr if r['event'] in {'continued_trend', 'plateau', 'peak_decline', 'reacceleration'})
                assert abs(regime_sum - 1) <= 0.011
                cont = next(float(r['probability']) for r in rr if r['event'] == 'continued_trend')
                anyp = next(float(r['probability']) for r in rr if r['event'] == 'any_substantial_change')
                assert abs(cont + anyp - 1) <= 0.011
            case_any = [float(r['probability']) for r in tp_rows if r['country'] == country and r['metric'] == 'cases' and r['event'] == 'any_substantial_change']
            death_any = [float(r['probability']) for r in tp_rows if r['country'] == country and r['metric'] == 'deaths' and r['event'] == 'any_substantial_change']
            assert all(d <= c + 0.001 for d, c in zip(death_any, case_any))
    # Spillover cumulative constraints and aggregate bounds.
    for event in ('imported_case', 'local_transmission'):
        for n in NEIGHBOURS:
            ps = [float(r['probability']) for r in spread_rows if r['event'] == event and r['neighbour_country'] == n]
            assert ps == sorted(ps) and all(0 < p < 1 for p in ps)
        anyps = [float(r['probability']) for r in spread_rows if r['event'] == event and r['neighbour_country'] == 'ANY_NEIGHBOUR']
        assert anyps == sorted(anyps)
        for k, ap in enumerate(anyps):
            vals = [float(r['probability']) for r in spread_rows if r['event'] == event and r['neighbour_country'] in NEIGHBOURS and r['horizon'] == f'+{k+1}']
            assert max(vals) - 0.002 <= ap <= sum(vals) + 0.002
    for n in NEIGHBOURS:
        ip = [float(r['probability']) for r in spread_rows if r['event'] == 'imported_case' and r['neighbour_country'] == n]
        lp = [float(r['probability']) for r in spread_rows if r['event'] == 'local_transmission' and r['neighbour_country'] == n]
        assert all(l <= i + 0.001 for l, i in zip(lp, ip))
    # Underreporting transforms and Uganda lower permanent undercount.
    for metric in ('cases', 'deaths'):
        for country in COUNTRIES:
            rr = {r['quantity']: r for r in ur_rows if r['country'] == country and r['metric'] == metric}
            rate = float(rr['reporting_rate']['median'])
            under = float(rr['underreporting_rate']['median'])
            factor = float(rr['underreporting_factor']['median'])
            assert abs(rate + under - 1) <= 0.002 and abs(rate * factor - 1) <= 0.02
        ug_rate = next(float(r['median']) for r in ur_rows if r['country'] == 'Uganda' and r['metric'] == metric and r['quantity'] == 'underreporting_rate')
        drc_rate = next(float(r['median']) for r in ur_rows if r['country'] == 'DRC' and r['metric'] == metric and r['quantity'] == 'underreporting_rate')
        assert ug_rate <= drc_rate
    # Late-reporting median identities and non-increasing residuals.
    for country in COUNTRIES:
        for metric in ('cases', 'deaths'):
            rr = [r for r in fur_rows if r['country'] == country and r['metric'] == metric]
            u = next(float(r['median']) for r in rr if r['quantity'] == 'unreported_this_week')
            late_ps = [float(r['median']) for r in rr if r['quantity'] == 'late_report_fraction']
            still = [float(r['median']) for r in rr if r['quantity'] == 'still_unreported_fraction']
            assert abs(u - sum(late_ps) - still[-1]) <= 0.002
            assert still == sorted(still, reverse=True)
            assert all(0 <= float(r['median']) <= 1 for r in rr)
    # Common frame checks.
    assert {r['forecast_date'] for r in number_rows + tp_rows + spread_rows + ur_rows + fur_rows} == {FORECAST_DATE.isoformat()}
    assert {r['current_week_ending'] for r in fur_rows} == {current_week_ending.isoformat()}
    assert {r['horizon_date'] for r in number_rows + tp_rows + spread_rows} == {d.isoformat() for d in hdates.values()}


if __name__ == '__main__':
    main()
