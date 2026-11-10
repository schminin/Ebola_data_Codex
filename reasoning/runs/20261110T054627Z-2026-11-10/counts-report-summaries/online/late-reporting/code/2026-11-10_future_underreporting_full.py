"""Population reporting-delay scenarios; standard library only.

Run from /work. All persistent outputs remain under forecasts/ and reasoning/.
No outbreak figures are fetched from the web. Source summaries were reviewed
only for separable population surveillance/access context; no operational
biological or clinical material is a model input.
"""
import csv
import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = date(2026, 11, 10)
ISSUE_TIME = "2026-11-10T06:09:12Z"
CURRENT_WEEK = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
INPUT = Path("data/processed/DRC_numerical_data_daily.csv")
PRIOR = Path("prior_forecasts/future_underreporting/2026-11-03_full.csv")
PRIOR_REASONING = Path("reasoning/2026-11-03_future-underreporting-full.md")
QCOLS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + QCOLS

# Every numeric judgment is named here. See generated reasoning for its basis.
ASSUMPTIONS = {
    "delay_family": "two exponential components conditional on eventual reporting",
    "fast_log_sd": 0.20,
    "slow_excess_log_sd": 0.30,
    "weight_logit_sd": 0.75,
    "weekly_drift_log_sd": 0.15,
    "drift_baseline_date": "2026-09-29",
    "occurrence_growth_mean_per_day": 0.0,
    "occurrence_growth_sd_per_day": 0.04,
    "current_access_delay_multiplier": 1.10,
    "access_multiplier_sensitivity": [1.0, 1.10, 1.25],
    "delay_scale_stress_multipliers": [0.7, 1.0, 1.3],
    "observation_gap_delay_penalty_days": 0,
    "constant_cohort_delay_parameters_over_followup": True,
    "weekday_effect": False,
    "metric_dependence": "independent; no joint case/death inference claimed",
    "finite_cohort_noise": False,
    "count_scale_assumption": "stationary occurrence/report flow; six-day flow times 7/6",
    "paths_per_metric": 100000,
    "quantile_interpolation": "linear at p*(n-1)",
    "path_tolerance": 1e-12,
    "rounded_median_balance_tolerance": 0.04,
}
PARAMETERS = {
    "cases": {"fast_center_days": 7, "slow_center_days": 35, "slow_weight_center": 0.20, "shared_log_sd": 0.50, "seed": 20261110},
    "deaths": {"fast_center_days": 10, "slow_center_days": 42, "slow_weight_center": 0.25, "shared_log_sd": 0.60, "seed": 20261111},
}
METHOD_SOURCES = [
    {"title": "CDC: Behind the Model: Nowcasting", "url": "https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html", "published": "2026-01-30", "accessed": "2026-11-10", "use": "Event/report linkage and archived vintages are needed for empirical delay estimation; conceptual only."},
    {"title": "McGough et al.: Nowcasting by Bayesian Smoothing", "url": "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735", "published": "2020-04-06", "accessed": "2026-11-10", "use": "Reporting delays can vary over time; conceptual only. No numerical delay parameter imported."},
]


def integral(x):
    """Integral exp(-x*a) da for a in [0,7], stable near zero."""
    return 7.0 if abs(x) < 1e-10 else -math.expm1(-7*x)/x


def residuals(fast, slow, weight, growth):
    denominator = integral(growth)
    f = (1-weight)*integral(growth + 1/fast)/denominator
    s = weight*integral(growth + 1/slow)/denominator
    return [f*math.exp(-7*k/fast) + s*math.exp(-7*k/slow) for k in range(5)]


def quantiles(values):
    ordered = sorted(values)
    out = []
    for percent in range(5, 100, 5):
        index = percent/100*(len(values)-1)
        low = int(index)
        out.append(ordered[low] + (index-low)*(ordered[min(low+1, len(values)-1)]-ordered[low]))
    return out


