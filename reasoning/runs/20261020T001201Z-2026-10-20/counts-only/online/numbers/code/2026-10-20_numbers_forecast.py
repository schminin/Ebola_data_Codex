"""Reported DRC confirmed-count forecast; standard library only, no web requests.

Run from /work: python reasoning/code/2026-10-20_numbers_forecast.py
Recompute and verify: python reasoning/code/2026-10-20_numbers_forecast.py --check PATH
All substantive choices are in J; estimates come exclusively from the frozen CSV.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import statistics
import sys
from datetime import date, datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
METADATA = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
METRICS = ('cases', 'deaths')
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QCOLS
J = {
    'weekly_window_days': (7, 'Full weeks reduce day-of-week and reporting noise.'),
    'trend_lookback_weeks': (3, 'Recent signal; oldest/latest log contrast spans two weekly steps.'),
    'trend_shrinkage': (0.75, 'Retain prior method; shrink noisy short-term growth toward zero.'),
    'trend_half_life_weeks': (2.0, 'Statistical damping limits extrapolation; not a biological duration.'),
    'last_week_center_offset_days': (3.0, 'Center of seven discrete days ending at anchor is three days earlier.'),
    'daily_variation_lookback_days': (28, 'Several reporting cycles; omit pairs without both exact dates.'),
    'weekly_report_log_sd_floor': (0.10, 'Avoid false certainty from smooth/missing reports.'),
    'level_log_sd': (0.10, 'Persistent uncertainty about starting reported rate, scaled by backtesting.'),
    'weekly_growth_log_sd': (0.10, 'Persistent uncertain growth, scaled by backtesting.'),
    'process_log_sd_per_sqrt_week': (0.08, 'Accumulating shared process deviations, scaled by backtesting.'),
    'case_death_gaussian_correlation': (0.60, 'Judgmental shared reporting dependence, not a fitted biological link.'),
    'explicit_intervention_log_adjustment_per_week': (0.0, 'No separately identified effect size/timing; effects may already enter recent data.'),
    'prior_error_log_adjustment': (0.0, 'One resolved prior horizon cannot identify systematic bias.'),
    'under_ascertainment_multiplier': (1.0, 'Target is reported counts only.'),
    'backlog_or_right_edge_adjustment': (0.0, 'No identifiable redistribution or correction from aggregate series.'),
    'calibration_first_origin': ('2026-08-23', 'Sunday origins; all 28-day variability windows exclude the July 22 reporting jump.'),
    'calibration_origin_stride_days': (7, 'Match current Sunday anchor and Sunday horizons.'),
    'holdout_endpoint_weeks': (1, 'Reserve latest observed Sunday endpoint from scale selection.'),
    'calibration_scale_grid': ([1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0], 'Broadening-only grid inherited from prior method.'),
    'coverage_floors': ({'50': 0.5, '80': 0.8, '90': 0.9}, 'Pooled historical coverage screening; not a future guarantee.'),
    'scale_selection': ('minimum_normalized_WIS_among_passing', 'Penalize excess width after coverage screening.'),
    'calibration_paths': (8000, 'Common random numbers across scale candidates.'),
    'final_paths': (120000, 'Monte Carlo marginal quantiles of coherent integer paths.'),
    'seed': (20261020, 'Deterministic run-specific seed.'),
    'calibration_seed_offset': (1000, 'Separate stream family from final and holdout.'),
    'calibration_metric_seed_stride': (100, 'Independent calibration marginal streams.'),
    'holdout_seed_offset': (20000, 'Diagnostic stream; no retuning from holdout.'),
    'final_seed_offset': (10000, 'Joint simulation stream.'),
    'rounding': ('floor(x+0.5)', 'Nonnegative integer counts.'),
    'quantile_method': ('inverse_empirical_CDF', 'Order statistic ceil(p*N)-1; exact anchor translation.'),
    'missing_count_policy': ('exact_endpoints_only', 'Missing reports are unobserved, never zero-filled.'),
    'death_case_guard': ('cumulative_deaths_le_cumulative_cases', 'Logical path bound, not a fixed death/case ratio.'),
}
P = {k: v[0] for k, v in J.items()}
DAY = timedelta(days=1)
WEEK = P['weekly_window_days']
context = json.loads((ROOT / 'run-context.json').read_text())
bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
FORECAST_DATE = date.fromisoformat(context['forecast_date'])
CUTOFF = datetime.fromisoformat(context['issue_time_utc'].replace('Z', '+00:00'))
assert bundle['available_at'] == context['issue_time_utc']
assert FORECAST_DATE == CUTOFF.date()
DATA = {m: {} for m in METRICS}
for row in csv.DictReader(SOURCE.open()):
    d = date.fromisoformat(row['date'])
    if row['nom'] == 'DRC' and d <= CUTOFF.date():
        for m in METRICS:
            value = row[f'national_cumulative_confirmed_{m}'].strip()
            if value:
                DATA[m][d] = int(value)
ANCHOR_DATE = max(set().union(*(set(v) for v in DATA.values())))
ANCHOR_VALUE_DATES = {m: max(d for d in DATA[m] if d <= ANCHOR_DATE) for m in METRICS}
ANCHORS = {m: DATA[m][ANCHOR_VALUE_DATES[m]] for m in METRICS}
first_sunday = FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 or 7)
HORIZONS = [first_sunday + timedelta(days=WEEK * h) for h in range(4)]
ENDS = [(d - ANCHOR_DATE).days for d in HORIZONS]


def fit(metric, origin, ends):
    series = DATA[metric]
    dates = [origin - timedelta(days=WEEK * i) for i in reversed(range(P['trend_lookback_weeks'] + 1))]
    totals = [series[d] for d in dates]  # No interpolation or forward fill.
    weeks = [b - a for a, b in zip(totals, totals[1:])]
    assert min(weeks) > 0
    rate = weeks[-1] / WEEK
    growth = P['trend_shrinkage'] * math.log(weeks[-1] / weeks[0]) / (len(weeks) - 1)
    daily = [series[d] - series[d - DAY]
             for d in sorted(series)
             if origin - timedelta(days=P['daily_variation_lookback_days']) < d <= origin and d - DAY in series]
    assert len(daily) >= 2 and min(daily) >= 0
    cv = statistics.stdev(daily) / statistics.mean(daily)
    report_sd = max(P['weekly_report_log_sd_floor'], math.sqrt(math.log1p(cv * cv / WEEK)))
    starts = [1] + [x + 1 for x in ends[:-1]]
    lengths = [b - a + 1 for a, b in zip(starts, ends)]
    mids = [(a + b) / 2 for a, b in zip(starts, ends)]
    centers = [sum(rate * math.exp(growth * trend_time(t)
                   + P['explicit_intervention_log_adjustment_per_week'] * t / WEEK
                   + P['prior_error_log_adjustment'])
                   * P['under_ascertainment_multiplier'] for t in range(a, b + 1))
               + P['backlog_or_right_edge_adjustment'] for a, b in zip(starts, ends)]
    return {'origin': str(origin), 'dates': list(map(str, dates)), 'totals': totals, 'weeks': weeks,
            'rate': rate, 'growth': growth, 'daily_cv': cv, 'daily_pairs': len(daily),
            'report_sd': report_sd, 'starts': starts, 'ends': ends, 'lengths': lengths,
            'midpoints': mids, 'centers': centers}


def trend_time(t):
    damping = math.log(2) / P['trend_half_life_weeks']
    return P['last_week_center_offset_days'] / WEEK + (1 - math.exp(-damping * t / WEEK)) / damping


def shock_from_normals(f, z):
    # z[0:2]: persistent level/growth; z[2:6]: Brownian innovations;
    # z[6:10]: independent interval reporting errors.
    brownian, prev = 0.0, 0.0
    out = []
    for h, mid in enumerate(f['midpoints']):
        brownian += math.sqrt((mid - prev) / WEEK) * z[2 + h]
        prev = mid
        out.append(P['level_log_sd'] * z[0]
                   + P['weekly_growth_log_sd'] * trend_time(mid) * z[1]
                   + P['process_log_sd_per_sqrt_week'] * brownian
                   + f['report_sd'] * math.sqrt(WEEK / f['lengths'][h]) * z[6 + h])
    return out


def marginal_draws(f, shocks, scale, anchor):
    new, cumulative = [[] for _ in range(4)], [[] for _ in range(4)]
    for s in shocks:
        total = anchor
        for h in range(4):
            value = math.floor(f['centers'][h] * math.exp(scale * s[h]) + 0.5)
            new[h].append(value)
            total += value
            cumulative[h].append(total)
    return {'new': new, 'cumulative': cumulative}


def quantiles(draws):
    ordered = sorted(draws)
    n = len(ordered)
    return [ordered[(k * n + 19) // 20 - 1] for k in range(1, 20)]


def score(q, y):
    wis = 0.5 * abs(y - q[9])
    coverage = {}
    for j, central in enumerate(range(10, 100, 10), 1):
        lo, hi = q[9 - j], q[9 + j]
        alpha = 1 - central / 100
        interval_score = hi - lo + 2 / alpha * (max(lo - y, 0) + max(y - hi, 0))
        wis += alpha / 2 * interval_score
        coverage[str(central)] = int(lo <= y <= hi)
    return wis / 9.5, coverage


def calibrate(metric, metric_index):
    target_cutoff = ANCHOR_DATE - timedelta(days=WEEK * P['holdout_endpoint_weeks'])
    origin = date.fromisoformat(P['calibration_first_origin'])
    origins = []
    while origin + timedelta(days=WEEK) <= target_cutoff:
        origins.append(origin)
        origin += timedelta(days=P['calibration_origin_stride_days'])
    candidates = {scale: [] for scale in P['calibration_scale_grid']}
    fits = []
    for oi, origin in enumerate(origins):
        f = fit(metric, origin, [WEEK * h for h in range(1, 5)])
        fits.append(f)
        rng = random.Random(P['seed'] + P['calibration_seed_offset'] + P['calibration_metric_seed_stride'] * metric_index + oi)
        shocks = [shock_from_normals(f, [rng.gauss(0, 1) for _ in range(10)]) for _ in range(P['calibration_paths'])]
        for scale in candidates:
            draws = marginal_draws(f, shocks, scale, DATA[metric][origin])
            for h in range(4):
                target = origin + timedelta(days=WEEK * (h + 1))
                previous = origin + timedelta(days=WEEK * h)
                if target > target_cutoff or target not in DATA[metric] or previous not in DATA[metric]:
                    continue
                for kind in ('new', 'cumulative'):
                    y = DATA[metric][target] - (DATA[metric][previous] if kind == 'new' else 0)
                    q = quantiles(draws[kind][h])
                    wis, cov = score(q, y)
                    candidates[scale].append({'origin': str(origin), 'target': str(target), 'horizon': h + 1,
                                              'type': kind, 'observed': y, 'quantiles': q, 'WIS': wis,
                                              'normalized_WIS': wis / f['weeks'][-1], 'coverage': cov})
    summaries = []
    for scale, rows in candidates.items():
        cov = {str(k): statistics.mean(r['coverage'][str(k)] for r in rows) for k in range(10, 100, 10)}
        summaries.append({'scale': scale, 'n': len(rows), 'coverage': cov,
                          'normalized_WIS': statistics.mean(r['normalized_WIS'] for r in rows),
                          'passes': all(cov[k] >= floor for k, floor in P['coverage_floors'].items())})
    passing = [s for s in summaries if s['passes']]
    assert passing, 'No scale passes coverage floors; review needed.'
    best = min(passing, key=lambda s: s['normalized_WIS'])
    return {'selected_scale': best['scale'], 'target_cutoff': str(target_cutoff), 'fits': fits,
            'candidates': summaries, 'selected_scores': candidates[best['scale']]}


def joint_draws(fits, scales, anchors, n, seed):
    rng = random.Random(seed)
    rho = P['case_death_gaussian_correlation']
    draws = {m: {k: [[] for _ in range(4)] for k in ('new', 'cumulative')} for m in METRICS}
    guard = 0
    for _ in range(n):
        zc = [rng.gauss(0, 1) for _ in range(10)]
        zd = [rho * z + math.sqrt(1 - rho * rho) * rng.gauss(0, 1) for z in zc]
        shocks = {'cases': shock_from_normals(fits['cases'], zc), 'deaths': shock_from_normals(fits['deaths'], zd)}
        total = dict(anchors)
        for h in range(4):
            for m in METRICS:
                inc = math.floor(fits[m]['centers'][h] * math.exp(scales[m] * shocks[m][h]) + 0.5)
                if m == 'deaths' and total[m] + inc > total['cases']:
                    inc = max(0, total['cases'] - total[m])
                    guard += 1
                assert inc >= 0
                total[m] += inc
                draws[m]['new'][h].append(inc)
                draws[m]['cumulative'][h].append(total[m])
                assert total[m] == anchors[m] + sum(draws[m]['new'][i][-1] for i in range(h + 1))
            assert total['deaths'] <= total['cases']
    return draws, guard


def prior_comparison():
    files = sorted((ROOT / 'prior_forecasts/numbers').glob('*_full*.csv'))
    if not files:
        return {'path': None, 'rows': []}
    latest = files[-1]
    rows = []
    for r in csv.DictReader(latest.open()):
        target = date.fromisoformat(r['horizon_date'])
        if target >= FORECAST_DATE:
            continue
        metric = r['metric']
        if metric not in METRICS or target not in DATA[metric]:
            continue
        start = date.fromisoformat(r['anchor_date']) if r['horizon'] == '+1' else target - timedelta(days=WEEK)
        if r['type'] == 'new' and start not in DATA[metric]:
            continue
        observed = DATA[metric][target] - (DATA[metric][start] if r['type'] == 'new' else 0)
        q = [int(r[k]) for k in QCOLS]
        wis, cov = score(q, observed)
        rows.append({'metric': metric, 'type': r['type'], 'horizon_date': str(target),
                     'start': str(start), 'observed': observed, 'median': q[9],
                     'error_observed_minus_median': observed - q[9], 'quantiles': q,
                     'WIS': wis, 'coverage': cov})
    return {'path': str(latest.relative_to(ROOT)), 'rows': rows}


def validate(rows):
    assert len(rows) == 16
    keyed = {(r['metric'], r['type'], r['horizon']): r for r in rows}
    assert len(keyed) == 16
    for r in rows:
        assert list(r) == HEADER
        assert r['country'] == 'DRC' and r['forecast_date'] == str(FORECAST_DATE)
        assert r['anchor_date'] == str(ANCHOR_DATE)
        h = int(r['horizon'][1:]) - 1
        assert r['horizon_date'] == str(HORIZONS[h]) and r['days_from_anchor'] == ENDS[h]
        q = [r[k] for k in QCOLS]
        assert all(type(v) is int and v >= 0 for v in q) and q == sorted(q)
        if r['type'] == 'cumulative':
            assert min(q) >= ANCHORS[r['metric']]
            if h == 0:
                assert all(r[k] == ANCHORS[r['metric']] + keyed[(r['metric'], 'new', '+1')][k] for k in QCOLS)
            else:
                assert all(r[k] >= keyed[(r['metric'], 'cumulative', f'+{h}')][k] for k in QCOLS)
    assert ENDS[0] == (HORIZONS[0] - ANCHOR_DATE).days
    assert all(b - a == WEEK for a, b in zip(ENDS, ENDS[1:]))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    calibration = {m: calibrate(m, i) for i, m in enumerate(METRICS)}
    scales = {m: calibration[m]['selected_scale'] for m in METRICS}
    fits = {m: fit(m, ANCHOR_DATE, ENDS) for m in METRICS}
    # For this frozen series both metric anchors coincide. A stale-metric fit needs explicit handling.
    assert all(d == ANCHOR_DATE for d in ANCHOR_VALUE_DATES.values())
    hold_origin = ANCHOR_DATE - timedelta(days=WEEK)
    hold_fits = {m: fit(m, hold_origin, [WEEK * h for h in range(1, 5)]) for m in METRICS}
    hold_draws, hold_guard = joint_draws(hold_fits, scales, {m: DATA[m][hold_origin] for m in METRICS},
                                       P['calibration_paths'], P['seed'] + P['holdout_seed_offset'])
    holdout = {}
    for m in METRICS:
        y = DATA[m][ANCHOR_DATE] - DATA[m][hold_origin]
        q = quantiles(hold_draws[m]['new'][0])
        wis, cov = score(q, y)
        holdout[m] = {'origin': str(hold_origin), 'target': str(ANCHOR_DATE), 'observed_new': y,
                      'quantiles': q, 'WIS': wis, 'coverage': cov}
    draws, guard = joint_draws(fits, scales, ANCHORS, P['final_paths'], P['seed'] + P['final_seed_offset'])
    rows = []
    for m in METRICS:
        for kind in ('new', 'cumulative'):
            for h in range(4):
                values = [str(FORECAST_DATE), str(ANCHOR_DATE), ENDS[h], 'DRC', m, kind, f'+{h + 1}', str(HORIZONS[h])]
                rows.append(dict(zip(HEADER, values + quantiles(draws[m][kind][h]))))
    validate(rows)
    prior = prior_comparison()
    audit = {'runtime': context, 'bundle': bundle, 'python': sys.version, 'parameters': J,
             'input_sha256': {str(p.relative_to(ROOT)): digest(p) for p in [SOURCE, METADATA, ROOT / 'run-context.json', ROOT / 'bundle-metadata.json']},
             'script_sha256': digest(Path(__file__)),
             'renderer_sha256': digest(Path(__file__).with_name('numbers_reasoning_20261020.py')),
             'anchor_date': str(ANCHOR_DATE), 'anchors': ANCHORS,
             'anchor_value_dates': {k: str(v) for k, v in ANCHOR_VALUE_DATES.items()},
             'fits': fits, 'calibration': calibration, 'holdout': holdout,
             'holdout_guard_activations': hold_guard, 'final_guard_activations': guard,
             'prior': prior, 'rows': rows, 'validation': 'PASS'}
    if prior['path']:
        audit['input_sha256'][prior['path']] = digest(ROOT / prior['path'])
    prior_notes = sorted(p for p in (ROOT / 'reasoning').glob('*_numbers-forecast-full*.md') if p.name[:10] < str(FORECAST_DATE))
    if prior_notes:
        audit['prior_reasoning'] = str(prior_notes[-1].relative_to(ROOT))
        audit['input_sha256'][audit['prior_reasoning']] = digest(prior_notes[-1])
    if args.check:
        with args.check.open() as f:
            reader = csv.DictReader(f)
            assert reader.fieldnames == HEADER
            existing = list(reader)
        assert existing == [{k: str(v) for k, v in r.items()} for r in rows], 'Recomputed CSV mismatch'
        print('PASS: all 16 rows exactly reproduced; schema, dates, quantiles and path coherence validated.')
        return
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        out = ROOT / f'forecasts/numbers/{FORECAST_DATE}_full{suffix}.csv'
        note = ROOT / f'reasoning/{FORECAST_DATE}_numbers-forecast-full{suffix}.md'
        audit_path = ROOT / f'reasoning/code/{FORECAST_DATE}_numbers_forecast_audit{suffix}.json'
        if not any(p.exists() for p in (out, note, audit_path)):
            break
        version += 1
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    # Renderer is local, deterministic and contains no forecast values.
    from numbers_reasoning_20261020 import render
    note.write_text(render(audit, out.relative_to(ROOT), audit_path.relative_to(ROOT)))
    print(json.dumps({'csv': str(out), 'reasoning': str(note), 'audit': str(audit_path),
                      'anchors': ANCHORS, 'scales': scales, 'guard': guard,
                      'rows': [{k: r[k] for k in ('metric', 'type', 'horizon_date', 'lo90', 'median', 'hi90')} for r in rows]}, indent=2))


if __name__ == '__main__':
    main()
