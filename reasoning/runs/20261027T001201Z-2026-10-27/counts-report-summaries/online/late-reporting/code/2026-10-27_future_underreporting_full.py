"""Population reporting-delay scenarios; standard-library Python, run from repo root.

All counts come from the frozen reference CSV. No biological/clinical operations.
Every elicited numerical assumption is declared in PARAMETERS or ASSUMPTIONS.
Outputs use the next common free suffix, preserving earlier runs.
"""
import csv
import hashlib
import json
import math
import platform
import random
from datetime import date, datetime, timedelta
from pathlib import Path


PARAMETERS = {
    "cases": {
        "fast_center_days": 7.0,
        "slow_center_days": 35.0,
        "slow_weight_center": 0.20,
        "shared_log_sd": 0.50,
        "seed": 20261027,
    },
    "deaths": {
        "fast_center_days": 10.0,
        "slow_center_days": 42.0,
        "slow_weight_center": 0.25,
        "shared_log_sd": 0.60,
        "seed": 20261028,
    },
}
ASSUMPTIONS = {
    "delay_family": "two_exponential_survival_conditional_on_eventual_reporting",
    "fast_log_sd": 0.20,
    "slow_excess_log_sd": 0.30,
    "weight_logit_sd": 0.75,
    "weekly_drift_log_sd": 0.15,
    "drift_reference_date": "2026-09-29",
    "occurrence_growth_mean_per_day": 0.0,
    "occurrence_growth_sd_per_day": 0.04,
    "observation_gap_delay_penalty_days": 0.0,
    "within_week_age_density": "continuous_exp_minus_growth_times_age_on_0_to_7",
    "finite_cohort_noise": False,
    "cross_metric_dependence": "independent_scenarios_no_joint_claim",
    "count_scale_assumption": "stationary_occurrence_and_reporting_six_day_flow_times_7_over_6",
    "sensitivity_scale_multipliers": [0.7, 1.0, 1.3],
}
NUMERICS = {
    "paths_per_metric": 100000,
    "antithetic": True,
    "quantile_method": "linear_interpolation_at_p_times_n_minus_1",
    "fraction_digits": 3,
    "path_tolerance": 1e-12,
    "approximate_median_tolerance": 0.04,
}
QUANTILES = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + QUANTILES
PROBS = [i / 20 for i in range(1, 20)]
ROOT = Path(__file__).resolve().parents[2]
SCRIPT = str(Path(__file__).resolve().relative_to(ROOT))
SERIES = "data/processed/DRC_numerical_data_daily.csv"
PRIOR_MD = "reasoning/2026-10-20_future-underreporting-full.md"
PRIOR_CSV = "prior_forecasts/future_underreporting/2026-10-20_full.csv"


def read_csv(path):
    with (ROOT / path).open(newline="") as f:
        return list(csv.DictReader(f))


def integral(x):
    return 7.0 if abs(x) < 1e-12 else -math.expm1(-7.0 * x) / x


def remaining(fast, slow, weight, growth):
    denominator = integral(growth)
    f = (1.0 - weight) * integral(growth + 1.0 / fast) / denominator
    s = weight * integral(growth + 1.0 / slow) / denominator
    return [f * math.exp(-7.0 * k / fast) + s * math.exp(-7.0 * k / slow) for k in range(5)]


def quantiles(values):
    values = sorted(values)
    result = {}
    for label, p in zip(QUANTILES, PROBS):
        position = p * (len(values) - 1)
        lo = int(position)
        fraction = position - lo
        result[label] = values[lo] * (1.0 - fraction) + values[min(lo + 1, len(values) - 1)] * fraction
    return result