def simulate(metric):
    p = PARAMETERS[metric]
    rng = random.Random(p["seed"])
    weeks = (FORECAST_DATE-date.fromisoformat(ASSUMPTIONS["drift_baseline_date"])).days/7
    keys = [("unreported_this_week", 0)] + [(q,k) for q in ["late_report_fraction", "still_unreported_fraction"] for k in range(1,5)]
    arrays = {key: [] for key in keys}
    mass_error = identity_error = 0.0
    for _ in range(ASSUMPTIONS["paths_per_metric"]//2):
        normals = [rng.gauss(0,1) for _ in range(6)]
        for sign in [1,-1]:
            zs,zf,zl,zw,zd,zg = [sign*z for z in normals]
            scale = p["shared_log_sd"]*zs + ASSUMPTIONS["weekly_drift_log_sd"]*math.sqrt(weeks)*zd
            multiplier = ASSUMPTIONS["current_access_delay_multiplier"]
            fast = multiplier*p["fast_center_days"]*math.exp(scale+ASSUMPTIONS["fast_log_sd"]*zf)
            slow = fast + multiplier*(p["slow_center_days"]-p["fast_center_days"])*math.exp(scale+ASSUMPTIONS["slow_excess_log_sd"]*zl)
            w0 = p["slow_weight_center"]
            weight = 1/(1+math.exp(-(math.log(w0/(1-w0))+ASSUMPTIONS["weight_logit_sd"]*zw)))
            growth = ASSUMPTIONS["occurrence_growth_mean_per_day"] + ASSUMPTIONS["occurrence_growth_sd_per_day"]*zg
            r = residuals(fast, slow, weight, growth)
            late = [r[k-1]-r[k] for k in range(1,5)]
            assert all(0 <= x <= 1 for x in r+late)
            assert all(r[k] <= r[k-1] for k in range(1,5))
            mass_error = max(mass_error, abs(r[0]-sum(late)-r[4]))
            identity_error = max(identity_error, *(abs(r[k]-(r[0]-sum(late[:k]))) for k in range(1,5)))
            arrays[("unreported_this_week",0)].append(r[0])
            for k in range(1,5):
                arrays[("late_report_fraction",k)].append(late[k-1])
                arrays[("still_unreported_fraction",k)].append(r[k])
    assert max(mass_error,identity_error) < ASSUMPTIONS["path_tolerance"]
    return {key:quantiles(values) for key,values in arrays.items()}, {"paths": ASSUMPTIONS["paths_per_metric"], "max_mass_error":mass_error, "max_residual_identity_error":identity_error}


def validate(rows):
    assert len(rows) == 18
    assert len({(r['metric'],r['quantity'],r['horizon']) for r in rows}) == 18
    for row in rows:
        assert list(row) == HEADER
        assert row["forecast_date"] == str(FORECAST_DATE)
        assert row["anchor_date"] == anchor_date
        assert row["current_week_ending"] == str(CURRENT_WEEK)
        assert row["country"] == "DRC"
        k = int(row["horizon"])
        assert row["horizon"] == ("0" if k == 0 else f"+{k}")
        assert row["horizon_week_ending"] == str(CURRENT_WEEK+timedelta(days=7*k))
        assert (row['quantity'] == 'unreported_this_week' and k == 0) or (row['quantity'] in ['late_report_fraction','still_unreported_fraction'] and k in range(1,5))
        values = [float(row[c]) for c in QCOLS]
        assert all(math.isfinite(x) and 0 <= x <= 1 for x in values)
        assert values == sorted(values)
    discrepancies = {}
    for m in PARAMETERS:
        subset = {(r['quantity'],int(r['horizon'])):r for r in rows if r['metric']==m}
        assert len(subset)==9
        start = subset['unreported_this_week',0]
        for c in QCOLS:
            seq = [float(start[c])] + [float(subset['still_unreported_fraction',k][c]) for k in range(1,5)]
            assert seq == sorted(seq,reverse=True)
        errors = [abs(float(start['median']) - sum(float(subset['late_report_fraction',j]['median']) for j in range(1,k+1)) - float(subset['still_unreported_fraction',k]['median'])) for k in range(1,5)]
        discrepancies[m] = max(errors)
        assert max(errors) <= ASSUMPTIONS['rounded_median_balance_tolerance']
    return discrepancies


def free_output_paths():
    for n in range(1,10000):
        suffix = '' if n==1 else f'_v{n}'
        paths = [Path(f'forecasts/future_underreporting/{FORECAST_DATE}_full{suffix}.csv'), Path(f'reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md'), Path(f'reasoning/code/{FORECAST_DATE}_future_underreporting_audit{suffix}.json')]
        if not any(p.exists() for p in paths):
            return paths
    raise RuntimeError('No free version')


raw = list(csv.DictReader(INPUT.open()))
eligible = [r for r in raw if r['date'] <= ISSUE_TIME[:10] and r['nom']=='DRC']
series = {m:{r['date']:int(r['national_cumulative_confirmed_'+m]) for r in eligible if r['national_cumulative_confirmed_'+m]} for m in PARAMETERS}
anchor_date = max(d for s in series.values() for d in s)
anchors = {m:{'date':max(d for d in s if d<=anchor_date), 'value':s[max(d for d in s if d<=anchor_date)]} for m,s in series.items()}
assert anchor_date == '2026-11-07'
prior_rows = list(csv.DictReader(PRIOR.open()))
week_windows = [('2026-10-04','2026-10-11'),('2026-10-11','2026-10-18'),('2026-10-18','2026-10-25'),('2026-10-25','2026-11-01'),('2026-11-01','2026-11-07')]
flows = {m:[{'start':a,'end':b,'start_value':s[a],'end_value':s[b],'flow':s[b]-s[a]} for a,b in week_windows] for m,s in series.items()}
count_scales = {m:flows[m][-1]['flow']*7/6 for m in PARAMETERS}
increments = {}
for m,s in series.items():
    pairs = sorted(s.items())
    increments[m] = [{'from':a,'to':b,'days':(date.fromisoformat(b)-date.fromisoformat(a)).days,'increment':y-x} for (a,x),(b,y) in zip(pairs,pairs[1:]) if a>='2026-11-01']

results, validation, rows = {}, {}, []
for m in PARAMETERS:
    results[m], validation[m] = simulate(m)
    for (quantity,k),qs in results[m].items():
        row = dict(zip(HEADER[:8],[str(FORECAST_DATE),anchor_date,str(CURRENT_WEEK),'DRC',m,quantity,'0' if k==0 else f'+{k}',str(CURRENT_WEEK+timedelta(days=7*k))]))
        row.update(zip(QCOLS,qs))
        rows.append(row)
validate(rows)
csv_path, reasoning_path, audit_path = free_output_paths()
for p in [csv_path,reasoning_path,audit_path]:
    p.parent.mkdir(parents=True,exist_ok=True)
with csv_path.open('w',newline='') as f:
    writer = csv.DictWriter(f,fieldnames=HEADER)
    writer.writeheader()
    writer.writerows({k:f'{v:.3f}' if k in QCOLS else v for k,v in row.items()} for row in rows)
with csv_path.open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == HEADER
    serialized = list(reader)
median_errors = validate(serialized)

def q(m,quantity,k,c='median'):
    return results[m][quantity,k][QCOLS.index(c)]

def medians(m,quantity):
    return ' / '.join(f'{q(m,quantity,k):.3f}' for k in range(1,5))

sensitivity = []
for m,p in PARAMETERS.items():
    for access in ASSUMPTIONS['access_multiplier_sensitivity']:
        r = residuals(access*p['fast_center_days'],access*p['slow_center_days'],p['slow_weight_center'],0)
        sensitivity.append({'metric':m,'access_multiplier':access,'R0':r[0],'R4':r[4]})
    for stress in ASSUMPTIONS['delay_scale_stress_multipliers']:
        factor=ASSUMPTIONS['current_access_delay_multiplier']*stress
        r=residuals(factor*p['fast_center_days'],factor*p['slow_center_days'],p['slow_weight_center'],0)
        sensitivity.append({'metric':m,'scale_stress_multiplier':stress,'R0':r[0],'R4':r[4]})

source_paths = [INPUT,PRIOR,PRIOR_REASONING,Path(__file__)] + [Path(f'data/{n}-summaries/{n}_summary.json') for n in ['context','spread','npi','pharma']] + [Path('data/processed/DRC_numerical_data_daily_metadata.json')]
audit = {'forecast_date':str(FORECAST_DATE),'issue_time':ISSUE_TIME,'current_week_ending':str(CURRENT_WEEK),'anchor_date':anchor_date,'anchors':anchors,'assumptions':ASSUMPTIONS,'parameters':PARAMETERS,'web_method_sources':METHOD_SOURCES,'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths},'weekly_flows':flows,'latest_observed_increments':increments,'count_scales':count_scales,'prior_rows':prior_rows,'sensitivity':sensitivity,'full_precision_rows':rows,'path_validation':validation,'rounded_median_max_identity_discrepancy':median_errors,'validation_passed':True}
audit_path.write_text(json.dumps(audit,indent=2)+'\n')

summary_table = '\n'.join(f"| {m} | {q(m,'unreported_this_week',0):.3f} ({q(m,'unreported_this_week',0,'lo90'):.3f}–{q(m,'unreported_this_week',0,'hi90'):.3f}) | {medians(m,'late_report_fraction')} | {medians(m,'still_unreported_fraction')} |" for m in PARAMETERS)
flow_table = '\n'.join(f"| {a} → {b} | {series['cases'][b]:,} − {series['cases'][a]:,} = {series['cases'][b]-series['cases'][a]} | {series['deaths'][b]:,} − {series['deaths'][a]:,} = {series['deaths'][b]-series['deaths'][a]} |" for a,b in week_windows)
late_count_text = {m: ' / '.join(format(count_scales[m]*q(m,'late_report_fraction',k),'.1f') for k in range(1,5)) for m in PARAMETERS}
counts_table = '\n'.join(f"| {m} | {count_scales[m]:.1f} | {count_scales[m]*q(m,'unreported_this_week',0):.1f} | {late_count_text[m]} | {count_scales[m]*q(m,'still_unreported_fraction',4):.1f} |" for m in PARAMETERS)
source_text = '\n'.join(f"- [{s['title']}]({s['url']}), published {s['published']}, accessed {s['accessed']}: {s['use']}" for s in METHOD_SOURCES)
sens_table='\n'.join(f"| {s['metric']} | {'access' if 'access_multiplier' in s else 'scale stress'} | {s.get('access_multiplier',s.get('scale_stress_multiplier')):.2f} | {s['R0']:.3f} | {s['R4']:.3f} |" for s in sensitivity)
validation_text='\n'.join(f"- {m}: {v['paths']:,} paths; maximum mass error {v['max_mass_error']:.2g}; residual identity error {v['max_residual_identity_error']:.2g}; largest rounded median identity discrepancy {median_errors[m]:.3f}." for m,v in validation.items())
prior_text=[]
for m,s in series.items():
    prior_lookup={(r['quantity'],int(r['horizon'])):r for r in prior_rows if r['metric']==m}
    r0=prior_lookup['unreported_this_week',0]
    prior_text.append(f"- {m}: prior R0 {r0['median']} ({r0['lo90']}–{r0['hi90']}), late +1 {prior_lookup['late_report_fraction',1]['median']}, residual +1 {prior_lookup['still_unreported_fraction',1]['median']}. The old 31 October anchor remains {s['2026-10-31']:,}. Newly visible 1 November reports add {s['2026-11-01']-s['2026-10-31']}; 2–7 November adds {s['2026-11-07']-s['2026-11-01']}; total since the old anchor is {s['2026-11-07']-s['2026-10-31']}.")
drift_weeks=(FORECAST_DATE-date.fromisoformat(ASSUMPTIONS['drift_baseline_date'])).days/7

reasoning_path.write_text(f'''# DRC reporting-delay / backfill nowcast — {FORECAST_DATE}

The cohort is **2–8 November 2026**: cases by symptom onset and deaths by date of death, conditional on eventual confirmed reporting. Never-reported events are excluded. These are elicited population-delay scenario intervals, not an empirically fitted posterior or a calibrated confidence interval. No finite-cohort noise is added because the eventual cohort denominators are unknown.

| Metric | Unreported at week end, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
{summary_table}

## Dates, outputs and reproducibility

Forecast date **{FORECAST_DATE}**, shared frozen issue time **{ISSUE_TIME}**, both from the pipeline runtime contract. Current week ends **{CURRENT_WEEK}**, the latest Sunday on or before the forecast date. Anchor **{anchor_date}**: **{anchors['cases']['value']:,} cases / {anchors['deaths']['value']:,} deaths**, with both metric values dated 7 November. Horizon +1…+4 ends **15, 22, 29 November and 6 December 2026**. The horizon week ending is also the requested horizon date.

- CSV: `{csv_path}`.
- Code: `reasoning/code/2026-11-10_future_underreporting_full.py`.
- Audit: `{audit_path}`; contains parameters, input hashes, unrounded values, evidence arithmetic, sensitivity and validation.
- Reproduce from `/work`: `python reasoning/code/2026-11-10_future_underreporting_full.py`. Standard-library Python; existing CSV, reasoning and audit files are preserved using the next common free `_vN` suffix.

The extract stops on Saturday, one day before cohort week end. Missing Sunday's extract is not proof of zero reports or an additional day of occurrence-to-report delay. We estimate reporting by Sunday end, without adding publication lag again. Publication dates bound eligible evidence; the repository's report-date series does not identify exact public-release times for each event.

## Sources and cutoff

All national case/death totals, additions and illustrative cohort scales come exclusively from `data/processed/DRC_numerical_data_daily.csv`. Local metadata (`data/processed/DRC_numerical_data_daily_metadata.json`, `insp_fallback`) cites [INSP report 177, data dated 7 November](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/). That URL is local provenance and was **not fetched for outbreak figures**. Its summary history gives publication **8 November**, and `data/context-summaries/screened_reports.json` records screening **9 November**: both before cutoff. The metadata's top-level `checked_at` remains 17 July and is not a publication timestamp. The frozen bundle is treated as available by issue time; no information after cutoff is incorporated.

Directory listings identify the newest cumulative summaries as `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. All four have report histories through **8 November**, superseding their September run files. Only separable population surveillance/access statements and geographic metadata were used. Pharma review was restricted to history dates and provenance, with no content-derived model input. Spread metadata confirms ongoing reporting across multiple DRC locations but supplies no delay linkage used here. Undated histories add no independent current evidence. Indices below are zero-based. The local summaries often give filenames rather than URLs; no URLs are invented.

Prior inputs: `{PRIOR_REASONING}` and `{PRIOR}`. No previous numerical vintage or previous model code is mounted. `data/processed/outdated_INSP_reports.csv` lists superseded documents, not a cohort revision triangle.

External inputs are bounded forecasting-method context only:

{source_text}

Both sources were published before cutoff. Neither supplies current-outbreak counts or numerical delay parameters. This is not fitted NobBS. No operational biological or clinical material is an input.

## Report-flow evidence and arithmetic

| Window (start exclusive, end inclusive) | Confirmed cases added | Confirmed deaths added |
|---|---:|---:|
{flow_table}

The last row spans six days. These are additions by report date across all occurrence cohorts, **not** onset/death-date incidence.

- Cases: 1→3 November adds **136 across two days**, then daily increments **73, 62, 75, 42**, totaling **388** through 7 November. The two-day average is **68/day**, not a one-day 136-case dump. Largest fully observed one-day increment is **75/388 = {75/388:.1%}** of the six-day flow, although the unobserved split of 2–3 November could contain a larger daily addition. Matched 26–31 October flow was **407**, so **388/407 − 1 = {388/407-1:.1%}**.
- Deaths: 1→3 November adds **72 across two days**, then **32, 37, 35, 21**, totaling **197**. The two-day average is **36/day**. Largest fully observed one-day increment is **37/197 = {37/197:.1%}**. Matched 26–31 October flow was **216**, so **197/216 − 1 = {197/216-1:.1%}**.
- Historical concentration: 22 July adds **369 cases / 236 deaths** from the reference series, versus **839 / 470** that report week: **{369/839:.1%} / {236/470:.1%}**. Context entry **17** independently describes retrospective batch reconciliation and an incomplete latest epidemic curve in that July week. Daily concentration is not itself the proportion of a cohort reported late; no individual July addition is assumed wholly backlog.
- Missing confirmed fields on 7–8 October produce a 6→9 October span of **186 cases / 110 deaths over three days**. The missing 2 November row similarly spans two days. Missing values are never treated as zero. There are **{sum(y<x for x,y in zip(list(series['cases'].values()),list(series['cases'].values())[1:]))} / {sum(y<x for x,y in zip(list(series['deaths'].values()),list(series['deaths'].values())[1:]))}** negative changes between observed cumulative case/death values, but this does not rule out within-cohort revisions.

There is no clear new isolated backlog release comparable with July. Lower report flow is compatible with lower incidence, more delay, or both. No latest-week occurrence curve, age of pending reports, or current incomplete-epi-week flag is available in the permitted evidence. Historical warnings justify accounting for truncation but do not measure November completeness. Case onset/report and death/report gaps cannot be estimated from these cumulative totals. Capacity scale-up and its balance between faster new reporting and older backlog release cannot be quantified safely from the available surveillance summaries; no numerical capacity correction is made.

**Source disagreements and revisions:** the prior reasoning says 30 October deaths were blank. The current reference now supplies **5,058**, between **5,026** on 29 October and **5,103** on 31 October: additions **32 then 45**, rather than an unsplit **77** across two days. This fills a historical report-date cell, not an occurrence-cohort backfill measurement. Metadata explicitly retains **5,058** over parser **5,372**; the latter would create an artificial surge/reversal and is not used. On 6 November the reference retains **10,878 cases** over parser **10,879**. Metadata also retains **9,066** over **9,065** on 11 October and the reference's October 1/4/5/6 totals over implausible parser values of 4 cases/2 deaths. Other metadata conflicts are historical or concern non-model fields; none replaces the reference series.

## Current surveillance context and judgment

- Context **18**, corroborated by NPI **3, 295, 296**, reports contact follow-up **84.0%** on 1 November, **83.9%** on 3 November, **82.7%** on 4 November, **82.6%** on 5 November, **75.4%** on 6 November and **69.8%** on 7 November. These dated INSP histories extend through publication 8 November. Different geographic coverage and missing reports mean this decline is not a clean national like-for-like trend. Contact follow-up is not eventual confirmed-event reporting completeness.
- Context **18** says Bafwasende data were unavailable because insecurity suspended response activities and South Ubangi contact data were unavailable on 6–7 November. Context **234** reports threats against response teams on 6 November. Context **415** links the continuing Tshopo strike to disrupted follow-up on 3 November. NPI **312** records a 5–6 November security disruption affecting observation of contacts; only the population-surveillance implication is used.
- Context **206** reports Bas-Uele administrative reporting completeness **45%, 59%, 55%, 50%** on 1, 3, 4, 5 November, with connectivity, mobility and strike constraints. Context **150** describes incomplete Haut-Uele administrative reports. These denominators differ from confirmed cases and deaths and cannot be substituted for delay probabilities.
- Context **240** specifically reported delayed community-death alerts in Bas-Uele on **4 October** (published 5 October), and sparse community reporting on 3–4 November. This supports a distinct longer death-attribution tail, without measuring its duration.

The strengthened access/reporting concerns warrant a **modest 1.10 multiplier on both delay-component means**, retaining prior weights and broad uncertainty. This is a named elicitation (`current_access_delay_multiplier`), not a fitted effect or a conversion of the contact percentages into delay. Unknown national geographic weights and denominator changes limit the adjustment; the no-adjustment and 1.25 alternatives below show its sensitivity. Barriers resulting in never-reporting remain outside this denominator. No future response schedule is assumed.

## Model, parameters and calculation of every CSV value

Delay D, conditional on eventual reporting, has survival

`S(d) = (1-w)*exp(-d/tau_fast) + w*exp(-d/tau_slow)`, for d ≥ 0.

Both components eventually report. This flexible early-plus-long-tail family is a scenario choice, not an observed delay law. Death delay starts at death; no onset-to-death interval is included.

| Named parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicited centers; catch-up concentrated in 1–2 weeks, longer attribution for deaths |
| `slow_center_days` | 35 | 42 | Prior elicited long tail; historical reconciliation and persistent access gaps, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Prior minority slow shares; greater retrospective death uncertainty |
| `shared_log_sd` | 0.50 | 0.60 | Broad speed uncertainty, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual fast-component uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in difference between slow and fast means |
| `weight_logit_sd` | 0.75 | 0.75 | Broad unknown national slow-component mix |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Prior unresolved reporting-speed drift convention |
| `drift_baseline_date` | 2026-09-29 | 2026-09-29 | Inherited prior baseline, not a validated change point |
| `current_access_delay_multiplier` | 1.10 | 1.10 | New modest access-stress judgment, as documented above |
| `occurrence_growth_mean_per_day` | 0 | 0 | Uniform occurrence within week at center; report trends do not identify occurrence trend |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allows mild within-week growth or decline |
| `observation_gap_delay_penalty_days` | 0 | 0 | Missing extract day does not itself add event-report delay |

These parameters are assumptions, not estimates fitted from cumulative totals. Additional named choices in `ASSUMPTIONS` are constant parameters over follow-up for each cohort scenario, no weekday effect, independent metric simulations, no finite-cohort sampling noise, and illustrative stationary count scaling only.

Let `zs,zf,zl,zw,zd,zg` be independent standard normals. `drift_weeks = (2026-11-10 - 2026-09-29)/7 = {drift_weeks:g}`. The script computes:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = current_access_delay_multiplier*fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + current_access_delay_multiplier*(slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

The drift SD is **{0.15*math.sqrt(drift_weeks):.4f}**, versus **{0.15*math.sqrt(drift_weeks-1):.4f}** at the previous issue. Combined shared-scale SD is **{math.sqrt(.5**2+.15**2*drift_weeks):.4f} cases / {math.sqrt(.6**2+.15**2*drift_weeks):.4f} deaths**. Drift is applied once to this cohort, not repeatedly to each future horizon. The inherited random-walk uncertainty is a judgment and should be replaced by linked data when available.

Age a at Sunday end lies continuously in [0,7], with density proportional to `exp(-g*a)`. Define `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Analytically integrate survival over occurrence times:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k], k=1,...,4
still_unreported_fraction[k] = R[k], k=1,...,4
```

Every path obeys `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])`. R tends to zero at long horizons; residual +4 means very late eventual reports, not never-reported events.

`simulate`, `residuals` and `quantiles` in the saved code produce all 342 numeric quantile cells. Each metric uses **100,000 paths**, 50,000 six-normal draws plus their antithetic negatives, with seeds **20261110 / 20261111**. Quantiles use linear interpolation at p(n−1) for p = .05, .10, …, .95, mapped exactly to `lo90,…,lo10,median,hi10,…,hi90`. Thus lo10/hi10 are the 45th/55th percentiles. Rounding to three decimals occurs only during CSV writing. Quantiles are computed from coherent joint paths and are not forced to add.

## Sensitivity, excluded from the probability intervals

Fix g=0 and w at its center. Access rows multiply the prior component centers by the listed factor. Scale-stress rows multiply this run's 1.10-adjusted centers by 0.7, 1.0 or 1.3; these ±30% stresses examine unidentified overall delay scale. These named alternatives illustrate assumptions and do not enter CSV quantiles.

| Metric | Sensitivity type | Multiplier | R0 | R4 |
|---|---|---:|---:|---:|
{sens_table}

## Comparison with the mounted previous forecast

The 3 November issue covered the occurrence week ending **1 November**. Its +1 week ends **8 November**, but this extract ends one day earlier.

{chr(10).join(prior_text)}

The 31 October cumulative anchors are unchanged. The newly visible 1 November values complete that **report** week, and the 30 October death cell has been filled as described above. No new additions can be allocated to the old occurrence cohort: they mix that cohort, earlier cohorts and new events. Consequently its late fractions, eventual cohort denominator and interval coverage **cannot be scored**. No central parameter is recalibrated to those mixed-cohort additions.

Changes this run: new cohort/anchor and flows; explicit two-day treatment of 2–3 November; resolution in the reference of the old missing 30 October death cell; new surveillance-access deterioration supporting the small 1.10 delay multiplier; and a sixth rather than fifth week of unresolved drift. The prior supplies assumptions and comparison, not copied output fractions.

## Implied late counts for context only

For eventual cohort size N, missing counts are N*R[k] and late counts N*late[k]. N is unknown. The named stationary-flow illustration uses **388×7/6 = {count_scales['cases']:.1f} cases** and **197×7/6 = {count_scales['deaths']:.1f} deaths**. These are hypothetical denominators, not measured cohort sizes or count forecasts. They assume approximate balance between incoming older reports and outgoing late reports and a representative missing Sunday. Prior full report-week flows were 472/239; nonstationary incidence or backlog releases can invalidate the illustration. Report-date flow is not divided by the same-week reporting fraction, which would mix cohorts.

| Metric | Illustrative eventual N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
{counts_table}

These are fixed-N marginal median products and need not sum exactly; path-level counts do sum. The CSV contains fractions only.

## Validation and limitations

The code checks all 200,000 paths for bounds, monotonic residuals, and both mass identities to 1e-12. It checks the exact header, 18 unique rows, nine per metric, horizon/date/country labels, ordered quantiles, and non-increasing residuals bounded by R0 at every quantile level. It reopens the rounded CSV and repeats all applicable checks. The prespecified approximate marginal-median identity tolerance is 0.04; it is not used to alter quantiles.

{validation_text}

**All checks passed.** The main uncertainties are unidentifiable occurrence/report linkage and denominators, no cohort revision triangle, missing Sunday and 2 November report snapshots, unknown national weights of disrupted areas, unmeasured capacity changes, and elicited delay shape/scale. These wide scenario intervals do not establish empirical coverage. This is reporting-delay/backfill among eventual confirmed reports, not a four-week count forecast or a never-reported undercount estimate.
''')
print(json.dumps({'csv':str(csv_path),'reasoning':str(reasoning_path),'audit':str(audit_path),'validation_passed':True,'summary':{m:{'unreported_median':q(m,'unreported_this_week',0),'lo90':q(m,'unreported_this_week',0,'lo90'),'hi90':q(m,'unreported_this_week',0,'hi90'),'late_medians':[q(m,'late_report_fraction',k) for k in range(1,5)],'residual_medians':[q(m,'still_unreported_fraction',k) for k in range(1,5)]} for m in PARAMETERS}},indent=2))
