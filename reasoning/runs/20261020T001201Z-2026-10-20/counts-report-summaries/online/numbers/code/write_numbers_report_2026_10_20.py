"""Render the public-health reasoning from model diagnostics; no hand-set forecasts."""
import json
import math


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"]*len(headers)) + " |"] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])


def render(d):
    f, p, cal = d["fit"], d["parameters"], d["calibration"]
    selected = next(x for x in cal["candidates"] if x["scale"] == cal["selected_scale"])
    weekly = table(["Week ending", "New confirmed cases", "New confirmed deaths", "Death/case increment ratio"],
                   [[date, *counts, f"{100*counts[1]/counts[0]:.2f}%"] for date, counts in zip(f["week_ends"], f["weekly_counts"])])
    coefficients = table(["Metric", "WLS weekly level exp(a)", "Blended weekly level exp(A)", "Raw slope/week", "Shrunk slope/week", "No-noise interval totals +1…+4"],
        [[m, f"{math.exp(f['a'][i]):.6f}", f"{math.exp(f['A'][i]):.6f}", f"{f['b'][i]:.9f}", f"{f['g'][i]:.9f}", ", ".join(f"{x[i]:.3f}" for x in d['simulation']['deterministic_interval_counts'])] for i, m in enumerate(["cases", "deaths"])])
    scores = table(["Scale", "Normalized new WIS", "All new 90%", "All cumulative 90%", "Recent new 90%", "Recent cumulative 90%", "Eligible"],
        [[c["scale"], f"{c['normalized_wis']:.6f}", *[f"{100*c['coverage'][k]['90']:.1f}%" for k in ["all_new", "all_cumulative", "recent_new", "recent_cumulative"]], c["eligible"]] for c in cal["candidates"]])
    cv = selected["coverage"]
    coverages = table(["Central interval", "All new", "All cumulative", "Recent new", "Recent cumulative"],
        [[f"{x}%", *[f"{100*cv[k][str(x)]:.1f}%" for k in ["all_new", "all_cumulative", "recent_new", "recent_cumulative"]]] for x in range(10, 100, 10)])
    prior = table(["Metric", "Type", "Observed Oct 18", "Prior median", "Observed − median", "Prior 90% interval", "WIS"],
        [[r["metric"], r["type"], r["observed"], r["median"], r["observed_minus_median"], f"{r['lo90']}–{r['hi90']}", f"{r['wis']:.3f}"] for r in d["prior_comparison"]])
    forecasts = table(["Metric", "Type", "Sunday", "Median", "Central 90% interval"],
        [[r["metric"], r["type"], r["horizon_date"], r["median"], f"{r['lo90']}–{r['hi90']}"] for r in d["rows"]])
    correlations = table(["Metric", "Corr(new +1,+2)", "Corr(new +1,+4)"],
        [[m, f"{d['simulation']['new_horizon_correlation'][i][0][1]:.3f}", f"{d['simulation']['new_horizon_correlation'][i][0][3]:.3f}"] for i, m in enumerate(["cases", "deaths"])])
    cases, deaths = f["anchor"]
    w = f["weekly_counts"]
    return f'''**DRC reported confirmed-count forecast — 2026-10-20**

CSV: `{d['csv_path']}`. Forecast date **2026-10-20** and shared information cutoff **2026-10-20T00:35:36Z** come from `run-context.json` and `bundle-metadata.json`, matching the pipeline contract. The only current-outbreak case/death input is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.

The latest date with either metric is **{d['anchor_date']}**, and both metrics are reported that day: **{cases:,} confirmed cases and {deaths:,} confirmed deaths**. The four Sundays strictly after issuance are **October 25, November 1, November 8 and November 15, 2026**, respectively **7, 14, 21 and 28 days from anchor**. New +1 covers October 19–25 inclusive, including the unreported pre-issue portion of the bridge; new +2, +3 and +4 cover October 26–November 1, November 2–8 and November 9–15. Every interval happens to be seven days this run. Cumulative totals start from the common anchor, not the issue date.

**Evidence, cutoff and provenance.** Directory discovery identified these newest consolidated histories; September 26/28 processing-run summaries are older. All latest publication dates below precede the issue time. Only separable population-level reporting, coverage and response context is used; mixed operational material is excluded from the evidence and parameterization. Source dates come from repository `report_history` records, and indices below are zero-based.

| File | Entries | Latest publication date |
| --- | --- | --- |
| data/context-summaries/context_summary.json | 356 | 2026-10-19 |
| data/spread-summaries/spread_summary.json | 85 | 2026-10-19 |
| data/npi-summaries/npi_summary.json | 220 | 2026-10-19 |
| data/pharma-summaries/pharma_summary.json | 131 | 2026-10-19 |

- Context entry 181 reports remaining gaps in alert verification and investigation across five reporting provinces for October 16 (published October 17). Entry 206 reports only 48.8% of Bas-Uele points of entry/control functional for October 16 (history published October 18). These support uncertainty about reporting completeness, not a numerical correction to confirmed counts.
- Spread entries 0, 1 and 8 identify DRC, Ituri and North Kivu as active through October 18. No provincial sum or foreign-country count replaces the national series.
- NPI entry 3 reports 76.9% follow-up of listed contacts across seven reporting provinces on October 18, with 69.9% in Ituri and 78.6% in North Kivu (published October 19). These denominators are listed contacts, not all infections or an ascertainment rate. NPI entry 24 records ongoing community engagement with reporting from ten of 28 Ituri health zones (36%) that day. The response is continuing, but its geographical coverage and reporting are incomplete.
- Pharma entry 67 reports Bas-Uele vaccination coverage of 11.4% of the targeted population through October 18 (published October 19). Entry 111 records an ongoing Haut-Uele campaign through October 17 (published October 18). Entry 129 describes preparations in Ituri without sufficient population, product or start-date information (October 18, published October 19). Entry 130 reports partial staff vaccination at a facility in Makiso-Kisangani (October 18, published October 19). These high-level observations do not establish a relevant national effectiveness estimate or timing profile for this outbreak. The model neither extrapolates local coverage to DRC nor assumes an independently measurable pharmaceutical reduction in cases or deaths. Ongoing response effects can already be present in the fitted reporting trend.

The numerical metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, identifies an INSP fallback extending the national series through October 18; the upstream cached series ends October 16. Repository provenance includes [INSP SitRep 157, activity October 18, published October 19, 2026](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/), [SitRep 156, activity October 17, published October 18](https://insp.cd/sitrep-n156-mve-bdbv-17-10-2026/). These are provenance links from the repository, not sources fetched for current figures. The metadata's top-level July `checked_at` is stale; the frozen runtime contract sets availability.

Disagreements in that metadata are preserved here. On August 8, alternative upstream/parser values are 4,209/4,294 cases and 1,916/1,960 deaths; the reference series retains the parser overrides. On August 25, alternative death values are 2,755/2,744, with 2,744 retained. On October 1, 4, 5 and 6, parser fields of 4 cases and 2 deaths conflict with the retained cumulative series (respectively cases 8,376/8,603/8,665/8,728 and deaths 4,042/4,148/4,178/4,205). On October 11, the parser has 9,065 cases versus **9,066** retained in the reference series. No alternate field overrides the prescribed national series, and partial regional summaries cannot independently reconcile national totals.

The sole external methodological input is [Bracher et al., *Evaluating epidemic forecasts in an interval format*, February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), with its [October 5, 2022 correction](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592), consulted by bounded web search October 20, 2026. They support central predictive intervals and weighted interval score (WIS). No web outbreak count, clinical parameter, or biological-method detail is used. The statistical model and its judgments are the forecaster's choices, not claims attributed to these publications.

**Dynamics and death reasoning.** Exact weekly endpoints give:

{weekly}

Latest cases: {cases} − {cases-w[-1][0]} = **{w[-1][0]}**, or **{w[-1][0]/7:.3f}/day**; previous week {w[-2][0]}, a **{100*(w[-1][0]/w[-2][0]-1):.2f}%** rise. Latest deaths: {deaths} − {deaths-w[-1][1]} = **{w[-1][1]}**, or **{w[-1][1]/7:.3f}/day**; previous week {w[-2][1]}, a **{100*(w[-1][1]/w[-2][1]-1):.2f}%** change. Cases have recovered from the late-September dip, while deaths fluctuate around a similar weekly reporting level. Four observations do not support imposing a future turning date.

The anchor death/case ratio is {deaths}/{cases} = **{100*deaths/cases:.2f}%**, and the latest weekly increment ratio is {w[-1][1]}/{w[-1][0]} = **{100*w[-1][1]/w[-1][0]:.2f}%**. Neither is a cohort fatality probability. Deaths have their own level, trend and observation draws; no fixed fraction of future cases is imposed. Aggregate confirmed reports do not identify an outcome-delay distribution or an independent intervention effect on mortality.

October 7–8 confirmed values are missing, not zero. October 6–9 increases of 186 cases and 110 deaths span three days and are never assigned to October 9 alone. The last two daily case increases are 40 and 97 (October 17 and 18); corresponding deaths are 25 and 41. Such variability warrants weekly aggregation, not a new trend inferred from one report. The larger July 22 additions of 369 cases and 236 deaths are retained in early calibration fits. The series cannot distinguish batching, changing reporting volume, incomplete recent reports and actual changes in incidence. There is no independently supported backlog-release amount or schedule. Uncertainty is on reported counts, without an under-ascertainment adjustment.

**Joint predictive model and reproducibility.** The independently written generator is `reasoning/code/numbers_forecast_2026_10_20.py`, the report renderer is `reasoning/code/write_numbers_report_2026_10_20.py`, and the independent validator is `reasoning/code/validate_numbers_2026_10_20.py`. Full coefficients, calibration predictions and observations, seeds, parameters, source hashes and final rows are saved in `{d['diagnostics_path']}`. Every numerical CSV entry follows the generator's `load_data` → `fit` → `simulate` → `quantiles` → `rows_from_paths` pipeline. Metadata fields follow the runtime contract and calendar arithmetic.

For each metric, fit `log(W_j)=a+b*x_j` to the four weekly increments, with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. With weighted means `xbar,ybar`, use `b=sum(w*(x-xbar)*(log(W)-ybar))/sum(w*(x-xbar)^2)` and `a=ybar-b*xbar`. Set `A=0.25*a+0.75*log(W_latest)` and `g=0.35*b`. Four weeks, recency weighting and 75% latest-level weight give timely adaptation with less influence from older reporting regimes; 35% trend retention limits extrapolation of short fluctuations. These structural settings are retained from the mounted prior, not copied forecast values.

For day `d` after the anchor, define `t=0.5+(d-0.5)/7`, `lambda=-log(0.8)`, and `H(t)=(1-exp(-lambda*t))/lambda`. The half-week offset places the historical weekly level at its midpoint. Trend retention 0.8 gradually damps the slope toward a stable reporting rate without forcing a trend reversal. The baseline rate is `exp(A-log(7)+g*H(t))`.

{coefficients}

For {p['final_paths']:,} paths and selected scale `s={cal['selected_scale']}`, the log daily rate is

`A-log(7)+g*H(t) + s*0.12*Z_level + s*0.10*H(t)*Z_slope + B_d`,

where `B_0=0` and each daily walk increment has SD `s*0.12/sqrt(7)`. Level and slope shocks persist across all horizons, and walk shocks propagate forward. Corresponding case/death shocks have correlation 0.65; the level, slope and walk shock families are independent of each other. These log-SD components represent initial reporting-level uncertainty, uncertain persistence and evolving future conditions. Their relative sizes and correlation are retained judgment parameters; the data are too thin to estimate them separately with confidence. Zero-centered log shocks, without a mean correction, give a right-skewed count distribution.

At each day and metric, draw a Gamma rate with shape `12/s²` and scale `rate/(12/s²)`, then a Poisson count. Shape 12 permits extra reporting variation. Observation draws are independent conditional on the latent paths. Cap daily deaths at cumulative cases after that day's case addition minus previous cumulative deaths; this enforces cumulative consistency without requiring daily deaths to be below daily cases. The cap affected **{d['simulation']['death_cap_path_days']:,} of {d['simulation']['total_path_days']:,} path-days**.

`extra_intervention_log_effect_per_week=0` means no separately identified national effect is added. Continuing response may help, and its observed effects are included in the fitted trend; uncertain coverage, relevance and timing do not support an additional coefficient. No separate turning point, infection multiplier, forecast spillover, or hidden-burden estimate is included.

For each path, `cumulative[m,h]=anchor[m]+sum(new[m,j], j<=h)`. Persistent shared shocks create dependence across horizons and metrics; estimated adjacent/distant horizon correlations are:

{correlations}

Quantiles are computed separately for new and cumulative paths with NumPy `inverted_cdf`, the order statistic at `ceil(N*p)`, for `p=0.05,0.10,…,0.95`. This gives nonnegative integer endpoints. Central X% uses quantiles `(50−X/2)%` and `(50+X/2)%`. Cumulative quantiles are not sums of new-count quantiles; only at +1 does exact anchor translation hold. Pathwise nonnegative increments guarantee cumulative marginal quantiles are non-decreasing across horizons.

**Calibration and limits.** Candidate weekly origins are Sundays from August 2 through October 11, matched to this run's 7/14/21/28-day geometry. Retained origins: {', '.join(cal['origins'])}. Skipped origins: {json.dumps(cal['skipped_origins'])}. August 2 starts a recent calibration window while still including the July reporting jump in early fits. Each origin uses only counts dated through that origin; targets require exact endpoints and must be observed by the final anchor. Missing targets are omitted, not interpolated. Recent origins: {', '.join(cal['recent_origins'])} (the latest three, chosen for a recent-regime check). There are {cv['all_new_n']} pooled new-count outcomes and {cv['all_cumulative_n']} cumulative outcomes; recent subsets each have {cv['recent_new_n']} outcomes.

For interval `[l,u]` with miscoverage `alpha`, `IS=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0)`. With nine central intervals, `WIS=(0.5*abs(y-median)+sum(alpha/2*IS))/9.5`. Each new-count score is divided by that metric's latest weekly increment at the origin. Scores are averaged with a six-week recency half-life within each metric/horizon cell, then the eight cell averages are averaged equally. This reduces domination by larger case counts and more numerous short horizons. Six weeks balances recent conditions and limited sample size.

Each scale uses {p['calibration_paths']:,} simulated paths per origin, with common origin-specific seeds. Selection requires at least 90% empirical central-90% coverage separately for new and cumulative counts, both pooled and recent. The inherited scale floor `s>=1` avoids narrowing on the strength of one resolved prospective target while reporting coverage remains incomplete. It is a conservative judgment, not a demonstrated optimal lower bound. Scales 0.5 and 0.75 are diagnostics only. Among eligible candidates, choose the lowest normalized WIS; if none qualify, generation stops. Selected scale: **{cal['selected_scale']}**.

{scores}

All requested levels are evaluated at the selected scale:

{coverages}

These are pseudo-retrospective checks using the currently revised series; historical real-time vintages are not mounted. Origins overlap, cases and deaths are correlated, and these observations are used in scale selection. There is no independent holdout claim. Four fitted weeks and this small dependent calibration sample cannot establish exact nominal coverage at every level, metric and horizon. The bands are empirically calibrated in the limited scale-selection sense described here and may be conservative due to the floor and coverage guards. They cannot guarantee coverage after a new reporting regime or major unobserved disruption.

**Mounted prior and what changed.** The available prior reasoning is `reasoning/2026-10-13_numbers-forecast-full.md` and its delivered forecast is `prior_forecasts/numbers/2026-10-13_full.csv`. Only its October 18 horizon has passed and has an exact observed endpoint. Its October 10 anchor was 8,978 cases and 4,336 deaths; therefore the observed eight-day new counts are 9,552−8,978=574 cases and 4,602−4,336=266 deaths.

{prior}

Cases were 77 above the prior median (15.49% of its new-count median), inside the central 60% and wider intervals but outside central 50%; deaths were 13 above (5.14%), inside central 20% and wider intervals but outside central 10%. The new and cumulative checks are exact translations at +1, not four independent observations. These errors favor updating the reporting level upward for cases, without inferring a sustained acceleration or changing the model from one resolved horizon. Deaths remain close to their prior path. No bias correction based on a single realization is fitted.

The model is refitted to the October 18 anchor and new weekly increments. The bridge changes from eight days to seven, calibration moves from Saturday to Sunday origins, and more resolved observations enter calibration. Structural trend damping, shock components, cross-metric correlation and uncertainty floor are retained; the uncertainty scale is selected again. Prior code was not mounted, so the generator is independently implemented from the documented model, with new seeds and larger simulation samples. Later prior horizons are not scored because they have not passed.

**Forecast and uncertainty.** The CSV includes all nine central intervals; a compact view is:

{forecasts}

All four new-count intervals are seven days. Persistent level and slope uncertainty plus accumulating process shocks widen later new-count uncertainty; cumulative uncertainty also grows as uncertain increments accumulate. The first interval explicitly includes the unobserved days between the anchor and issuance, rather than treating that reporting lag as zero. This forecasts reported confirmed counts only, not curve-shape change, spillover, or under-ascertainment.

**Reproduction and checks.** From `/work`, using Python {d['python']} and NumPy {d['numpy']}:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_10_20.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/validate_numbers_2026_10_20.py {d['diagnostics_path']}
```

Dependencies/cache are under `tmp/`. The generator chooses a shared next-free `_vN` suffix for CSV, Markdown and diagnostics on reruns, preserving existing outputs. Validation checks the exact header, 16 unique rows, all calendar and bridge definitions, nonnegative integers and ordered quantiles, cumulative anchors and monotonicity, exact +1 translation, and pathwise cumulative arithmetic and death bounds. The independent validator verifies recorded hashes and reproduces the final quantiles from the source fit and seed. Numerical coherence is distinct from predictive calibration.

Reference-series SHA-256: `{d['hashes']['data/processed/DRC_numerical_data_daily.csv']}`.

All named settings are below. The preceding model/calibration paragraphs document the rationale for each statistical judgment. `weekly_interval_days`, `horizon_count` and the missing-endpoint policy encode the target definition; the negative-increment policy rejects revisions rather than silently converting them into incident reports. Seeds/sample sizes and quantile method control reproducibility and integer precision, not disease behavior.

```json
{json.dumps(p, indent=2)}
```
'''
