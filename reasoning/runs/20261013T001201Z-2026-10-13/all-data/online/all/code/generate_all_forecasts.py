#!/usr/bin/env python3
"""Generate the five mutually coherent DRC forecast CSVs for 2026-10-13.

This is a population-level surveillance forecast.  It uses only counts and
high-level public-health context; it deliberately contains no operational
biological or clinical protocol information.
"""
from __future__ import annotations

import csv
import datetime as dt
import math
import os
import random
from pathlib import Path

ROOT = Path('/work')
FORECAST_DATE = dt.date(2026, 10, 13)
CUTOFF = dt.datetime(2026, 10, 13, 0, 38, 29)
N_PATHS = 30000
SEED = 20261013
METRICS = ('cases', 'deaths')
Q_LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
            0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
Q_LABELS = ('lo90', 'lo80', 'lo70', 'lo60', 'lo50', 'lo40', 'lo30',
            'lo20', 'lo10', 'median', 'hi10', 'hi20', 'hi30', 'hi40',
            'hi50', 'hi60', 'hi70', 'hi80', 'hi90')
NEIGHBOURS = ('Angola', 'Burundi', 'Central African Republic',
              'Republic of the Congo', 'Rwanda', 'South Sudan', 'Tanzania',
              'Uganda', 'Zambia')

# All judgment calls are named here so the runtime contract and markdown can
# point to a single source of truth.
PARAMS = {
    'mode_weights_cases': (0.44, 0.24, 0.20, 0.12),
    'mode_weights_deaths': (0.40, 0.25, 0.21, 0.14),
    'mode_names': ('continued_trend', 'reacceleration', 'plateau', 'peak_decline'),
    'mode_log_slopes_cases': (-0.020, 0.035, -0.003, None),
    'mode_log_slopes_deaths': (-0.018, 0.033, -0.003, None),
    'peak_first_slope': 0.045,
    'peak_decline_slope': -0.055,
    'shared_log_shock_sd': 0.065,
    'metric_log_noise_sd': 0.055,
    'count_gamma_shape': 16.0,
    'plateau_log_band': 0.08,
    'case_reporting_beta': (7.0, 14.0),
    'death_reporting_beta': (6.0, 16.0),
    'case_late_beta': (5.0, 19.0),
    'death_late_beta': (6.0, 20.0),
    # Dirichlet-like concentration for +1,+2,+3,+4,after +4 delay shares.
    'late_delay_shape_cases': (3.4, 2.2, 1.4, 0.8, 0.45),
    'late_delay_shape_deaths': (2.9, 2.0, 1.5, 0.9, 0.55),
    'backlog_fraction_of_current_week': 1.0,
    'spillover_imported_p4': {
        'Angola': 0.012, 'Burundi': 0.070, 'Central African Republic': 0.030,
        'Republic of the Congo': 0.020, 'Rwanda': 0.080, 'South Sudan': 0.105,
        'Tanzania': 0.060, 'Uganda': 0.130, 'Zambia': 0.016,
    },
    'spillover_border_weight': {
        'Angola': 0.45, 'Burundi': 0.90, 'Central African Republic': 0.55,
        'Republic of the Congo': 0.30, 'Rwanda': 0.95, 'South Sudan': 1.00,
        'Tanzania': 0.80, 'Uganda': 1.10, 'Zambia': 0.35,
    },
    'spillover_local_given_import_p4': {
        'Angola': 0.22, 'Burundi': 0.28, 'Central African Republic': 0.25,
        'Republic of the Congo': 0.20, 'Rwanda': 0.27, 'South Sudan': 0.32,
        'Tanzania': 0.28, 'Uganda': 0.35, 'Zambia': 0.22,
    },
}


