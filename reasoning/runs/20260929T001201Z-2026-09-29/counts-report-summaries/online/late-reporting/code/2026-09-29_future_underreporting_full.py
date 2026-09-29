"""Population reporting-delay scenarios, standard library only. No clinical inputs.

Run from any directory. Each run preserves existing outputs with a _vN suffix.
All inferential choices are in PARAMS, with their evidentiary interpretation.
No observed occurrence/report pairs exist here: this is elicitation, not a fit.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import statistics
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date.fromisoformat('2026-09-29')
ISSUE_TIME = '2026-09-29T08:48:40Z'
PARAMS = {
    'seed': 20260929,
    'draws': 100000,
    'week_days': 7,
    'occurrence_log_growth_mean_per_day': 0.0,
    'occurrence_log_growth_sd_per_day': 0.04,
    'fast_specific_log_sd': 0.20,
    'slow_excess_specific_log_sd': 0.30,
    'slow_weight_logit_sd': 0.75,
    'cases': {'fast_mean_days_center': 7.0, 'slow_mean_days_center': 35.0,
              'slow_weight_center': 0.20, 'common_log_sd': 0.50},
    'deaths': {'fast_mean_days_center': 10.0, 'slow_mean_days_center': 42.0,
               'slow_weight_center': 0.25, 'common_log_sd': 0.60},
    'scale_check': 'six_day_reporting_flow_times_7_over_6_as_stationary_cohort_proxy',
    'round_decimals': 3,
    'median_balance_tolerance': 0.025,
}
RATIONALE = {
    'fast_means': 'Elicited 7/10 days: persistent data-entry/reporting gaps; deaths need retrospective attribution. Not measured delay means.',
    'slow_means_weights': 'Elicited 35/42 days and 20%/25%: persistent access/connectivity gaps justify a recoverable long tail, larger for deaths. Not alert-completeness complements.',
    'common_log_sd': 'Broad epistemic variation because no linked occurrence/report dates or vintage panel; deaths less identifiable.',
    'specific_log_sds': 'Independent component variation permits changing delay shape, not just a common rescaling.',
    'weight_logit_sd': 'Uncertain delayed subpopulation; logistic transform keeps weights strictly between zero and one.',
    'growth': 'Uniform occurrence within week at center; uncertain exponential within-week slope. Report-date decline cannot identify onset-date slope.',
    'exponential_mixture': 'Parsimonious nonnegative continuous delay with early catch-up and a long recoverable tail; no permanent nonreporting mass.',
    'no_missing_day_penalty': 'Absent Sunday extract increases observation uncertainty but is not itself proof that reports were absent on Sunday.',
    'no_scaleup_adjustment': 'No safely assessed current quantitative throughput-to-delay relationship; no numeric acceleration inferred.',
    'count_scale': 'Stationary-throughput illustration only; does not identify current occurrence-cohort size. No division by the on-time fraction.',
}

Q_NAMES = ([f'lo{x}' for x in range(90, 0, -10)] + ['median']
           + [f'hi{x}' for x in range(10, 100, 10)])
Q_PROBS = [i / 100 for i in range(5, 100, 5)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + Q_NAMES
INPUT = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
rows = list(csv.DictReader(INPUT.open()))
rows = sorted((r for r in rows if r['nom'] == 'DRC' and r['date'] <= ISSUE_TIME[:10]),
              key=lambda r: r['date'])
index = {r['date']: r for r in rows}
columns = {m: 'national_cumulative_confirmed_' + m for m in ['cases', 'deaths']}
anchor = max(r['date'] for r in rows if any(r[columns[m]] for m in columns))
anchors = {m: int(next(r[columns[m]] for r in reversed(rows)
                       if r['date'] <= anchor and r[columns[m]])) for m in columns}
week_end = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
week_start = week_end - timedelta(days=6)


def integral(rate):
    """Integral exp(-rate*a) da for occurrence age a in [0,7]."""
    return PARAMS['week_days'] if abs(rate) < 1e-12 else -math.expm1(-PARAMS['week_days'] * rate) / rate


def quantiles(values):
    """Linear interpolated empirical quantiles (same definition as type 7)."""
    values = sorted(values)
    result = []
    for p in Q_PROBS:
        h = (len(values) - 1) * p
        j = int(h)
        result.append(values[j] + (h - j) * (values[min(j + 1, len(values) - 1)] - values[j]))
    return result


def increment(metric, a, b):
    return int(index[b][columns[metric]]) - int(index[a][columns[metric]])


def simulate(metric, rng):
    p = PARAMS[metric]
    samples = {('unreported_this_week', 0): []}
    samples.update({(q, k): [] for q in ['late_report_fraction', 'still_unreported_fraction'] for k in range(1, 5)})
    max_error = 0.0
    for _ in range(PARAMS['draws']):
        common = rng.gauss(0, 1)
        fast = p['fast_mean_days_center'] * math.exp(p['common_log_sd'] * common + PARAMS['fast_specific_log_sd'] * rng.gauss(0, 1))
        # Positive excess enforces slow > fast on every draw.
        slow = fast + (p['slow_mean_days_center'] - p['fast_mean_days_center']) * math.exp(p['common_log_sd'] * common + PARAMS['slow_excess_specific_log_sd'] * rng.gauss(0, 1))
        logit = math.log(p['slow_weight_center'] / (1 - p['slow_weight_center']))
        weight = 1 / (1 + math.exp(-(logit + PARAMS['slow_weight_logit_sd'] * rng.gauss(0, 1))))
        growth = rng.gauss(PARAMS['occurrence_log_growth_mean_per_day'], PARAMS['occurrence_log_growth_sd_per_day'])
        normalizer = integral(growth)
        f = integral(growth + 1 / fast) / normalizer
        s = integral(growth + 1 / slow) / normalizer
        remaining = [(1-weight)*f*math.exp(-7*k/fast) + weight*s*math.exp(-7*k/slow) for k in range(5)]
        late = [remaining[k-1] - remaining[k] for k in range(1, 5)]
        assert all(0 <= x <= 1 for x in remaining + late)
        assert all(remaining[k] <= remaining[k-1] for k in range(1, 5))
        error = abs(remaining[0] - sum(late) - remaining[4])
        max_error = max(max_error, error)
        assert error < 1e-12
        for k in range(1, 5):
            assert abs(remaining[k] - (remaining[0] - sum(late[:k]))) < 1e-12
            samples[('late_report_fraction', k)].append(late[k-1])
            samples[('still_unreported_fraction', k)].append(remaining[k])
        samples[('unreported_this_week', 0)].append(remaining[0])
    return {key: quantiles(vals) for key, vals in samples.items()}, max_error


out_dir = ROOT / 'forecasts/future_underreporting'
out_dir.mkdir(parents=True, exist_ok=True)
version = 1
while True:
    suffix = '' if version == 1 else f'_v{version}'
    csv_path = out_dir / f'{FORECAST_DATE}_full{suffix}.csv'
    md_path = ROOT / f'reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md'
    audit_path = ROOT / f'reasoning/code/{FORECAST_DATE}_future_underreporting_audit{suffix}.json'
    if not any(p.exists() for p in [csv_path, md_path, audit_path]):
        break
    version += 1

rng = random.Random(PARAMS['seed'])
outputs, summaries, errors = [], {}, {}
for metric in columns:
    qs, errors[metric] = simulate(metric, rng)
    summaries[metric] = qs
    for (quantity, k), vals in qs.items():
        outputs.append(dict(zip(HEADER, [str(FORECAST_DATE), anchor, str(week_end), 'DRC',
            metric, quantity, '0' if k == 0 else f'+{k}', str(week_end + timedelta(days=7*k))]
            + [f'{v:.3f}' for v in vals])))

with csv_path.open('x', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(outputs)

# Validate the serialized deliverable as well as every underlying joint path.
with csv_path.open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == HEADER
    persisted = list(reader)
assert len(persisted) == 18
assert len({(r['metric'], r['quantity'], r['horizon']) for r in persisted}) == 18
median_errors = {}
for metric in columns:
    subset = [r for r in persisted if r['metric'] == metric]
    lookup = {(r['quantity'], int(r['horizon'])): r for r in subset}
    assert len(subset) == 9
    for r in subset:
        vals = [float(r[q]) for q in Q_NAMES]
        assert 0 <= min(vals) <= max(vals) <= 1
        assert vals == sorted(vals)
        assert r['country'] == 'DRC'
        assert r['horizon_week_ending'] == str(week_end + timedelta(days=7*int(r['horizon'])))
        assert r['anchor_date'] == anchor
    for q in Q_NAMES:
        rem = [float(lookup[('unreported_this_week', 0)][q])] + [float(lookup[('still_unreported_fraction', k)][q]) for k in range(1, 5)]
        assert all(rem[k] <= rem[k-1] for k in range(1, 5))
    u = float(lookup[('unreported_this_week', 0)]['median'])
    median_errors[metric] = []
    for k in range(1, 5):
        balance = u - sum(float(lookup[('late_report_fraction', j)]['median']) for j in range(1, k+1)) - float(lookup[('still_unreported_fraction', k)]['median'])
        median_errors[metric].append(balance)
        assert abs(balance) < PARAMS['median_balance_tolerance']


def med(metric, quantity, k):
    return summaries[metric][(quantity, k)][9]


def fmt(values):
    return ', '.join(f'{x:.3f}' for x in values)


prior_path = ROOT / 'prior_forecasts/future_underreporting/2026-09-22_full.csv'
prior = list(csv.DictReader(prior_path.open()))
prior_u = {r['metric']: float(r['median']) for r in prior if r['country'] == 'DRC' and r['quantity'] == 'unreported_this_week'}
count_context = {}
for metric in columns:
    flow = increment(metric, '2026-09-20', anchor)
    exposure = (date.fromisoformat(anchor) - date(2026, 9, 20)).days
    proxy = flow * 7 / exposure
    count_context[metric] = {
        'six_day_increment': flow, 'stationary_weekly_cohort_proxy': proxy,
        'late_counts': [proxy * med(metric, 'late_report_fraction', k) for k in range(1, 5)],
        'after_four_weeks': proxy * med(metric, 'still_unreported_fraction', 4),
    }

input_paths = [INPUT, ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json',
    *[ROOT / f'data/{folder}-summaries/{folder}_summary.json' for folder in ['context', 'npi', 'pharma', 'spread']],
    prior_path, ROOT / 'reasoning/2026-09-22_future-underreporting-full.md']
audit = {
    'forecast_date': str(FORECAST_DATE), 'issue_time': ISSUE_TIME, 'anchor_date': anchor,
    'anchors': anchors, 'current_week_ending': str(week_end), 'parameters': PARAMS,
    'parameter_rationales': RATIONALE,
    'input_sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in input_paths},
    'quantiles': {m: {f'{q}/{k}': dict(zip(Q_NAMES, vals)) for (q,k),vals in qs.items()} for m,qs in summaries.items()},
    'count_context': count_context, 'sample_max_balance_error': errors,
    'rounded_median_balance_errors': median_errors, 'validation': 'passed',
}
audit_path.write_text(json.dumps(audit, indent=2) + '\n')

table = '\n'.join('| ' + m + ' | ' + ' | '.join(f'{v:.3f}' for v in
    [med(m,'unreported_this_week',0)] + [med(m,'late_report_fraction',k) for k in range(1,5)]
    + [med(m,'still_unreported_fraction',4)]) + ' |' for m in columns)
counts_text = '\n'.join(f"- {m}: {v['six_day_increment']} × 7/6 = {v['stationary_weekly_cohort_proxy']:.1f} eventual reports under the scale-only assumption; implied late arrivals +1…+4 = {', '.join(f'{x:.1f}' for x in v['late_counts'])}; after +4 = {v['after_four_weeks']:.1f}." for m,v in count_context.items())
headline = '\n'.join(f"- {m}: {med(m,'unreported_this_week',0):.3f} missing, central 90% interval [{summaries[m][('unreported_this_week',0)][0]:.3f}, {summaries[m][('unreported_this_week',0)][-1]:.3f}]. Remaining at +1…+4: {fmt([med(m,'still_unreported_fraction',k) for k in range(1,5)])}." for m in columns)

md = f'''# DRC reporting-delay / backfill nowcast, {FORECAST_DATE}

## Scope, dates and deliverables

This estimates fractions of **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **{week_start}–{week_end}**. Never-reported events are excluded. All probability beyond +4 eventually reports; none is permanent underreporting. The population is DRC only.

Forecast date: {FORECAST_DATE}; frozen publication cutoff: **{ISSUE_TIME}**. The latest Sunday on/before forecast date is **{week_end}**. Anchor: **{anchor}**, **{anchors['cases']:,} cumulative confirmed cases and {anchors['deaths']:,} cumulative confirmed deaths**, both observed that day. Horizons 0/+1/+2/+3/+4 end on 27 September / 4 October / 11 October / 18 October / 25 October 2026.

CSV: `{csv_path.relative_to(ROOT)}`. Reproduce using `python reasoning/code/2026-09-29_future_underreporting_full.py` (Python standard library only). Full precision quantiles, named parameters, input hashes and validation: `{audit_path.relative_to(ROOT)}`. Re-runs use the next free `_vN` for results and reasoning.

{headline}

## Sources and cutoff audit

1. `data/processed/DRC_numerical_data_daily.csv` is the sole quantitative case/death reference. `data/processed/DRC_numerical_data_daily_metadata.json` identifies [INSP report 135](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) for 26 September and the [upstream case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). These URLs are provenance recorded in-repo, not web-fetched outbreak data. Spread/pharma run metadata dated 28 September identifies report 135 as published **27 September**, before cutoff. The metadata's top-level `checked_at` remains 17 July despite September entries; it is stale and is not treated as the information cutoff. The supplied frozen repository and dated report histories define eligibility.
2. Latest available `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/pharma-summaries/pharma_summary.json`: each has report-history dates through **27 September**. Latest context run manifest is 26 September; latest spread/pharma manifests are 28 September, including the 25–26 September reports published 26–27 September. Only separable population-surveillance statements and metadata were used; no operational biological or clinical material enters the model. Pharma provides no usable delay calibration in that restricted review. Spread confirms recency/geographic heterogeneity but supplies no linked occurrence/report histories. No information after cutoff is used.
3. Prior files: `reasoning/2026-09-22_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-22_full.csv`. Their original model code and historical numerical vintages are not mounted.
4. Web method source only: CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **30 January 2026**, accessed **29 September 2026**. It describes estimating delays from event/report-date pairs and archived snapshots, with variation over time and place. That supports the distinction between reporting-day totals and cohort completeness. No respiratory-disease numerical delay distribution is transferred to Ebola; no current-outbreak web figures are used.

## Observed reporting dynamics and arithmetic

All case/death arithmetic below is from the reference CSV, not the qualitative summaries.

| Reporting period | Cases | Deaths |
|---|---:|---:|
| 7–13 September | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| 14–20 September | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| 21–26 September (six days) | 8,067 − 7,733 = 334 | 3,901 − 3,732 = 169 |

The latest daily increments are **40, 47, 70, 56, 43, 78 cases** and **27, 20, 20, 34, 19, 49 deaths**. Six-day rates imply 389.7 and 197.2 per seven days, down 18.0% and 11.2% from the previous reporting week. This is a flow comparison, not evidence that the occurrence cohort declined or a numerical estimator of truncation. Saturday's increments are 78/334 = 23.4% and 49/169 = 29.0% of six-day reports: somewhat concentrated but not proof of a backlog dump.

For historical scale, 22 July's cumulative jump was 2,905 − 2,536 = **369 cases** and 1,269 − 1,033 = **236 deaths**, 44.0% and 50.2% of that reporting week's respective 839 and 470 additions. Such concentrations are compatible with catch-up/reconciliation, but the occurrence ages and the true backlog contribution cannot be identified. Recent increments show no comparably large national spike. A missing death entry on 16 September is missing data, not zero deaths.

The latest occurrence week extends one day beyond the extract. There are **no Sunday totals** and no complete occurrence-date epidemic curve or explicit occurrence-week incompleteness flag available in the reviewed data. This missing extract is distinguished from reports not yet made by Sunday. Horizon 0 is evaluated at Sunday, allowing the model's ordinary Sunday reporting; it is **not** evaluated at Saturday or penalized by an extra missing-day fraction. Recent onset events necessarily have short reporting opportunity, which the within-week age integral captures.

Safe qualitative evidence, using zero-based JSON entry indices:

- Context **231**, Ituri: low DHIS2 Tracker alert entry and limited surveillance-team mobility persisted on 25–26 September (Rwampara/Nizi/Bunia on the 25th; Rwampara/Bunia on the 26th), supporting unresolved administrative delay.
- Context **150**, Haut-Uele: no point-of-entry/control report on 23 September and late health-zone data on 24 September. Context **240**, Bas-Uele: communication-credit and road-access constraints on 20 September. Context **207**, Ituri: insecurity still prevented a surveillance site from operating on 25–26 September. These justify a long-delay component, not a measured number of delayed cases.
- Context **134**, North Kivu: community alert reporting was 50.4%, 47.6% and 42.0% of expected alerts on 22–24 September, with response delays continuing through 26 September. These denominators are expected alerts, **not eventual confirmed cases**, so complements are not used as forecast fractions.
- NPI **3**: national contact follow-up was 78.3%, 83.4% and 79.2% on 22–24 September. These indicate persistent gaps but do not determine a case-delay distribution. Context **156** reports Tshopo point-of-entry/control completeness improving from 44.4% on 21 September to 100% on 24 September; local improvement does not establish national catch-up.
- Context **141** describes persistent community mortality and delayed notification, supporting a broader death-attribution prior. No clinical procedure, biological mechanism, or quantitative death-onset lag is inferred from it. Death delay begins at **date of death**, not symptom onset.

These observations support both ordinary catch-up and a persistent 3–4+ week tail. No safe quantitative time series links current confirmation throughput or scale-up to delay, and no direct onset-to-report or death-to-report gaps are available. Thus the model cannot measure how much scale-up accelerates recent reporting versus brings forward older backlog. It also cannot separate temporary delay from permanent underascertainment using these indicators; the latter is excluded by conditioning.

Source disagreement: numerical metadata records 8 August upstream values 4,209 cases/1,916 deaths versus preferred INSP values **4,294/1,960**, and 25 August upstream deaths 2,755 versus preferred **2,744**. The reference series contains the preferred values. These are same-date source conflicts, not measured revisions across data vintages. Recent qualitative summaries are not substituted for reference national counts. No latest-anchor conflict was identified in the reviewed provenance.

## Joint probability model and every judgment parameter

This is an **elicited scenario distribution**, not an empirically fitted or coverage-calibrated posterior. For each metric, eventual report delay D has survival

`P(D > d) = (1 − w) exp(−d / tau_fast) + w exp(−d / tau_slow)`, for d ≥ 0.

There is no mass at infinity. Two exponential components allow early catch-up and slower reporting without pretending to identify an exact backlog age distribution. Their component means, not their medians, are tau. The central choices are **cases: tau_fast=7 days, tau_slow=35 days, w=0.20; deaths: 10 days, 42 days, w=0.25**. These are judgment parameters motivated by the qualitative constraints and weak prior continuity, not reported epidemiological measurements. Deaths get a slower central scale and a larger slow share because retrospective attribution is less directly observed. No calibrated numerical change can be inferred from the weekly case/death totals alone.

For each of **100,000** draws (seed **20260929**), draw independent standard normals z, z_fast, z_slow, z_w. `tau_fast = fast_center * exp(sigma*z + 0.20*z_fast)`; `tau_slow = tau_fast + (slow_center-fast_center)*exp(sigma*z + 0.30*z_slow)`; `w = logistic(logit(w_center)+0.75*z_w)`. Here sigma is **0.50 for cases, 0.60 for deaths**. The positive excess enforces tau_slow > tau_fast. Shared scale uncertainty correlates fast and slow pathways within a metric; independent terms allow shape changes. These deliberately broad log/logit uncertainties represent lack of direct delay data and greater death uncertainty. Metric simulations are independent; no cross-metric joint assertion is required by this deliverable.

Occurrence intensity within the week is proportional to `exp(g*t)`, t measured from Monday, with `g ~ Normal(0, 0.04²)` per day, independently each draw. Center g=0 gives uniform occurrence; uncertainty allows rising/falling weekly incidence without equating report-date decline to onset-date decline. No other incidence or count model affects CSV fractions.

Let a be age in days at Sunday week end, 0≤a≤7, and `I(x) = (1−exp(−7*x))/x`, with I(0)=7. The exact within-week mean survival at horizon k is

`R[k] = (1−w)*I(g+1/tau_fast)/I(g)*exp(−7*k/tau_fast) + w*I(g+1/tau_slow)/I(g)*exp(−7*k/tau_slow)`.

For every draw, `unreported_this_week=R[0]`, `late_report_fraction[k]=R[k−1]−R[k]`, and `still_unreported_fraction[k]=R[k]`. Thus `R[0]=sum(late[1:4])+R[4]` exactly, with nonnegative increments and decreasing remaining fractions. Public release dates govern information eligibility; the reporting-day labels in the national series define the reporting endpoint. The reported publication lag is not added a second time to the elicited total delay.

All 19 reported quantiles are empirical linear-interpolated percentiles at 5%,10%,…,95%, subsequently rounded to three decimals. In particular lo10/hi10 are 45%/55%, lo50/hi50 are 25%/75%, and lo90/hi90 are 5%/95%. Uncertainty is about population delay fractions; no extra individual-event/binomial noise is imposed because the occurrence-cohort size is unidentified. Changing structural families could widen uncertainty further.

| Metric | Missing at week end | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
{table}

These are marginal medians and need not sum exactly. The largest rounded median subtraction discrepancies across +1…+4 are {max(abs(x) for x in median_errors['cases']):.3f} for cases and {max(abs(x) for x in median_errors['deaths']):.3f} for deaths. No medians or quantiles were edited to force additivity.

## Prior forecast and what is observable now

The prior's DRC missing fractions were **{prior_u['cases']:.3f} cases / {prior_u['deaths']:.3f} deaths**, with +1 late fractions 0.300/0.300 and +4 residuals 0.085/0.095. It covered 14–20 September, anchored at 19 September (7,672/3,699). Those anchor values remain unchanged in the current reference series. The newly visible 20 September row adds **61 cases / 33 deaths**; 21–26 September adds **334/169**, making **395/202** since the former anchor. These additions mix multiple occurrence cohorts. They cannot score the prior's +1 fractions or establish which older cohort filled in, and Sunday 27 September is still unavailable.

The previous reasoning's illustrative +1 death count was 270 under an assumption assigning all earlier six-day reports to that occurrence cohort. The current next week's six observed days total 169 deaths from all cohorts, but the full week and cohort membership remain unknown; this is a warning about that scaling assumption, not a failed fraction forecast. This run replaces that inflated scaling with an explicitly stationary-flow illustration and per-cohort fractions. It also replaces hand-specified weekly mass with a continuous-delay model, carries broad uncertainty, evaluates horizon 0 at Sunday without a missing-extract penalty, restricts scope to DRC, and treats **all** +4 residual mass as eventual reporting. The central death tail is longer than the prior's elicited tail, reflecting persistent constraints and conservative attribution uncertainty, not a learned revision rate. There is no claim of successful backtesting or empirical recalibration.

## Implied late counts for context only

For any externally specified eventual cohort size N, multiply each fraction by N; e.g. per 100 eventual cases/deaths the table percentages are also late counts. Absolute N cannot be identified from cumulative reporting dates. As a limited outbreak-scale illustration, assume the latest six-day reporting rate represents steady weekly occurrence and steady delay, so eventual cohort size is approximately reporting flow ×7/6:

{counts_text}

These are conditional scale calculations, **not forecasts of counts**, and not identified occurrence-cohort totals. The declining recent reporting flow, missing Sunday and changing delay can all invalidate stationarity. They intentionally do not divide report-date increments by the on-time fraction: those increments already include older cohorts. Multiplication by a fixed illustrative N preserves marginal quantiles; uncertainty in N is not estimated here.

## Validation and limits

The script validates all 200,000 metric-scenario paths, the exact requested header, **18 rows**, DRC-only scope, all horizon dates, [0,1] bounds, all 19 ordered quantiles, and remaining fractions non-increasing at every quantile and no greater than horizon 0. Maximum sample mass-balance errors are {errors['cases']:.2g} and {errors['deaths']:.2g}; rounded marginal median errors are reported above. It reads back and validates the CSV after writing. Input hashes and full-precision values are in the audit JSON.

The main limitations are absent occurrence/report pairs, absent data vintages, uncertain within-week incidence, missing Sunday extract, geographic heterogeneity, unmeasured changes in reporting speed, and the conditional assumption that all modeled reports eventually arrive. Component shapes and widths are judgments and these intervals have no demonstrated frequentist coverage. Greater geographic weighting or a genuine empirical nowcast would require data not mounted here. No never-reported fraction, clinical instruction or biological implementation detail is estimated.
'''
md_path.write_text(md)
print(json.dumps({'csv': str(csv_path.relative_to(ROOT)), 'reasoning': str(md_path.relative_to(ROOT)),
                  'anchor': anchor, 'anchors': anchors, 'week_ending': str(week_end),
                  'headlines': headline, 'count_context': count_context,
                  'median_balance_errors': median_errors, 'validation': 'passed'}, indent=2))
