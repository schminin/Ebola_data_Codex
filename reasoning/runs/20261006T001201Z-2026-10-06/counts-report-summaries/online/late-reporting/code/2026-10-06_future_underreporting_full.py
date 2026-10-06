"""Population reporting-delay scenarios; Python standard library only.

Run from the repository root. No network, biological or clinical inputs.
The parameter distribution is elicited, not fitted to occurrence/report pairs.
All outputs are derived from joint survival paths; no forecast cells are supplied.
"""
import csv
import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((ROOT / 'run-context.json').read_text())
FORECAST_DATE = date.fromisoformat(CONTRACT['forecast_date'])
CUTOFF = CONTRACT['issue_time_utc']
WEEK_DAYS = 7
WEEK_END = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
SEED = 20261006
N_DRAWS = 100000
# Central component means (days) and slow weights: weak continuity with prior,
# supported qualitatively by unresolved administrative/access delays, not fitted.
METRIC_PARAMETERS = {
    'cases': {'fast_center': 7.0, 'slow_center': 35.0,
              'slow_weight_center': 0.20, 'shared_log_sd': 0.50},
    'deaths': {'fast_center': 10.0, 'slow_center': 42.0,
               'slow_weight_center': 0.25, 'shared_log_sd': 0.60},
}
# Each parameter is documented in the generated reasoning file.
FAST_LOG_SD = 0.20
SLOW_EXCESS_LOG_SD = 0.30
WEIGHT_LOGIT_SD = 0.75
WEEKLY_DRIFT_LOG_SD = 0.15  # Unobserved evolution since the previous issue.
OCCURRENCE_GROWTH_MEAN = 0.0  # Do not equate reporting-flow growth to onset growth.
OCCURRENCE_GROWTH_SD = 0.04  # Per day, permits rising/falling within-week intensity.
HORIZONS = 4
QUANTILE_PROBS = [i / 20 for i in range(1, 20)]
QCOLS = [f'lo{i}' for i in range(90, 0, -10)] + ['median'] + [f'hi{i}' for i in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QCOLS
NUMERIC = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
series = [r for r in csv.DictReader(NUMERIC.open())
          if r['nom'] == 'DRC' and r['date'] <= CUTOFF[:10]]
series.sort(key=lambda r: r['date'])
by_date = {r['date']: r for r in series}
COL = {m: 'national_cumulative_confirmed_' + m for m in METRIC_PARAMETERS}
ANCHOR_DATE = max(r['date'] for r in series if any(r[COL[m]] for m in COL))
ANCHORS = {m: int(next(r[COL[m]] for r in reversed(series)
                       if r['date'] <= ANCHOR_DATE and r[COL[m]])) for m in COL}
prior_path = ROOT / 'prior_forecasts/future_underreporting/2026-09-29_full.csv'
prior = list(csv.DictReader(prior_path.open()))
elapsed_weeks = (FORECAST_DATE - date.fromisoformat(prior[0]['forecast_date'])).days / 7
assert elapsed_weeks >= 0

def difference(metric, a, b):
    return int(by_date[b][COL[metric]]) - int(by_date[a][COL[metric]])

def integral(x):
    """Integral of exp(-x*a) for ages a in [0,7], stably near zero."""
    return WEEK_DAYS if abs(x) < 1e-12 else -math.expm1(-WEEK_DAYS*x) / x

def quantiles(values):
    s = sorted(values)
    out = []
    for p in QUANTILE_PROBS:
        index = (len(s)-1)*p
        lo = int(index)
        frac = index-lo
        out.append(s[lo]*(1-frac)+s[min(lo+1, len(s)-1)]*frac)
    return out

def path(fast, slow, weight, growth):
    a = (1-weight)*integral(growth+1/fast)/integral(growth)
    b = weight*integral(growth+1/slow)/integral(growth)
    remaining = [a*math.exp(-7*k/fast)+b*math.exp(-7*k/slow) for k in range(5)]
    late = [remaining[k-1]-remaining[k] for k in range(1,5)]
    return remaining, late

output_rows, audit = [], {'parameters': {}, 'metrics': {}}
for metric_index, (metric, p) in enumerate(METRIC_PARAMETERS.items()):
    rng = random.Random(SEED + metric_index)
    arrays = {('unreported_this_week', 0): []}
    arrays.update({(q, k): [] for q in ['late_report_fraction', 'still_unreported_fraction'] for k in range(1,5)})
    max_balance_error = 0.0
    for _ in range(N_DRAWS):
        z_shared, z_fast, z_slow, z_weight, z_drift, z_growth = [rng.gauss(0,1) for _ in range(6)]
        scale = p['shared_log_sd']*z_shared + WEEKLY_DRIFT_LOG_SD*math.sqrt(elapsed_weeks)*z_drift
        fast = p['fast_center']*math.exp(scale + FAST_LOG_SD*z_fast)
        slow = fast + (p['slow_center']-p['fast_center'])*math.exp(scale + SLOW_EXCESS_LOG_SD*z_slow)
        logit = math.log(p['slow_weight_center']/(1-p['slow_weight_center'])) + WEIGHT_LOGIT_SD*z_weight
        weight = 1/(1+math.exp(-logit))
        growth = OCCURRENCE_GROWTH_MEAN + OCCURRENCE_GROWTH_SD*z_growth
        remaining, late = path(fast, slow, weight, growth)
        assert all(0 <= v <= 1 for v in remaining+late)
        assert all(remaining[k] <= remaining[k-1] for k in range(1,5))
        err = max(abs(remaining[k] - (remaining[0]-sum(late[:k]))) for k in range(1,5))
        max_balance_error = max(max_balance_error, err)
        assert err < 1e-12
        arrays[('unreported_this_week',0)].append(remaining[0])
        for k in range(1,5):
            arrays[('late_report_fraction',k)].append(late[k-1])
            arrays[('still_unreported_fraction',k)].append(remaining[k])
    qs = {key: quantiles(values) for key, values in arrays.items()}
    for values in qs.values():
        assert values == sorted(values) and all(0 <= v <= 1 for v in values)
    for qi in range(19):
        residuals = [qs[('unreported_this_week',0)][qi]] + [qs[('still_unreported_fraction',k)][qi] for k in range(1,5)]
        assert residuals == sorted(residuals, reverse=True)
    for (quantity,k), vals in qs.items():
        output_rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE, WEEK_END.isoformat(),
                            'DRC', metric, quantity, '0' if k == 0 else f'+{k}',
                            (WEEK_END+timedelta(days=7*k)).isoformat()] + [f'{v:.3f}' for v in vals])
    med = {f'{q}:{k}': vals[9] for (q,k),vals in qs.items()}
    u = med['unreported_this_week:0']
    rounded = {key: round(value,3) for key,value in med.items()}
    median_error = max(abs(rounded[f'still_unreported_fraction:{k}'] -
                          (rounded['unreported_this_week:0'] - sum(rounded[f'late_report_fraction:{j}'] for j in range(1,k+1)))) for k in range(1,5))
    flows = {f'{a}/{b}': difference(metric,a,b) for a,b in [
        ('2026-09-06','2026-09-13'),('2026-09-13','2026-09-20'),
        ('2026-09-20','2026-09-27'),('2026-09-27','2026-10-02'),
        ('2026-09-26','2026-10-02'),('2026-07-21','2026-07-22'),('2026-07-19','2026-07-26')]}
    scale_days = (date.fromisoformat(ANCHOR_DATE)-date.fromisoformat('2026-09-27')).days
    scale_n = flows['2026-09-27/2026-10-02']*7/scale_days
    audit['metrics'][metric] = {
        'anchor': ANCHORS[metric], 'quantiles': {f'{q}:{k}':v for (q,k),v in qs.items()},
        'medians': med, 'max_path_balance_error': max_balance_error,
        'max_rounded_median_identity_error': median_error, 'reporting_flows': flows,
        'illustrative_eventual_cohort_size': scale_n,
        'illustrative_counts': {key:scale_n*value for key,value in med.items()},
        'central_parameter_path': dict(zip(['remaining','late'],path(p['fast_center'],p['slow_center'],p['slow_weight_center'],0))),
        'prior_medians': {f"{r['quantity']}:{int(r['horizon'])}": float(r['median']) for r in prior if r['metric']==metric},
    }