def parse_date(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def load_drc():
    path = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
    rows = []
    with path.open(newline='') as f:
        for r in csv.DictReader(f):
            date = parse_date(r['date'])
            if date <= CUTOFF.date():
                rows.append((date,
                             int(r['national_cumulative_confirmed_cases']) if r['national_cumulative_confirmed_cases'] else None,
                             int(r['national_cumulative_confirmed_deaths']) if r['national_cumulative_confirmed_deaths'] else None))
    anchor_date = max(d for d, c, x in rows if c is not None or x is not None)
    lookup = {d: (c, x) for d, c, x in rows}
    anchor = lookup[anchor_date]
    return rows, lookup, anchor_date, anchor


def sunday_on_or_before(date: dt.date) -> dt.date:
    return date - dt.timedelta(days=(date.weekday() + 1) % 7)


def quantile(values, q):
    v = sorted(values)
    if not v:
        return 0
    pos = (len(v) - 1) * q
    lo = int(math.floor(pos)); hi = int(math.ceil(pos))
    if lo == hi:
        return v[lo]
    return v[lo] + (v[hi] - v[lo]) * (pos - lo)


def fmt(x, places):
    return f'{x:.{places}f}'


def poisson(rng, mean):
    mean = max(0.0, mean)
    if mean == 0:
        return 0
    if mean > 35:
        return max(0, int(round(rng.gauss(mean, math.sqrt(mean)))))
    # Knuth is exact enough for the small means used in this generator.
    threshold = math.exp(-mean)
    p = 1.0; k = 0
    while p > threshold:
        k += 1
        p *= rng.random()
    return k - 1


def negbin(rng, mean):
    shape = PARAMS['count_gamma_shape']
    lam = rng.gammavariate(shape, max(mean, 1e-9) / shape)
    return poisson(rng, lam)


def dirichlet(rng, shapes):
    g = [rng.gammavariate(a, 1.0) for a in shapes]
    s = sum(g)
    return [x / s for x in g]


def weekly_rate(lookup, end, metric):
    key = 0 if metric == 'cases' else 1
    prior_end = end - dt.timedelta(days=7)
    complete = lookup[end][key] - lookup[prior_end][key]
    current_week_end = sunday_on_or_before(FORECAST_DATE)
    prior_complete_end = current_week_end - dt.timedelta(days=7)
    complete_current = lookup[prior_complete_end][key]
    anchor_val = lookup[max(d for d in lookup if d <= CUTOFF.date() and lookup[d][key] is not None)][key]
    observed = anchor_val - complete_current
    observed_days = (max(d for d in lookup if d <= CUTOFF.date() and lookup[d][key] is not None) - prior_complete_end).days
    scaled = observed * 7.0 / observed_days
    return complete, scaled, 0.45 * complete + 0.55 * scaled


def sample_paths(lookup, anchor_date, anchor):
    current_week_ending = sunday_on_or_before(FORECAST_DATE)
    horizons = [FORECAST_DATE + dt.timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 + 7*k)
                for k in range(1, 5)]
    # The first Sunday strictly after Tuesday 2026-10-13 is 2026-10-18.
    horizons = [dt.date(2026, 10, 18) + dt.timedelta(days=7*k) for k in range(4)]
    durations = [(d - anchor_date).days if k == 0 else 7 for k, d in enumerate(horizons)]
    baselines = {m: weekly_rate(lookup, current_week_ending - dt.timedelta(days=7), m)[2]
                 for m in METRICS}
    recent = {m: weekly_rate(lookup, current_week_ending - dt.timedelta(days=7), m) for m in METRICS}

    rng = random.Random(SEED)
    new_paths = {m: [] for m in METRICS}
    cumulative_paths = {m: [] for m in METRICS}
    modes = {m: [] for m in METRICS}
    late = {m: {'unreported_this_week': [], 'late_report_fraction': [[] for _ in range(4)],
                'still_unreported_fraction': [[] for _ in range(4)]} for m in METRICS}
    reporting = {m: [] for m in METRICS}
    imported_times = {n: [] for n in NEIGHBOURS}
    local_times = {n: [] for n in NEIGHBOURS}

    for _ in range(N_PATHS):
        shared = [rng.gauss(0, PARAMS['shared_log_shock_sd']) * math.sqrt(k + 1) for k in range(4)]
        per_metric_rates = {}
        late_splits = {}
        for metric in METRICS:
            if metric == 'cases':
                rpt = rng.betavariate(*PARAMS['case_reporting_beta'])
                u = rng.betavariate(*PARAMS['case_late_beta'])
                shapes = PARAMS['late_delay_shape_cases']
                weights = PARAMS['mode_weights_cases']
                slopes = PARAMS['mode_log_slopes_cases']
            else:
                rpt = rng.betavariate(*PARAMS['death_reporting_beta'])
                u = rng.betavariate(*PARAMS['death_late_beta'])
                shapes = PARAMS['late_delay_shape_deaths']
                weights = PARAMS['mode_weights_deaths']
                slopes = PARAMS['mode_log_slopes_deaths']
            reporting[metric].append(rpt)
            split = dirichlet(rng, shapes)
            late_splits[metric] = (u, split)
            late[metric]['unreported_this_week'].append(u)
            remaining = u
            for k in range(4):
                late[metric]['late_report_fraction'][k].append(u * split[k])
                remaining -= u * split[k]
                late[metric]['still_unreported_fraction'][k].append(max(0.0, remaining))
            mode = rng.choices(range(4), weights=weights, k=1)[0]
            modes[metric].append(mode)
            rates = []
            for k in range(4):
                if mode == 3:
                    logtrend = PARAMS['peak_first_slope'] if k == 0 else PARAMS['peak_first_slope'] + PARAMS['peak_decline_slope'] * k
                else:
                    logtrend = slopes[mode] * (k + 1)
                logfactor = (logtrend + shared[k] +
                             rng.gauss(0, PARAMS['metric_log_noise_sd']) * math.sqrt(k + 1))
                rates.append(max(0.12, math.exp(logfactor)))
            per_metric_rates[metric] = rates

        for metric in METRICS:
            u, split = late_splits[metric]
            backlog_total = baselines[metric] * PARAMS['backlog_fraction_of_current_week'] * u
            vals = []
            for k, duration in enumerate(durations):
                mean = baselines[metric] * duration / 7.0 * per_metric_rates[metric][k]
                # The same delay draw feeds numbers and the late-report CSV.
                mean += backlog_total * split[k]
                vals.append(negbin(rng, mean))
            new_paths[metric].append(vals)
            running = anchor[0 if metric == 'cases' else 1]
            cum = []
            for x in vals:
                running += x
                cum.append(running)
            cumulative_paths[metric].append(cum)

        # Conditional, cumulative spillover event times.  The DRC path enters
        # each border's hazard through the same case trajectory used above.
        for neighbour in NEIGHBOURS:
            p4 = PARAMS['spillover_imported_p4'][neighbour]
            bw = PARAMS['spillover_border_weight'][neighbour]
            # The base p4 is calibrated at exposure=1; bw changes sensitivity
            # to the shared eastern/source trajectory around the border.
            exposure = []
            for k in range(4):
                rate7 = new_paths['cases'][-1][k] * 7.0 / durations[k]
                exposure.append(max(0.10, 0.65 + 0.35 * (rate7 / baselines['cases']) * bw))
            total_h = -math.log1p(-p4)
            threshold = -math.log(max(rng.random(), 1e-12))
            accum = 0.0; imp_time = None
            for k in range(4):
                accum += total_h * exposure[k] / 4.0
                if imp_time is None and threshold <= accum:
                    imp_time = k + 1
            imported_times[neighbour].append(imp_time)

            q4 = PARAMS['spillover_local_given_import_p4'][neighbour]
            # A second cumulative clock starts only after importation.  q4 is
            # the conditional chance of local transmission by +4.
            local_threshold = rng.random()
            local_time = None
            if imp_time is not None:
                for k in range(imp_time - 1, 4):
                    qk = q4 * ((k + 1) / 4.0) ** 0.75
                    if local_threshold <= qk:
                        local_time = k + 1
                        break
            local_times[neighbour].append(local_time)

    return {
        'horizons': horizons, 'durations': durations, 'baselines': baselines,
        'recent': recent, 'new': new_paths, 'cumulative': cumulative_paths,
        'modes': modes, 'late': late, 'reporting': reporting,
        'imported_times': imported_times, 'local_times': local_times,
        'current_week_ending': current_week_ending,
    }


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