def simulate(metric, drift_weeks):
    p = PARAMETERS[metric]
    rng = random.Random(p["seed"])
    bins = {"unreported_this_week:0": []}
    bins.update({f"{q}:{k}": [] for q in ["late_report_fraction", "still_unreported_fraction"] for k in range(1, 5)})
    mass_error = cumulative_error = 0.0
    for _ in range(NUMERICS["paths_per_metric"] // 2):
        draws = [rng.gauss(0.0, 1.0) for _ in range(6)]
        for sign in [1.0, -1.0]:
            zs, zf, zl, zw, zd, zg = [sign * z for z in draws]
            scale = p["shared_log_sd"] * zs + ASSUMPTIONS["weekly_drift_log_sd"] * math.sqrt(drift_weeks) * zd
            fast = p["fast_center_days"] * math.exp(scale + ASSUMPTIONS["fast_log_sd"] * zf)
            slow = fast + (p["slow_center_days"] - p["fast_center_days"]) * math.exp(scale + ASSUMPTIONS["slow_excess_log_sd"] * zl)
            logit = math.log(p["slow_weight_center"] / (1.0 - p["slow_weight_center"])) + ASSUMPTIONS["weight_logit_sd"] * zw
            weight = 1.0 / (1.0 + math.exp(-logit))
            growth = ASSUMPTIONS["occurrence_growth_mean_per_day"] + ASSUMPTIONS["occurrence_growth_sd_per_day"] * zg
            r = remaining(fast, slow, weight, growth)
            late = [r[k - 1] - r[k] for k in range(1, 5)]
            assert all(0.0 <= x <= 1.0 for x in r + late)
            assert all(r[k] <= r[k - 1] for k in range(1, 5))
            mass_error = max(mass_error, abs(r[0] - sum(late) - r[4]))
            for k in range(1, 5):
                cumulative_error = max(cumulative_error, abs(r[k] - (r[0] - sum(late[:k]))))
                bins[f"late_report_fraction:{k}"].append(late[k - 1])
                bins[f"still_unreported_fraction:{k}"].append(r[k])
            bins["unreported_this_week:0"].append(r[0])
    assert max(mass_error, cumulative_error) < NUMERICS["path_tolerance"]
    q = {key: quantiles(values) for key, values in bins.items()}
    sensitivity = []
    for multiplier in ASSUMPTIONS["sensitivity_scale_multipliers"]:
        r = remaining(p["fast_center_days"] * multiplier, p["slow_center_days"] * multiplier, p["slow_weight_center"], 0.0)
        sensitivity.append({"scale": multiplier, "unreported_this_week": r[0], "still_unreported_plus4": r[4]})
    return {"quantiles": q, "path_mass_error": mass_error, "path_cumulative_error": cumulative_error, "sensitivity": sensitivity}


def validate(rows, forecast_date, anchor_date, week):
    assert len(rows) == 18
    assert len({(r["metric"], r["quantity"], r["horizon"]) for r in rows}) == 18
    discrepancies = {}
    for row in rows:
        assert list(row) == HEADER
        assert row["country"] == "DRC" and row["metric"] in PARAMETERS
        assert row["forecast_date"] == forecast_date.isoformat()
        assert row["anchor_date"] == anchor_date.isoformat()
        assert row["current_week_ending"] == week.isoformat()
        k = int(row["horizon"])
        assert row["horizon"] == ("0" if k == 0 else f"+{k}")
        assert row["horizon_week_ending"] == (week + timedelta(days=7 * k)).isoformat()
        assert (row["quantity"] == "unreported_this_week" and k == 0) or (row["quantity"] in ["late_report_fraction", "still_unreported_fraction"] and 1 <= k <= 4)
        values = [float(row[label]) for label in QUANTILES]
        assert all(0.0 <= v <= 1.0 for v in values) and values == sorted(values)
    for metric in PARAMETERS:
        selected = {(r["quantity"], int(r["horizon"])): r for r in rows if r["metric"] == metric}
        for label in QUANTILES:
            residuals = [float(selected["unreported_this_week", 0][label])] + [float(selected["still_unreported_fraction", k][label]) for k in range(1, 5)]
            assert residuals == sorted(residuals, reverse=True)
        u = float(selected["unreported_this_week", 0]["median"])
        errors = [abs(u - sum(float(selected["late_report_fraction", j]["median"]) for j in range(1, k + 1)) - float(selected["still_unreported_fraction", k]["median"])) for k in range(1, 5)]
        discrepancies[metric] = max(errors)
        assert max(errors) <= NUMERICS["approximate_median_tolerance"]
    return discrepancies


def main():
    runtime = json.loads((ROOT / "run-context.json").read_text())
    bundle = json.loads((ROOT / "bundle-metadata.json").read_text())
    forecast_date = date.fromisoformat(runtime["forecast_date"])
    cutoff = datetime.fromisoformat(runtime["issue_time_utc"].replace("Z", "+00:00"))
    assert forecast_date.isoformat() == "2026-10-27"
    assert runtime["issue_time_utc"] == "2026-10-27T00:39:54Z" == bundle["available_at"]
    columns = {m: f"national_cumulative_confirmed_{m}" for m in PARAMETERS}
    series = [r for r in read_csv(SERIES) if r["nom"] == "DRC" and date.fromisoformat(r["date"]) <= cutoff.date()]
    by_date = {r["date"]: r for r in series}
    anchor_date = max(date.fromisoformat(r["date"]) for r in series if any(r[c] for c in columns.values()))
    anchors = {}
    for metric, column in columns.items():
        row = max((r for r in series if r[column] and date.fromisoformat(r["date"]) <= anchor_date), key=lambda r: r["date"])
        anchors[metric] = {"value": int(row[column]), "date": row["date"]}
    week = forecast_date - timedelta(days=(forecast_date.weekday() + 1) % 7)
    drift_weeks = (forecast_date - date.fromisoformat(ASSUMPTIONS["drift_reference_date"])).days / 7.0
    assert week.weekday() == 6 and drift_weeks >= 0

    n = 1
    while True:
        suffix = "" if n == 1 else f"_v{n}"
        paths = {
            "csv": f"forecasts/future_underreporting/{forecast_date}_full{suffix}.csv",
            "reasoning": f"reasoning/{forecast_date}_future-underreporting-full{suffix}.md",
            "audit": f"reasoning/code/{forecast_date}_future_underreporting_audit{suffix}.json",
        }
        if not any((ROOT / p).exists() for p in paths.values()):
            break
        n += 1

    def count(day, metric):
        return int(by_date[str(day)][columns[metric]])

    def increment(a, b, metric):
        return count(b, metric) - count(a, metric)

    windows = [("2026-09-13", "2026-09-20"), ("2026-09-20", "2026-09-27"), ("2026-09-27", "2026-10-04"), ("2026-10-04", "2026-10-11"), ("2026-10-11", "2026-10-18"), ("2026-10-18", str(anchor_date))]
    flows = [{"start_exclusive": a, "end_inclusive": b, **{m: increment(a, b, m) for m in PARAMETERS}} for a, b in windows]
    prior = read_csv(PRIOR_CSV)
    result = {}
    all_rows = []
    observed_days = (anchor_date - (week - timedelta(days=7))).days
    for metric in PARAMETERS:
        result[metric] = simulate(metric, drift_weeks)
        observed_flow = flows[-1][metric]
        daily = [increment(anchor_date - timedelta(days=k + 1), anchor_date - timedelta(days=k), metric) for k in reversed(range(observed_days))]
        previous_six = increment("2026-10-11", "2026-10-17", metric)
        p0 = next(r for r in prior if r["metric"] == metric and r["quantity"] == "unreported_this_week")
        p1 = next(r for r in prior if r["metric"] == metric and r["quantity"] == "late_report_fraction" and r["horizon"] == "+1")
        ps = next(r for r in prior if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == "+1")
        illustrative_n = observed_flow * 7.0 / observed_days
        result[metric].update({
            "daily_additions": daily,
            "largest_daily_share_observed_flow": max(daily) / observed_flow,
            "previous_same_six_days": previous_six,
            "same_days_relative_change": observed_flow / previous_six - 1.0,
            "july22_increment": increment("2026-07-21", "2026-07-22", metric),
            "july19_to26_increment": increment("2026-07-19", "2026-07-26", metric),
            "negative_cumulative_differences": sum(int(b[columns[metric]]) < int(a[columns[metric]]) for a, b in zip([r for r in series if r[columns[metric]]], [r for r in series if r[columns[metric]]][1:])),
            "illustrative_eventual_cohort_size": illustrative_n,
            "conditional_count_medians": {key: illustrative_n * q["median"] for key, q in result[metric]["quantiles"].items()},
            "prior": {"unreported_median": float(p0["median"]), "lo90": float(p0["lo90"]), "hi90": float(p0["hi90"]), "late_plus1": float(p1["median"]), "still_plus1": float(ps["median"]), "cohort_ending": p0["current_week_ending"], "plus1_ending": p1["horizon_week_ending"]},
        })
        for key, qs in result[metric]["quantiles"].items():
            quantity, kh = key.split(":")
            k = int(kh)
            row = dict(zip(HEADER[:8], [str(forecast_date), str(anchor_date), str(week), "DRC", metric, quantity, "0" if k == 0 else f"+{k}", str(week + timedelta(days=7 * k))]))
            row.update(qs)
            all_rows.append(row)
    full_precision_checks = validate(all_rows, forecast_date, anchor_date, week)
    for path in paths.values():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    with (ROOT / paths["csv"]).open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        for row in all_rows:
            writer.writerow({k: f"{v:.3f}" if k in QUANTILES else v for k, v in row.items()})
    serialized = read_csv(paths["csv"])
    rounded_checks = validate(serialized, forecast_date, anchor_date, week)
    inputs = ["run-context.json", "bundle-metadata.json", SERIES, "data/processed/DRC_numerical_data_daily_metadata.json", "data/processed/outdated_INSP_reports.csv", PRIOR_MD, PRIOR_CSV]
    inputs += [f"data/{d}-summaries/{d}_summary.json" for d in ["context", "spread", "npi", "pharma"]]
    source_hashes = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs}
    audit = {
        "runtime": runtime, "script": SCRIPT, "python_version": platform.python_version(),
        "input_sha256": source_hashes, "parameters": PARAMETERS, "assumptions": ASSUMPTIONS,
        "numerics": NUMERICS, "anchor_date": str(anchor_date), "anchors": anchors,
        "current_week_ending": str(week), "observed_days_this_week": observed_days,
        "anchor_gap_days": (week - anchor_date).days, "drift_weeks": drift_weeks,
        "report_flows": flows, "metrics": result, "outputs": paths,
        "validation": {"passed": True, "rows": len(serialized), "full_precision_median_max_errors": full_precision_checks, "rounded_median_max_errors": rounded_checks},
    }
    with (ROOT / paths["audit"]).open("x") as f:
        json.dump(audit, f, indent=2)
        f.write("\n")
    report = make_report(audit, count, increment)
    with (ROOT / paths["reasoning"]).open("x") as f:
        f.write(report)
    print(json.dumps({"outputs": paths, "validation": audit["validation"], "headlines": {m: result[m]["quantiles"]["unreported_this_week:0"] for m in PARAMETERS}}, indent=2))


