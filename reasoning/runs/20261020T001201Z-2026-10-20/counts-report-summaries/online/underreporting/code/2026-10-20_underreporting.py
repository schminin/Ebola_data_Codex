"""DRC permanent ascertainment nowcast. Run from /work with Python 3.

Standard library only. Parameters are elicited judgments, not fitted sample sizes.
All current-outbreak numerical observations below originate in repository files.
No event-delay estimate or operational biological/clinical material is used.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = "2026-10-20"
ISSUE_TIME = "2026-10-20T00:35:36Z"  # User's pipeline runtime contract.
SERIES = "data/processed/DRC_numerical_data_daily.csv"
PRIOR_CSV = "prior_forecasts/underreporting/2026-10-13_full.csv"
PRIOR_REASONING = "reasoning/2026-10-13_underreporting-full.md"
PARAMETERS = {
    "cases": {
        "prior_mean": 0.42,
        "net_evidence_update": -0.01,
        "concentration": 9.0,
        "basis": "Prior center; small cumulative revision for weaker follow-up, continued refusals/access gaps, and geographic heterogeneity; alert improvements attenuate it.",
    },
    "deaths": {
        "prior_mean": 0.51,
        "net_evidence_update": 0.0,
        "concentration": 8.0,
        "basis": "Prior center; no newer community-death share; continued burial failures but no clear worsening of pooled failure ratios. Deferrals are not permanent loss.",
    },
}
# Named sensitivity assumptions; these do not change the CSV distributions.
CFR_MATURITY_SCENARIOS = [1.0, 0.95, 0.90]
RELATIVE_REPORT_COMPLETION_SCENARIOS = [0.90, 1.0, 1.10]
MEAN_SENSITIVITY_SHIFTS = [-0.03, 0.03]
HISTORICAL_REPORTED_CFR_RANGE = [0.30, 0.50]
HISTORICAL_ADJUSTED_CFR_CENTERS = [0.314, 0.251]
HISTORICAL_ADJUSTED_CFR_INTERVALS = [[0.218, 0.428], [0.163, 0.346]]
# Carefully transcribed population-surveillance summaries, with zero-based indices.
# These are interpretation diagnostics, not independent likelihood observations.
SIGNALS = {
    "followup_current": {"seen": 25164, "listed": 32744, "target": 0.95,
        "event_date": "2026-10-18", "publication_date": "2026-10-19", "source": "data/npi-summaries/npi_summary.json[3]"},
    "followup_prior": {"seen": 15672, "listed": 19346, "event_date": "2026-10-10", "publication_date": "2026-10-11", "source": "data/npi-summaries/npi_summary.json[3]"},
    "contact_listing": {"listed_per_case": 8, "expected_range": [40, 60], "event_date": "2026-08-10", "source": "data/context-summaries/context_summary.json[181]"},
    "community_alert_percentages": {"values": [40.9, 66.9, 72.2, 86.3, 40.5], "event_dates": ["2026-10-11", "2026-10-12", "2026-10-13", "2026-10-14", "2026-10-15"], "source": "data/context-summaries/context_summary.json[134]"},
    "community_death_share": {"value": 0.67, "event_end_date": "2026-10-04", "availability_date": "2026-10-10", "source": "data/context-summaries/context_summary.json[141]; screened_reports.json"},
    "ituri_failures_recent": {"failed": [32, 24, 31, 9, 21], "alerts": [113, 102, 99, 89, 76], "event_dates": ["2026-10-13", "2026-10-15", "2026-10-16", "2026-10-17", "2026-10-18"], "source": "data/npi-summaries/npi_summary.json[4]"},
    "ituri_failures_prior": {"failed": [32, 26, 23], "alerts": [99, 91, 108], "event_dates": ["2026-10-08", "2026-10-09", "2026-10-10"], "source": "data/npi-summaries/npi_summary.json[4]"},
    "north_kivu_burial_latest": {"completed": 62, "new_alerts": 55, "carried": 47, "deferred": 40, "event_date": "2026-10-18", "publication_date": "2026-10-19", "source": "data/npi-summaries/npi_summary.json[148]"},
    "ituri_community_reporting": {"current": [10, 28], "prior": [11, 28], "event_date": "2026-10-12", "publication_date": "2026-10-13", "source": "data/context-summaries/context_summary.json[252]"},
}
WEB_SOURCES = [
    {"url": "https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606", "publication_date": "2026-06-08", "used": "Historical reported Bundibugyo CFRs of 30% and 50% only"},
    {"url": "https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161", "publication_date": "2018-01-22", "used": "Spatiotemporal variability of Ebola reporting; summarized historical reporting estimates 0.33–0.83"},
    {"url": "https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article", "publication_date": "2026-09-16", "used": "Uganda 2007 reanalysis: adjusted CFR centers 31.4% and 25.1%, intervals, and 15% underascertainment; contextual sensitivity only"},
]
PROBS = [i / 20 for i in range(1, 20)]
QUANTILE_COLUMNS = [f"lo{i}" for i in range(90, 0, -10)] + ["median"] + [f"hi{i}" for i in range(10, 100, 10)]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QUANTILE_COLUMNS
CDF_TOLERANCE = 3e-14
INVERSION_ITERATIONS = 90
FULL_PRECISION_TOLERANCE = 1e-11


def beta_fraction(a, b, x):
    """Continued fraction for the regularized incomplete beta function."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1 / d
    result = d
    for m in range(1, 1001):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d, c = 1 + aa * d, 1 + aa / c
        if abs(d) < tiny:
            d = tiny
        if abs(c) < tiny:
            c = tiny
        d = 1 / d
        result *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d, c = 1 + aa * d, 1 + aa / c
        if abs(d) < tiny:
            d = tiny
        if abs(c) < tiny:
            c = tiny
        d = 1 / d
        delta = d * c
        result *= delta
        if abs(delta - 1) < CDF_TOLERANCE:
            return result
    raise ArithmeticError("Beta continued fraction failed to converge")


