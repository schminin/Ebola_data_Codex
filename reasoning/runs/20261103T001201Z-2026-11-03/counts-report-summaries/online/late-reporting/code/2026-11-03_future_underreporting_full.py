"""Population-level reporting-delay scenarios conditional on eventual reporting.

Run from /work with Python >=3.10; standard library only. No network access.
All current-outbreak count calculations use the reference CSV. This is an
elicited scenario distribution, not a fitted posterior or a count forecast.
"""
import csv
import hashlib
import json
import math
import random
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 11, 3)
ISSUE_TIME = "2026-11-03T00:50:55Z"
WEEK_DAYS = 7
WEEK_END = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
SOURCE = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PRIOR_CSV = ROOT / "prior_forecasts/future_underreporting/2026-10-27_full.csv"
PRIOR_MD = ROOT / "reasoning/2026-10-27_future-underreporting-full.md"
PARAMETERS = {
    "cases": dict(fast_center_days=7.0, slow_center_days=35.0,
                  slow_weight_center=0.20, shared_log_sd=0.50, seed=20261103),
    "deaths": dict(fast_center_days=10.0, slow_center_days=42.0,
                   slow_weight_center=0.25, shared_log_sd=0.60, seed=20261104),
}
ASSUMPTIONS = dict(
    fast_log_sd=0.20, slow_excess_log_sd=0.30, weight_logit_sd=0.75,
    weekly_drift_log_sd=0.15, drift_reference_date="2026-09-29",
    occurrence_growth_mean_per_day=0.0, occurrence_growth_sd_per_day=0.04,
    observation_gap_delay_penalty_days=0.0,
    future_delay_schedule="constant within each scenario over this cohort's follow-up",
    within_week_age_density="continuous exp(-g*a), 0<=a<=7, normalized",
    finite_cohort_noise=False, metric_dependence="independent scenarios",
    center_update_policy="retain prior centers; no identified national change in delays",
    count_scale_assumption="stationary-flow illustration: six-day report flow times 7/6",
    sensitivity_multipliers=[0.7, 1.0, 1.3],
)
N_PATHS = 100000
PATH_TOLERANCE = 1e-12
MEDIAN_BALANCE_TOLERANCE = 0.04  # Approximate marginal medians; not a model fit.
QCOLS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
          "quantity", "horizon", "horizon_week_ending"] + QCOLS
