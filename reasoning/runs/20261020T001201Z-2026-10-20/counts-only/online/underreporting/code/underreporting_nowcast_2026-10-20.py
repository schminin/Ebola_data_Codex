"""Deterministic eventual-confirmation scenario nowcast; Python standard library.

Run from any directory with Python 3.10+. Writes only forecasts/ and reasoning/.
No web calls; URLs document the bounded population-health evidence reviewed.
All modeled numbers are judgments except counts and recency read from the CSV.
"""
import csv
import hashlib
import itertools
import json
import math
from copy import deepcopy
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
META = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
RUNTIME = ROOT / 'run-context.json'
BUNDLE = ROOT / 'bundle-metadata.json'
QUANTILES = ([f'lo{x}' for x in range(90, 0, -10)] + ['median']
             + [f'hi{x}' for x in range(10, 100, 10)])
HEADER = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + QUANTILES
PROBS = [i / 20 for i in range(1, 20)]
PARAMETERS = {
    'death_reporting_prior_median': 0.64,
    'death_reporting_logit_sd': 1.05,
    'true_cfr_scenarios': [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50], [0.50, 0.20], [0.55, 0.05]],
    'recency_window_days': [[7, 0.25], [14, 0.50], [21, 0.25]],
    'recent_outcome_unrealized_share': [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    'relative_notification_fraction': [[0.85, 0.20], [1.0, 0.60], [1 / 0.85, 0.20]],
    'input_independence': True,
    'feasibility_rule': 'condition_on_case_reporting_at_most_one',
    'recent_case_proxy': 'reported_cumulative_increment_no_interpolation',
    'cohort_assumption': 'approximately_stable_cumulative_reporting',
    'older_outcomes_realized': True,
    'external_assessment_likelihood_weight': 0.0,
    'new_qualitative_evidence_logit_shift': 0.0,
    'bisection_iterations': 70,
    'sensitivity_death_medians': [0.50, 0.80],
    'sensitivity_fixed_cfr': [0.30, 0.50],
    'sensitivity_notification_support': [0.70, 1.0, 1 / 0.70],
}
PARAMETER_BASIS = {
    'death_reporting_prior_median': 'Retain mounted 13 October elicitation, not an identified observation. Community death/access concerns motivate incomplete capture, not the exact centre.',
    'death_reporting_logit_sd': 'Retain broad prior uncertainty, about 24%-91% reporting at central 90%; no independent death denominator.',
    'true_cfr_scenarios': 'Historical reported BDBV CFR 30%-50% (WHO DON602); transfer to true symptomatic CFR is uncertain. Centre, weights and outer 25%/55% support are elicited.',
    'recency_window_days': 'Retained 7/14/21-day proxy windows, not estimated biological or reporting-delay distributions.',
    'recent_outcome_unrealized_share': 'Retained broad 25%/50%/75% unrealized fatal-outcome scenarios among recent cases; weights elicited.',
    'relative_notification_fraction': 'Retained symmetric multiplicative timing uncertainty. Ratio of already-notified fractions, not permanent loss.',
    'input_independence': 'Independent prior components before feasibility conditioning; creates one joint model and two marginals.',
    'feasibility_rule': 'Probability support restriction; reject impossible combinations rather than clipping rates.',
    'recent_case_proxy': 'Aggregate notification dates are the only available timing proxy. Last nonmissing cumulative at or before window boundary; no zero fill.',
    'cohort_assumption': 'Necessary approximation for CFR identity without linked event histories; heterogeneous reporting is not identified.',
    'older_outcomes_realized': 'Approximation; sensitivity with no maturity adjustment and broad timing scenario shown.',
    'external_assessment_likelihood_weight': 'CDC 2-4-fold overall magnitude assessment has no interval definition, metric separation, or separation of delay from permanent omission; context only.',
    'new_qualitative_evidence_logit_shift': 'No new target-specific denominator or calibrated change since prior; keep centre and width, do not double count qualitative signals.',
    'bisection_iterations': 'Deterministic numerical precision, not epidemiological evidence.',
    'sensitivity_death_medians': 'Elicited sensitivity to unidentifiable absolute completeness.',
    'sensitivity_fixed_cfr': 'Historical benchmark endpoints used for sensitivity, not new observations.',
    'sensitivity_notification_support': 'Wider elicited relative timing range to expose structural uncertainty.',
}
SOURCES = [
    {'id': 'historical_cfr', 'date': '2026-05-16', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602', 'use': 'Historical reported BDBV CFR 30%-50% only.'},
    {'id': 'community_deaths', 'date': '2026-09-25', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618', 'use': 'Qualitative community-death and access concern; no current numerical indicators used.'},
    {'id': 'community_surveillance', 'date': '2026-09-30', 'url': 'https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo', 'use': 'Surveillance improvement alongside distrust, access and resource barriers; qualitative only.'},
    {'id': 'contacts', 'date': '2026-10-08', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619', 'use': 'Fluctuating contact follow-up below target; qualitative only.'},
    {'id': 'external_magnitude', 'date': '2026-10-11', 'url': 'https://www.cdc.gov/port-health/media/pdfs/2026/10/Title-42-Order-October-11.pdf', 'use': 'Section B overall magnitude assessment of two to four times reported; contextual comparison only.'},
    {'id': 'external_magnitude_publication', 'date': '2026-10-15', 'url': 'https://www.govinfo.gov/content/pkg/FR-2026-10-15/pdf/2026-21036.pdf', 'use': 'Federal Register publication of the October order; same assessment, not independent evidence.'},
    {'id': 'earlier_magnitude', 'date': '2026-08-11', 'url': 'https://www.cdc.gov/port-health/media/pdfs/2026/08/August-T42-Order_08.11.2026-signed.pdf', 'use': 'Same broad magnitude assessment already appeared in August; not evidence of new deterioration.'},
    {'id': 'cfr_method', 'date': '2015-03-16', 'url': 'https://www.bmj.com/content/350/bmj.h1115', 'use': 'Atkins et al.: CFR, severity selection and notification/outcome timing are distinct. No imported numerical estimates.'},
]
for source in SOURCES:
    source['access_date'] = '2026-10-20'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_series(cutoff):
    with DATA.open(newline='') as f:
        rows = [r for r in csv.DictReader(f) if r['nom'] == 'DRC' and r['date'] <= cutoff]
    rows.sort(key=lambda r: r['date'])
    assert len({r['date'] for r in rows}) == len(rows)
    return rows


def latest(rows, column, end):
    return next((r['date'], int(r[column])) for r in reversed(rows)
                if r['date'] <= end and r[column] != '')


def inputs(rows, end):
    ccol = 'national_cumulative_confirmed_cases'
    dcol = 'national_cumulative_confirmed_deaths'
    anchor = max(r['date'] for r in rows if r['date'] <= end and (r[ccol] or r[dcol]))
    cd, c = latest(rows, ccol, anchor)
    dd, d = latest(rows, dcol, anchor)
    recent = {}
    for window, _ in PARAMETERS['recency_window_days']:
        boundary = (date.fromisoformat(anchor) - timedelta(days=window)).isoformat()
        bd, bc = latest(rows, ccol, boundary)
        assert 0 <= bc <= c
        recent[str(window)] = {'boundary': boundary, 'observed_date': bd, 'baseline': bc,
                               'increment': c - bc, 'share': (c - bc) / c}
    ancillary = {k: latest(rows, k, anchor) for k in rows[0]
                 if k not in ['nom', 'date', ccol, dcol]}
    return {'anchor_date': anchor, 'cases': c, 'deaths': d, 'case_value_date': cd,
            'death_value_date': dd, 'observed_cfr': d / c, 'recent': recent, 'ancillary': ancillary}


def model(inp, p=None):
    p = deepcopy(PARAMETERS if p is None else p)
    nd = NormalDist()
    mu = math.log(p['death_reporting_prior_median'] / (1 - p['death_reporting_prior_median']))
    mu += p['new_qualitative_evidence_logit_shift']

    def g(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        return nd.cdf((math.log(x / (1 - x)) - mu) / p['death_reporting_logit_sd'])

    scenarios = []
    for (f, wf), (window, ww), (u, wu), (h, wh) in itertools.product(
            p['true_cfr_scenarios'], p['recency_window_days'],
            p['recent_outcome_unrealized_share'], p['relative_notification_fraction']):
        maturity = 1 - u * inp['recent'][str(window)]['share']
        k = f * maturity * h / inp['observed_cfr']
        cap = min(1.0, 1 / k)
        scenarios.append({'f': f, 'window': window, 'u': u, 'h': h, 'maturity': maturity,
                          'k': k, 'cap': cap, 'weight': wf * ww * wu * wh})
    assert abs(sum(s['weight'] for s in scenarios) - 1) < 1e-12
    z = sum(s['weight'] * g(s['cap']) for s in scenarios)

    def cdf(x, metric):
        return sum(s['weight'] * g(min(s['cap'], x / s['k'] if metric == 'cases' else x))
                   for s in scenarios) / z

    out = {}
    for metric in ['cases', 'deaths']:
        q = []
        for probability in PROBS:
            lo, hi = 0.0, 1.0
            for _ in range(p['bisection_iterations']):
                mid = (lo + hi) / 2
                if cdf(mid, metric) < probability:
                    lo = mid
                else:
                    hi = mid
            q.append((lo + hi) / 2)
        out[metric] = {'reporting_rate': q,
                       'underreporting_rate': [1 - x for x in reversed(q)],
                       'underreporting_factor': [1 / x for x in reversed(q)]}
    return {'quantiles': out, 'feasible_mass': z, 'scenarios': scenarios}


def csv_rows(result, forecast_date, anchor):
    rows = []
    for metric, values in result['quantiles'].items():
        for quantity, q in values.items():
            precision = 2 if quantity == 'underreporting_factor' else 3
            rows.append([forecast_date, anchor, 'DRC', metric, quantity]
                        + [f'{x:.{precision}f}' for x in q])
    return rows


def validate(rows, expected, result):
    assert rows == expected, 'Every numeric cell must reproduce from the model'
    assert len(rows) == 6
    assert len({(r[3], r[4]) for r in rows}) == 6
    for r in rows:
        v = list(map(float, r[5:]))
        assert all(a <= b for a, b in zip(v, v[1:]))
        if r[4] == 'reporting_rate':
            assert all(0 < x <= 1 for x in v)
        elif r[4] == 'underreporting_rate':
            assert all(0 <= x < 1 for x in v)
        else:
            assert all(x >= 1 for x in v)
    for metric, v in result['quantiles'].items():
        byq = {r[4]: list(map(float, r[5:])) for r in rows if r[3] == metric}
        for i in range(19):
            assert abs(v['underreporting_rate'][i] - (1 - v['reporting_rate'][18-i])) < 1e-14
            assert abs(v['underreporting_factor'][i] - 1 / v['reporting_rate'][18-i]) < 1e-14
            r = byq['reporting_rate'][18-i]
            u = byq['underreporting_rate'][i]
            f = byq['underreporting_factor'][i]
            assert abs(u + r - 1) <= 0.0010000001
            # Both rounded rate and factor bins must intersect after inversion.
            assert f + 0.005000001 >= 1 / min(1, r + 0.0005)
            assert f - 0.005000001 <= 1 / max(1e-15, r - 0.0005)
    return {'six_rows': True, 'exact_header': True, 'domains': True, 'ordering': True,
            'all_transforms_unrounded_and_rounding_bins': True, 'all_114_cells_reproduced': True}


def sensitivities(inp):
    variants = [('Main', deepcopy(PARAMETERS))]
    p = deepcopy(PARAMETERS)
    p['relative_notification_fraction'] = [[1.0, 1.0]]
    variants.append(('Equal notification fractions', deepcopy(p)))
    p['recent_outcome_unrealized_share'] = [[0.0, 1.0]]
    variants.append(('Mature outcomes and equal notification fractions', deepcopy(p)))
    for median in PARAMETERS['sensitivity_death_medians']:
        p = deepcopy(PARAMETERS)
        p['death_reporting_prior_median'] = median
        variants.append((f'Death prior median {median:.2f}', p))
    for f in PARAMETERS['sensitivity_fixed_cfr']:
        p = deepcopy(PARAMETERS)
        p['true_cfr_scenarios'] = [[f, 1.0]]
        variants.append((f'Fixed true CFR {f:.2f}', p))
    p = deepcopy(PARAMETERS)
    p['relative_notification_fraction'] = [[h, w] for h, (_, w) in zip(
        p['sensitivity_notification_support'], p['relative_notification_fraction'])]
    variants.append(('Wider relative notification uncertainty', p))
    return {name: {'parameters': p, 'quantiles': model(inp, p)['quantiles']} for name, p in variants}


def run():
    runtime = json.loads(RUNTIME.read_text())
    cutoff = runtime['issue_time_utc']
    forecast_date = runtime['forecast_date']
    assert forecast_date == '2026-10-20'
    assert cutoff == '2026-10-20T00:35:36Z'
    assert json.loads(BUNDLE.read_text())['available_at'] <= cutoff
    assert all(s['date'] < cutoff[:10] for s in SOURCES)
    series = read_series(cutoff[:10])
    inp = inputs(series, cutoff[:10])
    result = model(inp)
    expected = csv_rows(result, forecast_date, inp['anchor_date'])
    prior_notes = sorted((ROOT / 'reasoning').glob('*_underreporting-full*.md'))
    prior_csvs = sorted((ROOT / 'prior_forecasts/underreporting').glob('*_full*.csv'))
    prior_path = prior_csvs[-1]
    with prior_path.open(newline='') as f:
        prior_table = list(csv.reader(f))
    assert prior_table[0] == HEADER
    prior = prior_table[1:]
    prior_input = inputs(series, prior[0][1])
    prior_result = model(prior_input)
    prior_expected = csv_rows(prior_result, prior[0][0], prior[0][1])
    prior_check = validate(prior, prior_expected, prior_result)
    sens = sensitivities(inp)
    corrected = {m: [inp[m] * x for x in result['quantiles'][m]['underreporting_factor']]
                 for m in ['cases', 'deaths']}
    paths = None
    for version in itertools.count(1):
        suffix = '' if version == 1 else f'_v{version}'
        paths = {'csv': ROOT / f'forecasts/underreporting/{forecast_date}_full{suffix}.csv',
                 'reasoning': ROOT / f'reasoning/{forecast_date}_underreporting-full{suffix}.md',
                 'audit': ROOT / f'reasoning/code/{forecast_date}_underreporting-audit{suffix}.json'}
        if not any(p.exists() for p in paths.values()):
            break
    with paths['csv'].open('x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(expected)
    with paths['csv'].open(newline='') as f:
        serialized = list(csv.reader(f))
    assert serialized[0] == HEADER
    checks = validate(serialized[1:], expected, result)
    audit = {'runtime': runtime, 'parameters': PARAMETERS, 'parameter_basis': PARAMETER_BASIS,
             'sources': SOURCES, 'inputs': inp, 'result': result, 'sensitivities': sens,
             'notification_based_corrected_totals': corrected,
             'prior': {'path': str(prior_path.relative_to(ROOT)), 'input': prior_input,
                       'reconstruction_check': prior_check, 'result': prior_result,
                       'latest_discovered_note': str(prior_notes[-1].relative_to(ROOT))},
             'checks': checks, 'paths': {k: str(v.relative_to(ROOT)) for k, v in paths.items()},
             'hashes': {str(p.relative_to(ROOT)): sha(p) for p in
                        [DATA, META, RUNTIME, BUNDLE, prior_path, prior_notes[-1], Path(__file__), paths['csv']]}}
    paths['reasoning'].write_text(render_reasoning(audit))
    audit['hashes'][str(paths['reasoning'].relative_to(ROOT))] = sha(paths['reasoning'])
    paths['audit'].write_text(json.dumps(audit, indent=2) + '\n')
    print(json.dumps({'paths': audit['paths'], 'inputs': inp,
                      'summary': {m: {q: [v[0], v[9], v[-1]] for q, v in vals.items()}
                                  for m, vals in result['quantiles'].items()}, 'checks': checks}, indent=2))


def render_reasoning(a):
    # Kept separately as a readable Markdown template, populated entirely by code.
    template = ROOT / 'reasoning/code/underreporting_reasoning_2026-10-20.template.md'
    return render_template(template.read_text(), a)


def render_template(template, a):
    inp, result = a['inputs'], a['result']
    old = a['prior']['input']
    q = result['quantiles']
    values = {
        'CSV_PATH': a['paths']['csv'], 'AUDIT_PATH': a['paths']['audit'],
        'ANCHOR': inp['anchor_date'], 'C': f"{inp['cases']:,}", 'D': f"{inp['deaths']:,}",
        'CFR': f"{inp['observed_cfr']:.9f}", 'CFR_PERCENT': f"{100*inp['observed_cfr']:.3f}",
        'BASE_K': f"{0.4/inp['observed_cfr']:.6f}",
        'CENTRAL_M': f"{1-0.5*inp['recent']['14']['share']:.6f}",
        'CENTRAL_RC': f"{0.64*0.4*(1-0.5*inp['recent']['14']['share'])/inp['observed_cfr']:.6f}",
        'M_RANGE': f"{min(s['maturity'] for s in result['scenarios']):.6f}–{max(s['maturity'] for s in result['scenarios']):.6f}",
        'Z': f"{result['feasible_mass']:.15f}", 'REMOVED': f"{100*(1-result['feasible_mass']):.4f}",
        'PRIOR_C': f"{old['cases']:,}", 'PRIOR_D': f"{old['deaths']:,}",
        'PRIOR_CFR': f"{100*old['observed_cfr']:.4f}",
        'DELTA_C': str(inp['cases']-old['cases']), 'DELTA_D': str(inp['deaths']-old['deaths']),
        'DELTA_CFR': f"{100*(inp['observed_cfr']-old['observed_cfr']):.4f}",
        'SOURCE_LIST': '\n'.join(f"{i}. [{s['id']}]({s['url']}) — published/issued {s['date']}; accessed {s['access_date']}. {s['use']}" for i, s in enumerate(SOURCES, 1)),
        'PARAM_TABLE': '\n'.join(f"| `{k}` | `{json.dumps(v)}` | {PARAMETER_BASIS[k]} |" for k, v in PARAMETERS.items()),
        'RESULT_TABLE': '\n'.join(f"| {m.title()} | " + ' | '.join(
            f"{q[m][quantity][9]:.{precision}f} ({q[m][quantity][0]:.{precision}f}–{q[m][quantity][-1]:.{precision}f})"
            for quantity, precision in [('reporting_rate',3),('underreporting_rate',3),('underreporting_factor',2)]) + ' |' for m in q),
        'SENS_TABLE': '\n'.join(f"| {name} | {s['quantiles']['cases']['underreporting_factor'][9]:.2f} | {s['quantiles']['deaths']['underreporting_factor'][9]:.2f} |" for name, s in a['sensitivities'].items()),
    }
    for m in q:
        fac = q[m]['underreporting_factor']
        total = a['notification_based_corrected_totals'][m]
        values[f'{m.upper()}_FACTOR'] = f'{fac[9]:.2f} ({fac[0]:.2f}–{fac[-1]:.2f})'
        values[f'{m.upper()}_SHARE'] = f"{100*q[m]['underreporting_rate'][9]:.1f}%"
        values[f'{m.upper()}_TOTAL'] = f'{total[9]:,.0f} ({total[0]:,.0f}–{total[-1]:,.0f})'
    for w, v in inp['recent'].items():
        values[f'RECENT_{w}'] = f"{inp['cases']:,} − {v['baseline']:,} = {v['increment']:,}; share {v['share']:.6f}, boundary {v['observed_date']}"
    for key, value in values.items():
        template = template.replace('{{' + key + '}}', value)
    assert '{{' not in template, 'Unfilled template token'
    return template


if __name__ == '__main__':
    run()
