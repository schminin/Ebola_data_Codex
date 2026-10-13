"""Population reporting-delay fractions; Python 3 standard library only.

Run from any directory. Never fetch inputs, revise source data, or use report
increments as observed occurrence cohorts. All output quantiles are simulated.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import re
from datetime import date, datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR_MD = ROOT / 'reasoning/2026-10-06_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-10-06_full.csv'
METRICS = ('cases', 'deaths')
COL = {m: 'national_cumulative_confirmed_' + m for m in METRICS}
QCOL = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QCOL
PARAMS = {
    'draws': 200000, 'sensitivity_draws': 40000,
    'seeds': {'cases': 20261013, 'deaths': 20261014},
    'hazard_logit_sd': 0.50, 'shared_severity_loading': 0.50,
    'inherited_innovation_logit_sd': 0.15,
    'new_week_innovation_logit_sd': 0.15,
    'headline_center_shift': 0.0, 'hazard_center_shift': 0.0,
    'stress_headline_odds_multiplier': 2.0,
    'stress_hazard_odds_multiplier': 0.5,
    'week_days': 7, 'path_tolerance': 1e-12, 'median_tolerance': 0.03,
    'within_week_timing': 'absorbed into week-averaged U and H',
    'cross_metric_dependence': 'separate simulations; no joint count inference',
    'count_context_assumption': 'stationary occurrence and stable delay: 7-day report-flow equivalent',
    'tail_completion': 'repeat sampled positive H4 after +4 until residual tends to zero',
    'uncertainty_target': 'population delay fractions, without finite-cohort sampling noise',
}


def logit(p):
    return math.log(p / (1 - p))


def expit(x):
    return 1 / (1 + math.exp(-x))


def quantiles(values):
    s = sorted(values)
    result = []
    for i in range(1, 20):
        ix = (len(s) - 1) * i / 20
        j = math.floor(ix)
        result.append(s[j] + (ix - j) * (s[min(j + 1, len(s) - 1)] - s[j]))
    return dict(zip(QCOL, result))


def prior_parameters():
    text = PRIOR_MD.read_text()
    out = {}
    for m in METRICS:
        # Select the unique numeric latent-parameter table, not output summaries.
        pattern = rf'^\| {m} \| ' + r'([0-9.]+) \| ' * 5 + r'([0-9.]+) \|$'
        matches = re.findall(pattern, text, re.M)
        assert len(matches) == 1, (m, matches)
        a = list(map(float, matches[0]))
        out[m] = {'u': a[0], 'headline_logit_sd': a[1], 'hazards': a[2:]}
    return out


def simulate(m, prior, n, new_sd=None, u_shift=0.0, h_shift=0.0):
    rng = random.Random(PARAMS['seeds'][m])
    p = prior[m]
    new_sd = PARAMS['new_week_innovation_logit_sd'] if new_sd is None else new_sd
    # Two independent normal innovations are exactly equivalent to one with
    # summed variance. Preserve the 6 October innovation and add this week's.
    innovation_sd = math.hypot(PARAMS['inherited_innovation_logit_sd'], new_sd)
    rho = PARAMS['shared_severity_loading']
    u0 = logit(p['u']) + PARAMS['headline_center_shift'] + u_shift
    h0 = [logit(h) + PARAMS['hazard_center_shift'] + h_shift for h in p['hazards']]
    values = [[] for _ in range(9)]  # U, L1..L4, R1..R4
    recovered_two = []
    recovered_four = []
    error = 0.0
    for _ in range(n // 2):
        z = [rng.gauss(0, 1) for _ in range(5)]
        d = [rng.gauss(0, 1) for _ in range(5)]
        for sign in (1, -1):
            u = expit(u0 + sign * (p['headline_logit_sd'] * z[0] + innovation_sd * d[0]))
            late, residuals = [], []
            r = u
            for k in range(4):
                shock = PARAMS['hazard_logit_sd'] * (-rho * z[0] + math.sqrt(1 - rho * rho) * z[k + 1]) + innovation_sd * d[k + 1]
                h = expit(h0[k] + sign * shock)
                late.append(r * h)
                r *= 1 - h
                residuals.append(r)
                error = max(error, abs(r - (u - sum(late))))
            error = max(error, abs(u - sum(late) - r))
            path = [u] + late + residuals
            assert all(0 <= x <= 1 for x in path)
            assert all(a >= b for a, b in zip([u] + residuals, residuals))
            for acc, x in zip(values, path):
                acc.append(x)
            recovered_two.append(1 - residuals[1] / u)
            recovered_four.append(1 - residuals[3] / u)
    qs = [quantiles(x) for x in values]
    median_error = max(abs(qs[0]['median'] - sum(qs[j]['median'] for j in range(1, k + 1)) - qs[4 + k]['median']) for k in range(1, 5))
    assert error < PARAMS['path_tolerance']
    for q in QCOL:
        assert all(a >= b for a, b in zip([qs[0][q]] + [x[q] for x in qs[5:]], [x[q] for x in qs[5:]]))
    return {'quantiles': qs, 'path_max_error': error, 'median_max_error': median_error,
            'recovered_by_two': quantiles(recovered_two), 'recovered_by_four': quantiles(recovered_four)}


def evidence(ctx):
    cutoff = datetime.fromisoformat(ctx['issue_time_utc'].replace('Z', '+00:00'))
    forecast_date = date.fromisoformat(ctx['forecast_date'])
    week = forecast_date - timedelta(days=(forecast_date.weekday() + 1) % 7)
    with DATA.open() as f:
        rows = [r for r in csv.DictReader(f) if r['nom'] == 'DRC' and date.fromisoformat(r['date']) <= cutoff.date()]
    assert len({r['date'] for r in rows}) == len(rows)
    rows.sort(key=lambda r: r['date'])
    series = {m: {r['date']: int(r[COL[m]]) for r in rows if r[COL[m]]} for m in METRICS}
    anchor = max(r['date'] for r in rows if any(r[COL[m]] for m in METRICS))
    out = {'anchor_date': anchor, 'week': week.isoformat(), 'cohort_start': (week - timedelta(days=6)).isoformat(), 'metrics': {}}
    for m in METRICS:
        s = series[m]
        anchor_metric_date = max(d for d in s if d <= anchor)
        prev_sunday = (week - timedelta(days=7)).isoformat()
        elapsed = (date.fromisoformat(anchor) - date.fromisoformat(prev_sunday)).days
        assert 0 < elapsed <= 7
        increments = []
        dates = sorted(s)
        for a, b in zip(dates, dates[1:]):
            assert s[b] >= s[a], (m, a, b)
            if b > prev_sunday:
                span = (date.fromisoformat(b) - date.fromisoformat(a)).days
                increments.append({'from': a, 'to': b, 'days': span, 'addition': s[b] - s[a], 'daily_equivalent': (s[b] - s[a]) / span})
        weeks = []
        for k in range(6, 0, -1):
            end = week - timedelta(days=7*k)
            start = end - timedelta(days=7)
            weeks.append({'week': end.isoformat(), 'addition': s[end.isoformat()] - s[start.isoformat()]})
        partial = s[anchor_metric_date] - s[prev_sunday]
        spike = s['2026-07-22'] - s['2026-07-21']
        spike_week = s['2026-07-26'] - s['2026-07-19']
        out['metrics'][m] = {
            'anchor': s[anchor_metric_date], 'anchor_metric_date': anchor_metric_date,
            'weekly': weeks, 'partial': partial, 'observed_elapsed_days': elapsed,
            'weekly_flow_proxy': partial * 7 / elapsed,
            'proxy_ratio_previous_week': partial * 7 / elapsed / weeks[-1]['addition'],
            'increments': increments,
            'missing_fields': [r['date'] for r in rows if not r[COL[m]]],
            'historical_spike': spike, 'historical_spike_week': spike_week,
            'historical_spike_share': spike / spike_week,
            'prior_anchor_current': s['2026-10-02'],
            'prior_week_completed': s['2026-10-04'] - s['2026-09-27'],
            'prior_missing_weekend': s['2026-10-04'] - s['2026-10-02'],
            'added_since_prior_anchor': s[anchor_metric_date] - s['2026-10-02'],
        }
    return out, series


def output_rows(ctx, ev, results):
    rows = []
    for m in METRICS:
        for j, qs in enumerate(results[m]['quantiles']):
            k = 0 if j == 0 else (j - 1) % 4 + 1
            quantity = 'unreported_this_week' if j == 0 else ('late_report_fraction' if j <= 4 else 'still_unreported_fraction')
            row = dict(zip(HEADER[:8], [ctx['forecast_date'], ev['anchor_date'], ev['week'], 'DRC', m, quantity, '0' if k == 0 else f'+{k}', (date.fromisoformat(ev['week']) + timedelta(days=7*k)).isoformat()]))
            row.update({q: f'{qs[q]:.3f}' for q in QCOL})
            rows.append(row)
    return rows


def validate(rows, ctx, ev, expected=None):
    assert len(rows) == 18
    assert list(rows[0]) == HEADER
    if expected is not None:
        assert rows == expected, 'Stored cells differ from recomputation'
    for r in rows:
        vals = [float(r[q]) for q in QCOL]
        assert all(0 <= x <= 1 for x in vals) and vals == sorted(vals)
        k = int(r['horizon'])
        assert r['forecast_date'] == ctx['forecast_date'] and r['anchor_date'] == ev['anchor_date']
        assert r['current_week_ending'] == ev['week'] and r['country'] == 'DRC'
        assert r['horizon_week_ending'] == (date.fromisoformat(ev['week']) + timedelta(days=7*k)).isoformat()
    for m in METRICS:
        rr = [r for r in rows if r['metric'] == m]
        assert len(rr) == 9
        u = rr[0]
        for q in QCOL:
            v = [float(u[q])] + [float(r[q]) for r in rr[5:]]
            assert v == sorted(v, reverse=True)
        for k in range(1, 5):
            assert abs(float(u['median']) - sum(float(rr[j]['median']) for j in range(1, k+1)) - float(rr[4+k]['median'])) <= PARAMS['median_tolerance'] + .003


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--validate-only', type=Path)
    args = ap.parse_args()
    ctx = json.loads((ROOT / 'run-context.json').read_text())
    assert ctx['forecast_date'] == '2026-10-13'
    assert ctx['issue_time_utc'] == '2026-10-13T00:38:29Z'
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    assert bundle['available_at'] <= ctx['issue_time_utc']
    prior = prior_parameters()
    ev, series = evidence(ctx)
    results = {m: simulate(m, prior, PARAMS['draws']) for m in METRICS}
    # Marginal-median tolerance is a deliverable check. Stress distributions
    # retain exact path accounting but can have larger nonadditive medians.
    assert all(r['median_max_error'] < PARAMS['median_tolerance'] for r in results.values())
    rows = output_rows(ctx, ev, results)
    validate(rows, ctx, ev)
    if args.validate_only:
        with args.validate_only.open() as f:
            saved = list(csv.DictReader(f))
        validate(saved, ctx, ev, rows)
        print('PASS: exact reproduction of all 342 fraction cells; 18 rows; dates, quantiles, path identities and monotonicity checked.')
        return
    sensitivity = {}
    for name, kw in [('no_new_week_shock', {'new_sd': 0.0}), ('slower_reporting', {'u_shift': math.log(PARAMS['stress_headline_odds_multiplier']), 'h_shift': math.log(PARAMS['stress_hazard_odds_multiplier'])})]:
        sensitivity[name] = {m: simulate(m, prior, PARAMS['sensitivity_draws'], **kw) for m in METRICS}
    with PRIOR_CSV.open() as f:
        prior_rows = list(csv.DictReader(f))
    metadata = json.loads((ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json').read_text())
    conflicts = []
    for c in metadata['github_parser_conflicts']:
        for d in c['differences']:
            if d['column'] in COL.values():
                m = next(m for m in METRICS if COL[m] == d['column'])
                conflicts.append({'date': c['date'], 'metric': m, 'series_value': series[m][c['date']], **d})
    dt = ctx['forecast_date']
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        csv_path = ROOT / f'forecasts/future_underreporting/{dt}_full{suffix}.csv'
        md_path = ROOT / f'reasoning/{dt}_future-underreporting-full{suffix}.md'
        audit_path = ROOT / f'reasoning/{dt}_future-underreporting-audit{suffix}.json'
        if not any(p.exists() for p in (csv_path, md_path, audit_path)):
            break
        version += 1
    with csv_path.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        w.writerows(rows)
    with csv_path.open() as f:
        validate(list(csv.DictReader(f)), ctx, ev, rows)
    audit = {'runtime': ctx, 'parameters': PARAMS, 'prior_latent_parameters': prior,
             'evidence': ev, 'results': results, 'sensitivity': sensitivity,
             'metadata_confirmed_conflicts': conflicts, 'prior_csv_rows': prior_rows,
             'sha256': {str(p.relative_to(ROOT)): sha(p) for p in [DATA, PRIOR_MD, PRIOR_CSV, Path(__file__), ROOT/'run-context.json', ROOT/'bundle-metadata.json', ROOT/'data/processed/DRC_numerical_data_daily_metadata.json', ROOT/'data/processed/outdated_INSP_reports.csv', csv_path]},
             'validation': {'rows': 18, 'fraction_cells': 342, 'all_checks_passed': True}}
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    template = (Path(__file__).parent / 'future_underreporting_2026-10-13_template.md').read_text()
    def summary(m, j):
        q = results[m]['quantiles'][j]
        return f"{q['median']:.3f} [{q['lo90']:.3f}, {q['hi90']:.3f}]"
    result_table = '\n'.join('| ' + m + ' | ' + ' | '.join(summary(m, j) for j in [0,1,2,3,4,8]) + ' |' for m in METRICS)
    residual_table = '\n'.join('| ' + m + ' | ' + ' | '.join(f"{results[m]['quantiles'][j]['median']:.3f}" for j in range(5,9)) + f" | {results[m]['recovered_by_two']['median']:.3f} | {results[m]['recovered_by_four']['median']:.3f} |" for m in METRICS)
    count_table = '\n'.join('| ' + m + f" | {ev['metrics'][m]['weekly_flow_proxy']:.1f} | " + ' | '.join(f"{ev['metrics'][m]['weekly_flow_proxy'] * results[m]['quantiles'][j]['median']:.1f}" for j in [0,1,2,3,4,8]) + ' |' for m in METRICS)
    sensitivity_table = '\n'.join('| ' + name + ' | ' + m + f" | {r['quantiles'][0]['median']:.3f} | {r['quantiles'][8]['median']:.3f} |" for name, mr in sensitivity.items() for m, r in mr.items())
    checks = '\n'.join(f"- {m}: maximum path accounting error {results[m]['path_max_error']:.2e}; maximum unrounded median accounting discrepancy over +1…+4 {results[m]['median_max_error']:.5f}." for m in METRICS)
    replacements = {'CSV_NAME': csv_path.name, 'AUDIT_NAME': audit_path.name, 'RESULT_TABLE': result_table, 'RESIDUAL_TABLE': residual_table, 'COUNT_TABLE': count_table, 'SENSITIVITY_TABLE': sensitivity_table, 'CHECKS': checks}
    for name, value in replacements.items():
        template = template.replace('{{' + name + '}}', value)
    assert '{{' not in template
    md_path.write_text(template)
    audit['sha256'][str(md_path.relative_to(ROOT))] = sha(md_path)
    audit['sha256'][str((Path(__file__).parent / 'future_underreporting_2026-10-13_template.md').relative_to(ROOT))] = sha(Path(__file__).parent / 'future_underreporting_2026-10-13_template.md')
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    print(json.dumps({'csv': str(csv_path), 'reasoning': str(md_path), 'audit': str(audit_path), 'headlines': {m: results[m]['quantiles'][0] for m in METRICS}, 'evidence': ev, 'checks': checks}, indent=2))


if __name__ == '__main__':
    main()
