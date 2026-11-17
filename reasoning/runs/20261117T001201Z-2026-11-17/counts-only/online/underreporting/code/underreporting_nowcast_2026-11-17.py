"""Deterministic DRC eventual-ascertainment scenario nowcast; Python stdlib only.

All numeric outputs are CDF inversions and monotone transforms, never entered
forecast quantiles. Run from any directory with python -B <this file>.
Only population surveillance counts and high-level epidemiological assumptions.
"""
import csv
import hashlib
import itertools
import json
import math
from copy import deepcopy
from datetime import date, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
CTX = json.loads((ROOT / 'run-context.json').read_text())
DAY, CUTOFF = CTX['forecast_date'], CTX['issue_time_utc']
INPUT = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
DATA = sorted([r for r in csv.DictReader(INPUT.open())
               if r['nom'] == 'DRC' and r['date'] <= CUTOFF[:10]], key=lambda r: r['date'])
COLS = {m: 'national_cumulative_confirmed_' + m for m in ('cases', 'deaths')}
ANCHOR = max(r['date'] for r in DATA if any(r[c] for c in COLS.values()))
LABELS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + LABELS
PROBS = [i / 20 for i in range(1, 20)]

# Elicited parameters retained from the mounted prior unless stated otherwise.
# Their scientific justification and identification limits are in the report.
PARAM = {
    'death_reporting_prior_median': 0.64,
    'death_reporting_logit_sd': 1.05,
    'true_cfr_scenarios': [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50], [0.50, 0.20], [0.55, 0.05]],
    'recency_window_days': [[7, 0.25], [14, 0.50], [21, 0.25]],
    'recent_outcome_unrealized_share': [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    'relative_notification_fraction': [[0.85, 0.20], [1.0, 0.60], [1 / 0.85, 0.20]],
    'new_qualitative_evidence_logit_shift': 0.0,
    'new_qualitative_evidence_sd_multiplier': 1.0,
    'unidentified_signal_extra_penalties': 0.0,
    'input_independence_before_feasibility': True,
    'feasibility_rule': 'condition on case reporting <= 1; do not clip',
    'recency_proxy': 'reported-case increments proxy onset recency',
    'cohort_assumption': 'approximately stable cumulative capture across contributing cohorts',
    'case_target': 'symptomatic BDBV illness by onset date; all severities',
    'bisection_iterations': 80,
}
SOURCES = [
    {'id': 'WHO-history', 'date': '2026-10-23', 'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622', 'use': 'Historical BDBV reported CFR benchmarks 30% and 50% only.'},
    {'id': 'ECDC-prior', 'date': '2026-11-09', 'url': 'https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09', 'use': '69.8% identified-contact follow-up, data through 7 November; context only.'},
    {'id': 'ECDC-new', 'date': '2026-11-13', 'url': 'https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-13', 'use': '80.9% identified-contact follow-up, data through 11 November; context only. Same-date headline counts checked against repository, never used as inputs.'},
    {'id': 'WHO-new', 'date': '2026-11-15', 'url': 'https://www.afro.who.int/countries/democratic-republic-of-congo/news/six-months-accessing-hard-reach-communities-key-halting-ebola-outbreak', 'use': 'Qualitative community-death burden, wider burial coverage, improved access in some locations, continued conflict/displacement, interrupted contact follow-up and payment delays. No current case/death figures or proportions imported.'},
    {'id': 'CFR-method', 'date': '2015-03-16', 'url': 'https://www.bmj.com/content/350/bmj.h1115', 'use': 'Separate case/death capture and outcome/reporting timing; selective severe-case ascertainment biases CFR.'},
    {'id': 'Historical-model', 'date': '2026-10', 'url': 'https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article', 'use': 'Indexed abstract: Uganda 2007 model-adjusted CFR about 31%, declining to 25%; underascertainment 15%. Historical CFR sensitivity only; do not transport historical completeness to DRC.'},
]


def latest(col, anchor):
    row = next(r for r in reversed(DATA) if r['date'] <= anchor and r[col])
    return {'date': row['date'], 'value': int(row[col])}