def output_stem():
    base = f'{FORECAST_DATE.isoformat()}_full'
    root = ROOT / 'forecasts/all/numbers'
    if not (root / f'{base}.csv').exists():
        return base
    n = 2
    while (root / f'{base}_v{n}.csv').exists():
        n += 1
    return f'{base}_v{n}'


def make_outputs(frame):
    rows, lookup, anchor_date, anchor = frame
    p = sample_paths(lookup, anchor_date, anchor)
    stem = output_stem()
    common = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country',
              'metric', 'type', 'horizon', 'horizon_date']
    tail = list(Q_LABELS)

    # Numbers: quantiles of pathwise new and cumulative values.
    number_rows = []
    for metric in METRICS:
        for typ in ('new', 'cumulative'):
            source = p[typ][metric]
            for k, horizon_date in enumerate(p['horizons']):
                qs = [quantile([path[k] for path in source], q) for q in Q_LEVELS]
                if typ == 'new':
                    qs = [max(0, int(round(x))) for x in qs]
                else:
                    qs = [max(anchor[0 if metric == 'cases' else 1], int(round(x))) for x in qs]
                number_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(),
                                    (horizon_date - anchor_date).days, 'DRC', metric,
                                    typ, f'+{k+1}', horizon_date.isoformat(), *qs])
    write_csv(ROOT / f'forecasts/all/numbers/{stem}.csv', common + tail, number_rows)

    # Turning points: classify each path, never the cumulative series.
    tp_rows = []
    for metric in METRICS:
        baseline = p['baselines'][metric]
        for k, horizon_date in enumerate(p['horizons']):
            labels = []
            for vals in p['new'][metric]:
                norm = [vals[j] * 7.0 / p['durations'][j] for j in range(4)]
                logs = [math.log(max(x, 0.1) / baseline) for x in norm]
                final = logs[k]
                past_max = max(logs[:k+1])
                if abs(final) <= PARAMS['plateau_log_band']:
                    lab = 'plateau'
                elif final > PARAMS['plateau_log_band']:
                    lab = 'reacceleration'
                elif past_max > PARAMS['plateau_log_band']:
                    lab = 'peak_decline'
                else:
                    lab = 'continued_trend'
                labels.append(lab)
            counts = {x: labels.count(x) / N_PATHS for x in PARAMS['mode_names']}
            any_change = counts['reacceleration'] + counts['plateau'] + counts['peak_decline']
            values = {
                'continued_trend': counts['continued_trend'],
                'any_substantial_change': any_change,
                'plateau': counts['plateau'], 'peak_decline': counts['peak_decline'],
                'reacceleration': counts['reacceleration'],
            }
            for event in ('continued_trend', 'any_substantial_change', 'plateau', 'peak_decline', 'reacceleration'):
                tp_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(),
                                (horizon_date - anchor_date).days, 'DRC', metric,
                                event, f'+{k+1}', horizon_date.isoformat(),
                                fmt(values[event], 2)])
    write_csv(ROOT / f'forecasts/all/turning_points/{stem}.csv',
              ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric',
               'event', 'horizon', 'horizon_date', 'probability'], tp_rows)

    # Spillover cumulative probabilities are path proportions.  ANY is built
    # pathwise as a union, retaining dependence through the shared DRC path.
    spread_rows = []
    events = ('imported_case', 'local_transmission')
    for neighbour in NEIGHBOURS + ('ANY_NEIGHBOUR',):
        for event in events:
            for k, horizon_date in enumerate(p['horizons']):
                probs = []
                for i in range(N_PATHS):
                    if neighbour == 'ANY_NEIGHBOUR':
                        hit = any((p['imported_times'][n][i] is not None and p['imported_times'][n][i] <= k+1)
                                  if event == 'imported_case' else
                                  (p['local_times'][n][i] is not None and p['local_times'][n][i] <= k+1)
                                  for n in NEIGHBOURS)
                    else:
                        t = p['imported_times' if event == 'imported_case' else 'local_times'][neighbour][i]
                        hit = t is not None and t <= k + 1
                    probs.append(1.0 if hit else 0.0)
                prob = sum(probs) / N_PATHS
                spread_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(),
                                    'DRC', neighbour, event, f'+{k+1}', horizon_date.isoformat(),
                                    fmt(prob, 3)])
    write_csv(ROOT / f'forecasts/all/spread/{stem}.csv',
              ['forecast_date', 'anchor_date', 'source_countries', 'neighbour_country',
               'event', 'horizon', 'horizon_date', 'probability'], spread_rows)

    # Underreporting is a monotone transform of the same sampled reporting-rate
    # distribution.  Quantile order is intentionally transformed directly.
    ur_rows = []
    for metric in METRICS:
        r = p['reporting'][metric]
        dist = {'reporting_rate': r, 'underreporting_rate': [1-x for x in r],
                'underreporting_factor': [1/x for x in r]}
        for quantity in ('reporting_rate', 'underreporting_rate', 'underreporting_factor'):
            vals = [quantile(dist[quantity], q) for q in Q_LEVELS]
            places = 3 if quantity != 'underreporting_factor' else 2
            ur_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), 'DRC',
                            metric, quantity, *[fmt(x, places) for x in vals]])
    write_csv(ROOT / f'forecasts/all/underreporting/{stem}.csv',
              ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + tail, ur_rows)

    # Late reporting.  The horizon-0 row and all future fractions are derived
    # from the same pathwise partition, so the scenario identities are exact.
    fr_rows = []
    for metric in METRICS:
        for quantity, hs in [('unreported_this_week', [None]),
                             ('late_report_fraction', list(range(4))),
                             ('still_unreported_fraction', list(range(4)))]:
            for h in hs:
                if quantity == 'unreported_this_week':
                    vals = p['late'][metric][quantity]
                    horizon = '0'; end = p['current_week_ending']
                else:
                    vals = p['late'][metric][quantity][h]
                    horizon = f'+{h+1}'; end = p['horizons'][h]
                qs = [quantile(vals, q) for q in Q_LEVELS]
                fr_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(),
                                p['current_week_ending'].isoformat(), 'DRC', metric,
                                quantity, horizon, end.isoformat(), *[fmt(x, 3) for x in qs]])
    write_csv(ROOT / f'forecasts/all/future_underreporting/{stem}.csv',
              ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric',
               'quantity', 'horizon', 'horizon_week_ending'] + tail, fr_rows)
    return p, stem


if __name__ == '__main__':
    frame = load_drc()
    p, stem = make_outputs(frame)
    print('stem', stem)
    print('anchor_date', frame[2].isoformat(), 'anchor', frame[3])
    print('current_week_ending', p['current_week_ending'].isoformat())
    print('horizons', ','.join(x.isoformat() for x in p['horizons']))
    print('baselines', p['baselines'])
