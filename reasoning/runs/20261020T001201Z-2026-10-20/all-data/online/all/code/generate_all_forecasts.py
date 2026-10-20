#!/usr/bin/env python3
"""Generate the complete population-level DRC BDBV forecast set.

The script deliberately uses only the repository numerical series for current
case/death counts.  All forecast quantities are generated from one seeded set
of joint paths; the other CSVs are projections or classifications of those
paths.  It uses only Python's standard library.
"""
from __future__ import annotations

import csv
import datetime as dt
import math
import random
from pathlib import Path

ROOT = Path('/work')
FORECAST_DATE = '2026-10-20'
CUTOFF = '2026-10-20T00:35:36Z'
SEED = 20261020
N_PATHS = 30000
BASE_STEM = FORECAST_DATE + '_full'

# Named judgment calls / model parameters.  These are kept here as the
# runtime contract for every value in the five CSVs.
PARAMS = {
    'recent_week_weights': [0.35, 0.25, 0.20, 0.20],
    'mode_weights_cases': [0.34, 0.25, 0.24, 0.17],
    'mode_weights_deaths': [0.34, 0.24, 0.24, 0.18],
    # mode order: continued trend, reacceleration, plateau, peak decline
    'mode_slopes_cases': [0.020, 0.145, 0.000, -0.145],
    'mode_slopes_deaths': [-0.015, 0.135, 0.000, -0.150],
    'rate_noise_cases': 0.115,
    'rate_noise_deaths': 0.125,
    'shared_shock_sd': 0.075,
    'count_gamma_shape': 18.0,
    'reporting_rate_beta_cases': (7.0, 14.0),
    'reporting_rate_beta_deaths': (6.0, 16.0),
    'current_unreported_beta_cases': (8.0, 32.0),
    'current_unreported_beta_deaths': (9.0, 31.0),
    # Fractions of the currently unreported, eventually confirmed cohort
    # arriving in +1,+2,+3,+4,after +4.  Random gamma noise widens them.
    'delay_shape_cases': ([0.43, 0.25, 0.14, 0.07, 0.11], 45.0),
    'delay_shape_deaths': ([0.36, 0.24, 0.16, 0.09, 0.15], 40.0),
    'turning_plateau_band': 0.060,
    'turning_reaccel_threshold': 0.120,
    'turning_decline_threshold': -0.080,
    'spillover_imported_p4': {
        'Angola': 0.012, 'Burundi': 0.070,
        'Central African Republic': 0.030,
        'Republic of the Congo': 0.020, 'Rwanda': 0.080,
        'South Sudan': 0.105, 'Tanzania': 0.060,
        'Uganda': 0.130, 'Zambia': 0.016,
    },
    'spillover_week_shares': [0.30, 0.26, 0.23, 0.21],
    'spillover_local_given_import': [0.12, 0.20, 0.28, 0.34],
    'spillover_border_shock_sd': 0.12,
}

NEIGHBOURS = [
    'Angola', 'Burundi', 'Central African Republic',
    'Republic of the Congo', 'Rwanda', 'South Sudan',
    'Tanzania', 'Uganda', 'Zambia',
]
Q_LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
            0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
Q_LABELS = ['lo90', 'lo80', 'lo70', 'lo60', 'lo50', 'lo40', 'lo30',
            'lo20', 'lo10', 'median', 'hi10', 'hi20', 'hi30', 'hi40',
            'hi50', 'hi60', 'hi70', 'hi80', 'hi90']


