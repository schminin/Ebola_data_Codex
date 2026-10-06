"""Reproducible population-level reported confirmed-count forecast; no web counts.

Run from /work: PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026-10-06.py
Writes only forecasts/ and reasoning/. All statistical judgments are in P.
"""
import csv
import hashlib
import json
import math
import platform
from datetime import date, timedelta
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
METRICS = ['cases', 'deaths']
QUANTILES = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = np.arange(1, 20) / 20
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QUANTILES
P = {
    'fit_weeks': 4,
    'fit_weights_oldest_first': [1, 2, 3, 4],
    'latest_week_log_level_weight': 0.75,
    'trend_shrinkage': 0.35,
    'weekly_trend_retention': 0.8,
    'extra_intervention_log_effect_per_week': 0.0,
    'log_level_sd': 0.12,
    'weekly_log_slope_sd': 0.10,
    'log_process_sd_per_sqrt_week': 0.12,
    'cross_metric_latent_correlation': 0.65,
    'daily_gamma_shape': 12.0,
    'uncertainty_scale_candidates': [0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5],
    'minimum_training_90_coverage_each_type': 0.90,
    'minimum_recent_90_coverage_each_type': 0.90,
    'calibration_first_candidate_origin': '2026-07-03',
    'calibration_holdout_origins': ['2026-09-11', '2026-09-18'],
    'calibration_last_origin': '2026-09-18',
    'calibration_recency_half_life_weeks': 6.0,
    'calibration_paths': 10000,
    'final_paths': 250000,
    'calibration_seed': 1006000,
    'final_seed': 20261006,
    'quantile_method': 'inverted_cdf',
    'weekly_interval_days': 7,
    'horizon_count': 4,
    'missing_endpoint_policy': 'skip fitting/evaluation; no interpolation or zero filling',
    'negative_revision_policy': 'reject negative fitted/evaluation increments',
    'cumulative_death_constraint': 'cap each daily death draw at cumulative cases minus previous cumulative deaths',
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_data(cutoff):
    rows = list(csv.DictReader(SOURCE.open()))
    out = {}
    for r in rows:
        d = date.fromisoformat(r['date'])
        if d <= cutoff:
            out[d] = np.array([float(r['national_cumulative_confirmed_' + m])
                               if r['national_cumulative_confirmed_' + m] else np.nan for m in METRICS])
    return out


def fit(data, origin):
    dates = [origin - timedelta(days=7*j) for j in range(P['fit_weeks'], -1, -1)]
    if any(d not in data or not np.isfinite(data[d]).all() for d in dates):
        return None
    levels = np.stack([data[d] for d in dates])
    weekly = np.diff(levels, axis=0)
    if (weekly <= 0).any():
        raise ValueError('Nonpositive weekly fit increment; this model requires positive increments.')
    x = np.arange(-P['fit_weeks']+1, 1)
    w = np.array(P['fit_weights_oldest_first'])
    y = np.log(weekly)
    xm = np.average(x, weights=w)
    ym = np.average(y, axis=0, weights=w)
    b = np.sum(w[:, None]*(x-xm)[:, None]*(y-ym), axis=0) / np.sum(w*(x-xm)**2)
    a = ym - b*xm
    mix = P['latest_week_log_level_weight']
    level = (1-mix)*a + mix*np.log(weekly[-1])
    slope = P['trend_shrinkage']*b + P['extra_intervention_log_effect_per_week']
    return {'week_end_dates': [d.isoformat() for d in dates[1:]], 'weekly': weekly,
            'wls_log_level': a, 'raw_slope': b, 'log_level': level, 'slope': slope}


def simulate(f, anchor, ends, scale, n, seed):
    rng = np.random.default_rng(seed)
    rho = P['cross_metric_latent_correlation']

    def shocks():
        z = rng.standard_normal((n, 2))
        z[:, 1] = rho*z[:, 0] + math.sqrt(1-rho*rho)*z[:, 1]
        return z

    zl, zg = shocks(), shocks()
    process = np.zeros((n, 2))
    current = np.broadcast_to(anchor, (n, 2)).astype(np.int64).copy()
    new = np.zeros((n, 2, len(ends)), dtype=np.int64)
    noiseless = np.zeros((2, len(ends)))
    caps = 0
    decay = -math.log(P['weekly_trend_retention'])
    gamma_shape = P['daily_gamma_shape']/scale**2
    for d in range(1, ends[-1]+1):
        h = int(np.searchsorted(ends, d))
        t = 0.5 + (d-0.5)/7
        ht = -math.expm1(-decay*t)/decay
        baseline = f['log_level'] - math.log(7) + f['slope']*ht
        noiseless[:, h] += np.exp(baseline)
        process += scale*P['log_process_sd_per_sqrt_week']/math.sqrt(7)*shocks()
        lograte = (baseline + scale*P['log_level_sd']*zl
                   + scale*P['weekly_log_slope_sd']*ht*zg + process)
        rate = np.exp(lograte)
        draw = rng.poisson(rng.gamma(gamma_shape, rate/gamma_shape))
        capacity = current[:, 0] + draw[:, 0] - current[:, 1]
        caps += int(np.count_nonzero(draw[:, 1] > capacity))
        draw[:, 1] = np.minimum(draw[:, 1], capacity)
        new[:, :, h] += draw
        current += draw
        assert np.all(current[:, 1] <= current[:, 0])
    cumulative = anchor[None, :, None] + np.cumsum(new, axis=2)
    assert np.array_equal(cumulative[:, :, -1], current)
    assert (new >= 0).all() and (np.diff(cumulative, axis=2) >= 0).all()
    return new, cumulative, noiseless, caps


def quantiles(paths):
    return np.quantile(paths, PROBS, axis=0, method=P['quantile_method']).astype(np.int64)


def wis(q, y):
    total = 0.5*abs(y-q[9])
    for k in range(9):
        alpha = 2*PROBS[k]
        lo, hi = q[k], q[18-k]
        score = hi-lo + 2/alpha*max(lo-y, 0) + 2/alpha*max(y-hi, 0)
        total += alpha/2*score
    return float(total/9.5)


def assess(records):
    result = {}
    for kind in ['new', 'cumulative']:
        rr = [r for r in records if r['type'] == kind]
        result[kind] = {'n': len(rr), 'coverage': {str(c): float(np.mean([
            r['q'][9-c//10] <= r['observed'] <= r['q'][9+c//10] for r in rr]))
            for c in range(10, 100, 10)}}
    cells = []
    for m in METRICS:
        for h in range(4):
            rr = [r for r in records if r['type']=='new' and r['metric']==m and r['horizon']==h+1]
            if rr:
                cells.append(np.average([r['normalized_wis'] for r in rr], weights=[r['weight'] for r in rr]))
    result['normalized_new_wis'] = float(np.mean(cells))
    return result


def calibrate(data, ends):
    start = date.fromisoformat(P['calibration_first_candidate_origin'])
    last = date.fromisoformat(P['calibration_last_origin'])
    origins, skipped = [], []
    d = start
    while d <= last:
        if fit(data, d) is None:
            skipped.append(d.isoformat())
        else:
            origins.append(d)
        d += timedelta(days=7)
    all_records, grid = {}, []
    for scale in P['uncertainty_scale_candidates']:
        rr = []
        for origin in origins:
            f = fit(data, origin)
            new, cum, _, _ = simulate(f, data[origin], ends, scale, P['calibration_paths'],
                                      P['calibration_seed'] + origin.toordinal())
            qs = {'new': quantiles(new), 'cumulative': quantiles(cum)}
            for h, end in enumerate(ends):
                target = origin + timedelta(days=end)
                previous = origin + timedelta(days=ends[h-1] if h else 0)
                if target not in data or previous not in data:
                    continue
                for mi, m in enumerate(METRICS):
                    if not np.isfinite([data[target][mi], data[previous][mi]]).all():
                        continue
                    if data[target][mi] < data[previous][mi]:
                        raise ValueError('Negative retrospective increment')
                    for kind in ['new', 'cumulative']:
                        y = int(data[target][mi] - (data[previous][mi] if kind=='new' else 0))
                        q = qs[kind][:, mi, h]
                        rr.append({'origin': origin.isoformat(), 'target': target.isoformat(),
                                   'metric': m, 'horizon': h+1, 'type': kind, 'observed': y,
                                   'q': q.tolist(), 'wis': wis(q, y),
                                   'normalized_wis': wis(q, y)/f['weekly'][-1, mi],
                                   'weight': 2**(-((last-origin).days/7)/P['calibration_recency_half_life_weeks']),
                                   'holdout': origin.isoformat() in P['calibration_holdout_origins']})
        train = assess([r for r in rr if not r['holdout']])
        holdout = assess([r for r in rr if r['holdout']])
        grid.append({'scale': scale, 'train': train, 'holdout': holdout})
        all_records[scale] = rr
    # Recent origins began as a diagnostic holdout. Its undercoverage prompted
    # this explicit second guard; they now participate in calibration.
    eligible = [r for r in grid if all(
        r['train'][k]['coverage']['90'] >= P['minimum_training_90_coverage_each_type']
        and r['holdout'][k]['coverage']['90'] >= P['minimum_recent_90_coverage_each_type']
        for k in ['new', 'cumulative'])]
    if not eligible:
        raise RuntimeError('No scale satisfies coverage guard; reconsider model explicitly.')
    selected = min(eligible, key=lambda r: r['train']['normalized_new_wis'])
    return {'origins': [d.isoformat() for d in origins], 'skipped_origins': skipped,
            'grid': grid, 'selected': selected, 'selected_records': all_records[selected['scale']]}


def prior_comparison(data, anchor_date):
    results = []
    for p in sorted((ROOT/'prior_forecasts/numbers').glob('*.csv')):
        rows = list(csv.DictReader(p.open()))
        for r in rows:
            if r['country'] != 'DRC' or r['type'] != 'new':
                continue
            mi = METRICS.index(r['metric'])
            target = date.fromisoformat(r['horizon_date'])
            a = date.fromisoformat(r['anchor_date'])
            previous = a if r['horizon']=='+1' else target-timedelta(days=7)
            obs = int(data[target][mi]-data[previous][mi]) if target in data and previous in data else None
            result = {'file': str(p.relative_to(ROOT)), 'metric': r['metric'], 'horizon': r['horizon'],
                      'target': target.isoformat(), 'observed': obs, 'median': int(r['median'])}
            if r['horizon']=='+1' and target > anchor_date:
                elapsed = (anchor_date-a).days
                full = (target-a).days
                partial = int(data[anchor_date][mi]-data[a][mi])
                result.update({'partial_end': anchor_date.isoformat(), 'partial_days': elapsed,
                               'full_days': full, 'partial_increase': partial,
                               'constant_rate_partial_median': int(r['median'])*elapsed/full,
                               'increase_needed_for_target_median': int(r['median'])-partial})
            results.append(result)
    return results


def serial(x):
    if isinstance(x, np.ndarray): return x.tolist()
    if isinstance(x, np.generic): return x.item()
    raise TypeError(type(x).__name__)


def main():
    runtime = json.loads((ROOT/'run-context.json').read_text())
    bundle = json.loads((ROOT/'bundle-metadata.json').read_text())
    assert runtime['forecast_date']=='2026-10-06' and runtime['issue_time_utc']=='2026-10-06T14:39:38Z'
    assert bundle['available_at'] <= runtime['issue_time_utc']
    issued = date.fromisoformat(runtime['forecast_date'])
    data = read_data(date.fromisoformat(runtime['issue_time_utc'][:10]))
    anchor_date = max(d for d, v in data.items() if np.isfinite(v).any())
    anchor = np.array([data[max(d for d, v in data.items() if d <= anchor_date and np.isfinite(v[mi]))][mi]
                       for mi in range(2)], dtype=np.int64)
    first = issued + timedelta(days=(6-issued.weekday()) % 7 or 7)
    targets = [first + timedelta(days=7*h) for h in range(P['horizon_count'])]
    ends = [(d-anchor_date).days for d in targets]
    f = fit(data, anchor_date)
    if f is None: raise RuntimeError('Latest fit lacks complete weekly endpoints')
    cal = calibrate(data, ends)
    scale = cal['selected']['scale']
    new, cum, noiseless, caps = simulate(f, anchor, ends, scale, P['final_paths'], P['final_seed'])
    q = {'new': quantiles(new), 'cumulative': quantiles(cum)}
    for kind in q:
        assert (q[kind] >= 0).all() and (np.diff(q[kind], axis=0) >= 0).all()
    assert (np.diff(q['cumulative'], axis=2) >= 0).all()
    assert np.array_equal(q['cumulative'][:, :, 0], q['new'][:, :, 0]+anchor)
    assert (q['cumulative'] >= anchor[None, :, None]).all()
    outdir = ROOT/'forecasts/numbers'
    outdir.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = '' if version==1 else f'_v{version}'
        csvpath = outdir/f'{issued}_full{suffix}.csv'
        reportpath = ROOT/f'reasoning/{issued}_numbers-forecast-full{suffix}.md'
        diagpath = ROOT/f'reasoning/code/{issued}_numbers-diagnostics{suffix}.json'
        if not any(p.exists() for p in [csvpath, reportpath, diagpath]): break
        version += 1
    rows = []
    for mi, m in enumerate(METRICS):
        for kind in ['new', 'cumulative']:
            for h, target in enumerate(targets):
                values = [str(issued), str(anchor_date), ends[h], 'DRC', m, kind, f'+{h+1}', str(target)]
                rows.append(dict(zip(HEADER, values + q[kind][:, mi, h].tolist())))
    with csvpath.open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=HEADER)
        writer.writeheader(); writer.writerows(rows)
    inputs = [SOURCE, ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',
              ROOT/'run-context.json', ROOT/'bundle-metadata.json']
    inputs += [ROOT/f'data/{g}-summaries/{g}_summary.json' for g in ['context', 'spread', 'npi', 'pharma']]
    diag = {'runtime': runtime, 'parameters': P, 'anchor_date': str(anchor_date), 'anchor': anchor,
            'targets': [str(d) for d in targets], 'ends': ends, 'fit': f, 'noiseless': noiseless,
            'calibration': cal, 'prior': prior_comparison(data, anchor_date), 'caps': caps,
            'new_horizon_correlations': {m: np.corrcoef(new[:, mi, :], rowvar=False) for mi, m in enumerate(METRICS)},
            'csv': str(csvpath.relative_to(ROOT)), 'report': str(reportpath.relative_to(ROOT)),
            'diagnostics': str(diagpath.relative_to(ROOT)), 'csv_sha256': sha(csvpath),
            'input_hashes': {str(p.relative_to(ROOT)): sha(p) for p in inputs},
            'code_sha256': sha(Path(__file__)), 'numpy': np.__version__, 'python': platform.python_version(),
            'rows': rows, 'path_checks': 'passed'}
    diagpath.write_text(json.dumps(diag, indent=2, default=serial)+'\n')
    # Report is rendered from this exact run's diagnostics, without retyping forecasts.
    from write_numbers_report_2026_10_06 import render
    render(json.loads(diagpath.read_text()), ROOT)
    print(json.dumps({'csv': str(csvpath), 'reasoning': str(reportpath), 'diagnostics': str(diagpath),
                      'selected_scale': scale, 'training': cal['selected']['train'],
                      'holdout': cal['selected']['holdout'], 'fit': f, 'noiseless': noiseless}, default=serial))


if __name__ == '__main__':
    main()
