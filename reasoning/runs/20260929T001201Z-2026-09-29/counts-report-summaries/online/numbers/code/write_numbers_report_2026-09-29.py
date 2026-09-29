"""Render reasoning and independently validate the delivered CSV.

Usage: python reasoning/code/write_numbers_report_2026-09-29.py DIAGNOSTICS.json
Only the numerical series, prior forecast, and generated diagnostics are opened.
The source narrative below records the separately reviewed safe summary evidence.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import sys

dpath = Path(sys.argv[1])
d = json.loads(dpath.read_text())
rows = list(csv.DictReader(open(d["csv"])))
qnames = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + qnames
assert list(rows[0]) == header and len(rows) == 16
series_path = Path("data/processed/DRC_numerical_data_daily.csv")
assert hashlib.sha256(series_path.read_bytes()).hexdigest() == d["series_sha256"]
series = {r["date"]: r for r in csv.DictReader(series_path.open())}
anchor_day = dt.date.fromisoformat(d["anchor_date"])
forecast_day = dt.date.fromisoformat(d["forecast_date"])
keys = set()
for r in rows:
    key = (r["metric"], r["type"], r["horizon"])
    assert key not in keys
    keys.add(key)
    assert r["forecast_date"] == str(forecast_day) and r["anchor_date"] == str(anchor_day)
    assert r["country"] == "DRC"
    vals = [int(r[q]) for q in qnames]
    assert min(vals) >= 0 and vals == sorted(vals)
    assert all(str(int(r[q])) == r[q] for q in qnames)
    target = dt.date.fromisoformat(r["horizon_date"])
    assert target.weekday() == 6 and target > forecast_day
    assert int(r["days_from_anchor"]) == (target-anchor_day).days
for metric in ["cases", "deaths"]:
    anchor = int(series[str(anchor_day)]["national_cumulative_confirmed_"+metric])
    assert anchor == d["anchor"][metric]
    n = [r for r in rows if r["metric"] == metric and r["type"] == "new"]
    c = [r for r in rows if r["metric"] == metric and r["type"] == "cumulative"]
    assert [r["horizon"] for r in n] == ["+1", "+2", "+3", "+4"]
    assert [int(r["days_from_anchor"]) for r in n] == [8, 15, 22, 29]
    for q in qnames:
        cv = [int(r[q]) for r in c]
        assert cv == sorted(cv) and min(cv) >= anchor
        assert int(c[0][q]) == anchor + int(n[0][q])

def table(head, entries):
    return "| " + " | ".join(head) + " |\n| " + " | ".join(["---"]*len(head)) + " |\n" + "\n".join("| " + " | ".join(str(x) for x in row) + " |" for row in entries)

weekly = d["fit"]["weekly_increments"]
weekly_table = table(["Week ending", "Confirmed case increase", "Confirmed death increase", "Reported death/case increment ratio"], [[date, weekly[0][i], weekly[1][i], f"{weekly[1][i]/weekly[0][i]:.1%}"] for i, date in enumerate(d["fit"]["ends"])])
forecast_table = table(["Metric", "Type", "Sunday", "Median", "Central 90% interval"], [[r["metric"],r["type"],r["horizon_date"],r["median"],f"{r['lo90']}–{r['hi90']}"] for r in rows])
fit_table = table(["Metric", "WLS weekly level exp(a)", "Raw log slope b/week", "Shrunk slope g/week", "No-noise interval totals (+1, +2, +3, +4)"], [[m, f"{math.exp(d['fit']['log_weekly_level'][j]):.6f}", f"{d['fit']['raw_log_slope'][j]:.9f}", f"{d['fit']['damped_initial_log_slope'][j]:.9f}", ", ".join(f"{v:.3f}" for v in d['deterministic_interval_totals'][j])] for j,m in enumerate(["cases","deaths"])])
cal = d["calibration"]
cal_table = table(["Uncertainty scale", "Normalized weighted interval score", "New 90% coverage", "Cumulative 90% coverage"], [[s,f"{score:.6f}",f"{cal['outer_coverage_by_scale'][s]['new']:.1%}",f"{cal['outer_coverage_by_scale'][s]['cumulative']:.1%}"] for s,score in cal['objective_by_scale'].items()])
coverage_table = table(["Nominal central interval", "New empirical coverage", "Cumulative empirical coverage"], [[f"{w}%",f"{cal['coverage']['new'][str(w)]['hits']}/{cal['coverage']['new'][str(w)]['n']} ({cal['coverage']['new'][str(w)]['fraction']:.1%})",f"{cal['coverage']['cumulative'][str(w)]['hits']}/{cal['coverage']['cumulative'][str(w)]['n']} ({cal['coverage']['cumulative'][str(w)]['fraction']:.1%})"] for w in range(10,100,10)])
prior_path = Path("prior_forecasts/numbers/2026-09-22_full.csv")
prior = [r for r in csv.DictReader(prior_path.open()) if r["country"] == "DRC" and r["type"] == "new" and r["horizon"] == "+1"]
prior_table_rows = []
for r in prior:
    metric = r["metric"]
    col = "national_cumulative_confirmed_"+metric
    partial = int(series[str(anchor_day)][col])-int(series[r["anchor_date"]][col])
    linear_partial = int(r["median"]) * 7/8
    prior_table_rows.append([metric,r["median"],partial,f"{linear_partial:.3f}",f"{partial-linear_partial:.3f}",int(r["median"])-partial])
prior_table = table(["Metric", "Prior 8-day median", "Observed 7-day increase to Sep 26", "7/8 of prior median (diagnostic only)", "Partial difference", "Sep 27 increase needed to reach prior median"],prior_table_rows)
corr_table = table(["Metric", "Corr(new +1, +2)", "Corr(new +1, +4)"],[[m,f"{mat[0][1]:.3f}",f"{mat[0][3]:.3f}"] for m,mat in d['new_path_correlations'].items()])

report = f"""**DRC reported confirmed-count forecast, {d['forecast_date']}**

