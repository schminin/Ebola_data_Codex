"""Population reporting-delay scenarios; Python standard library only.

Run from repository root: python reasoning/code/2026-09-29_reporting_delay.py
All outputs are new versioned files. No fitted outbreak-delay likelihood is
claimed: report-date totals do not identify an occurrence/reporting triangle.
"""
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import sys
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
N_SCENARIOS = 100_000
SEED = 20260929
WEEK_DAYS = 7
HORIZONS = 4
# Epistemic scenario priors, not estimates from linked delay observations.
# Routine scale = several-day reporting; tail = persistent access/reconciliation.
# Death parameters represent time FROM death, not time from symptom onset.
PARAMETERS = {
    "cases": dict(routine_mean_days=5.0, slow_mean_days=21.0,
                  slow_weight=0.30, duration_log_sd=0.60,
                  slow_excess_log_sd=0.40),
    "deaths": dict(routine_mean_days=8.0, slow_mean_days=28.0,
                   slow_weight=0.40, duration_log_sd=0.65,
                   slow_excess_log_sd=0.45),
}
# Shared congestion increases both delay lengths and slow-stream weight.
WEIGHT_CONGESTION_LOGIT_LOADING = 0.65
WEIGHT_INDEPENDENT_LOGIT_SD = 0.45
# Event intensity within the week: exp(g * time/7); centered flat because
# report-date decline is not identified as occurrence-date decline.
OCCURRENCE_WEEK_LOG_GROWTH_MEAN = 0.0
OCCURRENCE_WEEK_LOG_GROWTH_SD = 0.35
# No numerical mobility, intervention or backlog-dump multipliers: unidentifiable.
MOBILITY_DELAY_MULTIPLIER = 1.0
INTERVENTION_DELAY_MULTIPLIER = 1.0
BACKLOG_DUMP_DELAY_MULTIPLIER = 1.0
# For contextual counts ONLY: quasi-stationary report throughput as a proxy
# for eventual cohort size, scaling six observed days to seven. Not on-time count.
CONTEXT_SCALE_ASSUMPTION = "latest_report_additions_times_7_over_observed_days"
MEDIAN_IDENTITY_TOLERANCE = 0.04  # Quantiles of sums need not equal sums of quantiles.
QUANTILE_NAMES = ([f"lo{x}" for x in range(90, 0, -10)] + ["median"]
                  + [f"hi{x}" for x in range(10, 100, 10)])
QUANTILE_PROBS = [x / 100 for x in range(5, 100, 5)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country",
          "metric", "quantity", "horizon", "horizon_week_ending"] + QUANTILE_NAMES


def e_integral(x):
    """Integral from 0 to 1 of exp(-x*u), stable near zero."""
    return 1.0 if abs(x) < 1e-12 else -math.expm1(-x) / x


def survival(means, weight, growth):
    """Average survival over occurrence ages A in [0,7].

    A has density proportional to exp(-growth*A/7). Each delay is exponential;
    the mixture is proper and has zero probability of never being reported.
    S_k = E_A[(1-w) exp(-(A+7k)/m_fast) + w exp(-(A+7k)/m_slow)].
    """
    components = [e_integral(WEEK_DAYS / m + growth) / e_integral(growth)
                  for m in means]
    return [sum(w * a * math.exp(-WEEK_DAYS * k / m)
                for w, a, m in zip((1-weight, weight), components, means))
            for k in range(HORIZONS + 1)]


def quantiles(values):
    xs = sorted(values)
    result = []
    for p in QUANTILE_PROBS:
        j = (len(xs)-1)*p
        lo = int(j)
        result.append(xs[lo] + (j-lo)*(xs[min(lo+1,len(xs)-1)]-xs[lo]))
    return result


def latest_value(rows, metric, until):
    col = "national_cumulative_confirmed_" + metric
    eligible = [r for r in rows if r["date"] <= until.isoformat() and r[col]]
    return int(eligible[-1][col])