WEB_SOURCES = [
    dict(title="CDC: Behind the Model: Nowcasting", published="2026-01-30",
         accessed="2026-11-03", url="https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html",
         use="Event/report linkage and archived vintages are needed to estimate delays; conceptual only."),
    dict(title="McGough et al.: Nowcasting by Bayesian Smoothing", published="2020-04-06",
         accessed="2026-11-03", url="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735",
         use="Time-varying delays and uncertainty; conceptual only; no numerical parameters transferred."),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def quantiles(values):
    ordered = sorted(values)
    result = {}
    for name, p in zip(QCOLS, PROBS):
        pos = p * (len(ordered) - 1)
        j = int(pos)
        result[name] = ordered[j] + (pos - j) * (ordered[min(j + 1, len(ordered) - 1)] - ordered[j])
    return result


def integral(x):
    """Integral of exp(-x*a) over a in [0, 7], continuous at zero."""
    return WEEK_DAYS if abs(x) < 1e-12 else -math.expm1(-WEEK_DAYS * x) / x


def residuals(fast, slow, weight, growth):
    normalizer = integral(growth)
    a = (1 - weight) * integral(growth + 1 / fast) / normalizer
    b = weight * integral(growth + 1 / slow) / normalizer
    return [a * math.exp(-WEEK_DAYS * k / fast) + b * math.exp(-WEEK_DAYS * k / slow)
            for k in range(5)]


def simulate(metric):
    p = PARAMETERS[metric]
    rng = random.Random(p["seed"])
    drift_weeks = (FORECAST_DATE - date.fromisoformat(ASSUMPTIONS["drift_reference_date"])).days / 7
    paths = {("unreported_this_week", 0): []}
    paths.update({(q, k): [] for q in ["late_report_fraction", "still_unreported_fraction"] for k in range(1, 5)})
    mass_error = residual_error = 0.0
    catchup = {k: [] for k in range(1, 5)}
    for _ in range(N_PATHS // 2):
        z = [rng.gauss(0, 1) for _ in range(6)]
        for sign in (1, -1):
            zs, zf, zl, zw, zd, zg = [sign * v for v in z]
            scale = p["shared_log_sd"] * zs + ASSUMPTIONS["weekly_drift_log_sd"] * math.sqrt(drift_weeks) * zd
            fast = p["fast_center_days"] * math.exp(scale + ASSUMPTIONS["fast_log_sd"] * zf)
            slow = fast + (p["slow_center_days"] - p["fast_center_days"]) * math.exp(scale + ASSUMPTIONS["slow_excess_log_sd"] * zl)
            w0 = p["slow_weight_center"]
            w = 1 / (1 + math.exp(-(math.log(w0 / (1 - w0)) + ASSUMPTIONS["weight_logit_sd"] * zw)))
            g = ASSUMPTIONS["occurrence_growth_mean_per_day"] + ASSUMPTIONS["occurrence_growth_sd_per_day"] * zg
            r = residuals(fast, slow, w, g)
            late = [r[k - 1] - r[k] for k in range(1, 5)]
            assert all(0 <= v <= 1 for v in r + late)
            assert all(r[k] <= r[k - 1] for k in range(1, 5))
            mass_error = max(mass_error, abs(r[0] - sum(late) - r[4]))
            for k in range(1, 5):
                residual_error = max(residual_error, abs(r[k] - (r[0] - sum(late[:k]))))
                catchup[k].append((r[0] - r[k]) / r[0])
            paths[("unreported_this_week", 0)].append(r[0])
            for k in range(1, 5):
                paths[("late_report_fraction", k)].append(late[k - 1])
                paths[("still_unreported_fraction", k)].append(r[k])
    assert mass_error < PATH_TOLERANCE and residual_error < PATH_TOLERANCE
    qs = {key: quantiles(value) for key, value in paths.items()}
    sensitivity = []
    for m in ASSUMPTIONS["sensitivity_multipliers"]:
        r = residuals(p["fast_center_days"] * m, p["slow_center_days"] * m, p["slow_weight_center"], 0)
        sensitivity.append(dict(multiplier=m, unreported=r[0], after_four_weeks=r[4]))
    return qs, dict(path_mass_error=mass_error, path_residual_error=residual_error,
                   drift_weeks=drift_weeks, drift_sd=ASSUMPTIONS["weekly_drift_log_sd"] * math.sqrt(drift_weeks),
                   combined_shared_scale_sd=math.sqrt(p["shared_log_sd"] ** 2 + drift_weeks * ASSUMPTIONS["weekly_drift_log_sd"] ** 2),
                   catchup_fraction_of_initially_unreported={str(k): quantiles(v) for k, v in catchup.items()},
                   sensitivity=sensitivity)


def validate_rows(rows, anchor):
    assert len(rows) == 18
    assert len({(r["metric"], r["quantity"], r["horizon"]) for r in rows}) == 18
    for row in rows:
        assert list(row) == HEADER
        assert row["forecast_date"] == str(FORECAST_DATE)
        assert row["anchor_date"] == anchor and row["country"] == "DRC"
        assert row["current_week_ending"] == str(WEEK_END)
        k = int(row["horizon"])
        assert row["horizon"] == ("0" if k == 0 else f"+{k}")
        assert row["horizon_week_ending"] == str(WEEK_END + timedelta(days=7 * k))
        assert (row["quantity"] == "unreported_this_week" and k == 0) or (row["quantity"] in ["late_report_fraction", "still_unreported_fraction"] and 1 <= k <= 4)
        q = [float(row[c]) for c in QCOLS]
        assert all(0 <= x <= 1 for x in q) and q == sorted(q)
    median_errors = {}
    for metric in PARAMETERS:
        rr = {(r["quantity"], int(r["horizon"])): r for r in rows if r["metric"] == metric}
        assert len(rr) == 9
        for c in QCOLS:
            series = [float(rr[("unreported_this_week", 0)][c])] + [float(rr[("still_unreported_fraction", k)][c]) for k in range(1, 5)]
            assert all(series[k] <= series[k - 1] for k in range(1, 5))
        u = float(rr[("unreported_this_week", 0)]["median"])
        errors = [abs(u - sum(float(rr[("late_report_fraction", j)]["median"]) for j in range(1, k + 1)) - float(rr[("still_unreported_fraction", k)]["median"])) for k in range(1, 5)]
        median_errors[metric] = max(errors)
        assert max(errors) <= MEDIAN_BALANCE_TOLERANCE
    return median_errors


def main():
    raw = list(csv.DictReader(SOURCE.open()))
    raw = [r for r in raw if r["nom"] == "DRC" and r["date"] <= ISSUE_TIME[:10]]
    columns = {m: "national_cumulative_confirmed_" + m for m in PARAMETERS}
    data = {m: {r["date"]: int(r[col]) for r in raw if r[col]} for m, col in columns.items()}
    anchor = max(d for values in data.values() for d in values)
    anchors = {m: dict(date=max(d for d in data[m] if d <= anchor),
                      value=data[m][max(d for d in data[m] if d <= anchor)]) for m in PARAMETERS}
    prior = list(csv.DictReader(PRIOR_CSV.open()))
    evidence = {}
    windows = [("2026-09-27", "2026-10-04"), ("2026-10-04", "2026-10-11"),
               ("2026-10-11", "2026-10-18"), ("2026-10-18", "2026-10-25"),
               ("2026-10-25", anchor)]
    for m in PARAMETERS:
        d = data[m]
        def flow(a, b):
            return d[b] - d[a]
        ordered = sorted(d)
        intervals = [dict(start=a, end=b, days=(date.fromisoformat(b) - date.fromisoformat(a)).days,
                          increment=d[b] - d[a]) for a, b in zip(ordered, ordered[1:])]
        recent = [r for r in intervals if r["start"] >= "2026-10-25"]
        current_flow = flow("2026-10-25", anchor)
        observed_days = (date.fromisoformat(anchor) - date(2026, 10, 25)).days
        previous_matched = flow("2026-10-18", "2026-10-24")
        prior_anchor = next(r["anchor_date"] for r in prior if r["metric"] == m)
        evidence[m] = dict(
            windows=[dict(start=a, end=b, start_value=d[a], end_value=d[b], increment=flow(a, b)) for a, b in windows],
            recent_intervals=recent, current_flow=current_flow, observed_days=observed_days,
            previous_matched_flow=previous_matched, matched_change=current_flow / previous_matched - 1,
            largest_observed_single_day_share=max(r["increment"] for r in recent if r["days"] == 1) / current_flow,
            historical_july22_flow=flow("2026-07-21", "2026-07-22"),
            historical_july_week_flow=flow("2026-07-19", "2026-07-26"),
            historical_july22_share=flow("2026-07-21", "2026-07-22") / flow("2026-07-19", "2026-07-26"),
            negative_differences=sum(r["increment"] < 0 for r in intervals),
            prior_anchor_value_now=d[prior_anchor],
            newly_visible_since_prior_anchor=flow(prior_anchor, anchor),
            newly_visible_prior_sunday=flow("2026-10-24", "2026-10-25"),
            illustrative_cohort_n=current_flow * WEEK_DAYS / observed_days,
            prior_rows=[r for r in prior if r["metric"] == m],
        )
    rows, stats = [], {}
    for m in PARAMETERS:
        qs, stats[m] = simulate(m)
        for (quantity, k), q in qs.items():
            rows.append(dict(forecast_date=str(FORECAST_DATE), anchor_date=anchor,
                             current_week_ending=str(WEEK_END), country="DRC", metric=m,
                             quantity=quantity, horizon="0" if k == 0 else f"+{k}",
                             horizon_week_ending=str(WEEK_END + timedelta(days=7 * k)), **q))
    validate_rows(rows, anchor)
    outdir = ROOT / "forecasts/future_underreporting"
    outdir.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        suffix = "" if n == 1 else f"_v{n}"
        outcsv = outdir / f"{FORECAST_DATE}_full{suffix}.csv"
        outmd = ROOT / f"reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md"
        auditpath = ROOT / f"reasoning/code/{FORECAST_DATE}_future_underreporting_audit{suffix}.json"
        if not any(p.exists() for p in [outcsv, outmd, auditpath]):
            break
        n += 1
    with outcsv.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows({k: f"{v:.3f}" if k in QCOLS else v for k, v in row.items()} for row in rows)
    reread = list(csv.DictReader(outcsv.open()))
    errors = validate_rows(reread, anchor)
    def row(m, q, k):
        return next(r for r in rows if r["metric"] == m and r["quantity"] == q and int(r["horizon"]) == k)
    def med(m, q, k):
        return row(m, q, k)["median"]
    def series(m, q):
        return " / ".join(f"{med(m, q, k):.3f}" for k in range(1, 5))
    inputpaths = [SOURCE, SOURCE.with_name("DRC_numerical_data_daily_metadata.json"), PRIOR_CSV, PRIOR_MD]
    inputpaths += [ROOT / f"data/{x}-summaries/{x}_summary.json" for x in ["context", "spread", "npi", "pharma"]]
    audit = dict(forecast_date=str(FORECAST_DATE), issue_time=ISSUE_TIME, anchor_date=anchor,
                 anchors=anchors, current_week_ending=str(WEEK_END), parameters=PARAMETERS,
                 assumptions=ASSUMPTIONS, paths_per_metric=N_PATHS, quantile_probabilities=dict(zip(QCOLS, PROBS)),
                 evidence=evidence, simulation=stats, full_precision_rows=rows,
                 web_sources=WEB_SOURCES, inputs_sha256={str(p.relative_to(ROOT)): sha(p) for p in inputpaths},
                 code_sha256=sha(Path(__file__)), python=sys.version,
                 validation=dict(passed=True, rows=18, path_tolerance=PATH_TOLERANCE,
                                 median_tolerance=MEDIAN_BALANCE_TOLERANCE, rounded_median_max_errors=errors))
    auditpath.write_text(json.dumps(audit, indent=2) + "\n")
    result_table = "\n".join(
        f"| {m} | {med(m, 'unreported_this_week', 0):.3f} ({row(m, 'unreported_this_week', 0)['lo90']:.3f}–{row(m, 'unreported_this_week', 0)['hi90']:.3f}) | {series(m, 'late_report_fraction')} | {series(m, 'still_unreported_fraction')} |"
        for m in PARAMETERS)
    flow_table = "\n".join(
        f"| {c['start']} → {c['end']} | {c['end_value']:,} − {c['start_value']:,} = {c['increment']} | {d['end_value']:,} − {d['start_value']:,} = {d['increment']} |"
        for c, d in zip(evidence['cases']['windows'], evidence['deaths']['windows']))
    count_table = "\n".join(
        f"| {m} | {evidence[m]['illustrative_cohort_n']:.1f} | {evidence[m]['illustrative_cohort_n'] * med(m, 'unreported_this_week', 0):.1f} | "
        + " / ".join(f"{evidence[m]['illustrative_cohort_n'] * med(m, 'late_report_fraction', k):.1f}" for k in range(1, 5))
        + f" | {evidence[m]['illustrative_cohort_n'] * med(m, 'still_unreported_fraction', 4):.1f} |" for m in PARAMETERS)
    sensitivity_table = "\n".join(f"| {m} | {s['multiplier']} | {s['unreported']:.3f} | {s['after_four_weeks']:.3f} |" for m in PARAMETERS for s in stats[m]['sensitivity'])
    paths_text = "\n".join(f"- {m}: maximum path mass error {stats[m]['path_mass_error']:.2g}; maximum residual identity error {stats[m]['path_residual_error']:.2g}; largest rounded marginal-median discrepancy {errors[m]:.3f}." for m in PARAMETERS)
    web_text = "\n".join(f"- [{s['title']}]({s['url']}), published {s['published']}, accessed {s['accessed']}: {s['use']}" for s in WEB_SOURCES)
    prior_text = []
    for m in PARAMETERS:
        e = evidence[m]
        u = next(r for r in prior if r['metric'] == m and r['quantity'] == 'unreported_this_week')
        l = next(r for r in prior if r['metric'] == m and r['quantity'] == 'late_report_fraction' and r['horizon'] == '+1')
        r = next(r for r in prior if r['metric'] == m and r['quantity'] == 'still_unreported_fraction' and r['horizon'] == '+1')
        prior_text.append(f"- **{m}:** prior R0 {u['median']} ({u['lo90']}–{u['hi90']}), late +1 {l['median']}, residual +1 {r['median']}. The 24 October anchor is still {e['prior_anchor_value_now']:,}; the newly visible 25 October flow is {e['newly_visible_prior_sunday']}. The total added since the old anchor is {e['newly_visible_since_prior_anchor']}, including {e['current_flow']} in 26–31 October. The matched Monday–Saturday flow changes by {100*e['matched_change']:+.1f}% from last week.")
    note = f"""# DRC reporting-delay / backfill nowcast — {FORECAST_DATE}

These fractions refer to the **26 October–1 November 2026 occurrence cohort**, conditional on eventual confirmed reporting. Cases use symptom-onset date; deaths use date of death. Never-reported events are excluded. This is an elicited population-delay scenario distribution, not an empirically fitted posterior, a calibrated confidence interval, or a four-week count forecast.

| Metric | Unreported at week end, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
{result_table}

The intervals describe uncertainty about population reporting fractions. No finite-cohort binomial noise is added because the occurrence-cohort denominator is unknown.

## Dates and reproducibility

The pipeline runtime contract supplies forecast date **{FORECAST_DATE}** and frozen shared issue time **{ISSUE_TIME}**. Latest Sunday on or before forecast date: **{WEEK_END}**. Anchor: **{anchor}**, **{anchors['cases']['value']:,} confirmed cases / {anchors['deaths']['value']:,} confirmed deaths**; both metrics have that date. Horizon +1…+4 ends **8, 15, 22 and 29 November 2026**. `horizon_week_ending` is also the requested horizon date.

The extract stops on Saturday, one day before cohort week end. This is an observation gap, not proof of zero Sunday reports or an extra day of event-to-report delay. We estimate national reporting by Sunday end even though that day's report is unavailable. Publication timing determines evidence eligibility; publication lag is not added again to event-to-report delay.

- CSV: `{outcsv.relative_to(ROOT)}`.
- Code: `reasoning/code/2026-11-03_future_underreporting_full.py`.
- Audit: `{auditpath.relative_to(ROOT)}` (parameters, hashes, full-precision quantiles, count arithmetic, prior rows, sensitivity and validation).
- Reproduce: `python reasoning/code/2026-11-03_future_underreporting_full.py` from `/work`; standard-library Python. Existing CSV/reasoning/audit files are preserved with the next common free `_vN` suffix.

## Evidence and source eligibility

All case/death totals and flow calculations below come from `data/processed/DRC_numerical_data_daily.csv`. Counts mentioned elsewhere in summaries are not substituted for this reference. The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` gives local provenance for [INSP report 170, data dated 31 October](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/) and the [upstream national series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These links are copied from local provenance and were **not fetched for current figures**. The latest report is dated 31 October, published 1 November in the summary histories and screened 2 November in `data/context-summaries/screened_reports.json`, before cutoff. Cached upstream series provenance stops 29 October; the local combined series includes later fallback entries. The metadata's top-level `checked_at` is stale (17 July), so it is not used as the publication date.

Directory listings and dated report histories were reviewed for `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. All latest histories reach **1 November**, superseding the September run files. Only separable surveillance/access statements were used; pharma review was restricted to dates and provenance. No operational biological or clinical material is an input. The frozen bundle is the availability boundary; undated items supply no new current evidence. Entry indices below are zero-based. Older summaries identify source filenames but often supply no URLs; no source URL is invented.

The prior reasoning is `reasoning/2026-10-27_future-underreporting-full.md`; the mounted prior CSV is `prior_forecasts/future_underreporting/2026-10-27_full.csv`. No prior code or full prior numerical vintage is mounted. `data/processed/outdated_INSP_reports.csv` records superseded reports, not occurrence-cohort revision triangles.

External methods context, all published before the issue time:

{web_text}

Only these methodological findings enter the analysis. This implementation is not fitted NobBS and imports no numerical delay estimate from another disease or from web outbreak counts.

## Report-flow arithmetic and truncation

| Window (start exclusive, end inclusive) | Confirmed cases | Confirmed deaths |
|---|---:|---:|
{flow_table}

The last row covers six days. These are report-date additions across all occurrence cohorts, not onset/date-of-death incidence.

- Cases, 26–31 October: daily increments **81, 52, 81, 77, 63, 53**, totaling **407**. Largest increment / six-day flow = **81/407 = {100*evidence['cases']['largest_observed_single_day_share']:.1f}%**. The comparable 19–24 October flow was **412**, a **{100*evidence['cases']['matched_change']:+.1f}%** change.
- Deaths: **41, 32, 32, 34**, then a missing 30 October field and **77 across 29–31 October**. The two-day average is **38.5/day**, not a 77-death one-day dump. Total six-day flow is **216**, versus **239** in the prior matched six days (**{100*evidence['deaths']['matched_change']:+.1f}%**). The maximum fully observed single-day increment is **41/216 = {100*evidence['deaths']['largest_observed_single_day_share']:.1f}%** of the six-day flow; the split of the last two days is unknown.
- Historical concentration: 22 July added **369 cases / 236 deaths**, or **369/839 = {100*evidence['cases']['historical_july22_share']:.1f}% / 236/470 = {100*evidence['deaths']['historical_july22_share']:.1f}%** of that week's report flow. Context entry 17 independently describes retrospective batch reconciliation and an incomplete most recent epidemic curve in that July week. The spike is a concentration proxy, not a measured late fraction; all daily additions cannot be assumed backlog.
- Confirmed fields remain blank for 7–8 October. The 6→9 October rise is **186 cases / 110 deaths over three days**, or **62.0 / 36.7 per day**. Missing fields are not zeros. There are **{evidence['cases']['negative_differences']} / {evidence['deaths']['negative_differences']} negative successive observed cumulative changes** in cases/deaths, but positive-only report totals do not rule out revisions within cohorts.

No new isolated report surge comparable with the July concentration is established. The modest matched-day changes do not identify a change in reporting speed. The data do not measure the current cohort's missing fraction, its eventual denominator, or its onset/report and death/report gaps. Historical incomplete-curve warnings do not quantify November truncation; no current-week occurrence curve or flag was available in the permitted extract.

**Conflicts with the reference:** local metadata's fallback for **30 October** contains **5,372 deaths**, whereas the authoritative CSV leaves that field blank; 29 and 31 October contain **5,026 and 5,103**. Taking the fallback literally would create a +346 then −269 sequence. We do not fill the blank, use that apparent spike, or infer a large backlog release/reversal. Its cause is unresolved. Metadata also documents historical parser disagreements: the reference retains **9,066** cases on 11 October versus **9,065**; on 1, 4, 5 and 6 October it retains case/death pairs **8,376/4,042; 8,603/4,148; 8,665/4,178; 8,728/4,205** against parser values **4/2**. These conflicts do not supply cohort backfill. All model context arithmetic continues to use the reference CSV.

## Recent surveillance context and judgment

- Context entry **18**, corroborated by NPI **3**, gives contact follow-up **84.5%, 85.8%, 86.6%** on 29–31 October, with substantial provincial variation. These are contact-follow-up percentages, not same-week case-reporting probabilities.
- Context **150** reports that Wamba follow-up data were not transmitted on 28 October and that three Haut-Uele control points lacked connectivity on 29 October. Context **206** describes Bas-Uele reporting gaps associated with connectivity, mobility and a provider strike; control-point completeness was **64%** on 31 October. These are different administrative reporting denominators, not confirmed-event completeness.
- Context **234** reports that assaults disrupted contact follow-up in Tshopo on 26 October; context **415** reports a Tshopo strike disrupting surveillance and follow-up on 27 October. Context **265** reports unavailable South Ubangi alert indicators on 31 October even though contact-follow-up data were submitted. National delay weights for these areas are unavailable.
- Context **240** explicitly identified delayed community-death alerts in Bas-Uele on **4 October**, published 5 October. This older evidence supports retaining a distinct death-attribution tail; it gives no numerical distribution. Spread histories and separable geographic statements indicate geographically dispersed reporting but no linked occurrence/report delays.

These findings support broad uncertainty and a prolonged component, particularly for retrospective death attribution. They do not identify a national change in the central delay since last week's issue, so the centers are retained after review. A decline in report flow could reflect incidence, delay or both. The safe evidence does not quantify confirmation-capacity scale-up, backlog ages, geographic mixture, or its net effect on delay. Scale-up could accelerate catch-up while surfacing older events; no numerical capacity correction is imposed. Access barriers that lead to **never** reporting are outside this denominator.

## Delay distribution and named assumptions

Conditional on eventual reporting, delay D has survival

`S(d) = (1-w)*exp(-d/tau_fast) + w*exp(-d/tau_slow), d >= 0`.

This is a parsimonious scenario family for early catch-up plus a long tail, not a measured mechanistic law. Both components eventually report. For deaths the delay clock begins at death; no onset-to-death duration is added.

| Named parameter | Cases | Deaths | Judgment and basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicited mean; main catch-up in 1–2 weeks, slower retrospective death attribution |
| `slow_center_days` | 35 | 42 | Prior elicited long-tail mean; persistent access gaps and historical reconciliation, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow share, larger for deaths; unknown geographic mix |
| `shared_log_sd` | 0.50 | 0.60 | Broad uncertainty about reporting speed, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual fast-component uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in slow-minus-fast mean |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty about slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Retain prior convention for unresolved speed drift since 29 September |
| `occurrence_growth_mean_per_day` | 0 | 0 | Uniform within-week occurrence at center; report flows cannot identify occurrence trend |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allows mild growth/decline within the cohort week |
| `observation_gap_delay_penalty_days` | 0 | 0 | Do not interpret absent Sunday extract as an extra reporting delay |

Other named assumptions in `ASSUMPTIONS`: delay parameters stay constant over a cohort's follow-up within each scenario; no future reporting intervention schedule or weekday/geographic effect is imposed; metric simulations are independent; finite-cohort noise is disabled; count scaling is illustrative only. The parameter values above are judgments, not estimates fitted to report totals. They preserve the prior's epidemiological scenario choices because no new timing data can calibrate them.

Let independent standard normals be `zs,zf,zl,zw,zd,zg`, and `drift_weeks = (2026-11-03 - 2026-09-29)/7 = 5`:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

The drift SD grows from **0.3000** last issue to **{stats['cases']['drift_sd']:.4f}**. Combined shared-scale SD is **{stats['cases']['combined_shared_scale_sd']:.4f} cases / {stats['deaths']['combined_shared_scale_sd']:.4f} deaths**, versus **0.5831 / 0.6708** previously. This widens uncertainty modestly without asserting slower reporting. The 29 September baseline and random-walk growth are prior conventions, not validated breakpoints; they should be replaced when linked data become available. Drift is applied once to this cohort's delay parameters, not anew to each future horizon.

Event age `a` at Sunday end ranges continuously from 0 to 7 days, with density proportional to `exp(-g*a)`. Let `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Integrating the survival over occurrence times gives:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k], k=1,...,4
still_unreported_fraction[k] = R[k], k=1,...,4
```

Every path satisfies `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])`. R tends to zero at long horizons: after-four-week residuals are very late eventual reports, not never-reported events. Pathwise ordering guarantees ordering of all corresponding residual quantiles across horizons.

Each metric uses **100,000 paths**, 50,000 six-normal draws with their antithetic negatives, using seeds **20261103 / 20261104**. Every CSV entry is generated by `simulate`, `residuals` and `quantiles` in the saved code. Quantiles use linear interpolation at `p*(n-1)` for `p=0.05,0.10,...,0.95`, mapping in order to `lo90,...,lo10,median,hi10,...,hi90`. Thus lo10/hi10 are 45th/55th percentiles and lo90/hi90 are 5th/95th. Only CSV serialization rounds to three decimals. No fraction is copied from the prior CSV or hardcoded as an output.

Shape/scale sensitivity: fixing w at its center and g=0, multiply both component means by 0.7, 1.0 or 1.3. These explicitly named ±30% stress scenarios are not extra probability intervals and do not enter the CSV.

| Metric | Delay multiplier | R0 | R4 |
|---|---:|---:|---:|
{sensitivity_table}

## Comparison with the previous issue

The mounted 27 October forecast covers the occurrence week ending **25 October**. Its first subsequent report week ends **1 November**, but the new extract still stops one day before that endpoint.

{chr(10).join(prior_text)}

The old 24 October anchors match the prior reasoning, so no revision is visible at those particular cumulative points. The newly available 25 October reports are report-flow additions, not identified fill-in of that occurrence cohort. Reports since the old issue cannot be allocated among the old cohort, earlier cohorts and this new cohort. Consequently, prior missing/late fractions and interval coverage **cannot be scored**. A prior illustrative count-scale change is not evidence that the old cohort filled faster or slower.

Changes this run: updated cohort and anchors; newly available prior Sunday and current six-day flows; explicit handling of the 30 October death conflict; updated strike/connectivity context; and a fifth week of unresolved reporting-speed drift. Central delay assumptions remain unchanged after that review. Prior numbers are used for comparison and prior assumptions, not copied into the deliverable.

## Implied late counts for context only

For any eventual cohort size N, path-level late counts are `N*late[k]` and missing counts are `N*R[k]`. N is unidentified here. To give scale only, `count_scale_assumption` uses approximate stationarity of occurrence and reporting: **407*7/6 = {evidence['cases']['illustrative_cohort_n']:.1f} cases** and **216*7/6 = {evidence['deaths']['illustrative_cohort_n']:.1f} deaths**. These are illustrative denominators, not observed cohort totals or forecasts. They assume no systematic difference on the missing Sunday and no material imbalance between incoming old reports and outgoing late reports. The prior full report week had 508/285 reports; trends and backlog release can invalidate stationarity. We do not divide report-date flow by the same-week reporting probability, which would mix occurrence cohorts.

| Metric | Illustrative N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
{count_table}

These are fixed-N marginal-median products and need not sum exactly. The path-level counts do sum.

## Validation and limits

The script checks all **200,000 paths**, exact mass and residual identities to **1e-12**, [0,1] bounds, non-increasing residuals, exact header, 18 unique rows, nine rows per metric, horizon/date/country labels, all 19 ordered quantiles and cross-horizon residual quantile ordering. It reopens the three-decimal CSV and repeats all applicable checks. Marginal medians need not add; the prespecified approximate-balance tolerance is 0.04. Quantiles are not rescaled to force additivity.

{paths_text}

**All checks passed.** Main limitations are unidentifiable occurrence/report linkage and cohort denominators, absent revision vintages, the unobserved Sunday, the conflicting 30 October death extraction, unmeasured capacity changes, unknown geographic weights and elicited delay distributions. The wide intervals are scenario uncertainty and do not guarantee empirical coverage. This deliverable concerns reporting delay among eventual confirmed reports only.
"""
    outmd.write_text(note)
    print(json.dumps(dict(csv=str(outcsv.relative_to(ROOT)), reasoning=str(outmd.relative_to(ROOT)),
                          audit=str(auditpath.relative_to(ROOT)), anchor=anchors,
                          current_week_ending=str(WEEK_END), headline=[row(m, "unreported_this_week", 0) for m in PARAMETERS],
                          median_balance_errors=errors), indent=2))


if __name__ == "__main__":
    main()