Delivered CSV: `{d['csv']}`. This forecasts population-level reported confirmed cases and reported confirmed deaths, separately, as new and cumulative counts. It does not forecast a curve-shape event, spillover, infections, or an under-ascertainment multiplier. The issue cutoff is **{d['issue_time']}**; the runtime date is **{d['forecast_date']}**, even though the last numerical observation is older. All surveillance evidence was frozen by that cutoff.

The common anchor is **{d['anchor_date']}: 8,067 confirmed cases and 3,901 confirmed deaths**, both reported on that date. Horizons are **4, 11, 18 and 25 October 2026**, the first four Sundays strictly after the forecast date. Days from anchor are **8, 15, 22 and 29**. New +1 covers **27 September–4 October inclusive (8 days)**, including the unreported days before issuance; new +2, +3 and +4 each cover seven days. Missing reports after September 26 are not treated as zeros or replaced with web figures.

All current-outbreak case and death values in this report, the fitting data, and retrospective outcomes derive exclusively from `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` associates the anchor with [INSP SitRep 135, reporting September 26, 2026](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/). Summary histories mark publication as September 27. The metadata's top-level `checked_at` is stale (July 17); it is not used as the information cutoff. No linked outbreak page or PDF was fetched for numerical inputs.

Directory discovery found the current `context_summary.json`, `spread_summary.json`, `npi_summary.json` and `pharma_summary.json` as the newest substantive consolidated inputs. All four have source histories extending through September 27. Dated September 26/28 run files are processing summaries, not newer epidemiological observations. I reviewed only separable, high-level surveillance, response-coverage and availability statements; technical biological and clinical portions were excluded.

The qualitative evidence used is traceable as follows (array indices are zero-based):

