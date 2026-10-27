"""Deterministic population-level eventual-ascertainment scenario nowcast.

Run from repository root with Python 3; standard library only. No network use.
All epidemiological assumptions are named in PARAMETERS and the generated note.
The previous posterior is reconstructed for comparison, never reused as a prior.
"""
import csv
import hashlib
import itertools
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PARAMETERS = {
    'death_reporting_prior_median': 0.64,
    'death_reporting_logit_sd': 1.05,
    'true_cfr_scenarios': [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50], [0.50, 0.20], [0.55, 0.05]],
    'recency_window_days': [[7, 0.25], [14, 0.50], [21, 0.25]],
    'recent_outcome_unrealized_share': [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    'relative_notification_fraction': [[0.85, 0.20], [1.0, 0.60], [1 / 0.85, 0.20]],
    'new_qualitative_evidence_logit_shift': 0.0,
    'input_independence': True,
    'feasibility_rule': 'condition_on_case_reporting_at_most_one',
    'recent_case_proxy': 'last_nonmissing_reported_cumulative_at_or_before_boundary_no_interpolation',
    'cohort_assumption': 'approximately_stable_cumulative_capture_across_contributing_cohorts',
    'older_outcomes_realized': True,
    'bisection_iterations': 70,
    'sensitivity_death_medians': [0.50, 0.80],
    'sensitivity_fixed_cfr': [0.30, 0.50],
    'sensitivity_notification_support': [0.70, 1.0, 1 / 0.70],
}
SOURCES = [
    {'id': 'historical_cfr', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602', 'published': '2026-05-16', 'use': 'Historical reported BDBV CFR approximately 30%-50%; no current counts used.'},
    {'id': 'cfr_method', 'url': 'https://www.bmj.com/content/350/bmj.h1115', 'published': '2015-03-16', 'use': 'Atkins et al.: severity selection, unequal reporting and outcome/notification timing bias aggregate CFR. No numeric estimates imported.'},
    {'id': 'surveillance', 'url': 'https://www.afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo', 'published': '2026-09-30', 'use': 'Qualitative surveillance improvement alongside access, resource and trust barriers.'},
    {'id': 'previous_contacts', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619', 'published': '2026-10-08', 'use': 'Qualitative contact-follow-up shortfalls; no web counts or rates used.'},
    {'id': 'new_surveillance', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622', 'published': '2026-10-23', 'use': 'Continued community deaths and contact-follow-up shortfalls, ongoing response expansion and funding constraints; qualitative only.'},
    {'id': 'new_trust', 'url': 'https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-response-disinformation-kills-care-saves-lives', 'published': '2026-10-26', 'use': 'Distrust can deter care seeking; community engagement can improve access. No individual clinical narrative or counts used.'},
]
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + QCOLS
PROBS = [i / 20 for i in range(1, 20)]
QUANTITIES = ['reporting_rate', 'underreporting_rate', 'underreporting_factor']
COL = {'cases': 'national_cumulative_confirmed_cases', 'deaths': 'national_cumulative_confirmed_deaths'}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_series():
    with SERIES.open() as f:
        rows = sorted((r for r in csv.DictReader(f) if r['nom'] == 'DRC'), key=lambda r: r['date'])
    assert len({r['date'] for r in rows}) == len(rows)
    return rows


def latest(rows, column, boundary):
    found = [r for r in rows if r['date'] <= boundary and r[column].strip()]
    r = found[-1]
    return {'date': r['date'], 'value': int(r[column])}


def evidence(rows, cutoff_date):
    eligible = [r for r in rows if r['date'] <= cutoff_date and any(r[c].strip() for c in COL.values())]
    anchor_date = eligible[-1]['date']
    a = {m: latest(rows, c, anchor_date) for m, c in COL.items()}
    for m in COL:
        assert a[m]['value'] > 0
    recent = {}
    for window, _ in PARAMETERS['recency_window_days']:
        boundary = (date.fromisoformat(anchor_date) - timedelta(days=window)).isoformat()
        old = latest(rows, COL['cases'], boundary)
        increment = a['cases']['value'] - old['value']
        assert increment >= 0
        recent[str(window)] = {'boundary': boundary, 'base': old, 'increment': increment, 'share': increment / a['cases']['value']}
    extras = {c: latest(rows, c, anchor_date) for c in rows[0] if c.startswith('national') and c not in COL.values()}
    return {'anchor_date': anchor_date, 'anchors': a, 'observed_cfr': a['deaths']['value'] / a['cases']['value'], 'recent': recent, 'extras': extras}


def model(e, overrides=None):
    p = dict(PARAMETERS)
    p.update(overrides or {})
    med = p['death_reporting_prior_median']
    normal = NormalDist(math.log(med / (1 - med)) + p['new_qualitative_evidence_logit_shift'], p['death_reporting_logit_sd'])

    def g(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        return normal.cdf(math.log(x / (1 - x)))

    components = []
    for (f, wf), (window, ww), (u, wu), (h, wh) in itertools.product(p['true_cfr_scenarios'], p['recency_window_days'], p['recent_outcome_unrealized_share'], p['relative_notification_fraction']):
        maturity = 1 - u * e['recent'][str(window)]['share']
        k = f * maturity * h / e['observed_cfr']
        cap = min(1.0, 1.0 / k)
        components.append({'f': f, 'window': window, 'u': u, 'h': h, 'maturity': maturity, 'k': k, 'weight': wf * ww * wu * wh, 'cap': cap})
    assert abs(sum(c['weight'] for c in components) - 1) < 1e-12
    z = sum(c['weight'] * g(c['cap']) for c in components)

    def cdf(x, metric):
        return sum(c['weight'] * g(min(c['cap'], x / c['k'] if metric == 'cases' else x)) for c in components) / z

    rates = {}
    values = {}
    for metric in COL:
        qs = []
        for prob in PROBS:
            lo, hi = 0.0, 1.0
            for _ in range(p['bisection_iterations']):
                mid = (lo + hi) / 2
                if cdf(mid, metric) < prob:
                    lo = mid
                else:
                    hi = mid
            qs.append((lo + hi) / 2)
        rates[metric] = qs
        values[metric] = {
            'reporting_rate': qs,
            'underreporting_rate': [1 - q for q in reversed(qs)],
            'underreporting_factor': [1 / q for q in reversed(qs)],
        }
    return {'normalization': z, 'excluded_mass': 1 - z, 'components': components, 'quantiles': values}


def formatted_rows(forecast_date, e, result):
    out = []
    for metric in COL:
        for quantity in QUANTITIES:
            digits = 2 if quantity == 'underreporting_factor' else 3
            row = dict(zip(HEADER[:5], [forecast_date, e['anchor_date'], 'DRC', metric, quantity]))
            row.update({name: f'{x:.{digits}f}' for name, x in zip(QCOLS, result['quantiles'][metric][quantity])})
            out.append(row)
    return out


def validate(rows, e, result, forecast_date):
    assert len(rows) == 6 and list(rows[0]) == HEADER
    assert rows == formatted_rows(forecast_date, e, result)
    for row in rows:
        vals = [float(row[c]) for c in QCOLS]
        assert vals == sorted(vals)
        quantity = row['quantity']
        if quantity == 'reporting_rate':
            assert all(0 < x <= 1 for x in vals)
        elif quantity == 'underreporting_rate':
            assert all(0 <= x < 1 for x in vals)
        else:
            assert all(x >= 1 for x in vals)
    for metric in COL:
        q = result['quantiles'][metric]
        byq = {r['quantity']: r for r in rows if r['metric'] == metric}
        for i, col in enumerate(QCOLS):
            r = q['reporting_rate'][18 - i]
            assert abs(q['underreporting_rate'][i] - (1 - r)) < 1e-12
            assert abs(q['underreporting_factor'][i] - 1 / r) < 1e-12
            displayed_r = float(byq['reporting_rate'][QCOLS[18 - i]])
            displayed_u = float(byq['underreporting_rate'][col])
            displayed_f = float(byq['underreporting_factor'][col])
            assert abs(displayed_u - (1 - displayed_r)) <= 0.00100000001
            # Reciprocal bins overlap after allowing both rate and factor rounding.
            assert displayed_f + 0.00500000001 >= 1 / min(1, displayed_r + 0.0005)
            assert displayed_f - 0.00500000001 <= 1 / max(1e-15, displayed_r - 0.0005)
    return {'passed': True, 'rows': 6, 'numeric_cells': 114, 'header_exact': True, 'bounds_ordered': True, 'domains_valid': True, 'all_transforms_coherent_within_rounding': True, 'every_cell_reproduced': True}


def sensitivities(e):
    configs = [('Main', {})]
    configs += [('Equal notification fractions', {'relative_notification_fraction': [[1, 1]]}),
                ('Mature outcomes and equal notifications', {'relative_notification_fraction': [[1, 1]], 'recent_outcome_unrealized_share': [[0, 1]]})]
    configs += [(f'Death prior median {x:.2f}', {'death_reporting_prior_median': x}) for x in PARAMETERS['sensitivity_death_medians']]
    configs += [(f'Fixed true CFR {x:.2f}', {'true_cfr_scenarios': [[x, 1]]}) for x in PARAMETERS['sensitivity_fixed_cfr']]
    configs += [('Wider relative notification uncertainty', {'relative_notification_fraction': [[v, w] for v, (_, w) in zip(PARAMETERS['sensitivity_notification_support'], PARAMETERS['relative_notification_fraction'])]})]
    out = []
    for name, changes in configs:
        q = model(e, changes)['quantiles']
        out.append({'name': name, 'overrides': changes, **{m: q[m]['underreporting_factor'][9] for m in COL}})
    return out


def main():
    runtime = json.loads((ROOT / 'run-context.json').read_text())
    forecast_date = runtime['forecast_date']
    cutoff = runtime['issue_time_utc']
    assert forecast_date == '2026-10-27' and cutoff == '2026-10-27T00:39:54Z'
    assert json.loads((ROOT / 'bundle-metadata.json').read_text())['available_at'] == cutoff
    for source in SOURCES:
        assert date.fromisoformat(source['published']) <= datetime.fromisoformat(cutoff.replace('Z', '+00:00')).date()
    series = read_series()
    e = evidence(series, cutoff[:10])
    result = model(e)
    rows = formatted_rows(forecast_date, e, result)
    validation = validate(rows, e, result, forecast_date)
    prior_note = sorted((ROOT / 'reasoning').glob('*_underreporting-full*.md'))[-1]
    prior_csv = sorted((ROOT / 'prior_forecasts/underreporting').glob('*_full*.csv'))[-1]
    # Select original previous-date note on reruns, never today's generated note.
    prior_notes = [p for p in (ROOT / 'reasoning').glob('*_underreporting-full*.md') if p.name[:10] < forecast_date]
    prior_note = sorted(prior_notes)[-1]
    with prior_csv.open() as f:
        prior_rows = list(csv.DictReader(f))
    pe = evidence(series, prior_rows[0]['anchor_date'])
    presult = model(pe)
    reconstructed = formatted_rows(prior_rows[0]['forecast_date'], pe, presult)
    assert reconstructed == prior_rows, 'Mounted prior cannot be reproduced from retained assumptions'
    prior = {'reasoning_path': str(prior_note.relative_to(ROOT)), 'csv_path': str(prior_csv.relative_to(ROOT)), 'all_114_cells_reproduced': True, 'evidence': pe, 'result': presult}
    corrected = {m: [e['anchors'][m]['value'] * result['quantiles'][m]['underreporting_factor'][i] for i in (0, 9, 18)] for m in COL}
    outdir = ROOT / 'forecasts/underreporting'
    outdir.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        suffix = '' if n == 1 else f'_v{n}'
        paths = {
            'csv': outdir / f'{forecast_date}_full{suffix}.csv',
            'reasoning': ROOT / 'reasoning' / f'{forecast_date}_underreporting-full{suffix}.md',
            'audit': ROOT / 'reasoning/code' / f'{forecast_date}_underreporting-audit{suffix}.json',
        }
        if not any(p.exists() for p in paths.values()):
            break
        n += 1
    audit = {'runtime': runtime, 'parameters': PARAMETERS, 'sources': [{**s, 'accessed': forecast_date} for s in SOURCES], 'evidence': e, 'result': result, 'prior': prior, 'corrected_notification_equivalents_lo90_median_hi90': corrected, 'sensitivity': sensitivities(e), 'validation': validation, 'paths': {k: str(p.relative_to(ROOT)) for k, p in paths.items()}}
    template = ROOT / 'reasoning/code/underreporting_reasoning_2026-10-27.template.md'
    inputs = [SERIES, ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json', ROOT / 'run-context.json', ROOT / 'bundle-metadata.json', prior_note, prior_csv, Path(__file__), template, ROOT / 'reasoning/code/validate_underreporting_2026-10-27.py']
    audit['input_sha256'] = {str(p.relative_to(ROOT)): digest(p) for p in inputs}
    with paths['csv'].open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    replacements = render_values(audit)
    note = template.read_text()
    for key, value in replacements.items():
        note = note.replace('{{' + key + '}}', str(value))
    assert '{{' not in note
    with paths['reasoning'].open('x') as f:
        f.write(note)
    audit['output_sha256'] = {k: digest(paths[k]) for k in ['csv', 'reasoning']}
    with paths['audit'].open('x') as f:
        json.dump(audit, f, indent=2)
        f.write('\n')
    print(json.dumps({'paths': audit['paths'], 'anchor': e, 'results': {m: {q: [v[0], v[9], v[18]] for q, v in result['quantiles'][m].items()} for m in COL}, 'validation': validation}, indent=2))


def render_values(a):
    e, pe, q = a['evidence'], a['prior']['evidence'], a['result']['quantiles']
    c, d = (e['anchors'][m]['value'] for m in COL)
    maturity = 1 - 0.5 * e['recent']['14']['share']
    table = []
    for m in COL:
        cells = []
        for quantity in QUANTITIES:
            v = q[m][quantity]
            digits = 2 if quantity.endswith('factor') else 3
            cells.append(f'{v[9]:.{digits}f} ({v[0]:.{digits}f}–{v[18]:.{digits}f})')
        table.append('| ' + m.capitalize() + ' | ' + ' | '.join(cells) + ' |')
    recent_table = []
    for w, v in e['recent'].items():
        recent_table.append(f"| {w} | {v['boundary']} | {v['base']['date']} | {c:,} − {v['base']['value']:,} = {v['increment']:,} | {v['share']:.9f} |")
    comparison = []
    for m in COL:
        old = a['prior']['result']['quantiles'][m]['underreporting_factor']
        new = q[m]['underreporting_factor']
        comparison.append(f"| {m.capitalize()} | {old[9]:.2f} ({old[0]:.2f}–{old[18]:.2f}) | {new[9]:.2f} ({new[0]:.2f}–{new[18]:.2f}) |")
    corrected = []
    for m in COL:
        lo, med, hi = a['corrected_notification_equivalents_lo90_median_hi90'][m]
        corrected.append(f'{m}: {med:,.0f} ({lo:,.0f}–{hi:,.0f})')
    sources = '\n'.join(f"- [{s['id']}]({s['url']}), published {s['published']}; accessed {s['accessed']}. {s['use']}" for s in a['sources'])
    return {
        'CSV_PATH': a['paths']['csv'], 'AUDIT_PATH': a['paths']['audit'], 'ANCHOR_DATE': e['anchor_date'],
        'CASES': f'{c:,}', 'DEATHS': f'{d:,}', 'CFR': f"{e['observed_cfr']:.9f}", 'CFR_PCT': f"{100*e['observed_cfr']:.4f}",
        'CASE_UNDER_PCT': f"{100*q['cases']['underreporting_rate'][9]:.1f}", 'DEATH_UNDER_PCT': f"{100*q['deaths']['underreporting_rate'][9]:.1f}",
        'RECENT_TABLE': '\n'.join(recent_table), 'MATURITY': f'{maturity:.9f}',
        'MATURITY_MIN': f"{min(x['maturity'] for x in a['result']['components']):.9f}", 'MATURITY_MAX': f"{max(x['maturity'] for x in a['result']['components']):.9f}",
        'RELATIVE_BASE': f"{0.4/e['observed_cfr']:.6f}", 'RELATIVE_CENTRAL': f"{0.4*maturity/e['observed_cfr']:.6f}", 'CENTRAL_RC': f"{0.64*0.4*maturity/e['observed_cfr']:.6f}",
        'NORMALIZATION': f"{a['result']['normalization']:.15f}", 'EXCLUDED_PERCENT': f"{100*a['result']['excluded_mass']:.4f}",
        'RESULTS_TABLE': '\n'.join(table), 'CORRECTED': '; '.join(corrected), 'SOURCES': sources,
        'SENSITIVITY_TABLE': '\n'.join(f"| {s['name']} | {s['cases']:.2f} | {s['deaths']:.2f} |" for s in a['sensitivity']),
        'PRIOR_NOTE': a['prior']['reasoning_path'], 'PRIOR_CSV': a['prior']['csv_path'], 'PRIOR_ANCHOR': pe['anchor_date'],
        'PRIOR_CASES': f"{pe['anchors']['cases']['value']:,}", 'PRIOR_DEATHS': f"{pe['anchors']['deaths']['value']:,}",
        'CASE_INCREMENT': c-pe['anchors']['cases']['value'], 'DEATH_INCREMENT': d-pe['anchors']['deaths']['value'],
        'ANCHOR_DAYS': (date.fromisoformat(e['anchor_date'])-date.fromisoformat(pe['anchor_date'])).days,
        'PRIOR_CFR_PCT': f"{100*pe['observed_cfr']:.4f}", 'CFR_CHANGE_PP': f"{100*(e['observed_cfr']-pe['observed_cfr']):+.4f}",
        'PRIOR_COMPARISON': '\n'.join(comparison),
        'ISOLATION_RATIO': f'{100*1008/c:.3f}', 'RESIDUAL': f'{c-d-2670:,}', 'OUTCOME_RATIO': f'{100*d/(d+2670):.3f}',
    }


if __name__ == '__main__':
    main()