def parse_date(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def read_series():
    rows = []
    with (ROOT / 'data/processed/DRC_numerical_data_daily.csv').open(newline='') as f:
        for r in csv.DictReader(f):
            rows.append({
                'date': parse_date(r['date']),
                'cases': int(r['national_cumulative_confirmed_cases']) if r['national_cumulative_confirmed_cases'] else None,
                'deaths': int(r['national_cumulative_confirmed_deaths']) if r['national_cumulative_confirmed_deaths'] else None,
            })
    cutoff = parse_date(FORECAST_DATE)
    eligible = [r for r in rows if r['date'] <= cutoff and (r['cases'] is not None or r['deaths'] is not None)]
    anchor_date = max(r['date'] for r in eligible)
    anchor_row = next(r for r in reversed(rows) if r['date'] == anchor_date)
    # Sunday observations are used to estimate report-date weekly intensity.
    sundays = [r for r in rows if r['date'].weekday() == 6 and r['date'] <= anchor_date
               and r['cases'] is not None and r['deaths'] is not None]
    weekly = []
    for i in range(len(sundays) - 1, 0, -1):
        newer, older = sundays[i], sundays[i - 1]
        weekly.append((newer['cases'] - older['cases'], newer['deaths'] - older['deaths'], newer['date']))
    recent = weekly[:4]
    weights = PARAMS['recent_week_weights']
    base_cases = sum(w * x[0] for w, x in zip(weights, recent))
    base_deaths = sum(w * x[1] for w, x in zip(weights, recent))
    return rows, anchor_date, anchor_row, recent, base_cases, base_deaths


def horizon_frame(anchor_date: dt.date):
    fdate = parse_date(FORECAST_DATE)
    hdates = []
    d = fdate + dt.timedelta(days=1)
    while d.weekday() != 6:
        d += dt.timedelta(days=1)
    for k in range(4):
        hdates.append(d + dt.timedelta(days=7 * k))
    current_week_ending = fdate - dt.timedelta(days=(fdate.weekday() + 1) % 7)
    return hdates, current_week_ending


def quantile(values, q):
    s = sorted(values)
    # Nearest-rank quantiles keep count outputs integral and reproducible.
    idx = max(0, min(len(s) - 1, math.ceil(q * len(s)) - 1))
    return s[idx]


def quantile_dict(values, integer=False):
    out = {}
    for lab, q in zip(Q_LABELS, Q_LEVELS):
        v = quantile(values, q)
        out[lab] = int(v) if integer else v
    return out


def fmt(v, decimals):
    if decimals == 0:
        return str(int(v))
    return f'{v:.{decimals}f}'


def draw_count(rng, mean):
    # Gamma-Poisson overdispersion with a normal Poisson draw.  The normal
    # approximation is accurate at these large weekly counts and is faster
    # than a third-party dependency; clipping enforces non-negative integers.
    shape = PARAMS['count_gamma_shape']
    lam = rng.gammavariate(shape, max(mean, 1e-9) / shape)
    return max(0, int(round(lam + math.sqrt(max(lam, 1.0)) * rng.gauss(0.0, 1.0))))


def draw_delay_shares(rng, metric):
    means, shape = PARAMS['delay_shape_cases' if metric == 'cases' else 'delay_shape_deaths']
    vals = [rng.gammavariate(max(0.1, shape * m), 1.0) for m in means]
    z = sum(vals)
    return [v / z for v in vals]


def classify(rate_path, base, current_trend, k):
    """Classify the endpoint of one new-count path at horizon k (zero-indexed)."""
    # Counts are rates over equal seven-day intervals here.
    endpoint = math.log((rate_path[k] + 0.5) / (base + 0.5))
    peak_seen = max(rate_path[:k + 1]) > base * (1.0 + PARAMS['turning_plateau_band'])
    if endpoint > PARAMS['turning_reaccel_threshold']:
        return 'reacceleration'
    if endpoint < PARAMS['turning_decline_threshold'] and (peak_seen or current_trend > 0.03):
        return 'peak_decline'
    if abs(endpoint) <= PARAMS['turning_plateau_band']:
        return 'plateau'
    return 'continued_trend'


def round_regime_probs(raw):
    """Round regime probabilities while preserving both requested identities."""
    regimes = ['continued_trend', 'reacceleration', 'plateau', 'peak_decline']
    vals = {r: round(raw[r], 2) for r in regimes if r != 'continued_trend'}
    vals['continued_trend'] = round(1.0 - sum(vals.values()), 2)
    if vals['continued_trend'] < 0:
        # This is only a display safeguard for a pathological rounding case.
        vals['continued_trend'] = 0.0
    vals['any_substantial_change'] = round(sum(vals[r] for r in regimes if r != 'continued_trend'), 2)
    vals['continued_trend'] = round(1.0 - vals['any_substantial_change'], 2)
    return vals


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def output_stem():
    """Use the base stem once, then preserve prior same-date runs."""
    base = BASE_STEM
    probe = ROOT / 'forecasts/all/numbers' / f'{base}.csv'
    if not probe.exists():
        return base
    n = 2
    while (ROOT / 'forecasts/all/numbers' / f'{base}_v{n}.csv').exists():
        n += 1
    return f'{base}_v{n}'


def main():
    rng = random.Random(SEED)
    stem = output_stem()
    _, anchor_date, anchor_row, recent, base_cases, base_deaths = read_series()
    hdates, current_week_ending = horizon_frame(anchor_date)
    days_from_anchor = [(d - anchor_date).days for d in hdates]
    anchor = {'cases': anchor_row['cases'], 'deaths': anchor_row['deaths']}
    current_trend = {
        'cases': math.log(recent[0][0] / recent[1][0]),
        'deaths': math.log(recent[0][1] / recent[1][1]),
    }
    bases = {'cases': base_cases, 'deaths': base_deaths}
    metrics = ['cases', 'deaths']

    new_paths = {m: [] for m in metrics}
    cum_paths = {m: [] for m in metrics}
    reporting_paths = {m: [] for m in metrics}
    late_paths = {m: [] for m in metrics}
    still_paths = {m: [] for m in metrics}

    # One path-level source shock correlates the two metrics and the spillover
    # calculation, while each metric keeps its own current-series regime.
    for _ in range(N_PATHS):
        shared_shock = rng.gauss(0.0, PARAMS['shared_shock_sd'])
        path_new = {}
        for m in metrics:
            if m == 'cases':
                mode = rng.choices(range(4), weights=PARAMS['mode_weights_cases'])[0]
                slope = PARAMS['mode_slopes_cases'][mode]
                noise_sd = PARAMS['rate_noise_cases']
                report_rate = rng.betavariate(*PARAMS['reporting_rate_beta_cases'])
                u_now = rng.betavariate(*PARAMS['current_unreported_beta_cases'])
            else:
                mode = rng.choices(range(4), weights=PARAMS['mode_weights_deaths'])[0]
                slope = PARAMS['mode_slopes_deaths'][mode]
                noise_sd = PARAMS['rate_noise_deaths']
                report_rate = rng.betavariate(*PARAMS['reporting_rate_beta_deaths'])
                u_now = rng.betavariate(*PARAMS['current_unreported_beta_deaths'])
            delay = draw_delay_shares(rng, m)
            # The recent reported weekly baseline is the proxy for the cohort
            # size whose recoverable reports can arrive in future weeks.
            cohort_scale = max(0.60, rng.gauss(1.0, 0.12))
            late_amounts = [bases[m] * cohort_scale * u_now * p for p in delay[:4]]
            vals = []
            for k in range(4):
                mean = bases[m] * math.exp(shared_shock + slope * ((k + 1) / 4.0)
                                            + rng.gauss(0.0, noise_sd))
                vals.append(draw_count(rng, mean + late_amounts[k]))
            path_new[m] = vals
            reporting_paths[m].append(report_rate)
            late_paths[m].append([u_now * p for p in delay[:4]])
            still_paths[m].append([u_now - u_now * sum(delay[:k + 1]) for k in range(4)])
        for m in metrics:
            new_paths[m].append(path_new[m])
            running = anchor[m]
            cum = []
            for x in path_new[m]:
                running += x
                cum.append(running)
            cum_paths[m].append(cum)

    common = ['forecast_date', 'anchor_date', 'days_from_anchor']
    frame = {
        'forecast_date': FORECAST_DATE,
        'anchor_date': anchor_date.isoformat(),
        'hdates': hdates,
        'days': days_from_anchor,
        'current_week_ending': current_week_ending.isoformat(),
    }
    interval_cols = ['lo90', 'lo80', 'lo70', 'lo60', 'lo50', 'lo40', 'lo30',
                     'lo20', 'lo10', 'median', 'hi10', 'hi20', 'hi30', 'hi40',
                     'hi50', 'hi60', 'hi70', 'hi80', 'hi90']

    # 3.1 Numbers
    numbers_header = ['forecast_date', 'anchor_date', 'days_from_anchor',
                      'country', 'metric', 'type', 'horizon', 'horizon_date'] + interval_cols
    numbers_rows = []
    for m in metrics:
        for typ, paths in [('new', new_paths[m]), ('cumulative', cum_paths[m])]:
            for k, hdate in enumerate(hdates):
                q = quantile_dict([p[k] for p in paths], integer=True)
                row = {
                    'forecast_date': FORECAST_DATE, 'anchor_date': anchor_date.isoformat(),
                    'days_from_anchor': days_from_anchor[k], 'country': 'DRC',
                    'metric': m, 'type': typ, 'horizon': f'+{k + 1}',
                    'horizon_date': hdate.isoformat(),
                }
                row.update({c: str(q[c]) for c in interval_cols})
                numbers_rows.append(row)
    write_csv(ROOT / 'forecasts/all/numbers' / f'{stem}.csv', numbers_header, numbers_rows)

    # 3.2 Turning points: classifications are calculated from exactly the
    # same new-count paths, never from cumulative paths or marginal quantiles.
    tp_header = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country',
                 'metric', 'event', 'horizon', 'horizon_date', 'probability']
    tp_rows = []
    for m in metrics:
        for k, hdate in enumerate(hdates):
            counts = {r: 0 for r in ['continued_trend', 'reacceleration', 'plateau', 'peak_decline']}
            for p in new_paths[m]:
                counts[classify(p, bases[m], current_trend[m], k)] += 1
            raw = {r: counts[r] / N_PATHS for r in counts}
            probs = round_regime_probs(raw)
            for event in ['continued_trend', 'any_substantial_change', 'plateau', 'peak_decline', 'reacceleration']:
                tp_rows.append({
                    'forecast_date': FORECAST_DATE, 'anchor_date': anchor_date.isoformat(),
                    'days_from_anchor': days_from_anchor[k], 'country': 'DRC',
                    'metric': m, 'event': event, 'horizon': f'+{k + 1}',
                    'horizon_date': hdate.isoformat(), 'probability': f'{probs[event]:.2f}',
                })
    write_csv(ROOT / 'forecasts/all/turning_points' / f'{stem}.csv', tp_header, tp_rows)

    # 3.3 Spillover. Conditional event probabilities are averaged over the
    # same DRC source paths; union rows use conditional independence across
    # neighbours given the common source trajectory and shock.
    spread_header = ['forecast_date', 'anchor_date', 'days_from_anchor',
                     'source_countries', 'neighbour_country', 'event', 'horizon',
                     'horizon_date', 'probability']
    imp = {n: [[] for _ in range(4)] for n in NEIGHBOURS}
    loc = {n: [[] for _ in range(4)] for n in NEIGHBOURS}
    any_imp = [[] for _ in range(4)]
    any_loc = [[] for _ in range(4)]
    expected_total = bases['cases'] * 4.0
    for path_index in range(N_PATHS):
        source_total = sum(new_paths['cases'][path_index])
        source_mult = max(0.35, min(2.0, 0.65 + 0.35 * source_total / expected_total))
        border_shock = math.exp(rng.gauss(0.0, PARAMS['spillover_border_shock_sd']))
        path_imp = {n: [] for n in NEIGHBOURS}
        path_loc = {n: [] for n in NEIGHBOURS}
        for n in NEIGHBOURS:
            h4 = -math.log(1.0 - PARAMS['spillover_imported_p4'][n]) * source_mult * border_shock
            cum_share = 0.0
            for k, share in enumerate(PARAMS['spillover_week_shares']):
                cum_share += share
                p_imp = 1.0 - math.exp(-h4 * cum_share)
                p_loc = p_imp * PARAMS['spillover_local_given_import'][k]
                path_imp[n].append(p_imp)
                path_loc[n].append(p_loc)
                imp[n][k].append(p_imp)
                loc[n][k].append(p_loc)
        for k in range(4):
            any_imp[k].append(1.0 - math.prod(1.0 - path_imp[n][k] for n in NEIGHBOURS))
            any_loc[k].append(1.0 - math.prod(1.0 - path_loc[n][k] for n in NEIGHBOURS))
    spread_rows = []
    for n in NEIGHBOURS + ['ANY_NEIGHBOUR']:
        for event, store in [('imported_case', any_imp if n == 'ANY_NEIGHBOUR' else imp[n]),
                             ('local_transmission', any_loc if n == 'ANY_NEIGHBOUR' else loc[n])]:
            for k, hdate in enumerate(hdates):
                q = quantile_dict(store[k], integer=False)
                spread_rows.append({
                    'forecast_date': FORECAST_DATE, 'anchor_date': anchor_date.isoformat(),
                    'days_from_anchor': days_from_anchor[k], 'source_countries': 'DRC',
                    'neighbour_country': n, 'event': event, 'horizon': f'+{k + 1}',
                    'horizon_date': hdate.isoformat(), 'probability': f'{q["median"]:.3f}',
                })
    # Spread requests a single probability, but interval columns are not part
    # of its required schema. The median is the reported cumulative probability.
    write_csv(ROOT / 'forecasts/all/spread' / f'{stem}.csv', spread_header, spread_rows)

    # 3.4 Present-state underreporting: all three quantities are transforms
    # of the same reporting-rate paths.
    under_header = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + interval_cols
    under_rows = []
    for m in metrics:
        rr = reporting_paths[m]
        transforms = {
            'reporting_rate': rr,
            'underreporting_rate': [1.0 - x for x in rr],
            'underreporting_factor': [1.0 / x for x in rr],
        }
        for quantity, vals in transforms.items():
            q = quantile_dict(vals, integer=False)
            decimals = 2 if quantity == 'underreporting_factor' else 3
            under_rows.append({
                'forecast_date': FORECAST_DATE, 'anchor_date': anchor_date.isoformat(),
                'country': 'DRC', 'metric': m, 'quantity': quantity,
                **{c: fmt(q[c], decimals) for c in interval_cols},
            })
    write_csv(ROOT / 'forecasts/all/underreporting' / f'{stem}.csv', under_header, under_rows)

    # 3.5 Recent-week recoverable late reports. Quantiles are taken after the
    # path-level partition, so scenario identities hold exactly before output.
    future_header = ['forecast_date', 'anchor_date', 'current_week_ending',
                     'country', 'metric', 'quantity', 'horizon',
                     'horizon_week_ending'] + interval_cols
    future_rows = []
    for m in metrics:
        u = [sum(x) for x in late_paths[m]]
        # late_paths stores fractions of the cohort, so u is the current-week
        # unreported fraction. still_paths is already cumulative after each k.
        for quantity, horizon, vals, week_date in [
            ('unreported_this_week', '0', u, current_week_ending),
            *[("late_report_fraction", f'+{k + 1}', [p[k] for p in late_paths[m]],
               current_week_ending + dt.timedelta(days=7 * (k + 1))) for k in range(4)],
            *[("still_unreported_fraction", f'+{k + 1}', [p[k] for p in still_paths[m]],
               current_week_ending + dt.timedelta(days=7 * (k + 1))) for k in range(4)],
        ]:
            q = quantile_dict(vals, integer=False)
            future_rows.append({
                'forecast_date': FORECAST_DATE, 'anchor_date': anchor_date.isoformat(),
                'current_week_ending': current_week_ending.isoformat(), 'country': 'DRC',
                'metric': m, 'quantity': quantity, 'horizon': horizon,
                'horizon_week_ending': week_date.isoformat(),
                **{c: fmt(q[c], 3) for c in interval_cols},
            })
    write_csv(ROOT / 'forecasts/all/future_underreporting' / f'{stem}.csv', future_header, future_rows)

    print('Generated', stem)
    print('anchor', anchor_date.isoformat(), anchor)
    print('recent weekly increments', recent)
    print('baselines', round(base_cases, 3), round(base_deaths, 3))
    print('horizons', [d.isoformat() for d in hdates], 'days', days_from_anchor)


if __name__ == '__main__':
    main()