def make_report(a, count, increment):
    r = a["metrics"]
    p = a["outputs"]
    week = date.fromisoformat(a["current_week_ending"])
    def qs(m, quantity, k, label="median"):
        return r[m]["quantiles"][f"{quantity}:{k}"][label]
    headline_rows = []
    flow_rows = []
    evidence = []
    prior_rows = []
    count_rows = []
    sensitivity_rows = []
    check_rows = []
    for m in PARAMETERS:
        headline_rows.append(f"| {m} | {qs(m, 'unreported_this_week', 0):.3f} ({qs(m, 'unreported_this_week', 0, 'lo90'):.3f}–{qs(m, 'unreported_this_week', 0, 'hi90'):.3f}) | " + " / ".join(f"{qs(m, 'late_report_fraction', k):.3f}" for k in range(1, 5)) + " | " + " / ".join(f"{qs(m, 'still_unreported_fraction', k):.3f}" for k in range(1, 5)) + " |")
        evidence.append(f"- **{m}:** 19–24 October daily additions are {r[m]['daily_additions']}; the maximum is {max(r[m]['daily_additions'])}/{a['report_flows'][-1][m]} = {r[m]['largest_daily_share_observed_flow']:.1%} of the six-day flow. The previous Monday–Saturday flow was {r[m]['previous_same_six_days']}; the matched-day change is {r[m]['same_days_relative_change']:+.1%}. The historical 22 July addition was {r[m]['july22_increment']}, or {r[m]['july22_increment']/r[m]['july19_to26_increment']:.1%} of the 19→26 July flow of {r[m]['july19_to26_increment']}.")
        old = r[m]["prior"]
        prior_rows.append(f"- **{m}:** prior missing fraction {old['unreported_median']:.3f} (90% {old['lo90']:.3f}–{old['hi90']:.3f}), late +1 {old['late_plus1']:.3f}, still missing +1 {old['still_plus1']:.3f}. The prior 18 October anchor remains {count('2026-10-18', m):,}; newly visible 19–24 October reports total {a['report_flows'][-1][m]}, across all occurrence cohorts. The prior illustration used the complete previous report-week flow, {a['report_flows'][-2][m]}; the present six-day flow scaled to seven days is {r[m]['illustrative_eventual_cohort_size']:.1f} ({r[m]['illustrative_eventual_cohort_size']/a['report_flows'][-2][m]-1:+.1%}). This is only a flow-scale comparison.")
        c = r[m]["conditional_count_medians"]
        count_rows.append(f"| {m} | {r[m]['illustrative_eventual_cohort_size']:.1f} | {c['unreported_this_week:0']:.1f} | " + " / ".join(f"{c[f'late_report_fraction:{k}']:.1f}" for k in range(1, 5)) + f" | {c['still_unreported_fraction:4']:.1f} |")
        for s in r[m]["sensitivity"]:
            sensitivity_rows.append(f"| {m} | {s['scale']:.1f} | {s['unreported_this_week']:.3f} | {s['still_unreported_plus4']:.3f} |")
        check_rows.append(f"- {m}: maximum path mass error {r[m]['path_mass_error']:.2g}; maximum path residual identity error {r[m]['path_cumulative_error']:.2g}; largest rounded-median balance discrepancy {a['validation']['rounded_median_max_errors'][m]:.3f}.")
    for f in a["report_flows"]:
        start, end = f["start_exclusive"], f["end_inclusive"]
        flow_rows.append(f"| {start} → {end} | {count(end, 'cases'):,} − {count(start, 'cases'):,} = {f['cases']} | {count(end, 'deaths'):,} − {count(start, 'deaths'):,} = {f['deaths']} |")
    return f"""# DRC reporting-delay / backfill nowcast — 2026-10-27

The estimated fraction missing at the end of the occurrence week is shown below. The denominator is only events that will eventually be reported as confirmed. These are elicited population-level delay scenarios: aggregate report-date counts do not identify an occurrence-cohort delay distribution. Intervals are central scenario intervals, not calibrated confidence intervals or a fitted posterior. Never-reported events are excluded.

| Metric | Unreported at Sunday, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
{chr(10).join(headline_rows)}

## Dates, eligibility and reproducibility

`run-context.json` and `bundle-metadata.json` establish forecast date **2026-10-27** and shared cutoff **2026-10-27T00:39:54Z**. The cohort is **19–25 October 2026**, indexed by symptom onset for cases and date of death for deaths. Current week ending: **2026-10-25**. Anchor date: **2026-10-24**, with **{a['anchors']['cases']['value']:,} confirmed cases / {a['anchors']['deaths']['value']:,} confirmed deaths**, both dated 24 October. Horizon 0 ends 25 October; +1…+4 end **1, 8, 15 and 22 November 2026**. `horizon_week_ending` is also the requested horizon date.

The series has six report days for this occurrence week. The missing Sunday extract is not a known zero, an observed onset/death-cohort deficit, or an extra day automatically added to the delay distribution. This estimate still targets Sunday-end reporting in the national surveillance series, allowing Sunday to have occurred despite its absence from the extract. Publication lag after a surveillance report date is used to assess source eligibility and is not counted twice as an event-report delay.

- CSV: `{p['csv']}`.
- Reproducibility code: `{SCRIPT}`; run `python {SCRIPT}` from `/work` (standard-library Python {a['python_version']}).
- Audit: `{p['audit']}` contains all full-precision quantiles, parameters, input hashes, count arithmetic, prior comparison, sensitivity results, and validation errors.
- The script generates all three outputs, preserving any existing run using the next common free `_vN` suffix. No forecast fractions are hardcoded.

## Sources reviewed and cutoff discipline

1. **All current-outbreak case/death figures and arithmetic:** `{SERIES}`. Provenance is `data/processed/DRC_numerical_data_daily_metadata.json`, including [INSP report 163, data dated 24 October 2026](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/) and the [upstream national case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These URLs are local provenance, not web-fetched current figures. The newest report's local history gives publication **25 October** and screening **26 October**, both before cutoff. The metadata top-level `checked_at` is stale (17 July); the frozen runtime and dated histories govern eligibility. Upstream cached provenance ends 21 October; local INSP fallback entries supply 22–24 October in the authoritative combined CSV.
2. **Newest qualitative summaries:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, `data/pharma-summaries/pharma_summary.json`. All have dated histories through **25 October**, newer than the September 26/28 run summaries. Directory listings and report-history metadata were checked in all four. Only separable surveillance, geographic and access statements were considered; pharma review was restricted to dates/provenance, with no intervention detail used. Unknown publication dates did not supply new evidence. Entry indices below are zero-based. `data/processed/outdated_INSP_reports.csv` lists superseded reports but provides no prior cohort-count snapshots.
3. **Mounted prior:** `{PRIOR_MD}` and `{PRIOR_CSV}`, issued **20 October** for the occurrence week ending **18 October**. Its explicit delay assumptions are a weak prior, reviewed against this week's new evidence. Prior code and a full earlier numerical vintage are not mounted.
4. **Web methods, accessed 27 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **30 January 2026**, explains use of event/report dates and archived snapshots to estimate delays. McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **6 April 2020**, supports allowing time-varying reporting and uncertainty. These motivate the framing only; no numerical delay estimates are transferred from other diseases, and the present scenario model is not fitted NobBS. No web current-outbreak figures enter the analysis.

## Reporting dynamics and right truncation

| Report-date window, start exclusive | Cases | Deaths |
|---|---:|---:|
{chr(10).join(flow_rows)}

The final window is six days, not a complete reporting week. These differences are report flows across all occurrence cohorts, not occurrence incidence.

{chr(10).join(evidence)}

There is no isolated large new spike comparable with July's visible reporting concentration. Higher death flow could be genuine deaths, retrospective attribution, changing completeness, or a mixture; it does not identify a backlog release. Context entry 17 independently describes retrospective reconciliation/batch reporting in the week ending 26 July and incomplete latest epidemic curves in July/August. Its WHO source history includes `2026-07-26_afro_who_reports.pdf`; the source URL is absent. Those historical flags support a slow component but cannot quantify October truncation. We use the reference CSV for all national flow magnitudes, and do not equate one day's large increment with a measured late fraction.

The 7–8 October confirmed fields are still blank. The 6→9 October increments are **{increment('2026-10-06', '2026-10-09', 'cases')}/{increment('2026-10-06', '2026-10-09', 'deaths')} cases/deaths over three days**, averaging **{increment('2026-10-06', '2026-10-09', 'cases')/3:.1f}/{increment('2026-10-06', '2026-10-09', 'deaths')/3:.1f} per day**, not single-day dumps. There are **{r['cases']['negative_cumulative_differences']}/{r['deaths']['negative_cumulative_differences']} negative cumulative differences** in cases/deaths. One numerical vintage cannot expose revisions to earlier occurrence weeks.

**Not identifiable from permitted evidence:** the magnitude of this cohort's right truncation, an October occurrence-week incompleteness flag, an onset-versus-report or death-versus-report gap distribution, ages of the backlog, actual cohort denominators, and a numerical reporting-speed effect of scale-up. Increased reporting capacity could both shorten delay and expose older backlog; the available safe evidence cannot distinguish these effects. No numerical scale-up correction is applied.

## Latest safe qualitative findings

- **Context 18 and NPI 3:** follow-up on 22 October was 89.1%; the surveillance section gives 88.4% on 23 October and 87.1% on 24 October. This is improved relative to 76.9% on 18 October, but coverage and reporting provinces vary. Context 17 records 88.1% in the 23 October key messages versus 88.4% in the surveillance section. These are contact-follow-up denominators, not probabilities that an eventual confirmed case is already reported.
- **Context 150, Haut-Uele:** 20 October point-of-control completeness was 70.0% amid connectivity failures; two of ten returns were absent on 21 October. **Context 156 and 190:** Tshopo and Bas-Uele alert data were unavailable on 24 October. **Context 373:** North Ubangi alerts were unavailable on 21 October but appeared again on 24 October. These suggest uneven reporting availability rather than a measured national delay shift.
- **Context 19:** overall point-of-entry/control completeness reached 94% on 24 October, while South Kivu was 56% and Bas-Uele 85%. **Context 252:** Ituri community-engagement reporting completeness fell to 35.7% on 24 October. These distinct reporting systems cannot be substituted for confirmed-event completeness.
- **Context 240, Bas-Uele:** delayed community-death alerts were explicitly identified on 4 October (published 5 October); prior communication and road constraints support a possible prolonged attribution tail. This is older supporting evidence, not a newly measured delay.
- **Context 338/391:** the 22 October report (published 23 October) describes threats and violence affecting response work in Bafwasende and at PK15. This supports continuing access uncertainty; it gives no national delay weights. Spread metadata and separable geographic statements indicate continuing geographically dispersed surveillance, but supply no timing distribution.

Improved follow-up and persistent administrative/access gaps pull in different directions. They do not justify a numerical change in the national delay center. Death attribution retains a slower, more uncertain component; its duration and national weight remain judgments, not observations. Potential never-reporting implied by access gaps is outside the denominator and is not included.

**Reference-series disagreements:** the numerical metadata retains 9,066 confirmed cases on 11 October versus a parser's 9,065. For 1, 4, 5 and 6 October it retains cases/deaths 8,376/4,042; 8,603/4,148; 8,665/4,178; and 8,728/4,205 against parser outputs 4/2. On 8 August the reference uses 4,294/1,960 rather than upstream 4,209/1,916; on 25 August it uses 2,744 deaths rather than upstream 2,755. These resolved extraction disagreements are not observed negative cohort backfill. The reference CSV governs throughout; no summary replaces its national totals.

## Model, calculation and named judgments

Conditional on eventual confirmed reporting, the event-to-report delay D has survival

`S(d) = (1-w) exp(-d/tau_fast) + w exp(-d/tau_slow)`, for `d >= 0`.

The two components allow early catch-up and a prolonged reporting tail. Both component means are finite and S tends to zero: the +4 residual eventually reports. The death clock begins at death; no onset-to-death interval is added. Within each scenario the delay parameters apply to the occurrence cohort over its follow-up, with no assumed future intervention or weekly operational schedule.

The following values are explicitly named in `PARAMETERS` and `ASSUMPTIONS` in the code:

| Named parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Retain prior elicited component mean: main catch-up over 1–2 weeks, slower retrospective death attribution |
| `slow_center_days` | 35 | 42 | Retain prior prolonged tail consistent with access gaps and historical reconciliation; not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority delayed component; larger for deaths, unknown geographic composition |
| `shared_log_sd` | 0.50 | 0.60 | Broad reporting-speed uncertainty, larger for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual uncertainty in fast component |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in slow-minus-fast mean |
| `weight_logit_sd` | 0.75 | 0.75 | Wide uncertainty in slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unobserved national delay drift since `drift_reference_date` 29 September |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrence within the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without interpreting report flow as occurrence incidence |
| `observation_gap_delay_penalty_days` | 0 | 0 | Missing extract day is not a measured delay; broad existing scenarios cover reporting uncertainty |

The drift reference date continues the prior's uncertainty convention, not an empirically validated baseline. `drift_weeks = (forecast_date - 2026-09-29)/7 = {a['drift_weeks']:g}`. With independent standard normal draws `zs,zf,zl,zw,zd,zg`:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

Four weeks of unresolved drift give drift SD 0.3000, versus 0.2598 for last week's three. Combined shared-scale SD becomes 0.5831 for cases and 0.6708 for deaths (previously 0.5635/0.6538). This modest widening represents uncertainty about current speed, not evidence of slower reporting, and is not added afresh to each future horizon. Component centers are means of the conditional exponentials, not delay medians.

Let event age `a` at Sunday end lie continuously in `[0,7]`, with density proportional to `exp(-g*a)`. This models time of occurrence within the week. Define `I(x) = (1-exp(-7*x))/x`, with `I(0)=7`. Integrating over event ages gives:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k]          for k=1,...,4
still_unreported_fraction[k] = R[k]            for k=1,...,4
```

Thus `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])` on every path. No mass is assigned to never-reporting. Because every path's R decreases with k, every marginal quantile of R also decreases with k and is bounded by the corresponding R[0] quantile. Marginal quantiles of the incremental late fractions need not be additive or decrease.

Each metric uses **100,000 paths**, from 50,000 independent six-normal draws and their negatives; seeds are **20261027** for cases and **20261028** for deaths. Metrics are simulated independently. Linear-interpolated quantiles at `p*(n-1)` for p=0.05,0.10,...,0.95 map exactly to `lo90,...,lo10,median,hi10,...,hi90`. Only CSV serialization rounds to three decimals. The audit retains full precision. `finite_cohort_noise=False`: unknown cohort size precludes a defensible finite-cohort sampling model, so these quantify uncertainty in population fractions. No fitted weekday/geographic effects are claimed.

The ±30% sensitivity multipliers are named judgments, fix w at its center and g=0, and are not additional probability intervals or inputs to the CSV:

| Metric | Both delay means multiplied by | R0 | R4 |
|---|---:|---:|---:|
{chr(10).join(sensitivity_rows)}

## Comparison with the mounted previous forecast

The prior cohort ended 18 October and its first late-reporting week ended 25 October. The new extract reaches only 24 October, so even that reporting window is incomplete.

{chr(10).join(prior_rows)}

The available anchor values are unchanged. There is no occurrence-linked report triangle or full previous numerical vintage, so the new reports cannot be assigned to the old cohort. We cannot score the prior late fractions, occurrence-week fill-in, or interval coverage; a higher death report flow is not evidence that the old death cohort backfilled faster. This limits what can be learned from the previous issue.

Changes this run are the cohort/anchor dates, a one-day endpoint extract gap, new six-day flow evidence and updated access/reporting summaries, and a fourth week of unresolved speed uncertainty. Central delay assumptions remain unchanged after review. The resulting fractions are newly computed from this week's scenario distribution; the prior CSV is used only for comparison.

## Conditional late counts for context

If an eventual cohort contains N cases/deaths, its path-level late counts are N times the corresponding fractions. N is unidentified. `count_scale_assumption` uses approximate stationary occurrence and reporting solely to illustrate scale: this week's six-day flow times **7/6**, giving **{r['cases']['illustrative_eventual_cohort_size']:.1f} cases / {r['deaths']['illustrative_eventual_cohort_size']:.1f} deaths**. These are not observed cohort totals or count forecasts. The previous complete report-week flow was 486/221; report flow can include old events. No flow is divided by the same-week reporting probability. Sunday effects, changing occurrence, and backlog clearance can invalidate this illustration.

| Metric | Illustrative N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
{chr(10).join(count_rows)}

These are fixed-N marginal-median products. They need not add exactly; the underlying path-level scaled counts do.

## Validation and remaining limits

The script validates both identities on **200,000 paths**, all fractions in [0,1], exact header, 18 unique rows (9 per metric), horizon/date labels, country, every interval's quantile order, and non-increasing residual fractions at all 19 quantiles. It reopens the three-decimal CSV and repeats the applicable checks.

{chr(10).join(check_rows)}

All checks passed. The prespecified floating-point path tolerance is 1e-12 and approximate marginal-median balance tolerance is 0.04. No quantiles are rescaled to force additivity. The main limitations are absent linked event/report dates and cohort revisions, an unobserved Sunday report, unknown within-week occurrence and geographic weights, and elicited delay shape/scale. The intervals describe these assumptions and do not guarantee empirical coverage. This is a reporting-delay nowcast among eventual reports, not a forecast of total cases/deaths over the next four weeks and not an estimate of never-reported events.
"""


if __name__ == "__main__":
    main()