def main():
    rows = sorted([r for r in csv.DictReader(INPUT.open())
                   if r["nom"] == "DRC" and r["date"] <= FORECAST_DATE.isoformat()],
                  key=lambda r:r["date"])
    anchor = max(date.fromisoformat(r["date"]) for r in rows
                 if any(r["national_cumulative_confirmed_"+m] for m in PARAMETERS))
    week = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday()+1)%7)
    observed_end = min(anchor, week)
    baseline = week-timedelta(days=7)
    observed_days = (observed_end-baseline).days
    anchors = {m:latest_value(rows,m,anchor) for m in PARAMETERS}
    increments = {m:latest_value(rows,m,observed_end)-latest_value(rows,m,baseline)
                  for m in PARAMETERS}
    scales = {m:v*WEEK_DAYS/observed_days for m,v in increments.items()}
    out_dir = ROOT / "forecasts/future_underreporting"
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = ""
    v = 1
    while any(p.exists() for p in [
        out_dir / f"{FORECAST_DATE}_full{suffix}.csv",
        ROOT / f"reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md",
        ROOT / f"reasoning/{FORECAST_DATE}_reporting-delay-audit{suffix}.json"]):
        v += 1
        suffix = f"_v{v}"
    destination = out_dir / f"{FORECAST_DATE}_full{suffix}.csv"
    rng = random.Random(SEED)
    output = []
    audit = dict(forecast_date=str(FORECAST_DATE),issue_time=ISSUE_TIME,
                 current_week_ending=str(week),anchor_date=str(anchor),anchors=anchors,
                 input_sha256=hashlib.sha256(INPUT.read_bytes()).hexdigest(),
                 python=sys.version,scenario_count=N_SCENARIOS,seed=SEED,
                 parameters=PARAMETERS,shared_parameters=dict(
                     weight_congestion_logit_loading=WEIGHT_CONGESTION_LOGIT_LOADING,
                     weight_independent_logit_sd=WEIGHT_INDEPENDENT_LOGIT_SD,
                     occurrence_week_log_growth_mean=OCCURRENCE_WEEK_LOG_GROWTH_MEAN,
                     occurrence_week_log_growth_sd=OCCURRENCE_WEEK_LOG_GROWTH_SD,
                     mobility_delay_multiplier=MOBILITY_DELAY_MULTIPLIER,
                     intervention_delay_multiplier=INTERVENTION_DELAY_MULTIPLIER,
                     backlog_dump_delay_multiplier=BACKLOG_DUMP_DELAY_MULTIPLIER),
                 observed_days=observed_days,report_date_increments=increments,
                 contextual_eventual_cohort_scale=scales,
                 context_scale_assumption=CONTEXT_SCALE_ASSUMPTION,metrics={})
    for metric,p in PARAMETERS.items():
        series = {("unreported_this_week",0):[]}
        series.update({(q,k):[] for k in range(1,5) for q in
                       ("late_report_fraction","still_unreported_fraction")})
        max_path_error = 0.0
        for _ in range(N_SCENARIOS):
            z,zt,zw,zg = [rng.gauss(0,1) for _ in range(4)]
            congestion = math.exp(p["duration_log_sd"]*z)
            fast = p["routine_mean_days"]*congestion
            slow = fast+(p["slow_mean_days"]-p["routine_mean_days"])*congestion*math.exp(p["slow_excess_log_sd"]*zt)
            logit = math.log(p["slow_weight"]/(1-p["slow_weight"]))
            weight = 1/(1+math.exp(-(logit+WEIGHT_CONGESTION_LOGIT_LOADING*z+WEIGHT_INDEPENDENT_LOGIT_SD*zw)))
            growth = OCCURRENCE_WEEK_LOG_GROWTH_MEAN+OCCURRENCE_WEEK_LOG_GROWTH_SD*zg
            s = survival((fast,slow),weight,growth)
            late = [s[k-1]-s[k] for k in range(1,5)]
            assert all(0 <= x <= 1 for x in s+late)
            assert all(s[k]<=s[k-1] for k in range(1,5))
            err = max([abs(s[0]-sum(late)-s[4])] +
                      [abs(s[k]-(s[0]-sum(late[:k]))) for k in range(1,5)])
            max_path_error = max(max_path_error,err)
            assert err < 1e-12
            series[("unreported_this_week",0)].append(s[0])
            for k in range(1,5):
                series[("late_report_fraction",k)].append(late[k-1])
                series[("still_unreported_fraction",k)].append(s[k])
        qs = {key:quantiles(vals) for key,vals in series.items()}
        for key,vals in qs.items():
            q,k=key
            assert vals == sorted(vals)
            if q == "still_unreported_fraction":
                previous = qs[("unreported_this_week",0)] if k == 1 else qs[(q,k-1)]
                assert all(a<=b for a,b in zip(vals,previous))
            output.append(dict(zip(HEADER,
                [str(FORECAST_DATE),str(anchor),str(week),"DRC",metric,q,
                 "0" if k==0 else f"+{k}",str(week+timedelta(days=7*k))]
                +[f"{x:.3f}" for x in vals])))
        med = {key:vals[9] for key,vals in qs.items()}
        median_errors = {k:med[("unreported_this_week",0)]
                            -sum(med[("late_report_fraction",j)] for j in range(1,k+1))
                            -med[("still_unreported_fraction",k)] for k in range(1,5)}
        assert max(abs(x) for x in median_errors.values()) < MEDIAN_IDENTITY_TOLERANCE
        central = survival((p["routine_mean_days"],p["slow_mean_days"]),p["slow_weight"],0)
        sensitivity = {}
        for label,mult in [("faster_half",0.5),("base",1.0),("slower_double",2.0)]:
            ss = survival((p["routine_mean_days"]*mult,p["slow_mean_days"]*mult),p["slow_weight"],0)
            sensitivity[label] = dict(unreported=ss[0],after_four_weeks=ss[4])
        catchup = [(u-s)/u for u,s in zip(series[("unreported_this_week",0)],series[("still_unreported_fraction",2)])]
        audit["metrics"][metric]=dict(
            quantiles={f"{q}/{k}":dict(zip(QUANTILE_NAMES,vals)) for (q,k),vals in qs.items()},
            central_parameter_survival=central,median_identity_errors=median_errors,
            max_scenario_identity_error=max_path_error,
            share_initially_missing_arriving_by_week_two=dict(zip(QUANTILE_NAMES,quantiles(catchup))),
            context_counts_from_marginal_medians={f"{q}/{k}":val*scales[metric] for (q,k),val in med.items()},
            duration_scale_sensitivity=sensitivity)
    # Validate the serialized deliverable, including exact schema and all dates.
    assert len(output)==18 and len({(r['metric'],r['quantity'],r['horizon']) for r in output})==18
    with destination.open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=HEADER);writer.writeheader();writer.writerows(output)
    with destination.open() as f:
        reader=csv.DictReader(f);assert reader.fieldnames==HEADER;written=list(reader)
    for row in written:
        vals=[float(row[c]) for c in QUANTILE_NAMES]
        assert all(0<=v<=1 for v in vals) and vals==sorted(vals)
        assert row['country']=='DRC'
        assert date.fromisoformat(row['horizon_week_ending']) == week+timedelta(days=7*int(row['horizon']))
    for metric in PARAMETERS:
        rmap={(r['quantity'],int(r['horizon'])):r for r in written if r['metric']==metric}
        prior=rmap[('unreported_this_week',0)]
        for k in range(1,5):
            cur=rmap[('still_unreported_fraction',k)]
            assert all(float(cur[q])<=float(prior[q]) for q in QUANTILE_NAMES)
            prior=cur
    audit['validation']='PASS: 18 rows; exact schema; bounds; quantile and horizon ordering; all 200,000 scenario identities; median errors below documented tolerance'
    audit['csv_path']=str(destination.relative_to(ROOT))
    audit['csv_sha256']=hashlib.sha256(destination.read_bytes()).hexdigest()
    audit_path=ROOT/f"reasoning/{FORECAST_DATE}_reporting-delay-audit{suffix}.json"
    audit_path.write_text(json.dumps(audit,indent=2)+"\n")
    print(json.dumps({'csv':str(destination),'audit':str(audit_path),'validation':audit['validation'],
                      'headline':{m:audit['metrics'][m]['quantiles']['unreported_this_week/0'] for m in PARAMETERS}},indent=2))


if __name__ == '__main__':
    main()