def model(anchor, par):
    anchors = {m: latest(c, anchor) for m, c in COLS.items()}
    cases, deaths = (anchors[m]['value'] for m in ('cases', 'deaths'))
    observed_cfr = deaths / cases
    recent = {}
    for window, _ in par['recency_window_days']:
        boundary = (date.fromisoformat(anchor) - timedelta(days=window)).isoformat()
        base = latest(COLS['cases'], boundary)
        assert cases >= base['value']
        recent[window] = dict(base=base, increment=cases - base['value'], share=(cases - base['value']) / cases)
    median = par['death_reporting_prior_median']
    mu = math.log(median / (1 - median)) + par['new_qualitative_evidence_logit_shift']
    sd = par['death_reporting_logit_sd'] * par['new_qualitative_evidence_sd_multiplier']
    normal = NormalDist(mu, sd)

    def g(x):
        if x <= 0: return 0.0
        if x >= 1: return 1.0
        return normal.cdf(math.log(x / (1 - x)))

    components = []
    for (f, wf), (window, ww), (u, wu), (h, wh) in itertools.product(
        par['true_cfr_scenarios'], par['recency_window_days'],
        par['recent_outcome_unrealized_share'], par['relative_notification_fraction']):
        maturity = 1 - u * recent[window]['share']
        k = f * maturity * h / observed_cfr
        components.append(dict(f=f, window=window, u=u, h=h, maturity=maturity,
                               k=k, cap=min(1, 1 / k), weight=wf * ww * wu * wh))
    assert abs(sum(c['weight'] for c in components) - 1) < 1e-12
    z = sum(c['weight'] * g(c['cap']) for c in components)

    def cdf(x, metric):
        return sum(c['weight'] * g(min(c['cap'], x / c['k'] if metric == 'cases' else x))
                   for c in components) / z

    quantiles = {}
    for metric in COLS:
        q = []
        for p in PROBS:
            a, b = 0.0, 1.0
            for _ in range(par['bisection_iterations']):
                x = (a + b) / 2
                if cdf(x, metric) < p: a = x
                else: b = x
            q.append((a + b) / 2)
        quantiles[metric] = {'reporting_rate': q,
                             'underreporting_rate': [1 - x for x in reversed(q)],
                             'underreporting_factor': [1 / x for x in reversed(q)]}
    return dict(anchor_date=anchor, anchors=anchors, observed_cfr=observed_cfr,
                recent=recent, components=components, feasibility_mass=z, quantiles=quantiles)


def rows_for(result, forecast_date):
    rows = []
    for metric, quantities in result['quantiles'].items():
        for quantity, values in quantities.items():
            precision = 2 if quantity == 'underreporting_factor' else 3
            rows.append(dict(forecast_date=forecast_date, anchor_date=result['anchor_date'],
                             country='DRC', metric=metric, quantity=quantity,
                             **{label: f'{value:.{precision}f}' for label, value in zip(LABELS, values)}))
    return rows


def validate(path, result):
    with path.open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert rows == rows_for(result, DAY)
    assert len(rows) == 6 and len({(r['metric'], r['quantity']) for r in rows}) == 6
    for row in rows:
        values = [float(row[l]) for l in LABELS]
        assert values == sorted(values)
        for v in values:
            assert ((0 < v <= 1) if row['quantity'] == 'reporting_rate' else
                    (0 <= v < 1) if row['quantity'] == 'underreporting_rate' else v >= 1)
    for metric, q in result['quantiles'].items():
        rr, ur, uf = (next(r for r in rows if r['metric'] == metric and r['quantity'] == x)
                      for x in ('reporting_rate', 'underreporting_rate', 'underreporting_factor'))
        for i, label in enumerate(LABELS):
            reverse = LABELS[-1-i]
            r = q['reporting_rate'][-1-i]
            assert abs(q['underreporting_rate'][i] - (1-r)) < 1e-14
            assert abs(q['underreporting_factor'][i] - 1/r) < 1e-14
            assert abs(float(ur[label]) + float(rr[reverse]) - 1) < 0.00100001
            # The reciprocal of the rounded reporting-rate bin must intersect
            # the rounded factor bin; naive reciprocal equality is too strict.
            rounded_r, rounded_f = float(rr[reverse]), float(uf[label])
            low, high = 1/(rounded_r+0.0005), 1/(rounded_r-0.0005)
            assert max(low, rounded_f-0.005) <= min(high, rounded_f+0.005) + 1e-12
    return {'passed': True, 'rows': 6, 'numeric_cells': 114,
            'checks': ['exact header and labels', 'domain', 'ordering', 'exact unrounded transforms',
                       'rounded transform compatibility', 'regenerated every numeric cell']}


