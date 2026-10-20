"""Population reporting-delay scenarios, conditional on eventual confirmation.

Run from repository root with Python 3 (standard library only). No web fetches.
Writes CSV, full-precision audit and reasoning with a common unused version suffix.
All delay parameters are elicited judgments, not fitted to cumulative counts.
"""
import csv
import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = json.loads((ROOT / "run-context.json").read_text())
FORECAST = date.fromisoformat(RUN["forecast_date"])
CUTOFF = RUN["issue_time_utc"]
assert str(FORECAST) == "2026-10-20" and CUTOFF == "2026-10-20T00:35:36Z"
assert json.loads((ROOT / "bundle-metadata.json").read_text())["available_at"] == CUTOFF
WEEK_DAYS = 7
WEEK = FORECAST - timedelta(days=(FORECAST.weekday() + 1) % WEEK_DAYS)
SOURCE = ROOT / "data/processed/DRC_numerical_data_daily.csv"
METRICS = ("cases", "deaths")
COLS = {m: "national_cumulative_confirmed_" + m for m in METRICS}
RAW = list(csv.DictReader(SOURCE.open()))
DATA = {r["date"]: r for r in RAW if r["nom"] == "DRC" and r["date"] <= CUTOFF[:10]}
ANCHOR = max(d for d, r in DATA.items() if any(r[COLS[m]] for m in METRICS))
ANCHOR_VALUES = {
    m: int(DATA[max(d for d in DATA if d <= ANCHOR and DATA[d][COLS[m]])][COLS[m]])
    for m in METRICS
}

# Scientific judgments: source/basis is documented in the generated reasoning.
P = {
    "cases": dict(fast_center_days=7.0, slow_center_days=35.0,
                  slow_weight_center=0.20, shared_log_sd=0.50),
    "deaths": dict(fast_center_days=10.0, slow_center_days=42.0,
                   slow_weight_center=0.25, shared_log_sd=0.60),
}
COMMON = dict(
    fast_log_sd=0.20, slow_excess_log_sd=0.30, weight_logit_sd=0.75,
    weekly_drift_log_sd=0.15, drift_origin="2026-09-29",
    occurrence_growth_mean_per_day=0.0, occurrence_growth_sd_per_day=0.04,
    observation_gap_penalty=0.0,
    delay_family="two_exponential_mixture", within_week_shape="exponential_trend",
    individual_event_noise=False, metric_dependence="independent",
    count_scale_assumption="stationary occurrence and reporting; latest full report-week flow",
    sensitivity_scale_multipliers=[0.7, 1.0, 1.3],
)
NUMERICS = dict(paths_per_metric=100000, seeds={"cases": 20261020, "deaths": 20261021},
                antithetic=True, integral_zero_tolerance=1e-10,
                path_tolerance=1e-12, median_balance_tolerance=0.04,
                quantile_method="linear", decimal_places=3)
DRIFT_WEEKS = (FORECAST - date.fromisoformat(COMMON["drift_origin"])).days / WEEK_DAYS
QCOLS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
          "quantity", "horizon", "horizon_week_ending"] + QCOLS


def value(day, metric):
    return int(DATA[str(day)][COLS[metric]])


def integral(x):
    """Integral of exp(-x*a) over cohort ages 0..7 at Sunday end."""
    return WEEK_DAYS if abs(x) < NUMERICS["integral_zero_tolerance"] else -math.expm1(-WEEK_DAYS*x)/x


def remaining(fast, slow, weight, growth):
    norm = integral(growth)
    a = (1-weight)*integral(growth+1/fast)/norm
    b = weight*integral(growth+1/slow)/norm
    return [a*math.exp(-WEEK_DAYS*k/fast)+b*math.exp(-WEEK_DAYS*k/slow) for k in range(5)]


def quantiles(values):
    a = sorted(values)
    result = []
    for p in PROBS:
        t = (len(a)-1)*p
        j = int(t)
        result.append(a[j] + (t-j)*(a[min(j+1,len(a)-1)]-a[j]))
    return result


