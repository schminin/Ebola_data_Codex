"""Reproducible population-level reported confirmed count forecast; no biological model.

Run from repository root with PYTHONPATH=tmp/python_deps python <this file>.
All subjective model choices are named in P and documented in the reasoning template.
Only the two required columns of the frozen national CSV supply outbreak counts.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import platform
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
CONTRACT = json.loads((ROOT / 'run-context.json').read_text())
P = {
    'forecast_date': CONTRACT['forecast_date'],
    'issue_time': CONTRACT['issue_time_utc'],
    'seed': 20261117, 'n_paths': 250000,
    'calibration_paths': 20000, 'evaluation_paths': 40000,
    'fit_weeks': 4, 'fit_weights': [1, 2, 3, 4],
    'latest_week_log_level_weight': 0.75,
    'slope_retention': 0.30, 'weekly_trend_damping': 0.80,
    'level_log_sd': 0.13, 'slope_log_sd_per_week': 0.10,
    'process_log_sd_per_sqrt_week': 0.12, 'daily_gamma_shape': 12.0,
    'cross_metric_correlation': 0.65,
    'extra_intervention_log_effect_per_week': 0.0,
    'scale_candidates': [0.75, 1.0, 1.25, 1.5, 2.0],
    'context_uncertainty_multiplier': 1.15,
    'calibration_origins': ['2026-08-01', '2026-08-08', '2026-08-15', '2026-08-22'],
    'evaluation_origins': ['2026-09-26', '2026-10-03', '2026-10-10',
                           '2026-10-17', '2026-10-24', '2026-10-31'],
    'evaluation_seed_offset': 10000,
    'quantile_method': 'inverted_cdf',
    'death_cumulative_cap': True,
    'missing_endpoint_policy': 'reject_fit_or_omit_target_without_imputation',
    'nonpositive_training_increment_policy': 'reject_fit',
    'historical_vintage_assumption': 'current_frozen_series_pseudo_realtime',
}
METRICS = ['cases', 'deaths']
COLS = {m: 'national_cumulative_confirmed_' + m for m in METRICS}
QCOLS = ['lo' + str(x) for x in range(90, 0, -10)] + ['median'] + ['hi' + str(x) for x in range(10, 100, 10)]
PROBS = np.arange(1, 20) / 20
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QCOLS


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_data():
    cutoff_day = dt.datetime.fromisoformat(P['issue_time'].replace('Z', '+00:00')).date()
    data = {}
    with SOURCE.open() as f:
        for row in csv.DictReader(f):
            date = dt.date.fromisoformat(row['date'])
            if date <= cutoff_day:
                assert date not in data
                data[date] = {m: int(row[c]) for m, c in COLS.items() if row[c] != ''}
    return data


def anchor_values(data, origin):
    return np.array([data[max(d for d in data if d <= origin and m in data[d])][m]
                     for m in METRICS], dtype=np.int64)


def fit(data, origin):
    endpoints = [origin - dt.timedelta(days=7*j) for j in range(P['fit_weeks'], -1, -1)]
    # Exact observed endpoints preserve weekly totals across absent daily rows.
    values = np.array([[data[d][m] for m in METRICS] for d in endpoints])
    weekly = np.diff(values, axis=0)
    if np.any(weekly <= 0):
        raise ValueError('Nonpositive weekly training increment')
    x = np.arange(1-P['fit_weeks'], 1)
    design = np.column_stack([np.ones(len(x)), x])
    root_weight = np.sqrt(np.array(P['fit_weights']))[:, None]
    coef = np.linalg.lstsq(design*root_weight, np.log(weekly)*root_weight, rcond=None)[0]
    weight = P['latest_week_log_level_weight']
    A = (1-weight)*coef[0] + weight*np.log(weekly[-1])
    g = P['slope_retention']*coef[1]
    return A, g, {
        'origin': str(origin), 'endpoints': [str(d) for d in endpoints],
        'cumulative_values': values.tolist(), 'weekly_increments': weekly.tolist(),
        'fitted_log_intercept': coef[0].tolist(), 'weekly_level': np.exp(A).tolist(),
        'raw_slope': coef[1].tolist(), 'retained_slope': g.tolist(),
    }


def simulate(data, origin, ends, scale, n, seed):
    A, g, fitted = fit(data, origin)
    anchors = anchor_values(data, origin)
    rng = np.random.default_rng(seed)
    rho = P['cross_metric_correlation']

    def paired_normal():
        z = rng.standard_normal((n, 2))
        z[:, 1] = rho*z[:, 0] + math.sqrt(1-rho*rho)*z[:, 1]
        return z

    level = scale*P['level_log_sd']*paired_normal()
    slope = scale*P['slope_log_sd_per_week']*paired_normal()
    walk = np.zeros((n, 2))
    new = np.zeros((n, 4, 2), dtype=np.int64)
    running = np.broadcast_to(anchors, (n, 2)).copy()
    shape = P['daily_gamma_shape']/scale**2
    damping_rate = -math.log(P['weekly_trend_damping'])
    capped = 0
    h = 0
    for day in range(1, ends[-1]+1):
        if day > ends[h]:
            h += 1
        t = (day-0.5)/7
        H = -math.expm1(-damping_rate*t)/damping_rate
        walk += scale*P['process_log_sd_per_sqrt_week']/math.sqrt(7)*paired_normal()
        lograte = A-math.log(7) + g*H + level + slope*H + walk
        lograte += P['extra_intervention_log_effect_per_week']*t
        intensity = rng.gamma(shape, np.exp(lograte)/shape)
        inc = rng.poisson(intensity)
        if P['death_cumulative_cap']:
            capacity = running[:, 0]+inc[:, 0]-running[:, 1]
            capped += int(np.sum(inc[:, 1] > capacity))
            inc[:, 1] = np.minimum(inc[:, 1], capacity)
        new[:, h, :] += inc
        running += inc
    cumulative = anchors + np.cumsum(new, axis=1)
    assert np.all(new >= 0)
    assert np.array_equal(cumulative[:, -1, :], running)
    assert np.all(cumulative[:, :, 1] <= cumulative[:, :, 0])
    return new, cumulative, fitted, capped


def quantiles(paths):
    return np.quantile(paths, PROBS, axis=0, method=P['quantile_method']).astype(np.int64)


def score(y, q):
    wis = 0.5*abs(y-int(q[9]))
    coverage = {}
    for width in range(10, 100, 10):
        i = (90-width)//10
        lo, hi = int(q[i]), int(q[18-i])
        alpha = 1-width/100
        interval_score = hi-lo + 2/alpha*(max(lo-y, 0)+max(y-hi, 0))
        wis += alpha/2*interval_score
        coverage[str(width)] = bool(lo <= y <= hi)
    return wis/9.5, coverage


def evaluate(data, origins, ends, scale, n, seed_offset):
    records = []
    for index, origin_string in enumerate(origins):
        origin = dt.date.fromisoformat(origin_string)
        new, cumulative, fitted, _ = simulate(data, origin, ends, scale, n,
                                              P['seed']+seed_offset+index)
        anchors = anchor_values(data, origin)
        for kind, paths in [('new', new), ('cumulative', cumulative)]:
            qs = quantiles(paths)
            for h, end in enumerate(ends):
                date = origin+dt.timedelta(days=end)
                start = origin if h == 0 else origin+dt.timedelta(days=ends[h-1])
                for m, metric in enumerate(METRICS):
                    if metric not in data.get(date, {}):
                        continue
                    if kind == 'new' and metric not in data.get(start, {}):
                        continue
                    y = data[date][metric] - (data[start][metric] if kind == 'new' else 0)
                    q = qs[:, h, m]
                    wis, coverage = score(y, q)
                    exposure = (date-start).days if kind == 'new' else end
                    norm = fitted['weekly_increments'][-1][m]*exposure/7
                    records.append({'origin': origin_string, 'metric': metric, 'type': kind,
                                    'horizon': h+1, 'target': str(date), 'observed': y,
                                    'quantiles': q.tolist(), 'wis': wis, 'normalized_wis': wis/norm,
                                    'coverage': coverage})
    assert records
    summary = {'scale': scale, 'n_scores': len(records),
               'mean_normalized_wis': float(np.mean([r['normalized_wis'] for r in records])),
               'coverage': {str(w): float(np.mean([r['coverage'][str(w)] for r in records]))
                            for w in range(10, 100, 10)}}
    return summary, records


def prior_comparison(data, anchor):
    files = sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv'))
    result = []
    for path in files:
        for row in csv.DictReader(path.open()):
            if row['type'] != 'new':
                continue
            target = dt.date.fromisoformat(row['horizon_date'])
            if target >= dt.date.fromisoformat(P['forecast_date']):
                continue
            origin = dt.date.fromisoformat(row['anchor_date'])
            start = origin if row['horizon'] == '+1' else target-dt.timedelta(days=7)
            metric = row['metric']
            record = {'source': str(path.relative_to(ROOT)), 'metric': metric,
                      'target': str(target), 'prior_median': int(row['median']),
                      'prior_lo90': int(row['lo90']), 'prior_hi90': int(row['hi90'])}
            if metric in data.get(target, {}) and metric in data.get(start, {}):
                y = data[target][metric]-data[start][metric]
                q = np.array([int(row[c]) for c in QCOLS])
                wis, coverage = score(y, q)
                record.update(status='scorable', observed=y, wis=wis, coverage=coverage,
                              median_error=int(row['median'])-y)
            else:
                last = max(d for d in data if start <= d <= min(anchor, target) and metric in data[d])
                record.update(status='incomplete_target_do_not_score', partial_date=str(last),
                              partial_increase=data[last][metric]-data[start][metric],
                              partial_days=(last-start).days, full_days=(target-start).days)
            result.append(record)
    return result


def table(headers, rows):
    return '| ' + ' | '.join(headers) + ' |\n| ' + ' | '.join(['---']*len(headers)) + ' |\n' + ''.join(
        '| ' + ' | '.join(map(str, r)) + ' |\n' for r in rows)


def main():
    data = read_data()
    forecast_date = dt.date.fromisoformat(P['forecast_date'])
    anchor = max(d for d in data if data[d])
    anchors = anchor_values(data, anchor)
    first = forecast_date+dt.timedelta(days=((6-forecast_date.weekday()-1)%7)+1)
    dates = [first+dt.timedelta(days=7*h) for h in range(4)]
    ends = [(d-anchor).days for d in dates]
    lengths = np.diff([0]+ends).tolist()
    calibration = []
    all_calibration_records = {}
    for s in P['scale_candidates']:
        summary, records = evaluate(data, P['calibration_origins'], ends, s, P['calibration_paths'], 0)
        calibration.append(summary)
        all_calibration_records[str(s)] = records
    base_scale = min(calibration, key=lambda r: r['mean_normalized_wis'])['scale']
    scale = base_scale*P['context_uncertainty_multiplier']
    evaluation = {}
    for label, s in [('base', base_scale), ('delivered', scale)]:
        summary, records = evaluate(data, P['evaluation_origins'], ends, s, P['evaluation_paths'],
                                    P['evaluation_seed_offset'])
        evaluation[label] = {'summary': summary, 'records': records}
    new, cumulative, fitted, capped = simulate(data, anchor, ends, scale, P['n_paths'], P['seed'])
    rows = []
    for m, metric in enumerate(METRICS):
        for kind, paths in [('new', new), ('cumulative', cumulative)]:
            qs = quantiles(paths)
            for h, date in enumerate(dates):
                row = dict(zip(HEADER[:8], [P['forecast_date'], str(anchor), ends[h], 'DRC', metric,
                                          kind, '+'+str(h+1), str(date)]))
                row.update({c: int(qs[i, h, m]) for i, c in enumerate(QCOLS)})
                rows.append(row)
    # Preserve mounted files and every previous output, using one coordinated suffix.
    version = 1
    while True:
        suffix = '' if version == 1 else '_v'+str(version)
        csv_path = ROOT/f'forecasts/numbers/{forecast_date}_full{suffix}.csv'
        md_path = ROOT/f'reasoning/{forecast_date}_numbers-forecast-full{suffix}.md'
        diag_path = ROOT/f'reasoning/code/{forecast_date}_numbers-diagnostics{suffix}.json'
        if not any(p.exists() for p in [csv_path, md_path, diag_path]):
            break
        version += 1
    diagnostics = {
        'parameters': P, 'numpy_version': np.__version__, 'python_version': platform.python_version(),
        'input_sha256': digest(SOURCE), 'code_sha256': digest(__file__),
        'prior_sha256': {str(p.relative_to(ROOT)): digest(p) for p in (ROOT/'prior_forecasts/numbers').glob('*.csv')},
        'anchor_date': str(anchor), 'anchor_values': dict(zip(METRICS, map(int, anchors))),
        'horizon_dates': list(map(str, dates)), 'days_from_anchor': ends, 'interval_lengths': lengths,
        'fit': fitted, 'calibration': calibration, 'calibration_records': all_calibration_records,
        'base_scale': base_scale, 'delivered_scale': scale, 'evaluation': evaluation,
        'prior_comparison': prior_comparison(data, anchor), 'death_cap_path_days': capped,
        'joint_paths_sha256': hashlib.sha256(new.tobytes()).hexdigest(),
        'interval_path_correlations': {metric: np.corrcoef(new[:, :, m], rowvar=False).tolist()
                                       for m, metric in enumerate(METRICS)},
        'output_rows': rows,
    }
    with csv_path.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    diag_path.write_text(json.dumps(diagnostics, indent=2)+'\n')
    weekly_table = table(['Week ending', 'Cases: endpoint subtraction', 'Deaths: endpoint subtraction'], [
        [fitted['endpoints'][j+1]]+[f"{fitted['cumulative_values'][j+1][m]} − {fitted['cumulative_values'][j][m]} = {fitted['weekly_increments'][j][m]}" for m in range(2)]
        for j in range(P['fit_weeks'])])
    fit_table = table(['Metric', 'Weekly level exp(A)', 'Raw log slope b', 'Retained log slope g'], [
        [metric]+[f"{fitted[k][m]:.6f}" for k in ['weekly_level', 'raw_slope', 'retained_slope']]
        for m, metric in enumerate(METRICS)])
    cal_table = table(['Scale', 'Mean normalized WIS', '50% coverage', '90% coverage', 'Rows'], [
        [r['scale'], f"{r['mean_normalized_wis']:.6f}", f"{100*r['coverage']['50']:.1f}%",
         f"{100*r['coverage']['90']:.1f}%", r['n_scores']] for r in calibration])
    eval_table = table(['Nominal central interval', 'Base coverage', 'Delivered coverage'], [
        [f'{w}%']+[f"{100*evaluation[k]['summary']['coverage'][str(w)]:.1f}%" for k in ['base', 'delivered']]
        for w in range(10, 100, 10)])
    output_table = table(['Metric', 'Type', 'Sunday', 'Median', 'lo90', 'hi90'], [
        [r[k] for k in ['metric', 'type', 'horizon_date', 'median', 'lo90', 'hi90']] for r in rows])
    replacements = {
        'CSV_PATH': str(csv_path.relative_to(ROOT)), 'DIAG_PATH': str(diag_path.relative_to(ROOT)),
        'WEEKLY_TABLE': weekly_table, 'FIT_TABLE': fit_table, 'CAL_TABLE': cal_table,
        'EVAL_TABLE': eval_table, 'OUTPUT_TABLE': output_table,
        'BASE_SCALE': str(base_scale), 'DELIVERED_SCALE': str(scale), 'CAPPED': str(capped),
        'N_EVAL': str(evaluation['delivered']['summary']['n_scores']),
        'PARAMETERS': json.dumps(P, indent=2), 'NUMPY': np.__version__,
        'PRIOR_JSON': json.dumps(diagnostics['prior_comparison'], indent=2),
    }
    template = (ROOT/'reasoning/code/numbers_reasoning_2026_11_17_template.md').read_text()
    for key, value in replacements.items():
        template = template.replace('{{'+key+'}}', value)
    assert '{{' not in template
    md_path.write_text(template)
    print(json.dumps({'csv': str(csv_path.relative_to(ROOT)), 'reasoning': str(md_path.relative_to(ROOT)),
                      'diagnostics': str(diag_path.relative_to(ROOT)), 'anchor': dict(zip(METRICS, map(int, anchors))),
                      'base_scale': base_scale, 'delivered_scale': scale,
                      'evaluation': {k: v['summary'] for k, v in evaluation.items()}}, indent=2))


if __name__ == '__main__':
    main()
