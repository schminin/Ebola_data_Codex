"""DRC eventual-confirmation nowcast; standard library only, no network or Git.

Run from /work: python reasoning/code/underreporting_nowcast_2026-10-13.py
All empirical outbreak counts are read from the frozen reference CSV.
Parameters are elicited scenarios, not fitted completeness measurements.
"""
import copy
import csv
import hashlib
import itertools
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PARAMETERS = {
    'death_reporting_prior_median': 0.64,
    'death_reporting_logit_sd': 1.05,
    'true_cfr_scenarios': [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50], [0.50, 0.20], [0.55, 0.05]],
    'recency_window_days': [[7, 0.25], [14, 0.50], [21, 0.25]],
    'recent_outcome_unrealized_share': [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    'relative_notification_fraction': [[0.85, 0.20], [1.0, 0.60], [1/0.85, 0.20]],
    'quantile_bisection_iterations': 70,
    'input_independence': 'Independent scenario parameters and death prior before joint feasibility conditioning',
    'feasibility_rule': 'Condition on 0 < case reporting <= 1; do not clip',
    'older_outcomes_assumed_realized': True,
    'report_date_recency_is_onset_proxy': True,
    'cohort_reporting_approximately_stable': True,
    'new_qualitative_evidence_parameter_shift': 0.0,
    'sensitivity_death_prior_medians': [0.50, 0.80],
    'sensitivity_fixed_cfr': [0.30, 0.50],
}
PARAMETER_BASIS = {
    'death_reporting_prior_median': 'Mounted 6 October prior elicitation, retained: absolute completeness remains unidentified.',
    'death_reporting_logit_sd': 'Mounted prior broad scale; persistent community/access losses and no independent denominator do not justify narrowing.',
    'true_cfr_scenarios': 'Historical WHO BDBV reported CFR 30-50%; outer 25/55% and weights are judgments allowing transfer and selection bias.',
    'recency_window_days': 'Prior broad 7/14/21-day notification recency proxies; no fitted event-time delay distribution.',
    'recent_outcome_unrealized_share': 'Prior uncertainty in unrealized fatal outcomes among recent onset-proxy cases; older outcomes treated as realized.',
    'relative_notification_fraction': 'Prior reciprocal timing scenarios; ratio of already-notified fractions among eventually reported deaths versus cases. Timing nuisance only.',
    'input_independence': 'Simplifying assumption, not empirical evidence; conditioning introduces dependence.',
    'feasibility_rule': 'Rates are probabilities; jointly impossible prior combinations are conditioned out.',
    'new_qualitative_evidence_parameter_shift': 'WHO 8 October contact gaps support caution, not a calibrated change in cumulative permanent losses; no numerical shift.',
    'quantile_bisection_iterations': 'Deterministic numerical precision choice, no Monte Carlo.',
    'sensitivity_death_prior_medians': 'Deliberately lower/higher absolute completeness assumptions, not additional evidence.',
    'sensitivity_fixed_cfr': 'Historical benchmark endpoints to show fatality-to-ascertainment ambiguity.',
}
SOURCES = [
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602', 'published': '2026-05-16', 'use': 'Historical BDBV reported CFR range 30-50% only.'},
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617', 'published': '2026-09-10', 'use': 'Qualitative access, displacement, surveillance and reconciliation context only.'},
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618', 'published': '2026-09-25', 'use': 'Qualitative persistent community deaths and access challenges only.'},
    {'url': 'https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo', 'published': '2026-09-30', 'use': 'Qualitative community surveillance improvement alongside distrust and access barriers only.'},
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619', 'published': '2026-10-08', 'use': 'New qualitative persistent, fluctuating contact-follow-up shortfall only; no web outbreak figures enter.'},
    {'url': 'https://www.bmj.com/content/350/bmj.h1115', 'published': '2015-03-16', 'use': 'Population CFR, outcome maturation and differential ascertainment methodology only.'},
]
LABELS = [f'lo{i}' for i in range(90, 0, -10)] + ['median'] + [f'hi{i}' for i in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + LABELS
COLS = {'cases': 'national_cumulative_confirmed_cases', 'deaths': 'national_cumulative_confirmed_deaths'}


def read_inputs():
    runtime = json.loads((ROOT / 'run-context.json').read_text())
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    assert runtime['forecast_date'] == '2026-10-13'
    assert runtime['issue_time_utc'] == bundle['available_at'] == '2026-10-13T00:38:29Z'
    cutoff = datetime.fromisoformat(runtime['issue_time_utc'].replace('Z', '+00:00'))
    for src in SOURCES:
        assert date.fromisoformat(src['published']) < cutoff.date()
    with SOURCE.open(newline='') as f:
        rows = sorted([r for r in csv.DictReader(f) if r['nom'] == 'DRC' and date.fromisoformat(r['date']) <= cutoff.date()], key=lambda r: r['date'])
    assert len({r['date'] for r in rows}) == len(rows)
    anchor_date = max(r['date'] for r in rows if any(r[c] for c in COLS.values()))
    return runtime, rows, anchor_date


def latest(rows, column, through):
    row = next(r for r in reversed(rows) if r['date'] <= through and r[column] != '')
    return {'date': row['date'], 'value': int(row[column])}


def evidence(rows, anchor_date):
    anchors = {m: latest(rows, col, anchor_date) for m, col in COLS.items()}
    c, d = [anchors[m]['value'] for m in ('cases', 'deaths')]
    recency = {}
    for days, _ in PARAMETERS['recency_window_days']:
        target = (date.fromisoformat(anchor_date) - timedelta(days=days)).isoformat()
        base = latest(rows, COLS['cases'], target)
        assert 0 <= base['value'] <= c
        recency[days] = {'target_date': target, 'baseline': base, 'increment': c-base['value'], 'share': (c-base['value'])/c}
    extra = {col: latest(rows, col, anchor_date) for col in rows[0] if col not in ['nom', 'date', *COLS.values()]}
    rec = extra['national_cumulative_recovered_cases']['value']
    iso = extra['national_suspected_cases_in_isolation']['value']
    return {'anchor_date': anchor_date, 'anchors': anchors, 'observed_cfr': d/c, 'recency': recency, 'other_latest': extra,
            'isolation_share': iso/c, 'outcome_residual': c-d-rec, 'resolved_only_ratio_not_used': d/(d+rec)}


def distribution(ev, parameters):
    p = parameters
    mu = math.log(p['death_reporting_prior_median']/(1-p['death_reporting_prior_median']))
    normal = NormalDist(mu=mu, sigma=p['death_reporting_logit_sd'])

    def g(x):
        if x <= 0: return 0.0
        if x >= 1: return 1.0
        return normal.cdf(math.log(x/(1-x)))

    axes = [p[k] for k in ['true_cfr_scenarios', 'recency_window_days', 'recent_outcome_unrealized_share', 'relative_notification_fraction']]
    for axis in axes:
        assert abs(sum(w for _, w in axis)-1) < 1e-12
    components = []
    for (f, wf), (days, ww), (u, wu), (h, wh) in itertools.product(*axes):
        maturity = 1-u*ev['recency'][days]['share']
        k = f*maturity*h/ev['observed_cfr']
        cap = min(1.0, 1/k)
        components.append({'f': f, 'window': days, 'u': u, 'h': h, 'maturity': maturity, 'k': k, 'weight': wf*ww*wu*wh, 'cap': cap})
    z = sum(j['weight']*g(j['cap']) for j in components)

    def cdf(x, metric):
        return sum(j['weight']*g(min(j['cap'], x/j['k'] if metric == 'cases' else x)) for j in components)/z

    results = {}
    for metric in COLS:
        qs = []
        for probability in PROBS:
            lo, hi = 0.0, 1.0
            for _ in range(p['quantile_bisection_iterations']):
                mid = (lo+hi)/2
                if cdf(mid, metric) < probability: lo = mid
                else: hi = mid
            qs.append((lo+hi)/2)
        assert max(abs(cdf(x, metric)-prob) for x, prob in zip(qs, PROBS)) < 1e-12
        results[metric] = {'reporting_rate': qs, 'underreporting_rate': [1-x for x in reversed(qs)], 'underreporting_factor': [1/x for x in reversed(qs)]}
    return {'quantiles': results, 'feasible_mass': z, 'components': components}


def csv_rows(result, forecast_date, anchor_date):
    rows = []
    for metric, quantities in result['quantiles'].items():
        for quantity, values in quantities.items():
            digits = 2 if quantity == 'underreporting_factor' else 3
            rows.append(dict(zip(HEADER, [forecast_date, anchor_date, 'DRC', metric, quantity] + [f'{x:.{digits}f}' for x in values])))
    return rows


def validate(path, result, forecast_date, anchor_date):
    with path.open(newline='') as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert len(rows) == 6
    assert rows == csv_rows(result, forecast_date, anchor_date)
    by_key = {(r['metric'], r['quantity']): r for r in rows}
    assert len(by_key) == 6
    for row in rows:
        xs = [float(row[q]) for q in LABELS]
        assert xs == sorted(xs)
        if row['quantity'] == 'reporting_rate': assert all(0 < x <= 1 for x in xs)
        if row['quantity'] == 'underreporting_rate': assert all(0 <= x < 1 for x in xs)
        if row['quantity'] == 'underreporting_factor': assert all(x >= 1 for x in xs)
    for metric in COLS:
        for i, label in enumerate(LABELS):
            opposite = LABELS[-1-i]
            r = float(by_key[metric, 'reporting_rate'][opposite])
            u = float(by_key[metric, 'underreporting_rate'][label])
            factor = float(by_key[metric, 'underreporting_factor'][label])
            assert abs(u-(1-r)) <= 0.0010000001
            # Intersect the reciprocal of rate rounding bin with factor rounding bin.
            rate_lo, rate_hi = max(1e-15, r-0.0005), min(1, r+0.0005)
            assert max(1/rate_hi, factor-0.005) <= min(1/rate_lo, factor+0.005)+1e-12
            raw = result['quantiles'][metric]
            assert abs(raw['underreporting_rate'][i]+raw['reporting_rate'][-1-i]-1) < 1e-14
            assert abs(raw['underreporting_factor'][i]*raw['reporting_rate'][-1-i]-1) < 1e-14
    return {'status': 'PASS', 'rows': 6, 'numeric_cells': 114, 'header_exact': True, 'ranges_order_transforms': True, 'all_cells_reproduced': True}


def main():
    runtime, rows, anchor_date = read_inputs()
    ev = evidence(rows, anchor_date)
    model = distribution(ev, PARAMETERS)
    forecast_date = runtime['forecast_date']
    outdir = ROOT / 'forecasts/underreporting'
    outdir.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        out = outdir / f'{forecast_date}_full{suffix}.csv'
        note = ROOT / 'reasoning' / f'{forecast_date}_underreporting-full{suffix}.md'
        audit_path = ROOT / 'reasoning/code' / f'{forecast_date}_underreporting-audit{suffix}.json'
        if not any(p.exists() for p in (out, note, audit_path)): break
        version += 1
    with out.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(csv_rows(model, forecast_date, anchor_date))
    check = validate(out, model, forecast_date, anchor_date)
    prior_paths = sorted((ROOT / 'prior_forecasts/underreporting').glob('*_full*.csv'))
    prior_path = prior_paths[-1]
    with prior_path.open(newline='') as f: prior_rows = list(csv.DictReader(f))
    prior_ev = evidence(rows, prior_rows[0]['anchor_date'])
    prior_model = distribution(prior_ev, PARAMETERS)
    # Reconstruct the prior from its documented parameters; catches implementation drift.
    assert csv_rows(prior_model, prior_rows[0]['forecast_date'], prior_rows[0]['anchor_date']) == prior_rows
    sensitivities = {}
    variants = [('equal_notification', {'relative_notification_fraction': [[1.0, 1.0]]}),
                ('mature_equal_notification', {'relative_notification_fraction': [[1.0, 1.0]], 'recent_outcome_unrealized_share': [[0.0, 1.0]]})]
    variants += [(f'death_prior_{x}', {'death_reporting_prior_median': x}) for x in PARAMETERS['sensitivity_death_prior_medians']]
    variants += [(f'fixed_cfr_{x}', {'true_cfr_scenarios': [[x, 1.0]]}) for x in PARAMETERS['sensitivity_fixed_cfr']]
    for name, change in variants:
        p = copy.deepcopy(PARAMETERS)
        p.update(change)
        fit = distribution(ev, p)
        sensitivities[name] = {'changes': change, 'factors': {m: {k: fit['quantiles'][m]['underreporting_factor'][i] for k, i in [('lo90', 0), ('median', 9), ('hi90', 18)]} for m in COLS}}
    equivalents = {m: {k: ev['anchors'][m]['value']*model['quantiles'][m]['underreporting_factor'][i] for k, i in [('lo90', 0), ('median', 9), ('hi90', 18)]} for m in COLS}
    audit = {'runtime': runtime, 'source': str(SOURCE.relative_to(ROOT)), 'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
             'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'parameters': PARAMETERS, 'parameter_basis': PARAMETER_BASIS,
             'web_sources': SOURCES, 'web_access_date': forecast_date, 'evidence': ev, 'model': model, 'sensitivities': sensitivities,
             'permanent_only_count_equivalents': equivalents, 'prior': {'path': str(prior_path.relative_to(ROOT)), 'rows': prior_rows, 'evidence': prior_ev, 'reconstructed_all_cells': True},
             'validation': check, 'csv_path': str(out.relative_to(ROOT)), 'reasoning_path': str(note.relative_to(ROOT))}
    audit_path.write_text(json.dumps(audit, indent=2)+'\n')
    print(json.dumps({'csv': str(out), 'reasoning': str(note), 'audit': str(audit_path), 'validation': check, 'evidence': ev,
                      'factors': {m: {k: model['quantiles'][m]['underreporting_factor'][i] for k, i in [('lo90', 0), ('median', 9), ('hi90', 18)]} for m in COLS},
                      'equivalents': equivalents, 'sensitivities': sensitivities, 'feasible_mass': model['feasible_mass']}, indent=2))


if __name__ == '__main__':
    main()