def simulate(metric):
    p, rng = P[metric], random.Random(NUMERICS["seeds"][metric])
    samples = {("unreported_this_week",0): []}
    samples.update({(q,k): [] for q in ("late_report_fraction","still_unreported_fraction") for k in range(1,5)})
    errors = {"mass_balance": 0.0, "cumulative_balance": 0.0}
    for _ in range(NUMERICS["paths_per_metric"]//2):
        normals = [rng.gauss(0,1) for _ in range(6)]
        for sign in (1,-1):
            zs,zf,zl,zw,zd,zg = [sign*z for z in normals]
            scale = p["shared_log_sd"]*zs + COMMON["weekly_drift_log_sd"]*math.sqrt(DRIFT_WEEKS)*zd
            fast = p["fast_center_days"]*math.exp(scale+COMMON["fast_log_sd"]*zf)
            slow = fast + (p["slow_center_days"]-p["fast_center_days"])*math.exp(scale+COMMON["slow_excess_log_sd"]*zl)
            logit = math.log(p["slow_weight_center"]/(1-p["slow_weight_center"])) + COMMON["weight_logit_sd"]*zw
            weight = 1/(1+math.exp(-logit))
            growth = COMMON["occurrence_growth_mean_per_day"]+COMMON["occurrence_growth_sd_per_day"]*zg
            r = remaining(fast,slow,weight,growth)
            late = [r[k-1]-r[k] for k in range(1,5)]
            assert all(0 <= x <= 1 for x in r+late)
            assert all(r[k] <= r[k-1] for k in range(1,5))
            errors["mass_balance"] = max(errors["mass_balance"],abs(r[0]-sum(late)-r[4]))
            errors["cumulative_balance"] = max(errors["cumulative_balance"],max(abs(r[k]-(r[0]-sum(late[:k]))) for k in range(1,5)))
            samples["unreported_this_week",0].append(r[0])
            for k in range(1,5):
                samples["late_report_fraction",k].append(late[k-1])
                samples["still_unreported_fraction",k].append(r[k])
    assert max(errors.values()) < NUMERICS["path_tolerance"]
    return {key: quantiles(v) for key,v in samples.items()}, errors


def validate(rows):
    assert len(rows) == 18
    assert len({(r["metric"],r["quantity"],r["horizon"]) for r in rows}) == 18
    for r in rows:
        assert list(r) == HEADER
        assert r["country"] == "DRC" and r["forecast_date"] == str(FORECAST)
        assert r["anchor_date"] == ANCHOR and r["current_week_ending"] == str(WEEK)
        k = int(r["horizon"])
        assert r["horizon_week_ending"] == str(WEEK+timedelta(days=WEEK_DAYS*k))
        if r["quantity"] == "unreported_this_week": assert r["horizon"] == "0"
        else: assert r["horizon"] in ["+1","+2","+3","+4"]
        a = [float(r[c]) for c in QCOLS]
        assert all(0 <= x <= 1 for x in a) and a == sorted(a)
    discrepancies = {}
    for m in METRICS:
        lookup = {(r["quantity"],int(r["horizon"])):r for r in rows if r["metric"] == m}
        assert len(lookup) == 9
        for col in QCOLS:
            a = [float(lookup["unreported_this_week",0][col])] + [float(lookup["still_unreported_fraction",k][col]) for k in range(1,5)]
            assert a == sorted(a,reverse=True)
        u = float(lookup["unreported_this_week",0]["median"])
        discrepancies[m] = max(abs(u-sum(float(lookup["late_report_fraction",j]["median"]) for j in range(1,k+1))-float(lookup["still_unreported_fraction",k]["median"])) for k in range(1,5))
        assert discrepancies[m] <= NUMERICS["median_balance_tolerance"]
    return discrepancies


def main():
    suffix = ""
    version = 1
    while True:
        csvpath = ROOT/f"forecasts/future_underreporting/{FORECAST}_full{suffix}.csv"
        mdpath = ROOT/f"reasoning/{FORECAST}_future-underreporting-full{suffix}.md"
        auditpath = ROOT/f"reasoning/code/{FORECAST}_future_underreporting_audit{suffix}.json"
        if not any(p.exists() for p in (csvpath,mdpath,auditpath)): break
        version += 1
        suffix = f"_v{version}"
    rows, allq, audit = [], {}, {}
    for metric in METRICS:
        qs, errors = simulate(metric)
        allq[metric] = qs
        audit[metric] = dict(path_errors=errors,quantiles={f"{q}/{k}":v for (q,k),v in qs.items()})
        for (q,k),vals in qs.items():
            row = dict(zip(HEADER[:8], [str(FORECAST),ANCHOR,str(WEEK),"DRC",metric,q,
                       "0" if k==0 else f"+{k}",str(WEEK+timedelta(days=WEEK_DAYS*k))]))
            row.update({c:f"{v:.3f}" for c,v in zip(QCOLS,vals)})
            rows.append(row)
    discrepancies = validate(rows)
    csvpath.parent.mkdir(parents=True,exist_ok=True)
    with csvpath.open("w",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=HEADER)
        writer.writeheader(); writer.writerows(rows)
    with csvpath.open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        validate(list(reader))
    windows = []
    for k in range(4,-1,-1):
        end = WEEK-timedelta(days=7*k); start = end-timedelta(days=7)
        windows.append(dict(start=str(start),end=str(end),
            **{m:dict(start=value(start,m),end=value(end,m),increment=value(end,m)-value(start,m)) for m in METRICS}))
    daily = {m:[value(WEEK-timedelta(days=6-i),m)-value(WEEK-timedelta(days=7-i),m) for i in range(7)] for m in METRICS}
    current_flow = {m:windows[-1][m]["increment"] for m in METRICS}
    prior_csv = ROOT/"prior_forecasts/future_underreporting/2026-10-13_full.csv"
    prior_rows = list(csv.DictReader(prior_csv.open()))
    prior_comparison = {}
    prior_scales = {"cases":(value("2026-10-10","cases")-value("2026-10-04","cases"))*7/6,
                    "deaths":(value("2026-10-10","deaths")-value("2026-10-04","deaths"))*7/6}
    for m in METRICS:
        old = next(r for r in prior_rows if r['metric']==m and r['quantity']=='unreported_this_week')
        prior_comparison[m] = dict(prior_median=float(old['median']),prior_lo90=float(old['lo90']),prior_hi90=float(old['hi90']),
            old_anchor_current_value=value("2026-10-10",m),sunday_additions=value("2026-10-11",m)-value("2026-10-10",m),
            completed_prior_report_week=value("2026-10-11",m)-value("2026-10-04",m),
            prior_flow_scale=prior_scales[m],current_followup_flow=current_flow[m],
            flow_scale_relative_error=(value("2026-10-11",m)-value("2026-10-04",m))/prior_scales[m]-1)
    sensitivities = {m:{str(s):remaining(P[m]['fast_center_days']*s,P[m]['slow_center_days']*s,P[m]['slow_weight_center'],0) for s in COMMON['sensitivity_scale_multipliers']} for m in METRICS}
    counts = {m:{f"{q}/{k}":current_flow[m]*v[9] for (q,k),v in allq[m].items()} for m in METRICS}
    negative_diffs = {}
    for m in METRICS:
        seq=[int(DATA[d][COLS[m]]) for d in sorted(DATA) if DATA[d][COLS[m]]]
        negative_diffs[m]=sum(b<a for a,b in zip(seq,seq[1:]))
    inputs = [SOURCE,ROOT/'run-context.json',ROOT/'bundle-metadata.json',prior_csv,
        ROOT/'reasoning/2026-10-13_future-underreporting-full.md',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',
        ROOT/'data/processed/outdated_INSP_reports.csv'] + sorted((ROOT/'data').glob('*-summaries/*summary.json'))
    audit.update(parameters=P,common_parameters=COMMON,numerics=NUMERICS,drift_weeks=DRIFT_WEEKS,
        forecast_date=str(FORECAST),cutoff=CUTOFF,anchor_date=ANCHOR,anchor_values=ANCHOR_VALUES,
        current_week_ending=str(WEEK),weekly_arithmetic=windows,daily_increments=daily,
        negative_confirmed_differences=negative_diffs,prior_comparison=prior_comparison,
        conditional_median_counts=counts,sensitivity_remaining=sensitivities,
        median_balance_discrepancy=discrepancies,validated_rows=len(rows),
        input_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    auditpath.write_text(json.dumps(audit,indent=2)+"\n")
    write_reasoning(mdpath,csvpath,auditpath,allq,audit)
    print(json.dumps(dict(csv=str(csvpath.relative_to(ROOT)),reasoning=str(mdpath.relative_to(ROOT)),
          anchor=ANCHOR,week=str(WEEK),headlines={m:allq[m]['unreported_this_week',0][::9] for m in METRICS},
          median_balance_discrepancy=discrepancies),indent=2))


def write_reasoning(mdpath,csvpath,auditpath,qs,audit):
    def median(m,q,k): return qs[m][q,k][9]
    result_table = "| Metric | Unreported at Sunday (central 90%) | Late +1 | Late +2 | Late +3 | Late +4 | Still unreported +1 / +2 / +3 / +4 |\n|---|---|---:|---:|---:|---:|---|\n"
    for m in METRICS:
        u=qs[m]['unreported_this_week',0]
        result_table += f"| {m} | {u[9]:.3f} ({u[0]:.3f}–{u[-1]:.3f}) | " + " | ".join(f"{median(m,'late_report_fraction',k):.3f}" for k in range(1,5)) + " | " + " / ".join(f"{median(m,'still_unreported_fraction',k):.3f}" for k in range(1,5)) + " |\n"
    arithmetic="| Reporting window (start exclusive) | Cases | Deaths |\n|---|---:|---:|\n"
    for w in audit['weekly_arithmetic']:
        arithmetic += f"| {w['start']} → {w['end']} | " + " | ".join(f"{w[m]['end']:,} − {w[m]['start']:,} = {w[m]['increment']}" for m in METRICS) + " |\n"
    latest = audit['weekly_arithmetic'][-1]
    previous = audit['weekly_arithmetic'][-2]
    daily_text="\n".join(f"- {m}: daily additions {audit['daily_increments'][m]}; maximum {max(audit['daily_increments'][m])}/{latest[m]['increment']} = {max(audit['daily_increments'][m])/latest[m]['increment']:.1%} of weekly flow. Weekly change {latest[m]['increment']}/{previous[m]['increment']} − 1 = {latest[m]['increment']/previous[m]['increment']-1:+.1%}." for m in METRICS)
    comparison=""
    for m,p in audit['prior_comparison'].items():
        comparison += f"- {m}: prior missing median {p['prior_median']:.3f} (90% {p['prior_lo90']:.3f}–{p['prior_hi90']:.3f}); old anchor remains {p['old_anchor_current_value']:,}. The newly visible 11 October increment is {p['sunday_additions']}, completing that report week at {p['completed_prior_report_week']}. This is {p['flow_scale_relative_error']:+.1%} relative to the prior illustrative flow scale {p['prior_flow_scale']:.1f}. The following week added {p['current_followup_flow']} reports across all occurrence cohorts.\n"
    counts=""
    sensitivity=""
    for m in METRICS:
        n=latest[m]['increment']
        counts += f"- {m}: illustrative N={n}; missing at Sunday {n*median(m,'unreported_this_week',0):.1f}; incremental late +1…+4 = " + ", ".join(f"{n*median(m,'late_report_fraction',k):.1f}" for k in range(1,5)) + f"; after +4 = {n*median(m,'still_unreported_fraction',4):.1f}.\n"
        sensitivity += f"- {m}: " + "; ".join(f"scale {s}: R0={r[0]:.3f}, R4={r[4]:.3f}" for s,r in audit['sensitivity_remaining'][m].items()) + ".\n"
    validation="; ".join(f"{m}: path mass error {audit[m]['path_errors']['mass_balance']:.2g}, cumulative error {audit[m]['path_errors']['cumulative_balance']:.2g}, largest rounded-median balance discrepancy {audit['median_balance_discrepancy'][m]:.3f}" for m in METRICS)
    text=f"""# DRC occurrence-cohort reporting-delay nowcast, {FORECAST}

This is an elicited population-level delay scenario distribution for events that will eventually be reported as confirmed. It estimates backfill for one occurrence week, excludes never-reported events, and is not a four-week incident-count forecast. The aggregate inputs do not identify event-to-report delays; the intervals are conditional scenario quantiles, not calibrated confidence intervals or an empirically fitted delay posterior.

## Dates and deliverables

The runtime file `run-context.json` specifies forecast date **{FORECAST}** and cutoff **{CUTOFF}**, confirmed by `bundle-metadata.json`. The cohort is **12–18 October 2026**: symptom-onset dates for cases and dates of death for deaths. The current week ends **{WEEK}**. The latest eligible national confirmed value is dated **{ANCHOR}**, with anchors **{ANCHOR_VALUES['cases']:,} cases / {ANCHOR_VALUES['deaths']:,} deaths**; both metrics share that date. Horizon 0 ends 18 October; +1…+4 end **25 October, 1 November, 8 November, 15 November**. There is no anchor-to-Sunday extract gap this run.

CSV: `{csvpath.relative_to(ROOT)}`. Reproducible code: `reasoning/code/2026-10-20_future_underreporting_full.py`. Full-precision quantiles, input hashes, parameter values, arithmetic, sensitivity and validation results: `{auditpath.relative_to(ROOT)}`. Run from the repository root:

```sh
python reasoning/code/2026-10-20_future_underreporting_full.py
```

The standard-library script preserves existing outputs with the next unused common `_vN` suffix. No source data or prior files are modified.

{result_table}
## Sources and eligibility

1. **All current-outbreak case/death count calculations:** `data/processed/DRC_numerical_data_daily.csv`, frozen at issue time. `data/processed/DRC_numerical_data_daily_metadata.json` records provenance, including [INSP report 157, data date 18 October](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/) and the [upstream national series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These URLs are repository provenance, not web-fetched figures. The summary histories date the 18 October report to **19 October**, before cutoff. Metadata `checked_at` remains 17 July and is stale; it does not supersede the frozen bundle's availability or dated provenance.
2. **Latest local context:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, `data/pharma-summaries/pharma_summary.json`. Each has dated histories through **19 October**, newer than the 26/28 September run files. Only separable population-surveillance/access statements enter the reasoning. Spread and pharma review uses recency/provenance metadata; no intervention details or figures supply delay parameters. Entries with unknown publication dates do not supply new evidence. `data/processed/outdated_INSP_reports.csv` is a supersession registry, not a numerical vintage archive.
3. **Prior:** `reasoning/2026-10-13_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-13_full.csv`. The earlier reasoning supplies elicited parameter centers as a weak prior. Earlier code and complete numerical snapshots are not mounted.
4. **Web methods only, accessed 20 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), **30 January 2026**; McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), **6 April 2020**. CDC explains how event/report dates and archived snapshots identify delay patterns. McGough et al. motivate allowing time-varying delay and uncertainty. These support framing only; no numerical delay from another disease is imported and this is not a fitted NobBS model. No current-outbreak web figures or operational biological/clinical methods are used.

## Observed reporting dynamics

{arithmetic}
{daily_text}

All seven current reporting days have both confirmed fields. The latest flow is near the preceding two weekly flows; there is no identified large current backlog release. A large report-date increment alone would not identify late reporting. For comparison, **22 July** added **{value('2026-07-22','cases')-value('2026-07-21','cases')} cases / {value('2026-07-22','deaths')-value('2026-07-21','deaths')} deaths**, representing **{(value('2026-07-22','cases')-value('2026-07-21','cases'))/(value('2026-07-26','cases')-value('2026-07-19','cases')):.1%}/{(value('2026-07-22','deaths')-value('2026-07-21','deaths'))/(value('2026-07-26','deaths')-value('2026-07-19','deaths')):.1%}** of that report week's **{value('2026-07-26','cases')-value('2026-07-19','cases')}/{value('2026-07-26','deaths')-value('2026-07-19','deaths')}** additions. Context entry 17 independently identifies retrospective reconciliation/batch reporting in the week ending 26 July and incomplete latest epidemiological weeks in the 26 July and 2 August WHO reports. Those are dated local histories (`2026-07-26_afro_who_reports.pdf`, `2026-08-02_afro_who_reports.pdf`); original URLs are absent. Only their qualitative findings are used. A historical incompleteness flag is not treated as a flag for October.

Both confirmed fields remain blank on **7–8 October**; the 6→9 October increments **{value('2026-10-09','cases')-value('2026-10-06','cases')}/{value('2026-10-09','deaths')-value('2026-10-06','deaths')}** span three days and average **{(value('2026-10-09','cases')-value('2026-10-06','cases'))/3:.1f}/{(value('2026-10-09','deaths')-value('2026-10-06','deaths'))/3:.1f}** per day. They are not one-day dumps. There are **{audit['negative_confirmed_differences']['cases']}/{audit['negative_confirmed_differences']['deaths']} negative differences** in the available confirmed cumulative series, but one vintage cannot expose historical revisions. The registry lists replacement of the 1 October report without old cohort counts.

The endpoint is entry in the national surveillance series. Its subsequent public-release lag is used to check eligibility, not added a second time to the event-to-report delay. Even with all seven report dates present, the symptom-onset/death cohort remains right truncated. No current occurrence-week incompleteness flag, linked dates, backlog age distribution, or revision triangle is available. Consequently the magnitude of that truncation is not estimable directly from these flows. High-level evidence does not quantify a change in reporting throughput or distinguish faster catch-up from surfacing older backlog; no numerical scale-up adjustment is made.

## Latest qualitative evidence and interpretation

Entry indices are zero-based. Their dated INSP histories refer to the report for the preceding calendar day; the 18 October report was published 19 October, within cutoff.

- **Context 240, Bas-Uele:** explicitly delayed community-death alerts on 4 October; low reporting of such alerts persists on 12 October (published 13 October). Earlier communication and road constraints support prolonged delays. This supports a longer death-attribution component but supplies no measured duration.
- **Context 134, North Kivu:** community alerts reach 57.2% of the expected level on 17 October and 86.5% on 18 October; point-of-entry/control completeness moves from 95.2% to 90.5%. These are separate surveillance denominators, not confirmed-cohort completeness.
- **Context 150/206:** Haut-Uele point-of-entry/control completeness is 80.0% on 18 October, with connectivity affecting one return; Bas-Uele continues to report connectivity/administrative limitations on 17 October. **Context 265:** South Ubangi alert data are absent on 12 and 17 October, although follow-up reporting resumes on 17 October. These show heterogeneous availability rather than a measured national acceleration.
- **Context 338/326:** threats and assaults impede surveillance investigations in Bafwasende on 16 October (published 17 October), while the 14 October Haut-Uele security account is largely stable with localized exceptions (published 15 October). A slow tail remains plausible; its national weight is unknown.
- **NPI 3:** contact follow-up percentages during 12–18 October are 77.6, 81.8, 78.0, 79.2, 79.1, 80.0, 76.9. Reporting coverage varies across provinces. These support continuing surveillance gaps but are not converted to a delay or a probability of eventual confirmation.

This mixed evidence does not identify a direction or magnitude for national delay change. Central assumptions are retained after review; unresolved reporting-speed uncertainty increases. Administrative absence may also reflect never-reporting, but no such component is included here.

**Source disagreements:** the metadata records 11 October confirmed cases as **9,066 in the reference/upstream series versus 9,065 in a parser result**; the reference governs. It also retains reference cumulative cases/deaths **8,376/4,042 on 1 October, 8,603/4,148 on 4 October, 8,665/4,178 on 5 October and 8,728/4,205 on 6 October**, against parser outputs **4/2** on each date. These are extraction conflicts, not observed negative backfill. August conflicts likewise follow the reference's resolved values. No summary or parser total replaces the reference series.

## Model and named judgments

For delay D conditional on eventual reporting, assume survival

`S(d) = (1-w) exp(-d/tau_fast) + w exp(-d/tau_slow)`, d ≥ 0.

The two-exponential family is an elicited shape allowing prompt catch-up and prolonged administrative/access delays. Its tail tends to zero: there is no never-reported mass and no four-week hard cutoff. Cases start at symptom onset; deaths start at death, with no onset-to-death interval. Events are exchangeable within the cohort conditional on the scenario, with no fitted local or weekday effects.

Every numerical judgment appears in `P`, `COMMON`, or `NUMERICS` in the script:

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicitation: catch-up over the next 1–2 weeks; slower retrospective death attribution assumed |
| `slow_center_days` | 35 | 42 | Prior elicitation: long tail consistent with access/reporting constraints, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow component; larger for deaths; unknown national geographic weights |
| `shared_log_sd` | 0.50 | 0.60 | Broad uncertainty without linked dates, greater for death attribution |
| `fast_log_sd` | 0.20 | 0.20 | Residual uncertainty in fast timescale |
| `slow_excess_log_sd` | 0.30 | 0.30 | Residual uncertainty in slow excess over fast timescale |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty in slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unobserved weekly speed drift; variance is judgment, not fitted |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrences within the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without equating report flow with incidence |
| `observation_gap_penalty` | 0 | 0 | Extract gaps are not event reporting delays; none at this endpoint |

Timescales are component **means**, not medians. With six independent standard normals `(zs,zf,zl,zw,zd,zg)`, draw:

```
drift_weeks = (forecast_date - 2026-09-29)/7 = 3
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

Compared with the prior's two weeks of unresolved drift, the drift SD rises from **{0.15*math.sqrt(2):.4f} to {0.15*math.sqrt(3):.4f}**. Combined shared-scale SD rises **{math.sqrt(.5**2+2*.15**2):.4f}→{math.sqrt(.5**2+3*.15**2):.4f} for cases** and **{math.sqrt(.6**2+2*.15**2):.4f}→{math.sqrt(.6**2+3*.15**2):.4f} for deaths**. This is one additional cohort's uncertainty, not a claim that delay speeds actually worsened and not extra independent drift during each future reporting week.

Let age `a` at Sunday end range continuously from 0 to 7 days, with density proportional to `exp(-g*a)`. Define `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Exact integration yields:

```
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
       + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k]   (k=1,...,4)
still_unreported_fraction[k] = R[k]      (k=1,...,4)
```

Thus every path satisfies `R0=sum(late1..4)+R4` and `Rk=R0-sum(late1..k)`. For every path R is non-increasing, so its marginal quantiles are non-increasing too. R4 is very late reporting among eventual reports. No finite-cohort binomial noise is added because cohort sizes are unidentified; uncertainty concerns population proportions. Metrics are simulated independently; no cross-metric joint claim is made.

For each metric, **100,000 paths** use 50,000 independent six-normal draws and their negatives, with seeds **20261020 (cases), 20261021 (deaths)**. Antithetic draws reduce simulation imbalance without changing the scenario marginal. Linear-interpolated empirical quantiles at 5%,10%,…,95% produce the exact requested interval labels. For example lo10 is the 45th percentile, hi10 the 55th, and lo90/hi90 the 5th/95th. Only serialization rounds to three decimals; the audit retains full precision. Quantiles need not add.

Illustrative sensitivity rescales both central delay means by `sensitivity_scale_multipliers` = 0.7, 1.0, 1.3, fixing g=0 and w at its center. These ±30% changes expose dependence on elicitation, are not new probability intervals, and do not affect the CSV:

{sensitivity}
## Comparison with mounted prior

The 13 October issue covered **5–11 October**, anchored at **10 October**. Its +1 horizon ended **18 October**, now present in the reference series.

{comparison}
The prior late +1 marginal medians were **0.332 cases / 0.297 deaths**, with +1 residual medians **0.349/0.475**. The newly available 486/221 reports cannot be assigned to the earlier cohort. No linked dates, archived cohort triangle, or historical numerical snapshot lets us score its late fractions, interval coverage, or occurrence-week backfill. The completed report-week comparison above checks only the prior flow illustration. The old anchor values remain unchanged, and newly present dates are not evidence that prior cumulative values were revised.

Changes this run: dates and anchors advance, the missing final-day extract gap closes, the current report flow supplies the count illustration, and a third week of unresolved speed drift is propagated. Central delay parameters stay unchanged because the newer qualitative evidence does not identify a national speed shift. Result changes are due to uncertainty propagation and simulation, not observed cohort calibration.

## Conditional late counts for scale

For eventual cohort size N, each simulated count is N times its fraction. Actual occurrence-cohort N is unidentified. Under the explicitly named `count_scale_assumption` of approximately stationary occurrence and reporting, use the latest complete report-week flow as an illustrative N: **486 cases / 221 deaths**. This is not a cohort-size estimate; report flow includes older cohorts and is not divided by same-week reporting probability. Changing incidence, weekday effects or backlog clearance can invalidate this scale.

{counts}
These are fixed-N marginal-median products, not forecasts of actual future weekly counts. Median products inherit non-additivity; path-level scaled counts balance exactly.

## Validation and limitations

The code validates 200,000 scenario paths, both identities, bounds, ordered intervals, 18 unique rows, exact header, all dates/horizons, DRC-only scope, and non-increasing remaining fractions at every quantile. It reopens the serialized CSV and repeats the checks. Results: **{validation}**. The prespecified approximate-median balance tolerance is 0.04; full-precision path errors must be below 1e-12. No quantiles are renormalized to force median addition.

Dominant limitations are unobserved occurrence/report pairs and revisions, unknown cohort size and within-week incidence, unidentified national weighting of local access constraints, and the assumed delay family. The broad central 90% intervals describe the named scenarios and do not guarantee empirical coverage. The historical incomplete-week flags and latest administrative gaps justify allowing delay, but do not measure October's missing fraction. Current testing/reporting scale-up and backlog ages cannot be assessed quantitatively from the permitted evidence. Never-reported cases and deaths are excluded throughout.
"""
    mdpath.write_text(text)


if __name__ == "__main__":
    main()
