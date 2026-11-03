"""DRC permanent under-ascertainment nowcast; Python 3 standard library only.

Run from repository root. No network, biological methods, or delay fitting.
Numerical outputs are inverse-beta quantiles, never hand-entered forecasts.
"""
import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNTIME = json.loads((ROOT / 'run-context.json').read_text())
DATE = RUNTIME['forecast_date']
CUTOFF = RUNTIME['issue_time_utc']
assert DATE == '2026-11-03' and CUTOFF == '2026-11-03T00:50:55Z'
SERIES = 'data/processed/DRC_numerical_data_daily.csv'
PRIOR_REASONING = 'reasoning/2026-10-27_underreporting-full.md'
PRIOR_CSV = 'prior_forecasts/underreporting/2026-10-27_full.csv'

# Elicited means and width controls, not sample sizes or measured capture rates.
# Retaining the prior requires a new evidence review, documented in SIGNAL_JUDGMENTS.
PARAMETERS = {
    'cases': {'prior_mean': .41, 'concentration': 9.0},
    'deaths': {'prior_mean': .51, 'concentration': 8.0},
}
SIGNAL_JUDGMENTS = {
    'cfr_relative_ascertainment': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'Stable apparent CFR; timing-sensitive relative coherence check only.'},
    'contacts_and_alerts': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'Follow-up approximately stable; selective alert improvement does not measure eventual capture.'},
    'community_deaths_and_burial_failures': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'Community-death share is stale; new explicit burial failures lack unique BDBV denominators and final dispositions.'},
    'access_and_trust': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'New local strikes and funding gaps reinforce existing concerns; national cumulative impact unidentified.'},
    'pending_and_reconciled_reports': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'Pending work and recovered records are not permanent omissions; do not add a delay penalty.'},
    'geography_and_free_care': {
        'cases_delta': 0.0, 'deaths_delta': 0.0,
        'reason': 'Heterogeneity and earlier access support remain relevant, with no measured national ascertainment effect.'},
}
SENSITIVITY = {
    'historical_reported_cfr_benchmark': [.30, .50],
    'onset_cohort_fatal_outcome_maturity': [1.0, .95, .90],
    'relative_late_completion_deaths_over_cases': [.90, 1.0, 1.10],
    'elicited_mean_shifts': [-.03, .03],
    'concentration_scale_stress': .5,
}
WEB_CONTEXT = [
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606',
     'published': '2026-06-08', 'retrieved': DATE,
     'used': 'Historical reported BDBV CFRs 30% and 50% only; no current-outbreak web counts.'},
    {'url': 'https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161',
     'published': '2018-01-22', 'retrieved': DATE,
     'used': 'Reporting heterogeneity and summarized historical reporting estimates 0.33–0.83; qualitative width context only.'},
]


