"""Reproduce the frozen 2026-10-13 DRC permanent-ascertainment nowcast.

Run from /work: python reasoning/code/2026-10-13_underreporting.py
Python standard library only. Each run uses the next unused output suffix.
No operational biological/clinical inputs or methods are used.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((ROOT / 'run-context.json').read_text())
DATE = CONTRACT['forecast_date']
CUTOFF = CONTRACT['issue_time_utc']
assert DATE == '2026-10-13' and CUTOFF == '2026-10-13T00:38:29Z'
INPUT = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR = ROOT / 'prior_forecasts/underreporting/2026-10-06_full.csv'

# Elicited judgments, not fitted capture probabilities or effective sample sizes.
# Means inherited as starting points from the mounted reasoning, then reassessed.
PARAMETERS = {
    'cases': {
        'prior_mean': 0.42,
        'net_evidence_update': 0.0,  # improved listed-contact follow-up offsets
        # continued listing/alert/access gaps and incomplete province submission
        'concentration': 9.0,
    },
    'deaths': {
        'prior_mean': 0.52,
        'net_evidence_update': -0.01,  # new repeated burial failures/resistance,
        # rising community share; attenuated for cumulative target and deferrals
        'concentration': 8.0,
    },
}
# CFR diagnostic only: neither parameter changes the CSV or estimates delay.
# Fraction of eventual deaths among onset-cohort cases that has occurred by anchor.
MATURITY_SCENARIOS = (0.90, 0.95, 1.00)
# Relative completion of reports of already-occurred deaths vs onset cases.
REPORT_COMPLETION_RATIO_SCENARIOS = (0.90, 1.00, 1.10)
HISTORICAL_CFR_BENCHMARK = (0.30, 0.50)
# Sensitivity to the judgmental center: ±3 percentage points, not a second model.
CENTER_SENSITIVITY = 0.03
NUMERICS = {'continued_fraction_tolerance': 3e-14,
            'continued_fraction_iterations': 300, 'tiny': 1e-300,
            'quantile_bisections': 90}

LABELS = ([f'lo{x}' for x in range(90, 0, -10)] + ['median'] +
          [f'hi{x}' for x in range(10, 100, 10)])
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity'] + LABELS


def beta_fraction(a, b, x):
    """Continued fraction for the regularized incomplete beta function."""
    qab, qap, qam = a + b, a + 1, a - 1
    c = 1.0
    d = 1 - qab * x / qap
    if abs(d) < NUMERICS['tiny']:
        d = NUMERICS['tiny']
    d = 1 / d
    h = d
    for m in range(1, NUMERICS['continued_fraction_iterations'] + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        c = 1 + aa / c
        if abs(d) < NUMERICS['tiny']:
            d = NUMERICS['tiny']
        if abs(c) < NUMERICS['tiny']:
            c = NUMERICS['tiny']
        d = 1 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        c = 1 + aa / c
        if abs(d) < NUMERICS['tiny']:
            d = NUMERICS['tiny']
        if abs(c) < NUMERICS['tiny']:
            c = NUMERICS['tiny']
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < NUMERICS['continued_fraction_tolerance']:
            return h
    raise ArithmeticError('Incomplete beta did not converge')


def beta_cdf(x, a, b):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    term = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                    + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1) / (a + b + 2):
        return term * beta_fraction(a, b, x) / a
    return 1 - term * beta_fraction(b, a, 1 - x) / b


def beta_ppf(p, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(NUMERICS['quantile_bisections']):
        mid = (lo + hi) / 2
        if beta_cdf(mid, a, b) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def load_anchor():
    rows = list(csv.DictReader(INPUT.open()))
    rows = sorted((r for r in rows if r['nom'] == 'DRC' and
                   r['date'] <= CUTOFF[:10]), key=lambda r: r['date'])
    fields = {m: f'national_cumulative_confirmed_{m}' for m in PARAMETERS}
    anchor_date = max(r['date'] for r in rows if any(r[f] for f in fields.values()))
    anchors, dates = {}, {}
    for metric, field in fields.items():
        last = [r for r in rows if r['date'] <= anchor_date and r[field]][-1]
        anchors[metric], dates[metric] = int(last[field]), last['date']
    return rows, anchor_date, anchors, dates


def validate(export_rows, quantiles):
    assert len(export_rows) == 6
    assert set((r['metric'], r['quantity']) for r in export_rows) == {
        (m, q) for m in PARAMETERS for q in
        ['reporting_rate', 'underreporting_rate', 'underreporting_factor']}
    for row in export_rows:
        assert list(row) == HEADER and row['country'] == 'DRC'
        vals = [float(row[k]) for k in LABELS]
        assert vals == sorted(vals)
        q = row['quantity']
        assert all((0 < v <= 1 if q == 'reporting_rate' else
                    0 <= v < 1 if q == 'underreporting_rate' else v >= 1)
                   for v in vals)
        exact = quantiles[row['metric']][q]
        digits = 2 if q == 'underreporting_factor' else 3
        assert all(row[k] == f'{v:.{digits}f}' for k, v in zip(LABELS, exact))
    for m in PARAMETERS:
        rr = next(r for r in export_rows if r['metric'] == m and r['quantity'] == 'reporting_rate')
        ur = next(r for r in export_rows if r['metric'] == m and r['quantity'] == 'underreporting_rate')
        uf = next(r for r in export_rows if r['metric'] == m and r['quantity'] == 'underreporting_factor')
        for i, label in enumerate(LABELS):
            opposite = LABELS[-1-i]
            r = float(rr[opposite])
            assert abs(float(ur[label]) + r - 1) <= 0.001000001
            # Check reciprocal consistency using the full rounding cells;
            # simply comparing 1/(rounded rate) to rounded factor is invalid.
            f = float(uf[label])
            assert max(r - 0.0005, 1 / (f + 0.005)) <= min(
                r + 0.0005, 1 / (f - 0.005)) + 1e-12
        exact = quantiles[m]
        for i in range(19):
            assert exact['underreporting_rate'][i] == 1 - exact['reporting_rate'][-1-i]
            assert exact['underreporting_factor'][i] == 1 / exact['reporting_rate'][-1-i]


def main():
    rows, anchor_date, anchors, metric_dates = load_anchor()
    prior_rows = list(csv.DictReader(PRIOR.open()))
    prior_date = prior_rows[0]['anchor_date']
    prior_anchor = next(r for r in rows if r['date'] == prior_date)
    latest = next(r for r in rows if r['date'] == anchor_date)
    crude = anchors['deaths'] / anchors['cases']
    old_crude = int(prior_anchor['national_cumulative_confirmed_deaths']) / int(prior_anchor['national_cumulative_confirmed_cases'])
    unresolved = anchors['cases'] - anchors['deaths'] - int(latest['national_cumulative_recovered_cases'])
    quantiles, output_rows, sensitivity = {}, [], {}
    for metric, settings in PARAMETERS.items():
        mu = settings['prior_mean'] + settings['net_evidence_update']
        k = settings['concentration']
        a, b = mu * k, (1 - mu) * k
        settings.update(mean=mu, alpha=a, beta=b)
        r = [beta_ppf(p, a, b) for p in PROBS]
        assert max(abs(beta_cdf(x, a, b) - p) for x, p in zip(r, PROBS)) < 1e-10
        quantiles[metric] = {
            'reporting_rate': r,
            'underreporting_rate': [1 - x for x in reversed(r)],
            'underreporting_factor': [1 / x for x in reversed(r)],
        }
        sensitivity[metric] = {str(delta): 1 / beta_ppf(0.5, (mu + delta) * k,
                                (1 - mu - delta) * k)
                               for delta in [-CENTER_SENSITIVITY, 0, CENTER_SENSITIVITY]}
        for quantity, values in quantiles[metric].items():
            digits = 2 if quantity == 'underreporting_factor' else 3
            row = dict(zip(HEADER[:5], [DATE, anchor_date, 'DRC', metric, quantity]))
            row.update({label: f'{v:.{digits}f}' for label, v in zip(LABELS, values)})
            output_rows.append(row)
    validate(output_rows, quantiles)
    folder = ROOT / 'forecasts/underreporting'
    folder.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        out = folder / f'{DATE}_full{suffix}.csv'
        md = ROOT / f'reasoning/{DATE}_underreporting-full{suffix}.md'
        audit = ROOT / f'reasoning/code/{DATE}_underreporting-audit{suffix}.json'
        if not any(p.exists() for p in [out, md, audit]):
            break
        version += 1
    with out.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(output_rows)
    exported = list(csv.DictReader(out.open()))
    validate(exported, quantiles)
    cr, dr = [quantiles[m]['reporting_rate'][9] for m in PARAMETERS]
    corrected_ratio = crude * cr / dr
    cfr_sensitivity = [{'maturity': m, 'relative_report_completion': l,
                        'implied_eventual_CFR': corrected_ratio * l / m}
                       for m in MATURITY_SCENARIOS
                       for l in REPORT_COMPLETION_RATIO_SCENARIOS]
    summary = {
        'forecast_date': DATE, 'cutoff': CUTOFF, 'anchor_date': anchor_date,
        'anchors': anchors, 'metric_observation_dates': metric_dates,
        'parameters': PARAMETERS, 'numerics': NUMERICS,
        'probabilities': PROBS, 'labels': LABELS, 'quantiles_unrounded': quantiles,
        'crude_CFR': crude, 'prior_crude_CFR': old_crude,
        'unresolved_recorded_outcomes': unresolved,
        'delay_unadjusted_anchor_scaled_totals': {
            m: [anchors[m] * v for v in quantiles[m]['underreporting_factor']]
            for m in PARAMETERS},
        'corrected_ratio_of_marginal_medians': corrected_ratio,
        'CFR_sensitivity_only': cfr_sensitivity,
        'center_sensitivity_only': sensitivity,
        'input_sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in [INPUT, PRIOR, ROOT/'run-context.json']},
        'validation': 'PASS: six rows; exact header; ranges; ordering; every transform before and after rounding',
        'csv': str(out.relative_to(ROOT)),
    }
    audit.write_text(json.dumps(summary, indent=2) + '\n')
    result_lines = []
    for metric in PARAMETERS:
        q = quantiles[metric]
        f = q['underreporting_factor']
        u = q['underreporting_rate']
        result_lines.append(f"| {metric} | {q['reporting_rate'][9]:.6f} | {u[9]:.3f} ({u[0]:.3f}–{u[-1]:.3f}) | {f[9]:.2f} ({f[0]:.2f}–{f[-1]:.2f}) | {anchors[metric]*f[9]:,.0f} ({anchors[metric]*f[0]:,.0f}–{anchors[metric]*f[-1]:,.0f}) |")
    checkpoint_lines = [f"| {m} | " + ' | '.join(f'{quantiles[m]["reporting_rate"][i]:.9f}' for i in [0, 4, 9, 14, 18]) + ' |' for m in PARAMETERS]
    md.write_text(f'''# DRC permanent-underreporting nowcast — {DATE}

This is an evidence-elicited, present-state estimate of the share of true symptomatic Bundibugyo Ebola cases and attributable deaths **never reported as confirmed**. Cases are indexed by symptom onset and deaths by date of death through **{anchor_date}**. Asymptomatic infections are outside the symptom-onset denominator. Late reports are included in eventual ascertainment, not counted as permanent loss. There are no forecast horizons.

Forecast date: **{DATE}**; frozen publication/information cutoff: **{CUTOFF}**, from `run-context.json`. Country: **DRC**. Anchor: **{anchors['cases']:,} confirmed cases and {anchors['deaths']:,} confirmed deaths on {anchor_date}**. Both metric-specific observations are on that date; this is the latest eligible date with either confirmed cumulative field populated.

## Reproducibility and provenance

Run `python reasoning/code/2026-10-13_underreporting.py` from the repository root. The standard-library generator is [code/2026-10-13_underreporting.py](code/2026-10-13_underreporting.py); the full-precision quantiles, parameters, input hashes, diagnostics, and validation result are in [code/{audit.name}](code/{audit.name}). Output: `{out.relative_to(ROOT)}`. Re-runs preserve existing outputs and select the next `_vN` suffix. No CSV estimate is hard-coded: all 114 numerical entries are inverse-beta quantiles or their transforms.

Inputs were discovered by listing the requested directories. The latest cumulative summaries, rather than the older dated September run logs, contain observations through 10 October and INSP publication dates through 11 October. Their screened-report inventories extend through 12 October. All selected evidence was available before the issue cutoff. No operational biological or clinical material enters the analysis.

* `data/processed/DRC_numerical_data_daily.csv`: sole reference for national case/death counts, recoveries, and suspected-series status. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the 10 October INSP fallback, overriding a GitHub series ending 9 October. The metadata's July `checked_at` is stale and is not the cutoff. The final combined CSV is authoritative.
* `data/context-summaries/context_summary.json`: zero-based entries 18 (contacts), 19 (reporting completeness), 28 (missing provincial submissions), 37 (refusals), 63 (burial resistance), 126 and 287 (access/security), 134 (community alerts), 141 (community-death share), 181 (contact listing and alert processing), 240 (death alerts), and 252 (community reporting). Entry identifiers enable direct lookup without opening underlying mixed-content reports.
* `data/npi-summaries/npi_summary.json`: entries 3 (contacts), 4 (Ituri burial outcomes), 148 (North Kivu burial outcomes), and 13 (access disruption). Selected INSP reports have `date_report` 5–11 October for activities on 4–10 October; 2 October comparator observations were published 3 October.
* `data/spread-summaries/spread_summary.json`: DRC geographic descriptions, including entry 79, Alimbongo, with a later observation on 6 October, published 7 October. Geographic heterogeneity informs uncertainty; no alternative national counts are imported.
* `data/pharma-summaries/pharma_summary.json`: reviewed for safe population access context and source dates only. Entry 0 records a free-care policy as a potential access counterweight, but there is no measured effect on eventual confirmation. No quantitative ascertainment adjustment uses pharmaceutical material.
* Mounted prior: `reasoning/2026-10-06_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-06_full.csv`. Earlier reasoning/scripts mentioned inside that prior are not mounted and were not treated as independently verified inputs.

The WHO weekly community-death observation in context entry 141 has an unknown `date_report` and filename `2026-10-04_afro_who_reports.pdf`. Its screening record is dated **10 October**, establishing availability before this run's cutoff; 4 October is the observation endpoint, not an invented publication date. The other selected summary evidence has explicit publication dates. Local report references are provenance, not newly fetched web inputs. The anchor metadata gives [INSP SitRep 149, data 10 October, publication 11 October per summary history](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/); the underlying report was not opened.

## Bounded external context

Only high-level findings were used; current-outbreak numerical snippets returned by search were excluded from inputs. Web findings were retrieved for this run on 13 October, and the cited publications predate the cutoff.

1. [WHO Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617) gives historical Bundibugyo CFRs of approximately **30% and 50%**. These are reported historical CFRs with their own ascertainment limitations, not a known true CFR for this outbreak. Only that historical comparison is used.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161) describes substantial spatial and temporal variation in Ebola reporting and disproportionate omission of non-hospitalized cases; published reporting estimates summarized there span **0.33–0.83**. This supports broad uncertainty and the possibility of missed nonfatal illness, not a transported DRC estimate.

No current national capture-recapture estimate, representative serosurvey, complete death-registration denominator, or linked event-level data is available in the permitted repository evidence. Thus these are judgmental uncertainty distributions, not an identified statistical posterior or empirically calibrated coverage intervals.

## Anchor arithmetic and CFR, with censoring separated

Crude CFR = `{anchors['deaths']}/{anchors['cases']} = {crude:.6f}` (**{100*crude:.2f}%**). At the prior anchor, 2 October, it was `4080/8442 = {old_crude:.6f}`. Since then the reference series added `{anchors['cases']}-8442 = {anchors['cases']-8442}` confirmed cases and `{anchors['deaths']}-4080 = {anchors['deaths']-4080}` confirmed deaths; CFR changed by `{100*(crude-old_crude):.4f}` percentage points. This is little evidence for a large change in relative capture, but cannot validate absolute completeness.

Recorded recoveries at the anchor are `{latest['national_cumulative_recovered_cases']}`; the unresolved field difference is `{anchors['cases']}-{anchors['deaths']}-{latest['national_cumulative_recovered_cases']} = {unresolved}`. This is `{100*unresolved/anchors['cases']:.2f}%` of confirmed cases, but includes incomplete outcome recording as well as unresolved illness. It is **not** a forecast of future deaths. The complete-outcome shortcut `deaths/(deaths+recoveries)` is inappropriate without outcome linkage.

Ignoring reporting timing solely for a diagnostic, corrected death/case ratio = `(D/r_d)/(C/r_c) = {crude:.6f} × r_c/r_d`. The historical 30–50% comparator corresponds to relative rates `{0.30/crude:.3f}–{0.50/crude:.3f}` only if event/report timing is comparable. It does not identify either rate.

To explicitly allow deaths among recent cases that have not yet occurred, let `m` be the fraction of eventual deaths in the onset cohort that has occurred by the anchor. Let `L_d/L_c` be the ratio of eventual-to-current report completion for already-occurred deaths versus onset cases. An illustrative eventual CFR is `crude_CFR × r_c/r_d × (L_d/L_c)/m`. At the marginal rate medians the unsmoothed corrected ratio is **{100*corrected_ratio:.2f}%**. The named maturity scenarios `m = 1.00, 0.95, 0.90`, with balanced report completion, imply **{100*corrected_ratio:.2f}%, {100*corrected_ratio/0.95:.2f}%, {100*corrected_ratio/0.90:.2f}%**. Allowing the relative report-completion scenarios `0.90, 1.00, 1.10` gives a full diagnostic range of **{100*min(x['implied_eventual_CFR'] for x in cfr_sensitivity):.1f}–{100*max(x['implied_eventual_CFR'] for x in cfr_sensitivity):.1f}%**.

These are sensitivity assumptions, not estimated delays or asserted biological parameters. They do not change any CSV value, allocate future deaths into the anchor death target, or create a late-reporting output. Elevated crude CFR supplies weak directional support for greater omission of milder cases, but severe disease, differential death ascertainment, incomplete outcomes, and reporting balance can also affect it. I therefore use CFR as a center plausibility check, not as a likelihood that narrows either distribution. Marginal quantiles do not specify a joint case/death distribution; the ratio of medians is not a posterior median CFR.

## Ascertainment signals and their combination

| Signal and repository locator | Arithmetic / latest safe finding | Interpretation and model contribution |
|---|---|---|
| Contact listing, context 181 | About 8 listed contacts per case versus 40–60 expected at 10 August: `8/60–8/40 = 13.3–20.0%`; the source estimates actual tracing coverage at 12–18%. | Strong historical downward pressure on case ascertainment, retained in `cases.prior_mean`. Stale and conditional on detected cases; not a reporting probability and not evidence for a fresh weekly decrement. |
| Follow-up, context 18; NPI 3 | 2 October: 73.1%; 4–9 October: 79.7, 80.4, 82.0, 80.0, 83.5, 83.1%, whose unweighted mean is `{sum([79.7,80.4,82.0,80.0,83.5,83.1])/6:.2f}%`. Latest: `15672/19346 = {100*15672/19346:.2f}%`, or `95−81 = 14` percentage points below the stated threshold. | Moderate downward baseline pressure, modest positive new evidence. Latest rate excludes Ituri, and South Ubangi submissions are incomplete; improvement is not a comparable national probability. Helps keep the net case update at zero. |
| Community alerts, context 134 | North Kivu: 26.8% of expected alerts on 4 October, 41.4% on 7 October; `396/650 = {100*396/650:.2f}%` on 10 October, versus 71.7% on 2 October. | Moderate-to-strong negative case signal despite some recovery during the week. Expected-alert targets are not true-case denominators. Offsets improved follow-up. |
| Community reporting, context 252; province gaps, context 28 | Ituri `11/28 = {100*11/28:.2f}%` of health zones reporting community-engagement activity on 10 October, versus `9/28 = {100*9/28:.2f}%` on 1 October. Ituri did not submit updated alert/contact data on 10 October. | Persistent incompleteness and geographic heterogeneity. Activity submissions are not case capture; missing submissions may be temporary. Preserve wide case/death distributions, with no direct permanent-loss subtraction. |
| Access, refusal, mild illness | Context 37 documents a suspected person's transfer refusal on 7 October; context 287 documents an attack during contact identification on 6 October. NPI 13 records an access interruption from 3 October. | Downward pressure on both metrics; nonfatal illness plausibly less visible. No national mild-case or abscondment denominator. Already confirmed abscondments do not themselves become unreported cases. These support baseline case/death separation and offset positive case-process signals. |
| Community-death share, context 141 | 61.3% during 14–20 September, 64.1% the next week, 67.0% during 28 September–4 October: `67.0−64.1 = 2.9` percentage-point increase. | Strong persistent warning about death ascertainment, modest new negative evidence combined with burial refusals. These deaths were already confirmed; 67% is emphatically not a missed-death fraction. |
| Burial failures, NPI 4; context 63 | Ituri failures on 8, 9, 10 October: `32/99 = {100*32/99:.2f}%`, `26/91 = {100*26/91:.2f}%`, `23/108 = {100*23/108:.2f}%`. Pooled alert-episode ratio `(32+26+23)/(99+91+108) = {100*(32+26+23)/(99+91+108):.2f}%`. | Strong direct pathway to missed deaths, but these are burial-alert episodes, not unique Ebola deaths. Carryovers can repeat and failed burial does not establish failed confirmation. Combined with rising community share, motivates only `deaths.net_evidence_update = −0.01`. No separate multiplicative losses. |
| Active response and deferrals, NPI 4 and 148 | Ituri completed `70/108 = {100*70/108:.2f}%` of burial alerts on 10 October. North Kivu completed `53/101 = {100*53/101:.2f}%`; 37 were carried over and 48 deferred to the next day. Context 19 reports 95.0% point-of-entry/control submission completeness in its three-province table. | Active reporting and greater visibility of death support higher death capture than case capture. Deferred alerts explicitly belong to delay unless shown permanently lost. They attenuate, rather than enlarge, the negative death update. |
| Suspected cases never confirmed | Processed suspected-case and suspected-death fields last populated on 5 August and 11 July, respectively. There are 945 suspected people in isolation on 10 October. | No denominator of true suspected cases permanently excluded, no longitudinal disposition linkage. The 945 are neither confirmed Ebola cases nor necessarily permanently missed. Zero direct adjustment; retain uncertainty. |
| Harmonization | Missing confirmed fields on 7–8 October; 10 October enters through the metadata's INSP fallback. Some provincial allocations in older summaries were unresolved. | Gaps, delayed submission, and reconciliations are not permanent loss. No interpolation of missing confirmed daily values and no extra undercount multiplier. |

The processed CSV's last suspected-case value is **282 on 5 August**, whereas the metadata's individual GitHub descriptor stops at **270 on 4 August**. This corrects the prior reasoning's stale suspected-series endpoint; the combined CSV controls. Neither value measures never-confirmed true cases. Summary percentages sometimes use restricted provinces while their prose calls them national; I retain the restricted-denominator caveat rather than interpreting shifts as national ascertainment changes. No conflicting outside national totals replace the reference series.

**Cases:** retain the mounted prior's mean 0.42. The new evidence offers a modest positive contact-follow-up signal and persistent negative alert, access, and submission signals; there is no direct ascertainment denominator supporting a material cumulative-rate change. `cases.net_evidence_update = 0.00` is an explicit net judgment, not a multiplication or average of process percentages. Keep concentration 9, because additional process reports do not resolve the principal uncertainty.

**Deaths:** use the prior mean 0.52 minus a **one-percentage-point** cumulative revision for the combined new community-death and refusal/failure evidence, giving 0.51. The magnitude is deliberately small relative to local process gaps: the target includes the entire outbreak, evidence overlaps, alerts include non-Ebola deaths, and deferrals can resolve. It is a reassessment of cumulative capture, not an assertion that each week's event cohort loses one point. Active death-alert/burial systems and visibility of fatal illness keep mean death reporting above mean case reporting. Concentration remains 8: death uncertainty is especially dependent on the unseen community denominator.

No signal has an independently identified causal coefficient. The named means, net shifts, and concentrations are the complete set of ascertainment judgments; the detailed arithmetic makes their evidence basis inspectable without pretending those process ratios are probabilities of permanent capture. The older serosurvey and capture-recapture examples in the prior were not re-used quantitatively. No quantitative effect is assigned to free care, pharmaceuticals, spread, or absent suspected-case dispositions.

## Distribution and every CSV quantile

For each metric `r ~ Beta(alpha, beta)`, with `mu = prior_mean + net_evidence_update`, `alpha = mu × concentration`, and `beta = (1−mu) × concentration`.

| Metric | Prior mean | Net update | Current mean | Concentration | Alpha | Beta |
|---|---:|---:|---:|---:|---:|---:|
| Cases | 0.42 | 0.00 | {PARAMETERS['cases']['mean']:.2f} | 9 | {PARAMETERS['cases']['alpha']:.2f} | {PARAMETERS['cases']['beta']:.2f} |
| Deaths | 0.52 | −0.01 | {PARAMETERS['deaths']['mean']:.2f} | 8 | {PARAMETERS['deaths']['alpha']:.2f} | {PARAMETERS['deaths']['beta']:.2f} |

Concentrations are elicited uncertainty controls, not sample sizes. These broad beta marginals incorporate the combined evidence once; repeated reports are not independent observations. Their support allows substantially better or worse completeness than the historical point estimates.

For the 19 columns `lo90, lo80, …, lo10, median, hi10, …, hi90`, use probabilities `p = 0.05, 0.10, …, 0.95`. If `Q` is the inverse beta CDF, the three rows for a metric are exactly:

* `reporting_rate(p) = Q(p)`;
* `underreporting_rate(p) = 1 − Q(1−p)`;
* `underreporting_factor(p) = 1 / Q(1−p)`.

The script computes reporting quantiles once and reverses that array for both decreasing transforms, so all medians and bounds are coherent before rounding. Rates use three decimals and factors two. Every full-precision value is included in the audit JSON. Checkpoints:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
{chr(10).join(checkpoint_lines)}

## Results, context totals, and prior comparison

| Metric | Median reporting rate | Median never-reported share (90% interval) | Median factor (90% interval) | Anchor-scaled total (90% interval) |
|---|---:|---:|---:|---:|
{chr(10).join(result_lines)}

Anchor-scaled totals are `current reported anchor / permanent reporting rate`. They are **delay-unadjusted context proxies**, not full onset/death-date nowcasts: pending reports require a separate completion correction. If the reported anchor contains only events through the anchor, positive pending reports would increase these totals. They must not be interpreted as incorporating estimated future reporting. The CSV contains only rates and factors.

The mounted 6 October forecast had anchor 2 October (8,442 cases; 4,080 deaths), case factor **2.42 (1.45–5.76)** and death factor **1.92 (1.26–4.12)**. Observed later confirmations rose but apparent CFR remained stable. That supports continuity of the relative correction, not validation of latent underreporting: no true totals were subsequently observed. The case distribution is unchanged after balancing the new signals; the death mean falls from 0.52 to 0.51, producing the factor above. Concentrations are unchanged. We also correct the prior's suspected-series endpoint and make the reporting-delay limitation of anchor-scaled totals explicit.

Center sensitivity, holding each concentration fixed: moving the case mean by −0.03 or +0.03 changes its median factor to **{sensitivity['cases']['-0.03']:.2f} or {sensitivity['cases']['0.03']:.2f}**; doing the same for deaths gives **{sensitivity['deaths']['-0.03']:.2f} or {sensitivity['deaths']['0.03']:.2f}**. These alternative judgment settings are diagnostic only; the CSV uses the single distribution above for each metric.

## Uncertainties and validation

Uncertainty is dominated by absence of an all-case/all-death denominator, conditional surveillance indicators, selection toward severe disease, geographic heterogeneity, repeated alert episodes, unknown eventual disposition, event/report date mismatch, and transferability of historical CFRs. No evidence can separate permanent omission from eventual confirmation for individual pending records. The distinction is maintained by modeling eventual capture directly and assigning no permanent loss to backlog counts. The chosen death-above-case center is evidence-informed, not proof that every location or event cohort has that ordering.

The generator validates the saved file, and `reasoning/code/2026-10-13_validate_underreporting.py` independently checks its schema, quantiles, and transforms. Confirmed: **6 rows**, exact **24-column** requested header, DRC only, both metrics × all three quantities, no horizon columns, reporting rates in `(0,1]`, underreporting rates in `[0,1)`, factors `≥1`, and all 19 entries monotonically ordered in every row. Every median and bound maps to the same reporting-rate distribution; export checks account for the full rate/factor rounding cells. All current-outbreak numerical inputs trace to the repository; external inputs are dated and linked above; all model judgments and numerical tolerances are named in the generator. The independent validator's output records the numerical inversion check.
''')
    print(json.dumps({'csv': str(out), 'reasoning': str(md), 'audit': str(audit),
                      'anchor': anchors, 'anchor_date': anchor_date,
                      'factors': {m: [quantiles[m]['underreporting_factor'][i]
                                     for i in [0, 9, 18]] for m in PARAMETERS},
                      'validation': 'PASS'}, indent=2))


if __name__ == '__main__':
    main()