def main():
    assert DAY == '2026-11-17' and CUTOFF == '2026-11-17T00:37:04Z'
    assert all(s['date'] <= CUTOFF[:10] for s in SOURCES)
    prior_reasoning = sorted(p for p in (ROOT/'reasoning').glob('*_underreporting-full*.md') if p.name[:10] < DAY)[-1]
    prior_path = sorted((ROOT/'prior_forecasts/underreporting').glob('*_full*.csv'))[-1]
    prior_rows = list(csv.DictReader(prior_path.open()))
    prior = model(prior_rows[0]['anchor_date'], PARAM)
    # Ensures reconstructed method matches every mounted prior CSV cell.
    assert rows_for(prior, prior_rows[0]['forecast_date']) == prior_rows
    result = model(ANCHOR, PARAM)
    sensitivity_specs = {
        'Main': {},
        'Equal notification fractions': {'relative_notification_fraction': [[1.0, 1.0]]},
        'Mature outcomes, equal notification fractions': {'relative_notification_fraction': [[1.0, 1.0]], 'recent_outcome_unrealized_share': [[0.0, 1.0]]},
        'Death reporting center 0.50': {'death_reporting_prior_median': 0.50},
        'Death reporting center 0.80': {'death_reporting_prior_median': 0.80},
        'True CFR 0.30': {'true_cfr_scenarios': [[0.30, 1.0]]},
        'True CFR 0.50': {'true_cfr_scenarios': [[0.50, 1.0]]},
        'Historical-model CFR 0.25/0.31, equal weights': {'true_cfr_scenarios': [[0.25, 0.5], [0.31, 0.5]]},
        'Wider notification ratio': {'relative_notification_fraction': [[0.70, 0.2], [1.0, 0.6], [1/0.70, 0.2]]},
        'Illustrative deterioration -0.10 logit': {'new_qualitative_evidence_logit_shift': -0.10},
        'Illustrative improvement +0.10 logit': {'new_qualitative_evidence_logit_shift': 0.10},
    }
    sensitivity = {}
    for name, changes in sensitivity_specs.items():
        p = deepcopy(PARAM)
        p.update(changes)
        s = model(ANCHOR, p)
        sensitivity[name] = {'changes': changes, 'median_factors': {m: s['quantiles'][m]['underreporting_factor'][9] for m in COLS}}
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        out = ROOT/f'forecasts/underreporting/{DAY}_full{suffix}.csv'
        report = ROOT/f'reasoning/{DAY}_underreporting-full{suffix}.md'
        audit = ROOT/f'reasoning/code/{DAY}_underreporting-audit{suffix}.json'
        if not any(p.exists() for p in (out, report, audit)): break
        version += 1
    with out.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows_for(result, DAY))
    checks = validate(out, result)
    aux = {c: latest(c, ANCHOR) for c in DATA[0] if c not in ('nom', 'date') and c not in COLS.values()}
    corrected = {m: [result['anchors'][m]['value'] * x for x in result['quantiles'][m]['underreporting_factor']] for m in COLS}
    payload = dict(runtime=CTX, parameters=PARAM, sources=SOURCES, result=result,
                   auxiliary=aux, conditional_corrected_totals=corrected, sensitivity=sensitivity,
                   prior_csv=str(prior_path.relative_to(ROOT)), prior_reasoning=str(prior_reasoning.relative_to(ROOT)),
                   prior_exactly_reproduced=True, prior_result=prior, validation=checks,
                   hashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in [INPUT, Path(__file__), prior_path, prior_reasoning, out]})
    audit.write_text(json.dumps(payload, indent=2) + '\n')
    q = result['quantiles']
    c, d = (result['anchors'][m]['value'] for m in ('cases', 'deaths'))
    pc, pd = (prior['anchors'][m]['value'] for m in ('cases', 'deaths'))
    maturity = 1 - 0.5 * result['recent'][14]['share']
    k = 0.4 * maturity / result['observed_cfr']
    def triple(values, digits=3):
        return f'{values[9]:.{digits}f} ({values[0]:.{digits}f}–{values[-1]:.{digits}f})'
    source_lines = '\n'.join(f"- [{s['id']}]({s['url']}), published {s['date']}: {s['use']}" for s in SOURCES)
    param_lines = '\n'.join(f'| `{name}` | `{json.dumps(value)}` |' for name, value in PARAM.items())
    recent_lines = '\n'.join(f"| {w} | {v['base']['date']} | {c} − {v['base']['value']} = {v['increment']} | {v['share']:.10f} |" for w, v in result['recent'].items())
    result_lines = '\n'.join(f"| {m} | {triple(q[m]['reporting_rate'])} | {triple(q[m]['underreporting_rate'])} | {triple(q[m]['underreporting_factor'], 2)} |" for m in COLS)
    sensitivity_lines = '\n'.join(f"| {name} | {s['median_factors']['cases']:.2f} | {s['median_factors']['deaths']:.2f} |" for name, s in sensitivity.items())
    aux_lines = '\n'.join(f"| `{name}` | {v['date']} | {v['value']} |" for name, v in aux.items())
    comparison_lines = '\n'.join(f"| {m} | {triple(prior['quantiles'][m]['underreporting_factor'], 2)} | {triple(q[m]['underreporting_factor'], 2)} |" for m in COLS)
    report.write_text(f'''# DRC underreporting nowcast — {DAY}

Median shares never reported as confirmed are **{100*q['cases']['underreporting_rate'][9]:.1f}% of cases** and **{100*q['deaths']['underreporting_rate'][9]:.1f}% of deaths**. These are assumption-dependent scenario distributions. Absolute ascertainment is not identifiable from the aggregate confirmed series alone; the intervals are not empirically calibrated confidence intervals.

## Target and frozen inputs

[Runtime](../run-context.json): forecast date **{DAY}**, issue cutoff **{CUTOFF}**. The frozen bundle is available at that issue time. Anchor **{ANCHOR}** is the latest eligible date with either metric in [DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv). Both metric anchors occur on that date: **{c:,} confirmed cases and {d:,} confirmed deaths**. All current-outbreak case/death figures in the calculation and this report come from that CSV, including auxiliary and historical-date figures. Web case/death figures and proportions are excluded as inputs.

The target is eventual confirmation among all true symptomatic BDBV cases with onset through the anchor, and among all true BDBV deaths occurring through the anchor, in DRC. All severities and events never presented to surveillance are included. Asymptomatic infections have no symptom onset and are outside this case target. Pending reports that eventually become confirmed are captured, not permanently omitted. Deaths occurring after the anchor are outside the death target. This is a present-state nowcast, with no +1…+4 horizons and no prediction of counts, regime, or spillover.

Observed confirmed CFR O = {d}/{c} = **{result['observed_cfr']:.10f} ({100*result['observed_cfr']:.4f}%)**. Neither this crude ratio nor confirmed deaths divided by deaths plus recoveries identifies true symptomatic fatality. The latter is not a linked completed cohort.

Latest auxiliary series:

| Field | Date | Value |
| --- | --- | --- |
{aux_lines}

The isolation stock is {aux['national_suspected_cases_in_isolation']['value']}/{c} = {100*aux['national_suspected_cases_in_isolation']['value']/c:.3f}% of cumulative cases. It is neither an unreported true-case denominator nor a permanent-loss fraction. The residual cases minus deaths minus recoveries is {c-d-aux['national_cumulative_recovered_cases']['value']:,}; it is not used as an outcome cohort. Suspected and under-investigation series are stale and lack final classifications; despite column labels, their nonmonotone values cannot be added to confirmed totals.

[Metadata](../data/processed/DRC_numerical_data_daily_metadata.json) contains a stale July `checked_at`, while metric entries extend to the anchor. It also documents count-source conflicts and missing observations. The frozen processed CSV remains authoritative: no revisions from the web, interpolation, or zero-filling. Missing confirmations on 7–8 October and the missing 2 November row do not imply zero incidence. ECDC's 13 November headline values for 11 November agree with the reference series. No count disagreement requiring adjustment was found in this bounded check; WHO's rounded headline is not used to overwrite the series. Publication timestamps are not available per CSV row, so cutoff eligibility relies on the supplied frozen bundle contract rather than a reconstructed release history.

## External evidence, restricted to population health

Sources accessed {DAY}, all published before cutoff. Only the epidemiological findings specified here were retained; no operational biological or clinical material was used or stored.

{source_lines}

The historical-model abstract was available in indexed primary-source search results; direct PMC/PubMed opens returned access/empty-content pages. Its abstract-level results alone support the sensitivity, with publication identified as October 2026. No supplementary methods were needed. The ECDC 16 November URL was inaccessible; the verified 13 November update is the new dated ECDC context used here. The search was bounded, not an exhaustive claim that no other updates existed.

ECDC identified-contact follow-up changes from 69.8% to 80.9%: **+11.1 percentage points**; the unmonitored fraction changes from 30.2% to 19.1%. These are snapshots of identified contacts, not all exposed people or true cases. WHO's newer account describes improved service reach and burial coverage alongside continued community deaths, insecurity, displacement, payment delays and interrupted follow-up. This mixed context does not identify a numerical change in cumulative eventual completeness. WHO's community-death and burial findings are used qualitatively; no current death proportions are imported from the web.

## Signal triangulation

| Signal | Value/arithmetic and direction | Quantitative role |
| --- | --- | --- |
| Apparent versus expected CFR | O={result['observed_cfr']:.6f}, versus historical reported 30%–50%; true symptomatic fatality scenarios 25%–55%, centered at 40%. | Central relative capture before maturity is 0.40/O={0.4/result['observed_cfr']:.6f}; after maturity it is K={k:.6f}, implying cases about {100*(1-k):.1f}% less likely than deaths to be captured. This is relative, not absolute, completeness. |
| Fatal outcomes not yet occurring | Central M=1−0.5×{result['recent'][14]['share']:.10f}={maturity:.10f}; scenario range {min(x['maturity'] for x in result['components']):.6f}–{max(x['maturity'] for x in result['components']):.6f}. | Central correction reduces K by {100*(1-maturity):.2f}% relative to mature outcomes. It does not add future deaths to the anchor denominator. |
| Reports still pending | Relative notification ratio H spans 0.85 to 1/0.85, centered at 1. | Marginal nuisance uncertainty only, distinct from permanent omission. No pending-case or pending-death count is estimated. |
| Community deaths / unsafe burials | WHO documents community-death burden and improved burial coverage. Neither true community-death completeness nor unregistered burials is observed in repo. | Supports broad death-reporting uncertainty, but magnitude cannot be calibrated. Already confirmed community deaths are captured. No additional multiplier. |
| Contact follow-up | +11.1 percentage points between ECDC snapshots, but localized disruptions in WHO account. | Opposing signals; zero fitted center shift, no precision gain. Missing contacts are not necessarily infections or permanently missed cases. |
| Suspected cases never confirmed | Isolation stock and stale auxiliary values above; no eventual classifications or true-case yield. | Cannot distinguish noncases, pending confirmations and permanent loss; zero added penalty. |
| Mild illness / care seeking / distrust | Selective detection of severe illness can elevate CFR; WHO describes access and community-engagement challenges. No measured mild-case or nonattendance fraction. | Severity selection is represented once in the CFR scenarios; no separate arbitrary mild-case penalty. Distrust's distinct effect is unmeasured. |
| Insecurity / access / abscondment | New WHO account documents interrupted access and follow-up. No representative eventual-loss denominator. | Retain broad prior. Abscondment-specific loss is not measurable; confirmed people subsequently unaccounted for are not newly unreported cases. |
| Harmonization | Repository metadata documents conflicts and stale metadata; no independent revision history. | Preserve reference series; do not convert discrepancies or backlog into permanent omission. |

These mechanisms overlap, so independent penalties would double-count evidence. One joint distribution yields a separate reporting-rate marginal for each metric. No overlapping case lists, representative symptomatic-case survey, target-aligned serosurvey, linked onset/death/notification histories, or excess-mortality denominator is mounted. Capture–recapture cannot be fitted without list overlaps; aggregate back-calculation cannot separately identify fatality, timing and absolute capture.

Recent reported-case arithmetic (last nonmissing observation on or before each boundary):

| Window days | Base date | Increment | Increment / anchor cases |
| --- | --- | --- | --- |
{recent_lines}

## Model and named judgments

[Generator and validator](code/{Path(__file__).name}); [machine-readable audit](code/{audit.name}). Run `python -B reasoning/code/{Path(__file__).name}` from the repository or any directory. The script uses only the Python standard library, writes the next free version on reruns, and records hashes, parameters, all mixture components, unrounded quantiles, sensitivity and validation. No forecast quantiles are manually entered.

Let R_C and R_D be eventual confirmation probabilities, F true eventual symptomatic fatality for onset-eligible cases, M the fraction of those fatal outcomes occurring by anchor, and H=L_D/L_C the ratio of fractions of eligible eventual reports already notified. Under approximate stability of cumulative capture across contributing cohorts:

```text
O ≈ F × M × H × R_D / R_C
K = F × M × H / O;  R_C = K × R_D
M = 1 − u × recent_reported_case_share(window)
logit(R_D) ~ Normal(logit(0.64) + shift, (1.05 × sd_multiplier)^2)
```

Using report recency as an onset proxy and assuming roughly stable capture are explicit limitations. Timing can move the observed CFR without changing eventual reporting. H is a relative timing nuisance, not the late-reporting task's output. The broad prior is not evidence of a measured death denominator.

| Named parameter | Value |
| --- | --- |
{param_lines}

Parameter rationale: the death-reporting center 0.64 and logit SD 1.05 are retained elicited judgments from the mounted prior, reflecting visibility of fatal events but substantial potential community/access omissions. Before feasibility conditioning they imply about 24%–91% reporting in a 90% interval. The true-CFR weights 0.05/0.20/0.50/0.20/0.05 are elicited, not fitted frequencies; historical reported CFRs motivate the 30%–50% range, widened to 25%–55% because reported and true fatality differ and settings vary. The newly found historical 25%–31% modeled CFR reinforces the lower tail, but does not justify replacing DRC's broad prior with a single small historical outbreak; a dedicated sensitivity shows its impact.

The 7/14/21-day recency windows and 25%/50%/75% unrealized-outcome fractions, both with weights 0.25/0.50/0.25, are coarse timing judgments, not fitted duration distributions. H has weights 0.20/0.60/0.20 and symmetric multiplicative support. Independence before feasibility is an elicitation simplification, not causal independence. New qualitative center shift=0, SD multiplier=1 and extra penalties=0 prevent unjustified numerical calibration and double counting. These choices preserve the prior uncertainty despite mixed new context. The feasibility condition excludes impossible joint rates; 80 bisection steps control numerical precision.

Central calculation: M={maturity:.10f}; K=0.40×M/O={k:.10f}; R_C at R_D=0.64 is {0.64*k:.10f}. The mixture median need not equal this plug-in value.

For G the death-prior CDF, component weight w_j, multiplier k_j and cap_j=min(1,1/k_j):

```text
Z = Σ w_j G(cap_j)
CDF_cases(x) = Σ w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = Σ w_j G(min(cap_j, x)) / Z
```

There are {len(result['components'])} components; Z={result['feasibility_mass']:.10f}, excluding {100*(1-result['feasibility_mass']):.4f}% infeasible prior mass. Each CDF is inverted at p=0.05,0.10,…,0.95. This gives one continuous reporting distribution per metric. Transform its quantiles directly:

```text
Q_underreporting_rate(p) = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

`loX` and `hiX` correspond to probabilities (50−X/2)/100 and (50+X/2)/100. The median maps to the median and bounds reverse. Round only at export, rates to three decimals and factors to two. The audit contains all 114 unrounded numeric cells; the code generates every CSV cell.

## Results and sensitivity

| Metric | Reporting: median (90%) | Never reported: median (90%) | Factor: median (90%) |
| --- | --- | --- | --- |
{result_lines}

Conditional corrected notification equivalents, applying factor quantiles to reported anchors, are **{triple(corrected['cases'], 0)} cases** and **{triple(corrected['deaths'], 0)} deaths**. These are context only, conditional on no additional anchor-eligible confirmations pending, not estimates of event-time totals. If A is pending eventual confirmation, the true target total is (reported anchor+A)/R. This task does not estimate A; multiplying the anchor by 1/R alone does not remove reporting delay.

| Sensitivity | Case median factor | Death median factor |
| --- | --- | --- |
{sensitivity_lines}

All sensitivity overrides are named in `sensitivity_specs` in the code and retained in the audit. The historical-model sensitivity's equal weights are an illustrative judgment, not a new posterior. ±0.10 shifts multiply reporting odds by exp(±0.10) and are stress tests, not estimated consequences of changing follow-up. Absolute death completeness and true fatality dominate uncertainty. Higher central capture of deaths than cases follows from the elevated observed CFR relative to central F, plus maturity; it is not imposed on every scenario. Some high-F or timing scenarios permit the reverse ordering. Geographic heterogeneity and unknown time-varying capture can violate the aggregate equation.

## Comparison with the mounted prior

Read [latest prior reasoning]({prior_reasoning.name}) and [prior CSV](../{prior_path.relative_to(ROOT)}). Its referenced code/audit were not mounted. This script independently reconstructs all 114 numeric cells and all labels exactly from its documented model before updating the anchor. Reproduction verifies implementation continuity, not accuracy of the undercount.

Anchor advances from {prior['anchor_date']} to {ANCHOR}. Repository counts change by {c-pc:,} cases ({pc:,} to {c:,}) and {d-pd:,} deaths ({pd:,} to {d:,}). CFR changes from {100*prior['observed_cfr']:.4f}% to {100*result['observed_cfr']:.4f}% ({100*(result['observed_cfr']-prior['observed_cfr']):+.4f} percentage points); the 14-day recent-case fraction changes from {prior['recent'][14]['share']:.6f} to {result['recent'][14]['share']:.6f}. The latest isolation stock rises from {latest('national_suspected_cases_in_isolation', prior['anchor_date'])['value']:,} to {aux['national_suspected_cases_in_isolation']['value']:,}, with no known link to permanent loss.

| Metric | Prior factor (90%) | Current factor (90%) |
| --- | --- | --- |
{comparison_lines}

New follow-up context improves at national snapshot level while insecurity and access disruptions persist. Neither supplies true-case/death denominators. The prior never-reported shares cannot be validated or falsified by these later confirmations: they mix new events and potentially late reports. The main parameters remain unchanged; only observed CFR and recency update. Added historical-CFR sensitivity makes a newly located, pre-cutoff benchmark explicit. Repeated qualitative reports are not independent likelihood evidence.

## Self-check

Output [CSV](../{out.relative_to(ROOT)}). Executed validator passed: **6 rows**, exact requested header, DRC only, correct dates, unique metric/quantity pairs, no horizon columns, and every numeric cell regenerated. Reporting rates are in (0,1], underreporting rates in [0,1), factors ≥1, and lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90 on every row. Complement and reciprocal transforms hold exactly before rounding and within compatible rounding bins afterward. Case/death differences, assumptions and uncertainties are justified above. All current-outbreak count arithmetic is traceable to the in-repo series; all retained external findings are dated and linked. No operational biological or clinical details were used. This is eventual under-ascertainment, separate from reporting delay.
''')
    print(json.dumps({'csv': str(out.relative_to(ROOT)), 'reasoning': str(report.relative_to(ROOT)),
                      'audit': str(audit.relative_to(ROOT)), 'anchor': result['anchors'],
                      'factors': {m: triple(q[m]['underreporting_factor'], 2) for m in COLS},
                      'never_reported': {m: triple(q[m]['underreporting_rate']) for m in COLS},
                      'validation': checks}, indent=2))


if __name__ == '__main__':
    main()