def beta_cdf(x, a, b):
    """Regularized incomplete beta using a convergent continued fraction."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    if x > (a + 1) / (a + b + 2):
        return 1 - beta_cdf(1 - x, b, a)
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1, a - 1
    c = 1.0
    d = 1 - qab * x / qap
    d = 1 / (d if abs(d) >= tiny else tiny)
    h = d
    for m in range(1, 10001):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        c = 1 + aa / c
        d = 1 / (d if abs(d) >= tiny else tiny)
        c = c if abs(c) >= tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        c = 1 + aa / c
        d = 1 / (d if abs(d) >= tiny else tiny)
        c = c if abs(c) >= tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1) < 3e-14:
            break
    else:
        raise ArithmeticError('Beta continued fraction failed to converge')
    logterm = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    logterm += a * math.log(x) + b * math.log1p(-x)
    return math.exp(logterm) * h / a


def beta_ppf(p, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(64):
        mid = (lo + hi) / 2
        if beta_cdf(mid, a, b) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def load_summary(name):
    return json.loads((ROOT / f'data/{name}-summaries/{name}_summary.json').read_text())


def latest_value(rows, column, date):
    r = max((r for r in rows if r['date'] <= date and r[column]), key=lambda r: r['date'])
    return int(r[column]), r['date']


def main():
    rows = list(csv.DictReader((ROOT / SERIES).open()))
    rows = [r for r in rows if r['nom'] == 'DRC' and r['date'] <= CUTOFF[:10]]
    cols = {m: f'national_cumulative_confirmed_{m}' for m in PARAMETERS}
    anchor_date = max(r['date'] for r in rows if any(r[c] for c in cols.values()))
    anchors = {m: latest_value(rows, c, anchor_date) for m, c in cols.items()}
    counts = {m: v[0] for m, v in anchors.items()}
    prior_rows = list(csv.DictReader((ROOT / PRIOR_CSV).open()))
    prior_anchor = prior_rows[0]['anchor_date']
    prior_counts = {m: latest_value(rows, c, prior_anchor)[0] for m, c in cols.items()}
    summaries = {n: load_summary(n) for n in ['context', 'npi', 'pharma', 'spread']}
    history_maxima = {
        n: max(h['date_report'] for d in a for h in d.get('report_history', []) if h.get('date_report'))
        for n, a in summaries.items()
    }
    assert all(d < CUTOFF[:10] for d in history_maxima.values())

    # These parsers extract population surveillance facts only, not intervention details.
    contact_text = summaries['npi'][3]['npi_description']
    contact_matches = re.findall(
        r'On (\d+) October 2026, (?:contact follow-up reached )?([\d,]+) of ([\d,]+) contacts', contact_text)
    contacts = {f'2026-10-{int(d):02d}': [int(n.replace(',', '')), int(z.replace(',', ''))]
                for d, n, z in contact_matches}
    assert anchor_date in contacts and prior_anchor in contacts
    cn, cd = contacts[anchor_date]
    pn, pd = contacts[prior_anchor]
    recent = {d: v for d, v in contacts.items() if prior_anchor < d <= anchor_date}
    burial_text = summaries['npi'][4]['npi_description']
    assert '16 failed burial interventions' in burial_text and '72 requests' in burial_text
    # Indexed observations; these are alert episodes, not counts of true BDBV deaths.
    burial_observations = {'new_failures': 16, 'new_requests': 72,
                           'prior_failures': [21, 22, 23, 22], 'prior_requests': [115, 86, 87, 78]}
    alerts_text = summaries['context'][134]['context_description']
    for token in ['56.0%', '364 of 650', '63.4%', '78.5%']:
        assert token in alerts_text
    observations = {
        'community_alert_percentages_selected_days': {'2026-10-27': 56.0, '2026-10-30': 63.4, '2026-10-31': 78.5},
        'investigation_percentages': {'2026-10-25': 57.0, '2026-10-26': 95.9,
                                     '2026-10-28': 98.4, '2026-10-29': 99.0, '2026-10-30': 78.7},
        'community_death_share_latest': .611,
        'community_death_share_previous_week': .674,
        'community_death_observation_week': '2026-10-12/2026-10-18',
        'contacts': contacts,
        'burial_episode_counts': burial_observations,
    }
    recovered, recovered_date = latest_value(rows, 'national_cumulative_recovered_cases', anchor_date)
    cfr = counts['deaths'] / counts['cases']
    previous_cfr = prior_counts['deaths'] / prior_counts['cases']
    diagnostics = {
        'apparent_cfr': cfr, 'prior_cfr': previous_cfr,
        'cfr_change_percentage_points': 100 * (cfr - previous_cfr),
        'reported_increments': {m: counts[m] - prior_counts[m] for m in counts},
        'recorded_recoveries': recovered, 'recorded_recovery_date': recovered_date,
        'unresolved_records': counts['cases'] - counts['deaths'] - recovered,
        'latest_followup': cn / cd, 'prior_followup': pn / pd,
        'followup_change_percentage_points': 100 * (cn / cd - pn / pd),
        'recent_followup_contact_day_ratio': sum(v[0] for v in recent.values()) / sum(v[1] for v in recent.values()),
        'burial_failure_episode_fraction_new': 16 / 72,
        'burial_failure_episode_fraction_prior': sum(burial_observations['prior_failures']) / sum(burial_observations['prior_requests']),
        'benchmark_relative_case_over_death_reporting': [x / cfr for x in SENSITIVITY['historical_reported_cfr_benchmark']],
        'latest_suspected_fields': {c: latest_value(rows, c, anchor_date) for c in [
            'national_cumulative_suspected_cases', 'national_cumulative_suspected_deaths', 'national_suspected_cases_in_isolation']},
    }
    labels = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
    probabilities = [i / 20 for i in range(1, 20)]
    header = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + labels
    quantiles, fitted, output = {}, {}, []
    for metric, par in PARAMETERS.items():
        shift = sum(j[metric + '_delta'] for j in SIGNAL_JUDGMENTS.values())
        mu, k = par['prior_mean'] + shift, par['concentration']
        a, b = mu * k, (1 - mu) * k
        fitted[metric] = {'mean': mu, 'net_evidence_shift': shift, 'concentration': k, 'alpha': a, 'beta': b}
        q = [beta_ppf(p, a, b) for p in probabilities]
        quantiles[metric] = {'reporting_rate': q, 'underreporting_rate': [1 - x for x in q[::-1]],
                             'underreporting_factor': [1 / x for x in q[::-1]]}
        for quantity, values in quantiles[metric].items():
            assert values == sorted(values)
            assert all((0 < x <= 1 if quantity == 'reporting_rate' else
                        0 <= x < 1 if quantity == 'underreporting_rate' else x >= 1) for x in values)
            digits = 2 if quantity == 'underreporting_factor' else 3
            output.append([DATE, anchor_date, 'DRC', metric, quantity] + [f'{x:.{digits}f}' for x in values])
    assert len(header) == 24 and len(output) == 6
    # Marginal median arithmetic is a plausibility check, not a joint posterior CFR.
    corrected_ratio = cfr * quantiles['cases']['reporting_rate'][9] / quantiles['deaths']['reporting_rate'][9]
    diagnostics['median_rate_corrected_ratio'] = corrected_ratio
    diagnostics['cfr_timing_scenarios'] = [
        {'maturity': m, 'relative_late_completion': l, 'illustrative_cfr': corrected_ratio * l / m}
        for m in SENSITIVITY['onset_cohort_fatal_outcome_maturity']
        for l in SENSITIVITY['relative_late_completion_deaths_over_cases']]
    diagnostics['center_sensitivity_median_factors'] = {
        metric: [1 / beta_ppf(.5, (par['mean'] + s) * par['concentration'],
                             (1 - par['mean'] - s) * par['concentration'])
                 for s in SENSITIVITY['elicited_mean_shifts']]
        for metric, par in fitted.items()}
    diagnostics['half_concentration_factor_90_intervals'] = {
        metric: [1 / beta_ppf(p, par['alpha'] * SENSITIVITY['concentration_scale_stress'],
                             par['beta'] * SENSITIVITY['concentration_scale_stress']) for p in [.95, .05]]
        for metric, par in fitted.items()}
    diagnostics['anchor_scaled_totals'] = {
        metric: {label: counts[metric] * quantiles[metric]['underreporting_factor'][i]
                 for label, i in [('lo90', 0), ('median', 9), ('hi90', 18)]}
        for metric in counts}
    suffix = ''
    version = 1
    while True:
        csv_path = ROOT / f'forecasts/underreporting/{DATE}_full{suffix}.csv'
        md_path = ROOT / f'reasoning/{DATE}_underreporting-full{suffix}.md'
        audit_path = ROOT / f'reasoning/code/{DATE}_underreporting-audit{suffix}.json'
        if not any(p.exists() for p in [csv_path, md_path, audit_path]):
            break
        version += 1
        suffix = f'_v{version}'
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(output)
    input_paths = [SERIES, PRIOR_REASONING, PRIOR_CSV, 'run-context.json', 'bundle-metadata.json',
                   'data/processed/DRC_numerical_data_daily_metadata.json']
    input_paths += [f'data/{n}-summaries/{n}_summary.json' for n in summaries]
    input_paths += ['data/context-summaries/screened_reports.json']
    audit = {'runtime': RUNTIME, 'anchor_date': anchor_date, 'anchors': anchors,
             'prior_anchor_date': prior_anchor, 'prior_counts': prior_counts,
             'parameters': PARAMETERS, 'signal_judgments': SIGNAL_JUDGMENTS, 'fitted': fitted,
             'sensitivity_parameters': SENSITIVITY, 'web_context': WEB_CONTEXT,
             'observations': observations, 'diagnostics': diagnostics,
             'summary_history_maxima': history_maxima, 'probabilities': probabilities,
             'quantile_labels': labels, 'full_precision_quantiles': quantiles,
             'input_sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in input_paths},
             'csv_path': str(csv_path.relative_to(ROOT)), 'reasoning_path': str(md_path.relative_to(ROOT))}
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    template = (ROOT / 'reasoning/code/2026-11-03_underreporting_template.md').read_text()
    result_lines = []
    for metric in counts:
        q = quantiles[metric]
        r, u, f = [q[k] for k in ['reporting_rate', 'underreporting_rate', 'underreporting_factor']]
        totals = diagnostics['anchor_scaled_totals'][metric]
        result_lines.append(f'| {metric} | {r[9]:.3f} ({r[0]:.3f}–{r[-1]:.3f}) | '
                            f'{u[9]:.3f} ({u[0]:.3f}–{u[-1]:.3f}) | {f[9]:.2f} ({f[0]:.2f}–{f[-1]:.2f}) | '
                            f'{totals["median"]:,.0f} ({totals["lo90"]:,.0f}–{totals["hi90"]:,.0f}) |')
    substitutions = {
        'CSV_PATH': str(csv_path.relative_to(ROOT)), 'AUDIT_NAME': audit_path.name,
        'ANCHOR_DATE': anchor_date, 'CASES': f'{counts["cases"]:,}', 'DEATHS': f'{counts["deaths"]:,}',
        'CFR': f'{100*cfr:.3f}', 'PRIOR_CFR': f'{100*previous_cfr:.3f}',
        'CFR_CHANGE': f'{100*(cfr-previous_cfr):.3f}',
        'CASE_INCREMENT': str(diagnostics['reported_increments']['cases']),
        'DEATH_INCREMENT': str(diagnostics['reported_increments']['deaths']),
        'RECOVERED': f'{recovered:,}', 'UNRESOLVED': str(diagnostics['unresolved_records']),
        'UNRESOLVED_PERCENT': f'{100*diagnostics["unresolved_records"]/counts["cases"]:.2f}',
        'FOLLOWUP': f'{100*cn/cd:.2f}', 'PRIOR_FOLLOWUP': f'{100*pn/pd:.2f}',
        'FOLLOWUP_CHANGE': f'{diagnostics["followup_change_percentage_points"]:.2f}',
        'POOLED_FOLLOWUP': f'{100*diagnostics["recent_followup_contact_day_ratio"]:.2f}',
        'RELATIVE_LOW': f'{.3/cfr:.3f}', 'RELATIVE_HIGH': f'{.5/cfr:.3f}',
        'RESULT_TABLE': '\n'.join(result_lines),
        'CORRECTED_RATIO': f'{100*corrected_ratio:.2f}',
        'MATURITY_95': f'{100*corrected_ratio/.95:.2f}', 'MATURITY_90': f'{100*corrected_ratio/.9:.2f}',
        'TIMING_LOW': f'{100*corrected_ratio*.9:.2f}', 'TIMING_HIGH': f'{100*corrected_ratio*1.1/.9:.2f}',
        'SENSITIVITY_TEXT': '; '.join(f'{m}: {v[0]:.2f}/{v[1]:.2f}' for m,v in diagnostics['center_sensitivity_median_factors'].items()),
        'WIDTH_STRESS': '; '.join(f'{m}: {v[0]:.2f}–{v[1]:.2f}' for m,v in diagnostics['half_concentration_factor_90_intervals'].items()),
    }
    for k, v in substitutions.items():
        template = template.replace('{{' + k + '}}', v)
    assert '{{' not in template
    md_path.write_text(template)
    print(json.dumps({'csv': str(csv_path), 'reasoning': str(md_path), 'audit': str(audit_path),
                      'anchor_date': anchor_date, 'anchors': counts, 'results': result_lines}, indent=2))


if __name__ == '__main__':
    main()