assert len(output_rows) == 18
suffix_index = 1
while True:
    suffix = '' if suffix_index == 1 else f'_v{suffix_index}'
    csv_path = ROOT / f'forecasts/future_underreporting/{FORECAST_DATE}_full{suffix}.csv'
    md_path = ROOT / f'reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md'
    audit_path = ROOT / f'reasoning/code/{FORECAST_DATE}_future_underreporting_audit{suffix}.json'
    if not any(p.exists() for p in [csv_path,md_path,audit_path]): break
    suffix_index += 1
with csv_path.open('x', newline='') as f:
    writer = csv.writer(f); writer.writerow(HEADER); writer.writerows(output_rows)
with csv_path.open(newline='') as f:
    reader = csv.DictReader(f); assert reader.fieldnames == HEADER; written = list(reader)
assert len(written) == 18
assert len({(r['metric'],r['quantity'],r['horizon']) for r in written}) == 18
for r in written:
    vals = [float(r[c]) for c in QCOLS]
    assert all(0 <= v <= 1 for v in vals) and vals == sorted(vals)
    k = int(r['horizon'])
    assert r['country']=='DRC' and r['anchor_date']==ANCHOR_DATE
    assert r['forecast_date']==str(FORECAST_DATE) and r['current_week_ending']==str(WEEK_END)
    assert r['horizon_week_ending']==str(WEEK_END+timedelta(days=7*k))
    assert (r['quantity']=='unreported_this_week' and k==0) or (r['quantity'] in ['late_report_fraction','still_unreported_fraction'] and 1<=k<=4)
