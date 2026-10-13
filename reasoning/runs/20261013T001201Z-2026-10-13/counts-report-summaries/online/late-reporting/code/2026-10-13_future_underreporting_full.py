"""Population reporting-delay scenarios; Python standard library only.

Run from /work: python reasoning/code/2026-10-13_future_underreporting_full.py
No network access, biological methods, or clinical inputs. All outbreak counts
come from the frozen DRC numerical series. Existing outputs are never replaced.
The qualitative assessment is documented in the generated reasoning file;
delay parameters are elicited, not fitted to non-identifying report totals.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import sys
from datetime import date, datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve()
NUMERICAL = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-10-06_full.csv'
PRIOR_MD = ROOT / 'reasoning/2026-10-06_future-underreporting-full.md'
P = {
    'draws_per_metric': 100000,
    'seed': 20261013,
    'antithetic_normals': True,
    'week_days': 7,
    'horizons': 4,
    'fast_log_sd': 0.20,
    'slow_excess_log_sd': 0.30,
    'weight_logit_sd': 0.75,
    'weekly_drift_log_sd': 0.15,
    'drift_origin': '2026-09-29',
    'occurrence_growth_mean_per_day': 0.0,
    'occurrence_growth_sd_per_day': 0.04,
    'within_week_occurrence_family': 'continuous exponential trend',
    'delay_family': 'two-component exponential survival mixture',
    'cross_metric_dependence': 'independent; no joint cross-metric claims',
    'observation_gap_penalty': 0.0,
    'conditional_count_scale': 'latest partial-week report flow * 7 / elapsed calendar days',
    'sensitivity_common_scale_multipliers': [0.70, 1.0, 1.30],
    'median_identity_tolerance': 0.04,
    'quantile_method': 'linear interpolation at (n-1)*p',
    'decimal_places': 3,
    'metrics': {
        'cases': {'fast_center_days': 7.0, 'slow_center_days': 35.0,
                  'slow_weight_center': 0.20, 'shared_log_sd': 0.50},
        'deaths': {'fast_center_days': 10.0, 'slow_center_days': 42.0,
                   'slow_weight_center': 0.25, 'shared_log_sd': 0.60},
    },
}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [x / 100 for x in range(5, 100, 5)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QCOLS


def quantiles(values):
    vals = sorted(values)
    out = []
    for prob in PROBS:
        index = (len(vals) - 1) * prob
        low = int(index)
        high = min(low + 1, len(vals) - 1)
        out.append(vals[low] + (index - low) * (vals[high] - vals[low]))
    return out


def integral(x):
    """Integral exp(-x*a) da, a in [0, 7], stable near zero."""
    z = P['week_days'] * x
    if abs(z) < 1e-7:
        return P['week_days'] * (1 - z / 2 + z * z / 6 - z**3 / 24)
    return -math.expm1(-z) / x


def remaining(fast, slow, weight, growth):
    base = integral(growth)
    a = (1 - weight) * integral(growth + 1 / fast) / base
    b = weight * integral(growth + 1 / slow) / base
    return [a * math.exp(-P['week_days'] * k / fast)
            + b * math.exp(-P['week_days'] * k / slow)
            for k in range(P['horizons'] + 1)]


def simulate(metric, metric_index, drift_weeks):
    m = P['metrics'][metric]
    rng = random.Random(P['seed'] + metric_index)
    keys = [('unreported_this_week', 0)] + [
        (quantity, k) for quantity in ['late_report_fraction', 'still_unreported_fraction']
        for k in range(1, P['horizons'] + 1)]
    samples = {key: [] for key in keys}
    max_mass_error = 0.0
    max_cumulative_error = 0.0
    for _ in range(P['draws_per_metric'] // 2):
        z = [rng.gauss(0, 1) for _ in range(6)]
        for sign in [1, -1]:
            zs, zf, zl, zw, zd, zg = [sign * x for x in z]
            scale = m['shared_log_sd'] * zs + P['weekly_drift_log_sd'] * math.sqrt(drift_weeks) * zd
            fast = m['fast_center_days'] * math.exp(scale + P['fast_log_sd'] * zf)
            slow = fast + (m['slow_center_days'] - m['fast_center_days']) * math.exp(scale + P['slow_excess_log_sd'] * zl)
            w0 = m['slow_weight_center']
            weight = 1 / (1 + math.exp(-(math.log(w0 / (1 - w0)) + P['weight_logit_sd'] * zw)))
            growth = P['occurrence_growth_mean_per_day'] + P['occurrence_growth_sd_per_day'] * zg
            r = remaining(fast, slow, weight, growth)
            late = [r[k - 1] - r[k] for k in range(1, 5)]
            assert all(0 <= x <= 1 for x in r + late)
            assert all(r[k] <= r[k - 1] for k in range(1, 5))
            mass_error = abs(r[0] - sum(late) - r[4])
            cumulative_error = max(abs(r[k] - (r[0] - sum(late[:k]))) for k in range(1, 5))
            assert max(mass_error, cumulative_error) < 1e-12
            max_mass_error = max(max_mass_error, mass_error)
            max_cumulative_error = max(max_cumulative_error, cumulative_error)
            samples[('unreported_this_week', 0)].append(r[0])
            for k in range(1, 5):
                samples[('late_report_fraction', k)].append(late[k - 1])
                samples[('still_unreported_fraction', k)].append(r[k])
    q = {f'{quantity}:{k}': quantiles(values) for (quantity, k), values in samples.items()}
    for vals in q.values():
        assert len(vals) == 19 and all(0 <= x <= 1 for x in vals)
        assert vals == sorted(vals)
    for i in range(19):
        r = [q['unreported_this_week:0'][i]] + [q[f'still_unreported_fraction:{k}'][i] for k in range(1, 5)]
        assert all(r[k] <= r[k - 1] for k in range(1, 5))
    sensitivity = {}
    for factor in P['sensitivity_common_scale_multipliers']:
        r = remaining(m['fast_center_days'] * factor, m['slow_center_days'] * factor,
                      m['slow_weight_center'], P['occurrence_growth_mean_per_day'])
        sensitivity[str(factor)] = {'unreported_this_week': r[0], 'still_unreported_plus4': r[4]}
    return q, {'draws': P['draws_per_metric'], 'max_path_mass_error': max_mass_error,
               'max_path_cumulative_error': max_cumulative_error,
               'central_parameter_sensitivity': sensitivity}


def main():
    contract = json.loads((ROOT / 'run-context.json').read_text())
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    fd = date.fromisoformat(contract['forecast_date'])
    cutoff = datetime.fromisoformat(contract['issue_time_utc'].replace('Z', '+00:00'))
    assert datetime.fromisoformat(bundle['available_at'].replace('Z', '+00:00')) <= cutoff
    assert fd.isoformat() == '2026-10-13'
    week = fd - timedelta(days=(fd.weekday() + 1) % 7)
    start = week - timedelta(days=6)
    baseline = week - timedelta(days=7)
    drift_weeks = (fd - date.fromisoformat(P['drift_origin'])).days / 7
    raw = list(csv.DictReader(NUMERICAL.open()))
    data = [r for r in raw if r['nom'] == 'DRC' and date.fromisoformat(r['date']) <= cutoff.date()]
    series = {m: {r['date']: int(r[f'national_cumulative_confirmed_{m}']) for r in data
                  if r[f'national_cumulative_confirmed_{m}'] != ''} for m in P['metrics']}
    anchor_date = max(d for s in series.values() for d in s)
    anchor = {m: s[max(d for d in s if d <= anchor_date)] for m, s in series.items()}
    anchor_metric_dates = {m: max(d for d in s if d <= anchor_date) for m, s in series.items()}
    elapsed = (date.fromisoformat(anchor_date) - baseline).days
    assert 0 < elapsed <= 7
    audit = {'contract': contract, 'parameters': P, 'drift_weeks': drift_weeks,
             'anchor_date': anchor_date, 'anchors': anchor,
             'anchor_metric_dates': anchor_metric_dates,
             'current_week_ending': str(week), 'cohort_start': str(start),
             'python_version': sys.version, 'input_sha256': {}, 'metrics': {}}
    for p in [NUMERICAL, PRIOR_CSV, PRIOR_MD, ROOT / 'run-context.json', ROOT / 'bundle-metadata.json', SCRIPT]:
        audit['input_sha256'][str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
    rows = []
    for idx, (metric, s) in enumerate(series.items()):
        q, checks = simulate(metric, idx, drift_weeks)
        dates = sorted(s)
        observed_intervals = [{'from': a, 'to': b, 'calendar_days': (date.fromisoformat(b) - date.fromisoformat(a)).days,
                               'increment': s[b] - s[a]} for a, b in zip(dates, dates[1:])]
        windows = []
        for a, b in [('2026-09-13', '2026-09-20'), ('2026-09-20', '2026-09-27'),
                     ('2026-09-27', '2026-10-04'), ('2026-10-04', anchor_date)]:
            windows.append({'from_exclusive': a, 'to_inclusive': b,
                            'start_cumulative': s[a], 'end_cumulative': s[b], 'increment': s[b] - s[a]})
        partial_flow = s[anchor_date] - s[str(baseline)]
        scale_n = partial_flow * P['week_days'] / elapsed
        prior_flow_scale = (s['2026-10-02'] - s['2026-09-27']) * 7 / 5
        completed_prior_flow = s['2026-10-04'] - s['2026-09-27']
        prior_rows = [r for r in csv.DictReader(PRIOR_CSV.open()) if r['metric'] == metric]
        metric_audit = {'quantiles': q, 'validation': checks, 'windows': windows,
                        'recent_observed_intervals': [x for x in observed_intervals if x['to'] >= '2026-09-28'],
                        'negative_increments': [x for x in observed_intervals if x['increment'] < 0],
                        'partial_week_flow': partial_flow, 'elapsed_calendar_days': elapsed,
                        'illustrative_cohort_size': scale_n,
                        'illustrative_median_counts': {key: scale_n * vals[9] for key, vals in q.items()},
                        'prior_anchor_unchanged': s['2026-10-02'] == {'cases': 8442, 'deaths': 4080}[metric],
                        'since_prior_anchor': s[anchor_date] - s['2026-10-02'],
                        'prior_week_completion_flow': s['2026-10-04'] - s['2026-10-02'],
                        'prior_scale_n': prior_flow_scale, 'completed_prior_week_flow': completed_prior_flow,
                        'prior_scale_relative_error': completed_prior_flow / prior_flow_scale - 1,
                        'prior_csv_rows': prior_rows,
                        'historical_jump': s['2026-07-22'] - s['2026-07-21'],
                        'historical_week_flow': s['2026-07-26'] - s['2026-07-19']}
        audit['metrics'][metric] = metric_audit
        for key, vals in q.items():
            quantity, kstr = key.split(':')
            k = int(kstr)
            row = dict(zip(HEADER[:8], [str(fd), anchor_date, str(week), 'DRC', metric,
                                       quantity, '0' if k == 0 else f'+{k}', str(week + timedelta(days=7 * k))]))
            row.update({col: f'{val:.3f}' for col, val in zip(QCOLS, vals)})
            rows.append(row)
    # Select one shared suffix for the deliverable, reasoning, and audit.
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        csv_path = ROOT / f'forecasts/future_underreporting/{fd}_full{suffix}.csv'
        md_path = ROOT / f'reasoning/{fd}_future-underreporting-full{suffix}.md'
        audit_path = ROOT / f'reasoning/code/{fd}_future_underreporting_audit{suffix}.json'
        if not any(p.exists() for p in [csv_path, md_path, audit_path]):
            break
        version += 1
    for path in [csv_path, md_path, audit_path]:
        path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    with csv_path.open(newline='') as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        saved = list(reader)
    assert len(saved) == 18
    assert len({(r['metric'], r['quantity'], r['horizon']) for r in saved}) == 18
    for metric in series:
        mr = [r for r in saved if r['metric'] == metric]
        lookup = {(r['quantity'], int(r['horizon'])): r for r in mr}
        for r in mr:
            vals = [float(r[c]) for c in QCOLS]
            assert all(0 <= x <= 1 for x in vals) and vals == sorted(vals)
            assert r['country'] == 'DRC' and r['forecast_date'] == str(fd)
            assert r['anchor_date'] == anchor_date and r['current_week_ending'] == str(week)
            assert r['horizon_week_ending'] == str(week + timedelta(days=7 * int(r['horizon'])))
        for col in QCOLS:
            vals = [float(lookup[('unreported_this_week', 0)][col])] + [float(lookup[('still_unreported_fraction', k)][col]) for k in range(1, 5)]
            assert all(vals[k] <= vals[k - 1] for k in range(1, 5))
        missing = float(lookup[('unreported_this_week', 0)]['median'])
        discrepancy = max(abs(float(lookup[('still_unreported_fraction', k)]['median']) - missing
                              + sum(float(lookup[('late_report_fraction', j)]['median']) for j in range(1, k + 1))) for k in range(1, 5))
        assert discrepancy <= P['median_identity_tolerance']
        audit['metrics'][metric]['validation']['max_rounded_median_identity_error'] = discrepancy
    audit['validation'] = {'rows': len(saved), 'header_exact': True, 'all_path_and_quantile_checks_passed': True,
                           'serialized_csv_rechecked': True}
    audit['outputs'] = {'csv': str(csv_path.relative_to(ROOT)), 'reasoning': str(md_path.relative_to(ROOT)),
                        'audit': str(audit_path.relative_to(ROOT))}
    md_path.write_text(reasoning(audit))
    audit_path.write_text(json.dumps(audit, indent=2) + '\n')
    print(json.dumps({'outputs': audit['outputs'], 'anchor_date': anchor_date, 'anchors': anchor,
                      'current_week_ending': str(week), 'validation': audit['validation'],
                      'headlines': {m: dict(zip(QCOLS, a['quantiles']['unreported_this_week:0'])) for m, a in audit['metrics'].items()}}, indent=2))


def reasoning(a):
    def q(m, quantity, k=0, col='median'):
        return a['metrics'][m]['quantiles'][f'{quantity}:{k}'][QCOLS.index(col)]
    def f(x):
        return f'{x:.3f}'
    table = []
    counts = []
    validations = []
    sensitivities = []
    for m, d in a['metrics'].items():
        table.append('| ' + m + ' | ' + f(q(m, 'unreported_this_week')) + ' (' + f(q(m, 'unreported_this_week', col='lo90')) + '–' + f(q(m, 'unreported_this_week', col='hi90')) + ') | '
                     + ' | '.join(f(q(m, 'late_report_fraction', k)) for k in range(1, 5)) + ' | '
                     + ' / '.join(f(q(m, 'still_unreported_fraction', k)) for k in range(1, 5)) + ' |')
        c = d['illustrative_median_counts']
        counts.append(f"- {m}: N = {d['partial_week_flow']} × 7/{d['elapsed_calendar_days']} = {d['illustrative_cohort_size']:.1f}; missing at week end {c['unreported_this_week:0']:.1f}; incremental late +1…+4 = "
                      + ', '.join(f"{c[f'late_report_fraction:{k}']:.1f}" for k in range(1, 5))
                      + f"; after +4 = {c['still_unreported_fraction:4']:.1f}.")
        v = d['validation']
        validations.append(f"{m}: maximum path mass-balance error {v['max_path_mass_error']:.2g}, cumulative-identity error {v['max_path_cumulative_error']:.2g}, and maximum discrepancy among separately rounded marginal medians {v['max_rounded_median_identity_error']:.3f}")
        sensitivities.append(f"- {m}: " + '; '.join(f"scale {s}: missing {z['unreported_this_week']:.3f}, after +4 {z['still_unreported_plus4']:.3f}" for s, z in v['central_parameter_sensitivity'].items()) + '.')
    windows = []
    for c, d in zip(a['metrics']['cases']['windows'], a['metrics']['deaths']['windows']):
        windows.append(f"| {c['from_exclusive']} exclusive → {c['to_inclusive']} inclusive | {c['end_cumulative']:,} − {c['start_cumulative']:,} = {c['increment']} | {d['end_cumulative']:,} − {d['start_cumulative']:,} = {d['increment']} |")
    prior_comparison = []
    for m, d in a['metrics'].items():
        prior_comparison.append(f"- {m}: {d['prior_week_completion_flow']} additions on 3–4 October complete the prior reporting week at {d['completed_prior_week_flow']}; {d['partial_week_flow']} additions on 5–10 October and {d['since_prior_anchor']} since the old anchor. The prior illustrative flow equivalent was {d['prior_scale_n']:.1f}; the completed reporting flow is {100*d['prior_scale_relative_error']:.1f}% higher. This checks flow extrapolation only.")
    return f'''# DRC reporting-delay / backfill nowcast — 2026-10-13

This estimates fractions of **eventually reported confirmed** cases with symptom onset, and confirmed deaths with date of death, during **5–11 October 2026**. It excludes never-reported events. The estimates describe the backfill of one occurrence cohort, not future incident case/death counts. Because the inputs do not identify delays, these are explicitly elicited scenario quantiles, not an empirically fitted delay posterior or calibrated confidence intervals.

## Dates, outputs and headline

`run-context.json` sets forecast date **2026-10-13** and information cutoff **2026-10-13T00:38:29Z**; `bundle-metadata.json` confirms the same frozen availability time. The latest Sunday is **2026-10-11**. The national reference series has its latest confirmed cases or deaths on **2026-10-10**, the anchor date, with **8,978 cumulative confirmed cases and 4,336 cumulative confirmed deaths**. Both metric anchors have that date. Horizons 0/+1/+2/+3/+4 end **11/18/25 October, 1/8 November 2026**. `horizon_week_ending` is the requested horizon date; anchor counts are documented here because the prescribed CSV has no anchor-count column.

CSV: `{a['outputs']['csv']}`. Reasoning: `{a['outputs']['reasoning']}`. Reproduce all CSV cells, count illustrations, sensitivity calculations and validations from the repository root with:

```sh
python reasoning/code/2026-10-13_future_underreporting_full.py
```

The script uses only Python's standard library. It records full-precision quantiles, all numerical judgments, numerical-source hashes, arithmetic and checks in `{a['outputs']['audit']}`. Reruns preserve existing artifacts using the next free common `_vN` suffix. Code is not marked executable.

| Metric | Missing at week end (central 90%) | Late +1 | Late +2 | Late +3 | Late +4 | Still missing +1 / +2 / +3 / +4 |
|---|---|---:|---:|---:|---:|---|
{chr(10).join(table)}

All table cells and CSV quantiles are derived from the same joint scenario distribution per metric. Median columns need not add exactly.

## Sources and cutoff discipline

- **Current counts:** `data/processed/DRC_numerical_data_daily.csv`, frozen at the issue time, is the only source for case/death totals, differences and count illustrations. `data/processed/DRC_numerical_data_daily_metadata.json` documents the [upstream national cases series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), corresponding deaths series, and the 10 October fallback, [INSP report 149](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/). The summary histories date publication of the 10 October report to **11 October 2026**, before cutoff. These links are provenance from repository metadata, not web-fetched current figures. The metadata's top-level `checked_at` is stale (17 July); the frozen bundle and dated report histories establish eligibility.
- **Qualitative summaries:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/pharma-summaries/pharma_summary.json` all have dated report-history entries through **11 October**. Older run files dated 26/28 September are not the latest summaries. Only separable population surveillance/access statements were used. Spread metadata confirms latest DRC observation dates; it supplies no counts to this model. Pharma review was limited to recency/provenance metadata; substantive intervention content supplies no delay parameter. Unknown publication dates were not used as new evidence. No source later than cutoff is used.
- **Prior:** `reasoning/2026-10-06_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-06_full.csv`. The prior code, archived numerical vintage and occurrence-cohort backfill triangle are not mounted. Its elicited parameter values are a weak prior, not observations of delay.
- **External methods only, accessed 13 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **30 January 2026**; McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **6 April 2020**. CDC explains estimation from event/report dates and archived snapshots. McGough et al. discuss changes in delay and temporal smoothing. These support the statistical framing and identifiability limitation only. No numerical delay estimates from another disease, current-outbreak web figures, or operational biological/clinical content enter the analysis. This model is not a fitted implementation of NobBS.

## Numerical evidence and truncation arithmetic

Every figure in this section is computed from the reference CSV:

| Reporting window | Confirmed case additions | Confirmed death additions |
|---|---:|---:|
{chr(10).join(windows)}

The latest six-calendar-day flow equivalents are **375 × 7/6 = 437.5 cases** and **188 × 7/6 = 219.3 deaths**. Relative to the previous complete report week's 487/224, these are **{100*(437.5/487-1):.1f}% / {100*((188*7/6)/224-1):.1f}%**. The earlier rebound from 383/192 to 487/224 was **{100*(487/383-1):.1f}% / {100*(224/192-1):.1f}%**. Neither change identifies occurrence incidence or backlog clearing.

Within 5–10 October, increments between observed confirmed totals are **62, 63, 186, 64 cases** and **30, 27, 110, 21 deaths**. The 186/110 increments span **7–9 October (three days)** because both confirmed fields are blank on 7–8 October. Their per-calendar-day averages are **62.0/36.7**. The blocks account for **49.6%/58.5%** of the six-day flows, but cover half the calendar days; they are not identified one-day backlog dumps. Missing cells are neither zero incidence nor zero reports; no within-gap counts are imputed for inference. The endpoint differences still identify total additions over the six-day window.

On 3 October, the previous week had a single-day increase of **8,544−8,442 = 102 cases**, **20.9%** of that week's 487. For 28 September–4 October the largest one-day death increase was **4,080−4,042 = 38**, **17.0%** of 224. For a clearly larger historical concentration, 22 July added **369 cases / 236 deaths**, **44.0%/50.2%** of 19–26 July differences **839/470**. None of these report-date concentrations reveals the events' occurrence dates, so none is numerically converted into cohort missingness.

Context summary **17** independently confirms retrospective reconciliation/batch reporting in the week ending **26 July**, and describes the latest epidemiological week as shaded incomplete because of reporting delays in the **26 July and 2 August WHO reports**. Their report histories give publication dates **26 July and 2 August**, filenames `2026-07-26_afro_who_reports.pdf` and `2026-08-02_afro_who_reports.pdf`; original URLs are not present in those history records and were not invented or fetched. This strengthens the qualitative interpretation of the older spike as including reconciliation, without establishing that the entire 22 July increase was late or carrying a historical incomplete-week flag forward to October. Numeric totals above remain exclusively from the reference CSV.

The reference series contains **no negative confirmed cumulative increments**. That does not prove absence of historical revisions: a single final vintage cannot show how earlier values changed. The available supersession registry `data/processed/outdated_INSP_reports.csv` lists replaced documents, including the 1 October report, but contains no old numerical cohort values or reporting triangle.

There is **one missing calendar day between anchor and Sunday**. Reports on 11 October may have occurred without appearing in this frozen numerical extract. Horizon 0 is evaluated at Sunday end, not Saturday; the model adds **no 1/7 penalty** and does not treat absent rows as unreported events. This is a publication/extract gap separate from onset-to-report or death-to-report delay. The visible one-day difference between a report's data date and publication date is used for cutoff eligibility, not added again to the assumed total delay. The endpoint is reporting in the national surveillance series, not the subsequent public release of that series.

No current-cohort completeness flag, linked onset/report or death/report dates, multi-vintage revisions, or ages of backlog additions are available. The October occurrence cohort's right truncation is consequently estimated by scenarios; the observed report-date totals cannot measure its missing fraction. Permitted high-level evidence does not quantify a current change in confirmation/reporting throughput or connect scale-up to the ages of reports. Faster catch-up and discovery of older backlog remain confounded.

## Safe qualitative evidence and what it changes

Entry numbers are zero-based and refer to the repository JSON, not to web extraction. The most recent statements have dated INSP publication histories at or before 11 October:

- Context **240**, Bas-Uele: the report for **4 October**, published **5 October**, explicitly describes low and delayed community-death alerts. Earlier entries link weak reporting to communication and road constraints. Provenance: [INSP report 143](https://insp.cd/sitrep-n143-mve-bdbv-04-10-2026/), available as an in-repository summary. This is direct qualitative support for a longer death-reporting tail, with no measured delay duration.
- Context **134**, North Kivu: community alerts reached **41.4% of expected on 7 October**, and **396/650 = 60.9% on 10 October**, reported on **8/11 October**. Context **150** gives point-of-entry/control reporting completeness **70.0% on 9 October** (publication 10 October). These measure other surveillance denominators, not the reporting completeness of eventually confirmed events.
- NPI **3**: contact follow-up was **80.4%, 82.0%, 80.0%, 83.5%, 83.1%** on **5–9 October**. The **81.0%** figure on **10 October** covers only reporting provinces because Ituri and South Ubangi supplied no updated follow-up data (publication 11 October, report 149). Thus an apparently steady rate does not establish national reporting improvement. No contact counts are interpreted as cases.
- Context **206**: Bas-Uele point-of-entry/control completeness moved **83.3% → 88.9% → 72.2% on 7–9 October** (publications 8–10 October). Context **265** describes unavailable South Ubangi alert data on **8–9 October**, and missing follow-up data on 9 October. Context **298**, reported 11 October, records a missing service-continuity return in Bas-Uele for 10 October. These support continuing administrative heterogeneity; none supplies a delay-distribution weight.
- Context **286** records an assault on a surveillance worker in Kabondo on **6 October**, published **7 October**, while **234** describes continued threats to reporting/response personnel in Tshopo through **7 October**, published 8 October. This renews the qualitative access signal behind a slow tail. Context **290** reports calm at Bas-Uele sites on 7 October, showing constraints are geographically mixed rather than uniform.

The updated evidence supports keeping a fast 1–2-week component and a persistent 3–4+-week component, particularly for retrospective death attribution. It does not identify a national change in their centers. The prior's central assumptions are retained after this independent review, while another week's unobserved speed drift is propagated. Administrative missingness may also reflect never-reporting, but that mechanism is excluded from the denominator here and no administrative rate is directly used as a missing-cohort probability.

Source disagreements: the metadata lists retained upstream totals **8,603/4,148 on 4 October**, **8,665/4,178 on 5 October**, and **8,728/4,205 on 6 October**, versus parser outputs **4/2** on each date. The national reference CSV governs; these parser values are not cumulative revisions or negative backfill. The same problem appears on 1 October (**8,376/4,042** versus **4/2**). Older conflicts on 8 August and 25 August also have explicitly chosen values in the reference series. No auxiliary summary totals replace the reference counts.

## Joint statistical model and named judgments

Conditional on eventual reporting, event-to-report delay D has survival

`S(d) = (1−w) exp(−d/tau_fast) + w exp(−d/tau_slow)`, for d ≥ 0.

There is no mass at infinity and no hard cutoff at four weeks. The two-exponential family is an assumed parsimonious shape, not an empirical distribution. The clock starts at symptom onset for cases and date of death for deaths; no onset-to-death interval is used. Delays are assumed exchangeable across this week's events conditional on each scenario, with no fitted weekday or local weights. The +4 remainder comprises reports arriving later, not never-reported events.

All numerical judgments are named in dictionary `P` in the code:

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Weak prior; allows substantial early catch-up; longer death attribution assumed |
| `slow_center_days` | 35 | 42 | Weak prior; ongoing access and administrative gaps allow a long tail |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow component; no geographic weight estimates available |
| `shared_log_sd` | 0.50 | 0.60 | Wide uncertainty with absent linked dates, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Independent fast-scale uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Independent slow-excess uncertainty, ensuring slow > fast |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty in slow-component share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unmeasured reporting-speed evolution; judgment, not fitted variance |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrences across the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without equating report flow and incidence |
| `observation_gap_penalty` | 0 | 0 | Missing extract rows do not mean missing reports |

`tau` denotes component mean, not median. For each metric draw six independent standard normals z_shared, z_fast, z_slow, z_weight, z_drift, z_growth:

```
delta_weeks = (forecast_date - drift_origin) / 7 = 2
scale = shared_log_sd*z_shared + weekly_drift_log_sd*sqrt(delta_weeks)*z_drift
tau_fast = fast_center_days * exp(scale + fast_log_sd*z_fast)
tau_slow = tau_fast + (slow_center_days-fast_center_days)
                     * exp(scale + slow_excess_log_sd*z_slow)
w = logistic(logit(slow_weight_center) + weight_logit_sd*z_weight)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*z_growth
```

The prior used one week's drift after its 29 September baseline. This run retains that unresolved variance and adds the next week: drift SD becomes **0.15√2 = 0.2121**, rather than resetting to 0.15. Combined shared-scale SD rises from **√(0.50²+0.15²)=0.5220 to √(0.50²+2×0.15²)=0.5431 for cases**, and **0.6185 to 0.6364 for deaths**. This preserves broad uncertainty without inventing evidence of a shift in speed. It is not indefinitely extrapolated beyond this cohort. All four future reporting windows are implied by each drawn cohort delay distribution.

Within the occurrence week, intensity at t days after Monday is proportional to exp(g*t). At Sunday end, event age a ranges from 0 to 7 days and has density exp(−g*a)/I(g), where `I(x)=(1−exp(−7*x))/x`, with `I(0)=7`. Exact integration gives

```
R[k] = (1−w)*I(g+1/tau_fast)/I(g)*exp(−7*k/tau_fast)
       + w*I(g+1/tau_slow)/I(g)*exp(−7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k−1] − R[k], k=1,…,4
still_unreported_fraction[k] = R[k], k=1,…,4
```

Thus `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] − sum(late[1:k])` on every path. Shared scales correlate the fast and slow components. Metrics are simulated independently; no cross-metric probability claim is made. No individual-event binomial noise is added because eventual cohort sizes are unidentified; uncertainty is over population fractions, conditional on the assumed family.

The code generates **100,000 paths per metric** using **50,000 independent six-normal vectors and their negatives** (antithetic sampling), with `random.Random` seeds **20261013/20261014**. Antithetic pairing preserves normal marginal distributions and reduces simulation imbalance; it supplies no extra epidemiological information. It evaluates empirical linear-interpolated quantiles at **5%,10%,…,95%**, with `lo90=5th`, `lo10=45th`, `median=50th`, `hi10=55th`, `hi90=95th`. Only the CSV is rounded to three decimals; the audit retains full precision. The medians need not be the values of one common scenario.

To expose dependence on elicitation, the code also evaluates the central parameter configuration with both delay scales multiplied by **0.70, 1.00 and 1.30**. These are illustrative sensitivity multipliers, not extra forecast quantiles, and do not affect the CSV:

{chr(10).join(sensitivities)}

## Prior comparison and update

The prior issue covered **28 September–4 October**, anchored **2 October** at **8,442 cases/4,080 deaths**. Both anchor values remain unchanged in today's reference CSV. Its missing medians were **0.694 cases/0.777 deaths**, late +1 **0.333/0.296**, and +4 residual **0.095/0.161**. The current CSV does not retroactively attribute new reports to that cohort.

{chr(10).join(prior_comparison)}

The prior's +1 horizon ends **11 October**, still beyond the numerical anchor. Even if the endpoint were present, report-date additions from all cohorts would not identify the earlier cohort's late fraction. There is no linked onset/death information or prior numerical vintage, so observed backfill, interval coverage and the prior's delay accuracy cannot be scored. In particular, the 375/188 additions in 5–10 October must not all be assigned to the prior cohort.

What changed: the cohort, anchor and count illustration advance; the gap is one day rather than two, but is not translated into cohort missingness; internal missing fields are handled as multi-day differences; and drift variance accumulates for a second week. Central delay assumptions remain unchanged because the new evidence does not quantify a speed shift. Small changes in marginal medians also reflect the broadened scenario distribution and simulation, not an observed delay change.

## Conditional late-count context

For any eventual cohort size N, each sample's late counts are N times its fractions. These totals cannot identify N by onset/death week. For scale only, `conditional_count_scale` assumes approximately stationary occurrence and reporting delays so N is the latest six-day report flow × 7/6. This can fail under changing incidence, weekday effects and backlog release; it does not affect the CSV.

{chr(10).join(counts)}

These are marginal-median products under a fixed illustrative N, not forecasts of actual future weekly counts or estimates of the true cohort size. The report flow already contains older cohorts, so it is **not divided by the modeled same-week reporting fraction**. No uncertainty for the unidentified N is claimed.

## Validation and main uncertainties

The script checks 200,000 paths, fraction bounds, both path identities, exact column order, 18 unique metric/quantity/horizon rows, DRC-only scope, correct dates, all interval ordering, and non-increasing remaining fractions at every quantile. It rereads the serialized CSV and repeats the bounds, order and date checks. {'; '.join(validations)}. The median discrepancy tolerance is explicitly 0.04; non-additivity of marginal quantiles explains these small residuals, and no renormalization alters them.

The largest uncertainties are absent event/report pairs and vintage revisions, unknown within-week occurrence pattern, missing recent extract data, unmeasured delay evolution, heterogeneous access without national weights, and the assumed exponential-mixture family. Numerical delay centers and interval widths are elicited, not estimated from current totals. Publication lag and reference-series reporting lag are distinguished. Population surveillance indicators support uncertainty and delay heterogeneity but cannot identify the probability of reporting among eventually confirmed events. Never-reported cases/deaths remain outside this analysis.
'''


if __name__ == '__main__':
    main()
