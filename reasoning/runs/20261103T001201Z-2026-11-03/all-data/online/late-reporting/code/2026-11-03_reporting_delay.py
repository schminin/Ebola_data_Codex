"""Conditional population reporting-delay scenarios; Python standard library only.

Run from repository root. Outputs use the next free joint _vN suffix.
--validate CSV recomputes all values and checks the saved deliverable without writes.
No occurrence/reporting triangle is available: parameters are explicit judgments,
not fitted delay estimates. See the adjacent evidence Markdown for their basis.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
import statistics
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
TEMPLATE = Path(__file__).with_name('2026-11-03_reporting_delay_evidence.md')
PRIOR = ROOT / 'prior_forecasts/future_underreporting/2026-10-27_full.csv'
P = {
    'n_scenarios': 200000,
    'disruption_probability': 0.35,  # New geographically dispersed interruptions.
    'prior_disruption_probability': 0.20,
    'disruption_duration_multiplier': 1.50,  # Retain prior severity assumption.
    'weight_congestion_logit_loading': 0.65,
    'weight_independent_logit_sd': 0.45,
    'occurrence_week_log_growth_mean': 0.0,  # No onset-date trend is observed.
    'occurrence_week_log_growth_sd': 0.35,
    'extra_publication_delay_days': 0.0,  # Surveillance as-of clock, not web posting.
    'delay_stationary_within_cohort': True,
    'disruption_changes_slow_weight': False,
    'finite_cohort_sampling': False,  # Population fractions; unknown cohort N.
    'cross_metric_dependence': 'unspecified; separate marginal outputs',
    'mobility_delay_coefficient': 0.0,  # No current mobility-delay observations.
    'context_scale_assumption': 'latest six-day reported throughput times 7/6',
    'context_observation_days': 6,
    'fraction_decimal_places': 3,
    'quantile_interpolation': 'linear type 7',
    'scenario_balance_tolerance': 1e-12,
    'median_balance_tolerance': 0.05,
    'quadrature_bins': 20000,
    'quadrature_scenarios': 12,
    'quadrature_tolerance': 1e-7,
    'sensitivity_disruption_probabilities': [0.0, 0.20, 0.35, 0.50],
    'sensitivity_duration_multipliers': [0.5, 1.0, 2.0],
    'cases': {'routine_mean_days': 5.5, 'slow_mean_days': 24.0,
              'slow_weight': 0.34, 'duration_log_sd': 0.60,
              'slow_excess_log_sd': 0.42, 'seed': 20261103},
    'deaths': {'routine_mean_days': 9.0, 'slow_mean_days': 34.0,
               'slow_weight': 0.46, 'duration_log_sd': 0.65,
               'slow_excess_log_sd': 0.47, 'seed': 20261104},
}
QC = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QC
KEYS = [('unreported_this_week', 0)] + [('late_report_fraction', k) for k in range(1, 5)] + [('still_unreported_fraction', k) for k in range(1, 5)]


def j(x):
    return 1 - x/2 + x*x/6 if abs(x) < 1e-7 else -math.expm1(-x)/x


def survival(f, s, w, g):
    """Average Pr(D>A+7k) over A in [0,7], density exp(-g A/7)/(7J(g))."""
    af = (1-w)*j(7/f+g)/j(g)
    ass = w*j(7/s+g)/j(g)
    return [af*math.exp(-7*k/f) + ass*math.exp(-7*k/s) for k in range(5)]


def quantiles(values):
    values = sorted(values)
    result = []
    for i in range(1, 20):
        x = (len(values)-1)*i/20
        a = int(x)
        result.append(values[a] + (x-a)*(values[min(a+1, len(values)-1)]-values[a]))
    return result


def simulate(metric):
    m = P[metric]
    rng = random.Random(m['seed'])
    vals = [[] for _ in KEYS]
    sens = {p: [[], []] for p in P['sensitivity_disruption_probabilities']}
    accounting_error = 0.0
    quadrature_error = 0.0
    for i in range(P['n_scenarios']):
        z, zt, zw, zg = [rng.gauss(0, 1) for _ in range(4)]
        u = rng.random()
        c = math.exp(m['duration_log_sd']*z)
        f = m['routine_mean_days']*c
        s = f + (m['slow_mean_days']-m['routine_mean_days'])*c*math.exp(m['slow_excess_log_sd']*zt)
        w = 1/(1+math.exp(-(math.log(m['slow_weight']/(1-m['slow_weight'])) + P['weight_congestion_logit_loading']*z + P['weight_independent_logit_sd']*zw)))
        g = P['occurrence_week_log_growth_mean'] + P['occurrence_week_log_growth_sd']*zg
        base = survival(f, s, w, g)
        b = P['disruption_duration_multiplier']
        disrupted = survival(b*f, b*s, w, g)
        ss = disrupted if u < P['disruption_probability'] else base
        late = [ss[k-1]-ss[k] for k in range(1, 5)]
        path = [ss[0]] + late + ss[1:]
        assert all(0 <= v <= 1 for v in path)
        assert all(ss[k] <= ss[k-1] for k in range(1, 5))
        err = max(abs(ss[k] - (ss[0]-sum(late[:k]))) for k in range(1, 5))
        accounting_error = max(accounting_error, err)
        assert err < P['scenario_balance_tolerance']
        for a, v in zip(vals, path):
            a.append(v)
        for p, pair in sens.items():
            sp = disrupted if u < p else base
            pair[0].append(sp[0]); pair[1].append(sp[4])
        if i < P['quadrature_scenarios']:
            scale = b if u < P['disruption_probability'] else 1
            weights = [math.exp(-g*(h+0.5)/P['quadrature_bins']) for h in range(P['quadrature_bins'])]
            norm = sum(weights)
            for k in (0, 4):
                approx = sum(weight*((1-w)*math.exp(-(7*(h+0.5)/P['quadrature_bins']+7*k)/(f*scale)) + w*math.exp(-(7*(h+0.5)/P['quadrature_bins']+7*k)/(s*scale))) for h, weight in enumerate(weights))/norm
                quadrature_error = max(quadrature_error, abs(approx-ss[k]))
    assert quadrature_error < P['quadrature_tolerance']
    qs = [quantiles(v) for v in vals]
    discrepancies = [qs[0][9]-sum(qs[j][9] for j in range(1, k+1))-qs[4+k][9] for k in range(1, 5)]
    assert max(map(abs, discrepancies)) <= P['median_balance_tolerance']
    center0 = survival(m['routine_mean_days'], m['slow_mean_days'], m['slow_weight'], 0)
    center1 = survival(b*m['routine_mean_days'], b*m['slow_mean_days'], m['slow_weight'], 0)
    center = [(1-P['disruption_probability'])*a+P['disruption_probability']*v for a, v in zip(center0, center1)]
    center_path = [center[0]] + [center[k-1]-center[k] for k in range(1, 5)] + [center[4]]
    return {'quantiles': qs, 'joint_accounting_max_error': accounting_error,
            'quadrature_max_error': quadrature_error,
            'median_accounting_discrepancies': discrepancies,
            'representative_path': center_path,
            'disruption_sensitivity': {str(p): [statistics.median(v) for v in pair] for p, pair in sens.items()},
            'duration_sensitivity': {str(mult): [survival(mult*m['routine_mean_days'], mult*m['slow_mean_days'], m['slow_weight'], 0)[k] for k in (0, 4)] for mult in P['sensitivity_duration_multipliers']}}


def evidence(frame):
    rows = list(csv.DictReader(SERIES.open()))
    rows = [r for r in rows if r['nom'] == 'DRC' and r['date'] <= frame['cutoff'][:10]]
    cols = {m: f'national_cumulative_confirmed_{m}' for m in ('cases', 'deaths')}
    anchor = max(r['date'] for r in rows if any(r[c] for c in cols.values()))
    frame['anchor_date'] = anchor
    out = {}
    for m, c in cols.items():
        v = {r['date']: int(r[c]) for r in rows if r[c]}
        anchor_metric = max(v)
        current_start = date.fromisoformat(frame['current_week_ending'])-timedelta(days=7)
        old_start = current_start-timedelta(days=7)
        old_end = date.fromisoformat(anchor)-timedelta(days=7)
        increments = []
        for a, b in zip(sorted(v), sorted(v)[1:]):
            if current_start.isoformat() < b <= anchor:
                days = (date.fromisoformat(b)-date.fromisoformat(a)).days
                increments.append({'start': a, 'end': b, 'days': days, 'change': v[b]-v[a], 'daily_average': (v[b]-v[a])/days})
        current = v[anchor_metric]-v[current_start.isoformat()]
        matched = v[old_end.isoformat()]-v[old_start.isoformat()]
        per_day = [r['daily_average'] for r in increments for _ in range(r['days'])]
        out[m] = {'anchor': v[anchor_metric], 'metric_anchor_date': anchor_metric,
                  'current_six_day_additions': current, 'previous_matched_six_day_additions': matched,
                  'matched_fraction_change': current/matched-1,
                  'increments': increments, 'maximum_over_median_daily_rate': max(per_day)/statistics.median(per_day),
                  'weekly_additions': {b: v[b]-v[(date.fromisoformat(b)-timedelta(days=7)).isoformat()] for b in ['2026-10-04', '2026-10-11', '2026-10-18', '2026-10-25']},
                  'prior_anchor_still_in_series': v['2026-10-24'],
                  'additions_since_prior_anchor': v[anchor_metric]-v['2026-10-24'],
                  'oct25_addition': v['2026-10-25']-v['2026-10-24'],
                  'july22_change': v['2026-07-22']-v['2026-07-21'],
                  'july20_26_additions': v['2026-07-26']-v['2026-07-19'],
                  'context_cohort_scale': current*7/P['context_observation_days']}
    return out


def make_rows(frame, results):
    rows = []
    for metric, result in results.items():
        for (quantity, k), qs in zip(KEYS, result['quantiles']):
            row = {key: frame[key] for key in ['forecast_date', 'anchor_date', 'current_week_ending']}
            row.update(country='DRC', metric=metric, quantity=quantity,
                       horizon='0' if k == 0 else f'+{k}',
                       horizon_week_ending=(date.fromisoformat(frame['current_week_ending'])+timedelta(days=7*k)).isoformat())
            row.update({q: f'{x:.{P["fraction_decimal_places"]}f}' for q, x in zip(QC, qs)})
            rows.append(row)
    return rows


def validate(rows, fieldnames):
    assert fieldnames == HEADER
    assert len(rows) == 18
    assert len({(r['metric'], r['quantity'], r['horizon']) for r in rows}) == 18
    for r in rows:
        xs = [float(r[q]) for q in QC]
        assert all(0 <= x <= 1 for x in xs)
        assert xs == sorted(xs)
        assert all(re.fullmatch(r'[01]\.\d{3}', r[q]) for q in QC)
        assert date.fromisoformat(r['current_week_ending']).weekday() == 6
        assert date.fromisoformat(r['horizon_week_ending']) == date.fromisoformat(r['current_week_ending'])+timedelta(days=7*int(r['horizon']))
    for m in ('cases', 'deaths'):
        bykey = {(r['quantity'], int(r['horizon'])): r for r in rows if r['metric'] == m}
        assert set(bykey) == set(KEYS)
        for q in QC:
            seq = [float(bykey[('unreported_this_week', 0)][q])] + [float(bykey[('still_unreported_fraction', k)][q]) for k in range(1, 5)]
            assert all(b <= a for a, b in zip(seq, seq[1:]))
        for k in range(1, 5):
            err = float(bykey[('unreported_this_week', 0)]['median'])-sum(float(bykey[('late_report_fraction', j)]['median']) for j in range(1, k+1))-float(bykey[('still_unreported_fraction', k)]['median'])
            assert abs(err) <= P['median_balance_tolerance']


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---']*len(headers)) + ' |'] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows])


def computed_markdown(frame, ev, results, output):
    chunks = ['\n## Computed results\n', f'CSV: [{output.name}](../{output.relative_to(ROOT)}).']
    rr = []
    for m, r in results.items():
        q = r['quantiles']
        rr.append([m, f'{q[0][9]:.3f} ({q[0][0]:.3f}–{q[0][-1]:.3f})'] + [f'{q[k][9]:.3f}' for k in range(1, 5)] + [f'{q[8][9]:.3f} ({q[8][0]:.3f}–{q[8][-1]:.3f})'])
    chunks.append(table(['Metric', 'Initially missing (90% interval)', 'Late +1', 'Late +2', 'Late +3', 'Late +4', 'After +4 (90% interval)'], rr))
    chunks.append(table(['Metric', 'Still missing +1', '+2', '+3', '+4'], [[m]+[f'{r["quantiles"][k][9]:.3f}' for k in range(5, 9)] for m, r in results.items()]))
    chunks.append('\n## Reference-series arithmetic\n')
    chunks.append(table(['Metric', 'Week Oct 4', 'Oct 11', 'Oct 18', 'Oct 25', 'Oct 26–31', 'Oct 19–24', 'Matched change'], [[m]+list(e['weekly_additions'].values())+[e['current_six_day_additions'], e['previous_matched_six_day_additions'], f'{100*e["matched_fraction_change"]:.2f}%'] for m, e in ev.items()]))
    for m, e in ev.items():
        chunks.append(f'{m}: anchor {e["anchor"]} on {e["metric_anchor_date"]}; since the prior October 24 anchor, +{e["additions_since_prior_anchor"]}, including +{e["oct25_addition"]} on October 25. Latest interval increments: `{json.dumps(e["increments"])}`. Maximum/median daily rate = {e["maximum_over_median_daily_rate"]:.3f}; a two-day interval is averaged only for this descriptive statistic, never treated as observed daily data. July 22 increment {e["july22_change"]}/{e["july20_26_additions"]} of July 20–26 additions = {e["july22_change"]/e["july20_26_additions"]:.1%}.')
    chunks.append('\n## Illustrative counts\n')
    chunks.append('For an eventual cohort of size N, multiply each fraction by N. N is not observed. For scale only, the following uses the latest six-day report throughput × 7/6, assuming approximately stationary throughput and balanced inflow/outflow across cohorts. It uses a coherent path at parameter centers, averaged over disruption state; it is not an estimated occurrence-cohort size, and does not divide notification increments by same-week completeness.')
    chunks.append(table(['Metric', 'Illustrative N', 'Initially missing', 'Late +1', 'Late +2', 'Late +3', 'Late +4', 'After +4'], [[m, f'{ev[m]["context_cohort_scale"]:.2f}']+[f'{x*ev[m]["context_cohort_scale"]:.1f}' for x in r['representative_path']] for m, r in results.items()]))
    chunks.append('\n## Sensitivity and validation\n')
    chunks.append(table(['Metric', 'Disruption probability', 'Missing median', 'After +4 median'], [[m, p]+[f'{x:.3f}' for x in xs] for m, r in results.items() for p, xs in r['disruption_sensitivity'].items()]))
    chunks.append('The 0.20 scenario recreates the prior parameter law using the current common random draws; it isolates the effect of changing disruption probability from Monte Carlo variation. Structural sensitivities below scale both delay means at parameter centers, without disruption:')
    chunks.append(table(['Metric', 'Duration multiplier', 'Missing', 'After +4'], [[m, p]+[f'{x:.3f}' for x in xs] for m, r in results.items() for p, xs in r['duration_sensitivity'].items()]))
    for m, r in results.items():
        chunks.append(f'{m}: maximum scenario accounting error {r["joint_accounting_max_error"]:.3g}; independent integration error {r["quadrature_max_error"]:.3g}; unrounded marginal-median discrepancies at +1..+4: '+', '.join(f'{v:.5f}' for v in r['median_accounting_discrepancies'])+'.')
    chunks.append('All 400,000 scenario paths pass bounds, survival monotonicity and accounting within 1e-12. The CSV passes exact header, 18 unique rows, date/horizon labels, three-decimal fractions, interval nesting, survival monotonicity at all 19 quantiles, and median accounting within the disclosed 0.05 tolerance. No quantile is adjusted to force additivity. `--validate` recomputes and compares every label and all 342 fraction cells.')
    return '\n\n'.join(chunks)+'\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--validate', type=Path)
    args = parser.parse_args()
    runtime = json.loads((ROOT/'run-context.json').read_text())
    fd = date.fromisoformat(runtime['forecast_date'])
    frame = {'forecast_date': fd.isoformat(), 'cutoff': runtime['issue_time_utc'],
             'current_week_ending': (fd-timedelta(days=(fd.weekday()+1)%7)).isoformat()}
    assert frame['forecast_date'] == '2026-11-03' and frame['cutoff'] == '2026-11-03T00:50:55Z'
    ev = evidence(frame)
    results = {m: simulate(m) for m in ('cases', 'deaths')}
    rows = make_rows(frame, results)
    validate(rows, HEADER)
    if args.validate:
        with args.validate.open() as f:
            reader = csv.DictReader(f)
            actual = list(reader)
            validate(actual, reader.fieldnames)
        assert actual == rows, 'Saved values differ from deterministic recomputation'
        print('PASS: all 18 rows and 342 fraction cells reproduce exactly.')
        return
    outdir = ROOT/'forecasts/future_underreporting'
    outdir.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        suffix = '' if n == 1 else f'_v{n}'
        output = outdir/f'{fd}_full{suffix}.csv'
        md = ROOT/'reasoning'/f'{fd}_future-underreporting-full{suffix}.md'
        audit = ROOT/'reasoning'/f'{fd}_reporting-delay-audit{suffix}.json'
        if not any(p.exists() for p in (output, md, audit)):
            break
        n += 1
    with output.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader(); writer.writerows(rows)
    with md.open('x') as f:
        f.write(TEMPLATE.read_text()+computed_markdown(frame, ev, results, output))
    hashed_paths = [SERIES, Path(__file__), TEMPLATE, PRIOR, ROOT/'run-context.json', ROOT/'bundle-metadata.json', ROOT/'reasoning/2026-10-27_future-underreporting-full.md', output, md]
    provenance = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in hashed_paths}
    with audit.open('x') as f:
        json.dump({'frame': frame, 'parameters': P, 'evidence': ev, 'results': results, 'sha256': provenance,
                   'prior_csv': list(csv.DictReader(PRIOR.open()))}, f, indent=2)
    print(json.dumps({'csv': str(output), 'reasoning': str(md), 'audit': str(audit), 'frame': frame,
                      'headline': {m: {q: results[m]['quantiles'][0][i] for q, i in [('lo90',0), ('median',9), ('hi90',18)]} for m in results}}, indent=2))


if __name__ == '__main__':
    main()