for m in COL:
    def row(q,k):return next(r for r in written if r['metric']==m and r['quantity']==q and int(r['horizon'])==k)
    for c in QCOLS:
        vals = [float(row('unreported_this_week',0)[c])]+[float(row('still_unreported_fraction',k)[c]) for k in range(1,5)]
        assert vals == sorted(vals,reverse=True)

audit.update({'forecast_date':str(FORECAST_DATE),'cutoff':CUTOFF,'anchor_date':ANCHOR_DATE,
              'current_week_ending':str(WEEK_END),'samples_per_metric':N_DRAWS,'seed':SEED,
              'parameters': {'metric_parameters':METRIC_PARAMETERS,'fast_log_sd':FAST_LOG_SD,
                'slow_excess_log_sd':SLOW_EXCESS_LOG_SD,'weight_logit_sd':WEIGHT_LOGIT_SD,
                'weekly_drift_log_sd':WEEKLY_DRIFT_LOG_SD,'elapsed_weeks':elapsed_weeks,
                'growth_mean':OCCURRENCE_GROWTH_MEAN,'growth_sd':OCCURRENCE_GROWTH_SD},
              'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                for p in [NUMERIC,prior_path,ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',ROOT/'reasoning/2026-09-29_future-underreporting-full.md']},
              'validation':'Passed pathwise identities, bounds, quantile order, monotonicity, CSV header/dates/scope and 18 rows.'})
audit_path.write_text(json.dumps(audit,indent=2)+'\n')

def fmt_table():
    lines=['| Metric | Missing at week end (90% interval) | Late +1 | Late +2 | Late +3 | Late +4 | Still missing +1 / +2 / +3 / +4 |',
           '|---|---|---:|---:|---:|---:|---|']
    for m,a in audit['metrics'].items():
        q=a['quantiles']['unreported_this_week:0']; med=a['medians']
        lines.append(f"| {m} | {q[9]:.3f} ({q[0]:.3f}–{q[-1]:.3f}) | "+' | '.join(f"{med[f'late_report_fraction:{k}']:.3f}" for k in range(1,5))+' | '+' / '.join(f"{med[f'still_unreported_fraction:{k}']:.3f}" for k in range(1,5))+' |')
    return '\n'.join(lines)