- `data/context-summaries/context_summary.json`, entries 134 and 231, describes persistent North Kivu reporting delays and missing provincial data, and continued Ituri data-entry and mobility gaps on September 26. Entry 194 records continuing resistance to contact follow-up. These favor wider reporting uncertainty; they do not identify a correction factor or a backlog release date. Source: INSP SitRep 135 above, reporting September 26, published September 27.
- `data/spread-summaries/spread_summary.json`, entries 0, 1 and 8, records ongoing activity in DRC, Ituri and North Kivu through September 26. This is qualitative national context only; no country outside DRC enters the model and no regional count is added to the national series. Same source/publication date.
- `data/npi-summaries/npi_summary.json`, entry 3, reports national contact follow-up of 74.7% on September 26, after 77.8% on September 25. Entries 24 and 82 document continuing community communication. Entry 13 records a security disruption affecting response personnel. These support recognizing ongoing public response while retaining uncertainty about its reach and future reporting. Sources: [INSP SitRep 134, September 25, published September 26](https://insp.cd/sitrep-n134-mve-bdbv-25-09-2026/) and SitRep 135.
- `data/pharma-summaries/pharma_summary.json`, entries 67 and 91, documents ongoing but incomplete and uneven vaccination coverage, with product and timing unspecified in one September 26 summary. Entry 66 says North Kivu rollout had not started as of September 24. This supports allowing existing response effects to be reflected in the fitted counts, but does not supply national effectiveness, timing, or coverage evidence sufficient to quantify an additional four-week reduction. `extra_intervention_log_effect_per_week=0` is an assumption about an **additional identifiable model adjustment**, not a claim that interventions have no effect. No separate pharmaceutical mortality reduction can be estimated from these summaries. Sources: SitRep 135 and [INSP SitRep 133, September 24, published September 25](https://insp.cd/sitrep-n133-mve-bdbv-24-09-2026/).

Numerical provenance disagreements remain resolved in favor of the processed DRC series. Its metadata records August 8 alternative cumulative values of 4,209 cases/1,916 deaths versus the retained 4,294/1,960, and August 25 alternative deaths of 2,755 versus the retained 2,744. These are repository metadata values, not independently fetched figures. Neither is overwritten. Some summary contact-coverage totals also do not reconcile with their listed provincial components, so they are used only as qualitative indicators. The current anchor itself agrees with the metadata. Deaths are missing on September 16; there is no zero-death assumption or daily interpolation. All fitted weekly endpoints have both metrics available.

The sole web method input was [Bracher et al., Evaluating epidemic forecasts in an interval format, published February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), accessed for this September 29, 2026 run. It supports central predictive-interval representation and weighted interval score (WIS) for assessment. No outbreak numbers, biological parameters, or operational content were taken from the web. The predictive model below is my specified statistical model; the citation does not validate its parameters.

Recent arithmetic from the reference series:

{weekly_table}

Case increments changed by {(472/596-1):.1%} and {(395/472-1):.1%} in the last two weeks; death increments changed by {(224/300-1):.1%} and {(202/224-1):.1%}. The latest week averages {395/7:.3f} cases/day and {202/7:.3f} deaths/day. September 26 alone adds 78 cases and 49 deaths, against September 25 increases of 43 and 19; an end-of-series jump should not be extrapolated as a daily rate. Weekly aggregation dampens this reporting noise. Earlier July 22 increments were 369 cases and 236 deaths in the same series: the model treats such abrupt reported changes as a reason to assess heavy forecast errors rather than infer smooth incidence from every daily point. No recent backlog amount, confirmation scale-up multiplier, or right-truncation adjustment is identifiable, so none is invented.

The anchor death/case ratio is 3,901/8,067 = {3901/8067:.2%}; the most recent increment ratio is 202/395 = {202/395:.2%}. Neither is a cohort fatality probability. Deaths have their **own** fitted level, trend and daily count draws. They are not calculated by multiplying forecast cases by a fixed CFR. This accommodates divergent reporting trajectories without assuming an unobserved delay distribution or clinical effect.

For each metric, form the last four seven-day increments W_j at exact endpoints, using x=(-3,-2,-1,0) and weights w=(1,2,3,4), oldest first. Fit log(W_j)=a+b*x_j by weighted least squares: xbar=sum(w*x)/sum(w), ybar=sum(w*log W)/sum(w), b=sum(w*(x-xbar)*(log W-ybar))/sum(w*(x-xbar)^2), a=ybar-b*xbar. The four-week window and recency weights balance recent evidence against day-to-day artifacts. The fitted intercept is retained and the future slope is g=0.65*b; this shrinkage reflects uncertainty about the persistence of the recent change. The slope's influence decays with weekly retention 0.80, rather than forcing a reversal or a specific turning date.

For future day d=1,...,29 after the anchor, t=0.5+(d-0.5)/7 places the latest weekly total at its interval midpoint. Let lambda=-log(0.80), H(t)=(1-exp(-lambda*t))/lambda. The no-noise daily expected count is exp(a-log(7)+g*H(t)). Summing these expectations over the prescribed intervals gives:

{fit_table}

The no-noise totals are explanatory calculations, **not** the CSV medians: the latter are marginal order statistics from simulated integer paths. No forecast count or interval endpoint is typed into the generation script.

For each of {d['parameters']['final_paths']:,} paths, log daily rate = a-log(7)+g*H(t)+s*0.12*Z_level+s*0.10*H(t)*Z_slope+B_d. Z_level and Z_slope are independent standard normals for a given metric, drawn once per entire path. B_0=0; daily increments of B have standard deviation s*0.12/sqrt(7). Corresponding case/death Gaussian components have correlation 0.65, with distinct independent residual components; this judgment represents shared surveillance and national conditions, not a fitted causal relationship. The process noise is on log expected reports. Gaussian effects are zero-centered in log space, so no lognormal mean correction is applied. Daily independent Gamma(shape=12/s^2, scale=expected_rate/(12/s^2)) rates followed by Poisson draws supply overdispersed integer reporting noise. At the selected scale s={cal['selected_scale']}, the daily Gamma shape is {12/cal['selected_scale']**2:.6f}.

Level SD 0.12, weekly slope SD 0.10, process SD 0.12/sqrt(week), Gamma shape 12, and latent cross-metric correlation 0.65 are explicit structural judgments rather than precisely estimated parameters. A common fitted uncertainty multiplier s rescales the three SDs and the Gamma overdispersion. They represent incomplete reporting, unsettled trend persistence and episodic reporting variability, without modeling undetected infections. Correlation 0.65 is too weakly identified to claim calibration for joint case/death events; the requested outputs are marginal distributions.

Uncertainty calibration uses rolling Saturday origins from July 4 through September 12. Each origin is fitted only to its preceding four weekly increments and is evaluated at +8,+15,+22,+29 days wherever both observed endpoints exist in the frozen series. This emulates the present Saturday-anchor/Tuesday-issue/eight-day-bridge schedule. There are 11 origins, yielding {len(cal['records'])} metric/horizon evaluations, including partially matured origins. Missing endpoints are skipped. No information after an origin enters its model fit, but this is a **pseudo-retrospective** check using today's historical revisions: historical publication vintages are unavailable, so genuine real-time calibration and reporting-delay reconstruction cannot be established.

For central interval coverage 1-alpha, IS_alpha=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0). With the nine central intervals, WIS=(0.5*abs(y-median)+sum((alpha/2)*IS_alpha))/9.5. The tuning objective uses new-count WIS divided by that origin's latest weekly increment, averages origins with six-week recency half-life, then averages the eight metric/horizon cells equally. This avoids allowing the larger case totals or more numerous short horizons to dominate. Simulations use 12,000 paths per origin per scale, with fixed origin seeds. A candidate must also attain at least 90% pooled empirical coverage in the 90% band **for each of new and cumulative counts**, after which the lowest objective is selected.

{cal_table}

The coarse grid initially favored s=1.0 by WIS but missed too many outer-band outcomes. I added the named 90% coverage guard, then refined the grid between 1.5 and 2.0 to avoid unnecessary widening. The final selected scale is **{cal['selected_scale']}**. This is a data-informed, conservative calibration choice; the guard and refinement were adopted after examining retrospective performance and were not tested on an independent holdout. Earlier CSVs from this same run are superseded by the delivered suffixed file. The final code and parameter manifest reproduce the selected forecast directly.

Observed coverage at the selected scale:

{coverage_table}

These frequencies are descriptive. Outcomes overlap in time, cases and deaths are correlated, and the same outcomes selected the scale. They are not {len(cal['records'])} independent validation trials or a guarantee of future nominal coverage. Inner intervals may be conservative because the outer-coverage requirement controls the single common scale. Full level-by-level or horizon-specific recalibration is too weakly supported by this short, revised series. The 10% through 90% labels identify the requested **central model probabilities**, not a claim of exactly matching these historical percentages.

Daily increments are accumulated on each single path: cumulative_m,h=anchor_m+sum(new_m,j for j<=h). Death draws are capped at cumulative confirmed cases minus preceding cumulative confirmed deaths, to preserve the basic cumulative constraint; this cap activated {d['constraint_activations']} times across {d['parameters']['final_paths']*29:,} simulated path-days. No future weekly death-to-case ratio is forced. Shared level, slope and accumulated process shocks create dependence across horizons; daily reporting noise remains distinct. Simulated new-count correlations illustrate that dependence:

{corr_table}

All marginal quantiles use NumPy's `inverted_cdf` empirical quantile: for N paths and probability p, take sorted order statistic ceil(N*p), using probabilities 0.05,0.10,...,0.95. Thus lo90 is the 5th percentile, lo10 the 45th, median the 50th, hi10 the 55th, and hi90 the 95th. Every output is an integer. Cumulative quantiles are extracted from cumulative paths, not from sums of quantiles. Only +1 has exact anchor-plus-matching-new-quantile equality. Later cumulative medians likewise need not equal anchor plus summed marginal new medians.

The eight-day bridge has a longer exposure than subsequent seven-day intervals. Even though the central new counts decline, uncertainty in the common slope and the persistent process accumulates, widening later relative intervals. Cumulative uncertainty incorporates correlated contributions across all earlier intervals. The broad upper tails allow much higher reported totals; they are not an estimate of unreported burden.

Prior comparison uses `reasoning/2026-09-22_numbers-forecast-full.md` and `{prior_path}`. Only its DRC rows are relevant. Its first target, September 27, has elapsed by issuance, but the series stops on September 26, so **no prior target is yet fully evaluable**. The later targets have not elapsed. The seven available days after its September 19 anchor give this partial diagnostic:

{prior_table}

Multiplying the prior eight-day median by 7/8 is only a constant-rate reference, not an observed September 27 outcome or a valid coverage score. The seven-day case/death increases are below that reference, supporting a lower current reported-count level when considered with the second successive weekly decline. I replaced manually specified prior central increments with the data-fitted damped model and separated death fitting from a fixed ratio. I also replaced the prior's stated matching-quantile cumulative sums with marginal quantiles from coherent sample paths. The prior script named in its reasoning was not mounted, so its code could not be audited. No claim is made that its September 27 forecast missed its interval.

Selected output summary (the CSV additionally contains all nine central intervals):

{forecast_table}

Reproducibility and traceability: [generation and path validation code](code/numbers_forecast_2026-09-29.py), [reasoning renderer and independent CSV validation](code/write_numbers_report_2026-09-29.py), and [full numerical diagnostics]({dpath.relative_to('reasoning')}). Diagnostics include exact fitted coefficients, the full named parameter dictionary, every retrospective outcome/quantile at the selected scale, scale scores, correlations, input/code hashes and runtime versions. Each CSV number is generated by `fit` → `simulate` → `quantiles`; calendar fields come from the runtime date and reference-series anchor. The input series SHA-256 is `{d['series_sha256']}`. NumPy version is {d['numpy_version']}; Python version is {d['python_version'].split()[0]}.

To regenerate from `/work` with NumPy available, run `PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026-09-29.py`, then run `python reasoning/code/write_numbers_report_2026-09-29.py <new diagnostics JSON path printed by the generator>`. Dependencies and download cache for this run reside only in `tmp/python_deps` and `tmp/pip_cache`. No forecast randomness depends on wall-clock time. A rerun writes the next free `_vN` suffix and preserves earlier files.

All named configuration values for the delivered run:

```json
{json.dumps(d['parameters'], indent=2)}
```

Validation passed for the exact 27-column header, all 16 unique DRC metric/type/horizon rows, nonnegative integer ordered quantiles at every level, Sunday dates, 8/7/7/7-day interval construction, days-from-anchor metadata, pathwise cumulative identities, cumulative deaths not exceeding cumulative cases, cumulative quantiles at least their anchors and non-decreasing over horizons, and all 19 exact +1 anchor translations for each metric. The independent renderer re-read the CSV, checked the source hash and reference anchors, and repeated the schema, calendar and marginal arithmetic checks. The limitations above concern inferential uncertainty and limited retrospective validation, not these file-format or coherence checks.
"""
out = Path(d["report"])
with out.open("x") as f:
    f.write(report)
print("Independent CSV checks passed; reasoning written:", out)