def beta_cdf(x, a, b):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    prefactor = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1) / (a + b + 2):
        return prefactor * beta_fraction(a, b, x) / a
    return 1 - prefactor * beta_fraction(b, a, 1 - x) / b


def beta_quantile(p, a, b):
    low, high = 0.0, 1.0
    for _ in range(INVERSION_ITERATIONS):
        middle = (low + high) / 2
        if beta_cdf(middle, a, b) < p:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def available_output_paths():
    version = 1
    while True:
        suffix = "" if version == 1 else f"_v{version}"
        paths = [ROOT / f"forecasts/underreporting/{FORECAST_DATE}_full{suffix}.csv",
                 ROOT / f"reasoning/{FORECAST_DATE}_underreporting-full{suffix}.md",
                 ROOT / f"reasoning/code/{FORECAST_DATE}_underreporting-audit{suffix}.json"]
        if not any(p.exists() for p in paths):
            return paths
        version += 1


def main():
    series = list(csv.DictReader((ROOT / SERIES).open()))
    eligible = sorted([r for r in series if r['nom'] == 'DRC' and r['date'] <= ISSUE_TIME[:10]], key=lambda r: r['date'])
    fields = {m: f"national_cumulative_confirmed_{m}" for m in PARAMETERS}
    anchor_date = max(r['date'] for r in eligible if any(r[f] for f in fields.values()))
    anchor_records = {m: next(r for r in reversed(eligible) if r['date'] <= anchor_date and r[f]) for m, f in fields.items()}
    anchors = {m: int(anchor_records[m][f]) for m, f in fields.items()}
    prior_rows = list(csv.DictReader((ROOT / PRIOR_CSV).open()))
    prior_date = prior_rows[0]['anchor_date']
    prior_observation = next(r for r in eligible if r['date'] == prior_date)
    latest = next(r for r in eligible if r['date'] == anchor_date)
    recovered = int(latest['national_cumulative_recovered_cases'])
    cfr = anchors['deaths'] / anchors['cases']
    prior_cfr = int(prior_observation[fields['deaths']]) / int(prior_observation[fields['cases']])
    rows, quantiles, distributions, totals = [], {}, {}, {}
    for metric, settings in PARAMETERS.items():
        mu = settings['prior_mean'] + settings['net_evidence_update']
        a, b = mu * settings['concentration'], (1 - mu) * settings['concentration']
        distributions[metric] = {"mean": mu, "alpha": a, "beta": b, **settings}
        q = [beta_quantile(p, a, b) for p in PROBS]
        assert max(abs(beta_cdf(x, a, b) - p) for x, p in zip(q, PROBS)) < FULL_PRECISION_TOLERANCE
        values = {"reporting_rate": q, "underreporting_rate": [1 - x for x in q[::-1]], "underreporting_factor": [1 / x for x in q[::-1]]}
        quantiles[metric] = values
        totals[metric] = [anchors[metric] * values['underreporting_factor'][i] for i in [0, 9, 18]]
        for quantity, v in values.items():
            assert all(x <= y for x, y in zip(v, v[1:]))
            if quantity == 'reporting_rate':
                assert all(0 < x <= 1 for x in v)
            elif quantity == 'underreporting_rate':
                assert all(0 <= x < 1 for x in v)
            else:
                assert all(x >= 1 for x in v)
            precision = 2 if quantity == 'underreporting_factor' else 3
            row = dict(zip(HEADER[:5], [FORECAST_DATE, anchor_date, 'DRC', metric, quantity]))
            row.update({col: f"{value:.{precision}f}" for col, value in zip(QUANTILE_COLUMNS, v)})
            rows.append(row)
    follow = SIGNALS['followup_current']; old_follow = SIGNALS['followup_prior']
    failures = SIGNALS['ituri_failures_recent']; old_failures = SIGNALS['ituri_failures_prior']
    diagnostics = {
        'crude_cfr': cfr, 'prior_crude_cfr': prior_cfr,
        'cfr_change_percentage_points': 100 * (cfr - prior_cfr),
        'confirmed_increments': {m: anchors[m] - int(prior_observation[f]) for m, f in fields.items()},
        'recovered': recovered, 'unresolved_field_difference': anchors['cases'] - anchors['deaths'] - recovered,
        'followup': follow['seen'] / follow['listed'],
        'followup_prior': old_follow['seen'] / old_follow['listed'],
        'failure_ratio': sum(failures['failed']) / sum(failures['alerts']),
        'failure_ratio_prior': sum(old_failures['failed']) / sum(old_failures['alerts']),
        'community_alert_average_percent': sum(SIGNALS['community_alert_percentages']['values']) / len(SIGNALS['community_alert_percentages']['values']),
        'last_populated_suspected_fields': {f: next({'date': r['date'], 'value': r[f]} for r in reversed(eligible) if r[f]) for f in ['national_cumulative_suspected_cases', 'national_cumulative_suspected_deaths']},
    }
    ratio_center = cfr * quantiles['cases']['reporting_rate'][9] / quantiles['deaths']['reporting_rate'][9]
    diagnostics['corrected_ratio_at_marginal_medians'] = ratio_center
    diagnostics['cfr_sensitivity'] = [{'maturity': m, 'relative_report_completion': l, 'cfr': ratio_center * l / m} for m in CFR_MATURITY_SCENARIOS for l in RELATIVE_REPORT_COMPLETION_SCENARIOS]
    diagnostics['factor_center_sensitivity'] = {metric: {str(shift): 1 / beta_quantile(0.5, (d['mean'] + shift) * d['concentration'], (1 - d['mean'] - shift) * d['concentration']) for shift in MEAN_SENSITIVITY_SHIFTS} for metric, d in distributions.items()}
    paths = available_output_paths()
    for p in paths:
        p.parent.mkdir(parents=True, exist_ok=True)
    with paths[0].open('x', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader(); writer.writerows(rows)
    reread = list(csv.DictReader(paths[0].open()))
    assert len(reread) == 6 and list(reread[0]) == HEADER
    assert reread == rows
    inputs = [SERIES, PRIOR_CSV, PRIOR_REASONING, 'data/processed/DRC_numerical_data_daily_metadata.json'] + [f'data/{k}-summaries/{k}_summary.json' for k in ['context', 'npi', 'spread', 'pharma']] + ['data/context-summaries/screened_reports.json']
    audit = {
        'forecast_date': FORECAST_DATE, 'issue_time': ISSUE_TIME, 'anchor_date': anchor_date,
        'anchors': anchors, 'metric_observation_dates': {m: r['date'] for m, r in anchor_records.items()},
        'parameters': distributions, 'signals': SIGNALS, 'web_sources': WEB_SOURCES,
        'sensitivity_parameters': {'maturity': CFR_MATURITY_SCENARIOS, 'relative_report_completion': RELATIVE_REPORT_COMPLETION_SCENARIOS, 'mean_shifts': MEAN_SENSITIVITY_SHIFTS, 'historical_reported_cfr': HISTORICAL_REPORTED_CFR_RANGE, 'historical_adjusted_cfr_centers': HISTORICAL_ADJUSTED_CFR_CENTERS, 'historical_adjusted_cfr_intervals': HISTORICAL_ADJUSTED_CFR_INTERVALS},
        'probabilities': PROBS, 'quantile_columns': QUANTILE_COLUMNS, 'full_precision_quantiles': quantiles,
        'anchor_scaled_totals_delay_unadjusted': totals, 'diagnostics': diagnostics,
        'input_sha256': {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs},
        'generator_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'paths': {'csv': str(paths[0].relative_to(ROOT)), 'reasoning': str(paths[1].relative_to(ROOT))},
        'generation_checks': 'passed; independent validator required separately',
    }
    paths[2].write_text(json.dumps(audit, indent=2) + '\n')
    paths[1].write_text(make_report(audit, prior_rows, paths, latest))
    print(json.dumps({'paths': [str(p.relative_to(ROOT)) for p in paths], 'anchors': anchors, 'anchor_date': anchor_date, 'results': {m: {'factor': [quantiles[m]['underreporting_factor'][i] for i in [0, 9, 18]], 'never_reported_share': [quantiles[m]['underreporting_rate'][i] for i in [0, 9, 18]]} for m in PARAMETERS}}, indent=2))


def make_report(audit, prior_rows, paths, latest):
    q, d = audit['full_precision_quantiles'], audit['diagnostics']
    c, deaths = audit['anchors']['cases'], audit['anchors']['deaths']
    result_table = '\n'.join(f"| {m} | {q[m]['reporting_rate'][9]:.6f} | {q[m]['underreporting_rate'][9]:.3f} ({q[m]['underreporting_rate'][0]:.3f}–{q[m]['underreporting_rate'][-1]:.3f}) | {q[m]['underreporting_factor'][9]:.2f} ({q[m]['underreporting_factor'][0]:.2f}–{q[m]['underreporting_factor'][-1]:.2f}) | {audit['anchor_scaled_totals_delay_unadjusted'][m][1]:,.0f} ({audit['anchor_scaled_totals_delay_unadjusted'][m][0]:,.0f}–{audit['anchor_scaled_totals_delay_unadjusted'][m][2]:,.0f}) |" for m in PARAMETERS)
    checkpoint_table = '\n'.join('| ' + m + ' | ' + ' | '.join(f'{q[m]["reporting_rate"][i]:.9f}' for i in [0, 4, 9, 14, 18]) + ' |' for m in PARAMETERS)
    param_table = '\n'.join(f"| {m} | {x['prior_mean']:.2f} | {x['net_evidence_update']:+.2f} | {x['mean']:.2f} | {x['concentration']:g} | {x['alpha']:.2f} | {x['beta']:.2f} |" for m,x in audit['parameters'].items())
    prior_factors = {r['metric']: r for r in prior_rows if r['quantity'] == 'underreporting_factor'}
    maturity_values = ', '.join(f"{100*d['corrected_ratio_at_marginal_medians']/m:.2f}%" for m in CFR_MATURITY_SCENARIOS)
    sensitivity_range = [min(x['cfr'] for x in d['cfr_sensitivity']), max(x['cfr'] for x in d['cfr_sensitivity'])]
    return f'''# DRC permanent-underreporting nowcast — {FORECAST_DATE}

Forecast date **{FORECAST_DATE}**; shared information cutoff **{ISSUE_TIME}**, from the user-supplied pipeline runtime contract. Anchor **{audit['anchor_date']}**: **{c:,} confirmed cases and {deaths:,} confirmed deaths**, both observed on that date in `{SERIES}`. This is the latest eligible row with either cumulative confirmed field populated. Country is DRC only.

The target is the fraction of true symptomatic BDBV cases with onset through the anchor, or attributable deaths occurring through the anchor, that are **ever** reported as confirmed. True cases include people never tested; asymptomatic infections have no symptom-onset date and are outside this case denominator. Eventual reports arriving after the anchor count as reported. The CSV estimates permanent ascertainment, with no horizons and no estimate of reporting delay.

These are evidence-elicited uncertainty distributions. Available data do not identify absolute ascertainment: there is no representative all-case denominator, linked independent enumeration for capture-recapture, or complete event/report-date linkage. Intervals express model and judgment uncertainty, not calibrated frequentist coverage or a fitted Bayesian posterior.

## Reproduction, input selection, and provenance

Run `python reasoning/code/2026-10-20_underreporting.py` from `/work`, then `python reasoning/code/2026-10-20_validate_underreporting.py <CSV path> <audit path>`. The generator uses only Python's standard library, preserves existing outputs with the next `_vN` suffix, and writes all 114 numeric CSV values by inverse-beta computation and exact transforms. It also computes this report's result tables and diagnostics.

- CSV: `{paths[0].relative_to(ROOT)}`.
- Generator: [code/2026-10-20_underreporting.py](code/2026-10-20_underreporting.py).
- Full-precision audit, parameters, arithmetic, input hashes, and source URLs: [{paths[2].name}](code/{paths[2].name}).
- Independent validation: [code/2026-10-20_validate_underreporting.py](code/2026-10-20_validate_underreporting.py). Its saved result is appended to the audit after validation.

Directory discovery found the four cumulative `*_summary.json` files to be newer than the dated September run logs. Each summary has report histories reaching **19 October**, before the cutoff. Only population-level surveillance, access, and geography findings were used. Entries below are zero-based list indices; historical descriptions were not mistaken for new observations. No underlying operational reports were needed.

The sole reference for national case/death figures is `{SERIES}`. Its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, attributes the anchor to INSP fallback SitRep 157, data 18 October, published 19 October in the summary histories: [INSP source URL recorded in repository](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/). This URL is provenance, not a separately fetched count source. Metadata documents a 11 October case discrepancy (parser 9,065 versus retained series 9,066); the series controls. Missing confirmed fields on 7–8 October and reconciliations are reporting issues, not evidence of permanent omission.

Sources reviewed: `data/context-summaries/context_summary.json` (especially 18, 28, 37, 63, 126, 134, 141, 181, 240, 252, 302, 306, 338, 346, 349, 352); `data/npi-summaries/npi_summary.json` (3, 4, 13, 148); `data/spread-summaries/spread_summary.json` (79, 82–84, DRC geography); and `data/pharma-summaries/pharma_summary.json` (0, free-care access context only). New observations through 18 October were published on or before 19 October. Community-death share entry 141 ends on 4 October and has a null publication date; `data/context-summaries/screened_reports.json` records screening of that WHO report on 10 October, establishing pre-cutoff availability. It is carried forward as old evidence, not a new worsening.

Mounted prior files are `{PRIOR_REASONING}` and `{PRIOR_CSV}`. Earlier scripts and earlier forecasts referenced inside that reasoning are not mounted and are not claimed as independently reproduced. The current run's date/cutoff comes from this task's runtime contract, not a missing `run-context.json` or filesystem clock.

## Bounded external epidemiological context

All external inputs were retrieved on 20 October 2026, restricted to publications preceding the issue cutoff. Current-outbreak web counts were excluded; only the following historical or methodological findings enter interpretation:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical reported Bundibugyo CFRs around 30% and 50%. They are selected reported-outcome benchmarks, not known true CFRs for DRC.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): Ebola reporting varies across place and time; published reporting estimates summarized there span 0.33–0.83. This supports broad uncertainty, not direct transport of another outbreak's reporting rate.
3. [de Padua and Akhmetzhanov, Emerging Infectious Diseases, originally published 16 September 2026](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article): reanalysis of Uganda 2007 estimated adjusted CFRs of 31.4% (95% credible interval 21.8–42.8%) before and 25.1% (16.3–34.6%) after intervention, and 15% underascertainment. This historical estimate is much less omission than our DRC center and cautions against assuming all BDBV outbreaks have the same ascertainment. The differently situated historical outbreak is not a national DRC denominator; these estimates are sensitivity comparators only. No transmission parameter or biological-methods material is used.

The third source is newly considered in this run but was already published before the prior issue: it is not new current-outbreak evidence. It strengthens the uncertainty/transferability caveat, rather than creating a numerical likelihood or a forced change toward historical completeness.

## CFR arithmetic and separation from reporting delay

Apparent confirmed CFR is `{deaths}/{c} = {d['crude_cfr']:.6f}` (**{100*d['crude_cfr']:.2f}%**), versus `{d['prior_crude_cfr']:.6f}` at the prior 10 October anchor. Since then the series added **{d['confirmed_increments']['cases']} cases and {d['confirmed_increments']['deaths']} deaths**, and CFR changed by **{d['cfr_change_percentage_points']:.4f} percentage points**. These are newly reported totals, not event incidence or outcomes of one linked cohort.

Recorded recoveries are **{d['recovered']}** and the unresolved field difference is `{c}−{deaths}−{d['recovered']} = {d['unresolved_field_difference']}` (**{100*d['unresolved_field_difference']/c:.2f}%**). This includes incomplete outcome records; it is not an estimate of future deaths. We do not use `deaths/(deaths+recoveries)` as true CFR.

For a diagnostic only, let `r_c,r_d` be eventual reporting rates, `L_c,L_d` be eventual/current reporting-completion multipliers for events already occurring through the anchor, and `m` be the fraction of eventual fatal outcomes in the onset cohort already occurring by the anchor. Then an illustrative eventual CFR is `D/C × r_c/r_d × (L_d/L_c)/m`. This explicitly allows future outcomes and late reports, without adding either to permanent underreporting. Event/report linkage and these timing quantities are unavailable, so this equation cannot identify either reporting rate.

At the marginal reporting medians, the delay-unadjusted corrected ratio is **{100*d['corrected_ratio_at_marginal_medians']:.2f}%**. Named maturity scenarios `m = 1.00, 0.95, 0.90`, with balanced reporting completion, imply **{maturity_values}**. Allowing the named relative completion scenarios `L_d/L_c = 0.90, 1.00, 1.10` gives **{100*sensitivity_range[0]:.1f}–{100*sensitivity_range[1]:.1f}%**. These are sensitivity assumptions, not estimated disease timing or reporting delays, and do not change CSV values. The resulting range is broadly consistent with WHO's historical range; some scenarios exceed the newer Uganda study's upper interval, emphasizing uncertain transportability.

With matched timing, the historical 30–50% CFR range would imply relative rates `r_c/r_d = 0.30/{d['crude_cfr']:.6f} to 0.50/{d['crude_cfr']:.6f} = {0.30/d['crude_cfr']:.3f}–{0.50/d['crude_cfr']:.3f}`. It cannot determine absolute capture. Elevated apparent CFR weakly favors omission of less severe cases, but severe outcomes, death omission, and censoring can produce different explanations. Therefore CFR checks the centers and supplies direction, not spurious precision. Marginal distributions do not specify a joint case/death distribution, and this ratio of medians is not a posterior median CFR.

## Ascertainment signals and their combination

| Signal and repository locator | Value and arithmetic | Direction, magnitude, and role |
|---|---|---|
| Incomplete contact listing: context 181 | On 10 August, about 8 contacts listed per detected case versus 40–60 expected: `8/60–8/40 = 13.3–20.0%`; source-estimated actual tracing coverage 12–18%. | Strong historical negative case signal retained in the prior center. Conditional, stale, and not a true-case reporting denominator; no fresh decrement. |
| Contact follow-up: NPI 3; context 18 | 18 October: `25164/32744 = {100*d['followup']:.2f}%`, {100*(0.95-d['followup']):.2f} percentage points below the 95% target. Prior 10 October: `15672/19346 = {100*d['followup_prior']:.2f}%`; apparent decline {100*(d['followup_prior']-d['followup']):.2f} points. Bunia: `936/3599 = {100*936/3599:.2f}%`. | Moderate negative case update signal, but province coverage changed (prior excluded Ituri). It is not a matched national comparison. Supports only a small cumulative case revision. |
| Community alerts: context 134 | North Kivu, 11–15 October: 40.9, 66.9, 72.2, 86.3, 40.5% of expected alerts; unweighted mean {d['community_alert_average_percent']:.2f}%. Prior 10 October: `396/650 = {100*396/650:.2f}%`. | Persistent substantial detection gap, with some improvement and high volatility. Target alerts include non-Ebola illness/death; improvement attenuates the case decrement, not a direct capture multiplier. |
| Reporting and processing: context 252, 28, 181 | Ituri activity reporting `10/28 = {100*10/28:.2f}%` on 12 October versus `11/28 = {100*11/28:.2f}%` on 10 October. Investigation coverage 98.7% among reporting provinces on 18 October, with outstanding investigations in Nyankunde/Mongbwalu. | Mixed: sparse upstream submissions but strong processing after recognition. Activity reports do not enumerate true cases. Missing submissions and pending investigations get zero automatic permanent-loss adjustment. |
| Access, refusal, and care seeking: context 37, 126, 302, 306, 338, 346, 349 | Refusal affected `4/5 = 80%` of validated live alerts at Ituri control points on 11 October, and half on 16–17 October; tiny selected denominators. New summaries describe disrupted access, reduced service attendance, unpaid surveillance staff, and continued community resistance. | Moderate negative support for both metrics, especially less severe cases whose illness may never enter surveillance. Neither national mild-case loss nor eventual outcomes of refusals are measured. Confirmed abscondments remain confirmed cases. |
| Community deaths: context 141 | Latest eligible share is 67.0% for 28 September–4 October, versus 64.1% and 61.3% in prior weeks. No newer share was found. | Strong persistent warning for death capture, but these deaths were already confirmed. The share is not a missed-death percentage; it was already included in the prior death center and is not penalized again. |
| Burial failures: NPI 4; context 63 | Ituri on 13, 15, 16, 17, 18 October: `(32+24+31+9+21)/(113+102+99+89+76) = 117/479 = {100*d['failure_ratio']:.2f}%`. Prior 8–10 October: `(32+26+23)/(99+91+108) = 81/298 = {100*d['failure_ratio_prior']:.2f}%`. Latest: `21/76 = {100*21/76:.2f}%`. | Strong negative baseline signal, no clear new deterioration in available episodes. Days without explicit failure counts were excluded, not set to zero. Repeated alerts, non-Ebola deaths, and unknown confirmation outcomes prevent conversion to a permanent death-loss fraction. |
| Active death reporting and deferred burials: NPI 148; context 240, 352 | North Kivu on 18 October: `62/(55+47) = {100*62/102:.2f}%` completed, 40 deferred; Bas-Uele low community-death notification persists on 12 October. | Fatal illness and active death-alert systems support a higher death than case center, while incomplete notification keeps death uncertainty wide. The 40 deferred episodes belong to delay unless proven permanently lost. No added loss from backlog. |
| Suspected cases never confirmed: processed CSV | Latest suspected cumulative case field: {d['last_populated_suspected_fields']['national_cumulative_suspected_cases']['value']} on {d['last_populated_suspected_fields']['national_cumulative_suspected_cases']['date']}; suspected death field: {d['last_populated_suspected_fields']['national_cumulative_suspected_deaths']['value']} on {d['last_populated_suspected_fields']['national_cumulative_suspected_deaths']['date']}. Current suspected isolation field: {latest['national_suspected_cases_in_isolation']}. | No linked final dispositions or true-BDBV fraction. Labels and historical values are not a cumulative register of permanent omissions. No quantitative loss assigned; uncertainty retained. |
| Geography and access counterweights: spread 83–84; pharma 0 | Newly documented Nord Ubangi/Wapinda involvement in the 16 October report, published 17 October; source has conflicting September/October introduction dates. Free-care support reported for 16 October is a possible access improvement. | More heterogeneous ascertainment supports caution on case capture; the unresolved introduction date is not imputed. No separate geographic multiplier, no imported cases from other countries, and no assumed numerical effect of free care. |

These signals overlap. Their ratios have different denominators and are **not multiplied together**, treated as independent samples, or equated to permanent reporting rates. Net effects are deliberately small relative to the local process gaps because the target is cumulative over the outbreak and many gaps can resolve through late reporting.

**Cases:** `prior_mean=0.42`, `net_evidence_update=-0.01`, hence mean **0.41**. The one-percentage-point revision is an explicit judgment for weaker follow-up, recurring refusal/access barriers, and newly documented geographic heterogeneity, attenuated by some alert improvement and active response. Its magnitude is not an estimated regression coefficient. Keep `concentration=9` because additional process observations do not identify true completeness.

**Deaths:** `prior_mean=0.51`, `net_evidence_update=0.00`, hence mean **0.51**. No new community-death share is available and pooled burial-failure episodes do not clearly worsen, so repeating the prior's negative revision would double-count evidence. Keep `concentration=8`: death visibility and active notification favor greater capture than cases, but inaccessible community deaths and refusal leave large uncertainty. The ordering is a central judgment, not a claim that deaths are better captured everywhere.

No measured coefficient is assigned to mild presentation, unsafe burials themselves, suspected cases lacking final disposition, free care, or administrative count harmonization. Their relevant high-level implications are incorporated once into the centers/uncertainty; unknown quantities remain unknown. A representative linked ascertainment study could move these estimates substantially.

## Distribution and quantiles

For each metric, `r ~ Beta(alpha, beta)`, with `mu = prior_mean + net_evidence_update`, `alpha = mu × concentration`, `beta = (1−mu) × concentration`. Concentration is a judgmental width parameter, not a sample size.

| Metric | Prior mean | Net revision | Current mean | Concentration | Alpha | Beta |
|---|---:|---:|---:|---:|---:|---:|
{param_table}

For probabilities `p = 0.05, 0.10, …, 0.95`, let `Q(p)` be the inverse beta CDF. The generator computes the 19 reporting quantiles once, then reverses that array for the decreasing transforms:

- `reporting_rate(p) = Q(p)`.
- `underreporting_rate(p) = 1 − Q(1−p)`.
- `underreporting_factor(p) = 1 / Q(1−p)`.

These match `lo90,…,lo10,median,hi10,…,hi90` exactly. Every CSV number is computed from this method, with rates rounded to three decimals and factors to two. Full-precision values are saved in the audit, enabling traceability of every bound without relying on rounded reciprocals.

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
{checkpoint_table}

## Results and comparison with mounted prior

| Metric | Median reporting | Never-reported share, median (90%) | Factor, median (90%) | Anchor-scaled total, median (90%) |
|---|---:|---:|---:|---:|
{result_table}

Context totals are `reported anchor / r`. They are **delay-unadjusted scaling illustrations**, not fully corrected onset/death-date counts: pending confirmations would require an additional completion correction from the separate late-reporting task. No future death is included in the death target. Totals are absent from the CSV.

The mounted 13 October estimate used a 10 October anchor of 8,978 cases and 4,336 deaths. Its case factor was **{prior_factors['cases']['median']} ({prior_factors['cases']['lo90']}–{prior_factors['cases']['hi90']})** and death factor **{prior_factors['deaths']['median']} ({prior_factors['deaths']['lo90']}–{prior_factors['deaths']['hi90']})**. Later confirmations increased while apparent CFR changed little. That is consistent with continuity of the relative correction, but does not validate permanent underreporting: no true-case or true-death denominator has since been observed. It would be incorrect to score the prior factors against new confirmed totals or treat the report increments as evidence that the prior omissions were all recovered.

Changes this run: case mean falls from 0.42 to 0.41; death mean stays 0.51; both concentrations are unchanged. The community-death share is explicitly recognized as stale, burial-failure arithmetic is refreshed, and the newly considered historical BDBV reanalysis broadens the discussion of transferability. The new date ambiguity in geographic summaries and minor 11 October parser discrepancy are retained as limitations, not converted into extra undercount.

Center sensitivity with concentration fixed: moving the case mean by −0.03/+0.03 changes its median factor to **{d['factor_center_sensitivity']['cases']['-0.03']:.2f}/{d['factor_center_sensitivity']['cases']['0.03']:.2f}**; for deaths, **{d['factor_center_sensitivity']['deaths']['-0.03']:.2f}/{d['factor_center_sensitivity']['deaths']['0.03']:.2f}**. These alternatives are diagnostic only; the CSV contains one distribution per metric.

## Uncertainty and self-check

Dominant uncertainties are the unseen denominator, selection toward severe illness, shifting provincial reporting scope, inaccessible communities, repeat burial-alert episodes, unknown eventual dispositions, incomplete outcomes, and event/report-date mismatch. The historical CFR comparisons constrain interpretation weakly and do not prove the case/death centers. Pending reports are never automatically counted as permanent loss.

The generator checks six rows, the exact 24-column requested header, all metric/quantity combinations, full-precision probability inversion, domain restrictions, and quantile ordering. The independent validator checks the saved CSV, verifies all 114 values against the audit, independently integrates the beta density to check quantiles, and tests median/bound transform coherence within the exported rounding cells. Required domains are reporting `(0,1]`, underreporting `[0,1)`, and factor `≥1`; order is `lo90 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. No horizon columns appear. The accompanying validation result records pass/fail; evidence-based case/death differences, count provenance, web URLs/publication dates, parameter choices, and every numeric transformation are documented above and in the cited code.
'''


if __name__ == '__main__':
    main()