count_lines=[]
for m,a in audit['metrics'].items():
    n=a['illustrative_eventual_cohort_size']; counts=a['illustrative_counts']
    count_lines.append(f"- {m}: illustrative N = {a['reporting_flows']['2026-09-27/2026-10-02']} × 7/5 = {n:.1f}; missing at week end {counts['unreported_this_week:0']:.1f}; late +1…+4 = "+', '.join(f"{counts[f'late_report_fraction:{k}']:.1f}" for k in range(1,5))+f"; after +4 = {counts['still_unreported_fraction:4']:.1f}.")
md = f'''# DRC reporting-delay / backfill nowcast — {FORECAST_DATE}

This estimates fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, in **28 September–4 October 2026**. Never-reported events are outside the denominator. It is a population reporting-delay scenario nowcast, not a four-week incidence or mortality-count forecast.

## Dates and outputs

The runtime contract gives forecast date **{FORECAST_DATE}**, shared issue time **{CUTOFF}**, and a frozen bundle available at that time. The latest eligible numerical date is **{ANCHOR_DATE}**, with **{ANCHORS['cases']:,} cumulative confirmed cases and {ANCHORS['deaths']:,} cumulative confirmed deaths**, both observed that day. The latest Sunday is **{WEEK_END}**. Horizons 0/+1/+2/+3/+4 end 4/11/18/25 October and 1 November 2026. The requested `anchor` values are documented here; the specified CSV schema has no anchor-value column.

CSV: `{csv_path.relative_to(ROOT)}`. Reproduce from the repository root with `python reasoning/code/2026-10-06_future_underreporting_full.py`. The script generates all fractions and intervals, validates them, and writes this document. Full-precision quantiles, parameters, numerical-input hashes, arithmetic and checks: `{audit_path.relative_to(ROOT)}`. Existing outputs are preserved using the next free `_vN` suffix.

{fmt_table()}

## Sources, eligibility and boundaries

1. `data/processed/DRC_numerical_data_daily.csv` is the sole source for all case/death figures and flow arithmetic. `data/processed/DRC_numerical_data_daily_metadata.json` records the [upstream case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), corresponding death series, and [INSP report 141 provenance](https://insp.cd/sitrep-n141-mve-bdbv-01-10-2026/). These are in-repository provenance links, not web-fetched outbreak figures. Latest observation date is 2 October; summary report histories associate report 141 with publication on 3 October. The metadata top-level `checked_at` is stale (17 July), and the filename/post label says 1 October while latest data are 2 October. The frozen bundle and dated histories, not that stale field, establish availability before cutoff. No later numerical rows are present.
2. The latest files in `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/` and `data/pharma-summaries/` are their respective `*_summary.json` files, with report histories through **3 October**. Older run manifests are dated 26 or 28 September and do not supersede the summary histories. Review used only separable surveillance/access statements and metadata. Pharma metadata was checked for recency; substantive pharma content was excluded because it provides no necessary reporting-delay calibration within this task's boundary. Spread entry 79 ties report 141 to 2 October data and 3 October publication; no local case counts were taken from it. Entries with no publication date were not needed as new quantitative evidence.
3. Prior: `reasoning/2026-09-29_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-29_full.csv`. No prior numerical vintage or prior executable model was mounted. The earlier reasoning is a weak parameter prior, not evidence of observed delay.
4. Web methods only, accessed **6 October 2026**, with publication dates before cutoff: CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), **30 January 2026**; McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), **6 April 2020**. CDC describes occurrence/report dates and archived snapshots as information for estimating reporting delays. McGough et al. show why reporting histories and temporal changes matter. These support the statistical framing and the limitation from missing histories; their disease-specific numerical parameters were not imported. The model below is an elicited survival mixture, not a fitted implementation of NobBS. No current-outbreak web counts or operational methods were used.

## Numerical evidence and right truncation

All figures here trace to the reference CSV:

| Reporting window | Case additions | Death additions |
|---|---:|---:|
| 7–13 September | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| 14–20 September | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| 21–27 September | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| 28 September–2 October, five days | 8,442 − 8,116 = 326 | 4,080 − 3,924 = 156 |

Latest daily additions are 55, 53, 76, 76, 66 cases and 30, 28, 36, 24, 38 deaths. Annualization is not used: the simple seven-day flow equivalents are 326×7/5 = **456.4 cases** and 156×7/5 = **218.4 deaths**, respectively **19.2%** and **13.8%** above the previous complete reporting week's flow. This rebound neither measures incidence growth nor identifies catch-up; changing reporting speed and cohort composition can produce the same pattern. Largest daily additions are 76/326 = **23.3%** and 38/156 = **24.4%** of the five-day flows.

For comparison, 22 July jumps were 2,905−2,536 = **369 cases** and 1,269−1,033 = **236 deaths**, or **44.0%** and **50.2%** of that reporting week's 839/470 additions (26 July minus 19 July). This historical concentration is compatible with reconciliation/backlog, but no occurrence ages identify its delayed share. Recent national additions show no similarly dominant spike. There are no negative confirmed cumulative increments in this extract; this does not establish an absence of historical revisions.

The extract ends **two days before the cohort week ends**. Missing 3–4 October rows are an observation gap, not proof that reports were not made on those days. The model estimates reporting by Sunday, including ordinary Saturday/Sunday reporting; it does not insert a 2/7 penalty or evaluate horizon 0 at Friday. There is no usable occurrence-week completeness flag, linked onset/report dates, linked death/report dates, reporting triangle, or multiple numerical vintages. Thus truncation magnitude is model-based and cannot be measured directly from these totals. Reports dated 5–6 October cannot be used to condition this cohort because none are in the frozen numerical series.

## Safe qualitative evidence and implications

Zero-based entry indices refer to the in-repository summary files above; dates below are observation dates, with publication histories no later than 3 October.

- Context **134**, North Kivu: community alerts were 39.4% of expected on 1 October and 71.7% on 2 October; the separate point-of-entry/control completeness measure was 81.0% on 1 October. These are different reporting denominators and cannot be converted into confirmed-cohort missing fractions. Improvement on one day does not identify faster national confirmation.
- NPI **3**: national contact follow-up was 82.0%, 78.7%, 80.6%, 81.3%, and 73.1% on 28 September–2 October. These show fluctuation and continuing surveillance gaps, not a numerical delay distribution. The entry flags conflicting provincial figures on 27 September; none are used as weights.
- Context **156**, Tshopo: point-of-entry/control report completeness moved from 44.4% on 28 September to 100.0% on 29 September. Context **150**, Haut-Uele, still describes weak data submission on 30 September. These support heterogeneous administration, without identifying the age of confirmed reports.
- Context **231** records low DHIS2 alert entry and limited surveillance-team mobility through 26 September; **207** records a surveillance site unavailable because of insecurity through 26 September; **240** records communication-credit and road constraints on 20 September. These are older, not renewed measurements of the latest week, but no supplied evidence establishes that the constraints ended. They support retaining a slow-delay component with broad uncertainty.
- Prior-reviewed context **141** described delayed notification of community mortality. It provides qualitative support for allowing slower death attribution, not a measured death-delay scale. The death clock here starts at death, not onset; no onset-to-death duration enters the model.

Neither safe summaries nor the numerical series quantify current changes in confirmation/reporting throughput or link scale-up to report ages. Fast catch-up versus release of older backlog cannot be separated. There are also no national geographic weights for delayed eventual reports. The current data therefore support continuity with broad uncertainty, not an empirically estimated shortening or lengthening of the median delay.

Source conflicts: metadata records 1 October preferred series totals **8,376 cases / 4,042 deaths** versus parser values **4 / 2**. The parser values are not treated as cumulative totals or revisions. A filename/data-date mismatch also exists around report 141. Older metadata conflicts are 8 August upstream **4,209/1,916** versus preferred **4,294/1,960**, and 25 August upstream deaths **2,755** versus preferred **2,744**. The reference series always governs. These are source/parser disagreements, not an observed sequence of cohort backfills.

## Joint delay model and named judgments

Conditional on eventual reporting, event-to-report delay D has survival

`S(d) = (1−w) exp(−d/tau_fast) + w exp(−d/tau_slow)`, d ≥ 0.

There is no mass at infinity. The exponential mixture is a parsimonious assumed family permitting early catch-up and a persistent tail; it is not an observed empirical distribution. Its components describe statistical reporting delays only. `tau` denotes a component mean, not a median.

Every numerical judgment is a named code parameter:

| Parameter | Cases | Deaths | Rationale |
|---|---:|---:|---|
| `fast_center` | 7 days | 10 days | Weak prior continuity; substantial 1–2-week catch-up allowed |
| `slow_center` | 35 days | 42 days | Persistent access/data-entry constraints permit a 3–4+ week tail |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow pathway; more uncertain retrospective death attribution |
| `shared_log_sd` | 0.50 | 0.60 | Broad scale uncertainty from absent linked dates, larger for deaths |
| `FAST_LOG_SD` | 0.20 | 0.20 | Independent variation of fast-component shape |
| `SLOW_EXCESS_LOG_SD` | 0.30 | 0.30 | Independent variation of slow excess, ensuring slow > fast |
| `WEIGHT_LOGIT_SD` | 0.75 | 0.75 | Wide uncertainty in slow-pathway share |
| `WEEKLY_DRIFT_LOG_SD` | 0.15 | 0.15 | Additional unmeasured weekly reporting-speed evolution since prior issue |
| `OCCURRENCE_GROWTH_MEAN`, `OCCURRENCE_GROWTH_SD` | 0, 0.04/day | 0, 0.04/day | Center uniform within-week occurrence; allow change without equating reports to occurrences |

The first seven parameter choices retain the previous forecast's elicitation after reviewing new evidence; none is claimed to be measured. Weekly drift is a new explicit uncertainty allowance: one week's central 90% scale multiplier is approximately exp(±1.645×0.15) = **0.781–1.280**. Its magnitude is judgment, not learned variance. No missing-extract penalty is added.

For each metric independently, draw six independent standard normals z_shared, z_fast, z_slow, z_weight, z_drift, z_growth. With Δ = **{elapsed_weeks:g} week** since prior issue:

```
scale = shared_log_sd*z_shared + WEEKLY_DRIFT_LOG_SD*sqrt(Δ)*z_drift
tau_fast = fast_center*exp(scale + FAST_LOG_SD*z_fast)
tau_slow = tau_fast + (slow_center-fast_center)*exp(scale + SLOW_EXCESS_LOG_SD*z_slow)
w = logistic(logit(slow_weight_center) + WEIGHT_LOGIT_SD*z_weight)
g = OCCURRENCE_GROWTH_MEAN + OCCURRENCE_GROWTH_SD*z_growth
```

This is a scenario distribution, not a posterior learned from counts, and no calibrated interval coverage is claimed. Shared scale correlates fast and slow times. National geographic heterogeneity is represented implicitly by the mixture rather than unsupported local weights. Between-metric independence is a computational choice; the deliverable makes no cross-metric joint-probability assertion.

Occurrence intensity within the seven-day week is proportional to exp(g*t), where t is days after Monday start. At Sunday end an event's age a lies in [0,7], with density proportional to exp(−g*a). Define `I(x)=(1−exp(−7*x))/x`, with I(0)=7. Exact integration yields

`R[k] = (1−w)*I(g+1/tau_fast)/I(g)*exp(−7*k/tau_fast) + w*I(g+1/tau_slow)/I(g)*exp(−7*k/tau_slow)`.

Then `unreported_this_week=R[0]`, `late_report_fraction[k]=R[k−1]−R[k]`, and `still_unreported_fraction[k]=R[k]`. Both required identities hold on every path. All +4 residual probability eventually reports; it is not never-reported mass. Reporting follows the national series' date labels, while publication dates govern source eligibility; the known publication-date offset is not added again to total delay.

The script uses **{N_DRAWS:,} draws per metric**, seed **{SEED}** (cases) and **{SEED+1}** (deaths), and empirical linear-interpolated quantiles at 5%,10%,…,95%. The central interval mapping is exactly lo90=5th, lo10=45th, median=50th, hi10=55th, hi90=95th. It rounds only the final CSV to three decimals. Sampling represents uncertainty in population fractions; no individual-event binomial noise is imposed because cohort sizes are unidentified. Other delay families could change these intervals.

## Comparison with prior and resulting changes

The prior covered 21–27 September, anchored at 26 September, **8,067/3,901**. Those anchor values remain the same. Its missing fractions were **0.696 cases / 0.776 deaths**, late +1 **0.334/0.297**, and residual after +4 **0.096/0.160**. The newly available 27 September row adds **49/23**, completing that reporting week's **383/192** additions. Additions during 28 September–2 October are **326/156**, for **375/179** since the prior anchor. All are reporting flows from potentially multiple occurrence cohorts. The prior +1 week ends 4 October, whose extract is still absent, and no occurrence attribution is available. Consequently neither the realized +1 fraction nor interval calibration can be scored; unchanged anchors alone do not establish correct delay forecasting.

The earlier illustrative steady-flow cohort sizes were 334×7/6 = 389.7 and 169×7/6 = 197.2; the completed reporting flows of 383/192 are about **1.7%/2.6% lower**. This checks only the flow extrapolation, not eventual onset/death cohort size or backfill. This run retains the central delay assumptions, adds explicit weekly drift uncertainty, updates the cohort and anchor, and updates the scale-only count illustration. It does not treat all 326/156 subsequent additions as backfill for the prior cohort or pretend to fit unavailable revisions.

## Implied late counts, conditional context only

For any specified eventual cohort size N, expected late counts equal N times each path fraction. Absolute N is not identifiable from these cumulative report-date totals. As a clearly conditional scale illustration, assume locally stationary occurrence and reporting delays, so N approximates the latest five-day report flow times 7/5. This assumption is named in code through `scale_n` and does not affect any CSV fraction. It can fail under changing incidence, day-of-week effects or catch-up.

{chr(10).join(count_lines)}

These are marginal-median products under a fixed illustrative N, not count forecasts and not estimated true cohort totals. In particular, reported flows are not divided by the week-zero reported fraction, because they already contain older cohorts. No uncertainty in N is asserted.

## Validation and principal limitations

The script validates 200,000 paths, all bounds, both identities, quantile ordering, monotonic remaining fractions at every quantile, exact header and horizon dates, DRC-only scope, unique rows and **18 rows**. Maximum path mass-balance error: cases **{audit['metrics']['cases']['max_path_balance_error']:.2g}**, deaths **{audit['metrics']['deaths']['max_path_balance_error']:.2g}**. Maximum discrepancy in the cumulative identities using separately rounded marginal medians: cases **{audit['metrics']['cases']['max_rounded_median_identity_error']:.3f}**, deaths **{audit['metrics']['deaths']['max_rounded_median_identity_error']:.3f}**. Medians are not forced to add; identities hold exactly up to floating-point error on paths. The saved CSV is read back and checked.

The main limitations are absence of occurrence/report pairs and historical vintages, two missing extract days, unknown within-week occurrence trajectory, uncertain changes in speed, unweighted geographic differences and an assumed mixture family. Administrative indicators have denominators different from eventually confirmed events. Delay parameters and uncertainty widths are elicited rather than identified by the data. These limits preclude empirical attribution of the recent rebound, quantitative assessment of reporting scale-up, or scoring prior cohort backfill. Never-reported cases/deaths remain outside this task.
'''
md_path.write_text(md)
print(json.dumps({'csv':str(csv_path.relative_to(ROOT)), 'reasoning':str(md_path.relative_to(ROOT)),
                  'audit':str(audit_path.relative_to(ROOT)), 'validation':audit['validation'],
                  'summary':{m:{'unreported_quantiles':a['quantiles']['unreported_this_week:0'],
                                'medians':a['medians']} for m,a in audit['metrics'].items()}},indent=2))
