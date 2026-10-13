"""Render the forecast audit trail from computed diagnostics."""
import json
import math
from pathlib import Path


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows])


def write_report(d):
    p=d['parameters'];f=d['fit'];cal=d['calibration'];sim=d['simulation'];anchor=d['anchor']
    selected=next(c for c in cal['candidates'] if c['scale']==cal['selected_scale'])
    weekly=table(['Week ending','New confirmed cases','New confirmed deaths','Death/case increment ratio'],
        [[day,w[0],w[1],f'{100*w[1]/w[0]:.2f}%'] for day,w in zip(f['endpoints'][1:],f['weekly'])])
    fit_table=table(['Metric','WLS weekly level exp(a)','Blended weekly level exp(A)','Raw log slope/week','Shrunk log slope/week','No-noise interval totals +1…+4'],
        [[m,f'{math.exp(f["a"][i]):.6f}',f'{math.exp(f["A"][i]):.6f}',f'{f["b"][i]:.9f}',f'{f["g"][i]:.9f}',', '.join(f'{x:.3f}' for x in sim['deterministic_interval_totals'][i])] for i,m in enumerate(['cases','deaths'])])
    calibration_table=table(['Scale','Normalized new-count WIS','All new 90%','All cumulative 90%','Recent new 90%','Recent cumulative 90%','Eligible'],
        [[c['scale'],f'{c["objective"]:.6f}']+[f'{100*c["coverage"][key]["levels"]["90"]:.1f}%' for key in ['all_new','all_cumulative','recent_new','recent_cumulative']]+[c['eligible']] for c in cal['candidates']])
    coverage_table=table(['Central interval','All new','All cumulative','Recent new','Recent cumulative'],
        [[f'{width}%']+[f'{100*selected["coverage"][key]["levels"][str(width)]:.1f}%' for key in ['all_new','all_cumulative','recent_new','recent_cumulative']] for width in range(10,100,10)])
    prior_table=table(['Prior CSV','Metric','Oct 11 median (9 days)','Observed through Oct 10 (8 days)','8/9 × median: diagnostic only'],
        [[Path(r['file']).name,r['metric'],r['prior_median'],r['observed_increment'],f'{r["partial_constant_rate_reference"]:.2f}'] for r in d['prior_comparison']])
    summary=table(['Metric','Type','Sunday','Median','Central 90% interval'],
        [[r['metric'],r['type'],r['horizon_date'],r['median'],f'{r["lo90"]}–{r["hi90"]}'] for r in d['rows']])
    correlations=table(['Metric','Corr(new +1,+2)','Corr(new +1,+4)'],
        [[m,f'{c[0][1]:.3f}',f'{c[0][3]:.3f}'] for m,c in sim['new_horizon_correlations'].items()])
    metadata=json.loads(Path('data/processed/DRC_numerical_data_daily_metadata.json').read_text())
    conflicts=[]
    for conflict in metadata['github_parser_conflicts']:
        for x in conflict['differences']:
            if x['column'] in ['national_cumulative_confirmed_cases','national_cumulative_confirmed_deaths']:
                conflicts.append([conflict['date'],x['column'].removeprefix('national_cumulative_confirmed_'),x['github_value'],x['parser_value'],x['resolution']])
    conflicts_table=table(['Date','Metric','GitHub field','Parser field','Metadata resolution'],conflicts)
    history=[]
    for group in ['context','spread','npi','pharma']:
        file=Path(f'data/{group}-summaries/{group}_summary.json')
        records=json.loads(file.read_text())
        # Only provenance metadata is used here, never operational descriptions.
        dates=[h['date_report'] for r in records for h in r.get('report_history',[]) if isinstance(h.get('date_report'),str)]
        history.append([str(file),len(records),max(dates)])
    history_table=table(['Latest consolidated summary','Entries','Latest source publication date'],history)
    forecast_date=d['context']['forecast_date']; ad=d['anchor_date']; dates=d['horizon_dates']
    w=f['weekly'];v=f['values']
    report=f'''**DRC reported confirmed-count forecast — {forecast_date}**

CSV: `{d['csv_path']}`. This forecasts reported confirmed cases and reported confirmed deaths separately, with new and cumulative counts at each of four Sundays. Forecast date is **{forecast_date}**, and the frozen information cutoff is **{d['context']['issue_time_utc']}**, from `run-context.json` and `bundle-metadata.json`. All outbreak count inputs come exclusively from the frozen repository's `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.

The common anchor is **{ad}: {anchor[0]:,} confirmed cases and {anchor[1]:,} confirmed deaths**. Both metrics were reported on that date; there is no metric-specific stale anchor. The next four Sundays strictly after the forecast date are **{', '.join(dates)}**, at **{', '.join(map(str,d['days_from_anchor']))} days from anchor**. New +1 covers October 11–18 inclusive, an **eight-day bridge**, including unobserved days before issuance. New +2, +3 and +4 cover October 19–25, October 26–November 1 and November 2–8, respectively, each seven days. Missing October 7–8 confirmed counts and the gap after October 10 are not zero counts.

**Evidence and provenance.** Directory discovery found the following newest consolidated summaries. The dated September 26/28 processing-run JSON files are older than their consolidated histories. All used histories were published on or before October 11, before the cutoff; undated claims were not treated as new evidence.

{history_table}

Only separable population surveillance, geographical activity, coverage and public-response information was used. No operational biological or clinical material was extracted as evidence, used as a parameter, or reproduced in this artifact. Array indices below are zero-based.

- `data/context-summaries/context_summary.json`, entries 134 and 252: October 10 community-alert reporting in North Kivu remained below expected levels, and Ituri community-engagement reporting covered 11 of 28 health zones (39.3%). Entry 298 records a missing service-continuity report in Bas-Uele that day. These indicate uneven visibility; community-engagement coverage is not a case ascertainment rate.
- `data/spread-summaries/spread_summary.json`, entries 0, 1 and 8: DRC, Ituri and North Kivu remain marked active with latest confirmed activity dated October 10. This supports continued national reporting. Regional figures are not summed or substituted for the national reference series. No other country's counts enter the model.
- `data/npi-summaries/npi_summary.json`, entry 3: contact-follow-up coverage is reported as 83.1% nationally on October 9 and 81.0% in reporting provinces on October 10. The October 10 denominator excludes Ituri and differs from the previous day's coverage, so the percentages are not interpreted as a like-for-like deterioration or used as numerical effects. Entries 24 and 82 describe continuing community communications in Ituri with incomplete geographical reporting.
- `data/pharma-summaries/pharma_summary.json`, entry 67: October 8 population-level reporting describes vaccination coverage of 11.4% of the targeted frontline population in Bas-Uele, along with supply interruptions elsewhere. Entry 111 describes a campaign launched October 8 in Haut-Uele, while entries 112–115 record uneven facility-staff coverage through October 10. Vaccine identity, relevant effectiveness and timing are insufficiently established in the selected population-level summaries to quantify a national reduction over the four forecast intervals. Context entry 274 also records a vaccination funding constraint on October 2. These are signs of ongoing, uneven response, not evidence for a separately identifiable national effect.

The principal repository source histories identify INSP reports for October 8–10, published October 9–11. Provenance URLs (not opened for outbreak counts) include [INSP SitRep 149, activity date October 10, published October 11, 2026](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/) and its [October 10 report](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf). The numerical metadata identifies October 10 as an INSP fallback extending the national source series past October 9. The underlying [national case-series URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national death-series URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) document origin only and were not fetched. Publication dates come from repository histories; the metadata's top-level July `checked_at` timestamp is stale and does not set the cutoff.

The following count disagreements are explicitly recorded in `data/processed/DRC_numerical_data_daily_metadata.json`. The retained DRC series governs throughout; no web figure or alternative metadata field overrides it. Values of 4 and 2 in the October parser fields conflict with cumulative totals and are not credible replacements. The summaries' partial regional coverage also prevents independent reconciliation to a national count.

{conflicts_table}

The sole external methodological reference is [Bracher et al., *Evaluating epidemic forecasts in an interval format*, February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), and its [October 5, 2022 correction](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592), consulted via bounded web search on October 13, 2026. These pre-cutoff publications support use of weighted interval score (WIS) and central predictive intervals; no current-outbreak web figures or biological parameters enter the forecast. The model specification and judgment parameters are the forecaster's, not claims made by that paper.

**Recent dynamics and death reasoning.** Weekly increments use exact seven-day cumulative endpoints. This aggregates across the October 7–8 missing observations without assigning report counts to those days.

{weekly}

The latest weekly case increase is {v[-1][0]} − {v[-2][0]} = **{w[-1][0]}**, or {w[-1][0]/7:.3f} reported cases/day; the death increase is {v[-1][1]} − {v[-2][1]} = **{w[-1][1]}**, or {w[-1][1]/7:.3f} reported deaths/day. Compared with the previous week, these change by **{100*(w[-1][0]/w[-2][0]-1):.2f}%** and **{100*(w[-1][1]/w[-2][1]-1):.2f}%**, respectively. The four-week sequence supports a broadly stable current reporting level after a dip and rebound; it does not establish a new sustained change. Between October 6 and 9, the series rises from 8,728 to 8,914 cases and from 4,205 to 4,315 deaths, increases of 186 and 110 across three days, not single-day incidence. October 10 adds 64 cases and 21 deaths. Earlier, July 22 adds 369 cases and 236 deaths, illustrating that large report jumps occur. No known backlog size or scheduled release is inferred from these changes.

The anchor death/case ratio is {anchor[1]}/{anchor[0]} = **{100*anchor[1]/anchor[0]:.2f}%**; the latest weekly increment ratio is {w[-1][1]}/{w[-1][0]} = **{100*w[-1][1]/w[-1][0]:.2f}%**. Neither is a cohort fatality probability. Deaths have their own fitted reporting level, slope and observation draws; they are not a fixed fraction of forecast cases. The aggregate reported series does not identify a defensible outcome-delay distribution, an onset-time correction, or a separate pharmaceutical mortality effect. Weekly fitting reduces daily noise but cannot resolve reporting delays, changes in confirmation volume or right-truncation. These are represented as reporting-rate uncertainty, not corrected into estimated unreported burden.

**Method: one joint predictive distribution.** The generating code is `{d['code_path']}`; the report renderer is `reasoning/code/write_numbers_report_2026_10_13.py`. For each metric, fit `log(W_j) = a + b*x_j` to four weekly increments, with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. Let `xbar=sum(w*x)/sum(w)`, `ybar=sum(w*log(W))/sum(w)`, `b=sum(w*(x-xbar)*(log(W)-ybar))/sum(w*(x-xbar)^2)` and `a=ybar-b*xbar`.

The fitted weekly log level is `A=0.25*a+0.75*log(W_latest)` and the projected log trend is `g=0.35*b`. These are retained structural choices from the previous forecast: four weeks and recency weighting follow current dynamics while limiting sensitivity to day-level batches; the 75% latest-week level weight adapts to recent reports; 35% slope retention avoids extrapolating a short-lived dip or rebound too strongly. They are judgments, not estimated intervention effects. The updated data and partial prior diagnostic do not justify another structural change.

For day `d` after the anchor, set `t=0.5+(d-0.5)/7`, `lambda=-log(0.80)` and `H(t)=(1-exp(-lambda*t))/lambda`. The half-week offset treats the last observed weekly count as a period ending at the anchor, and 0.80 trend retention gradually damps extrapolation without imposing a future turning date. The deterministic daily reporting rate is `exp(A-log(7)+g*H(t))`.

{fit_table}

The deterministic totals explain the projection; they are not the predictive medians. For {p['final_paths']:,} paths, with calibrated scale `s={cal['selected_scale']}`, the stochastic daily rate is

`log(rate_d) = A-log(7)+g*H(t) + s*0.12*Z_level + s*0.10*H(t)*Z_slope + B_d`,

where the path-level level and slope shocks are standard normal, and `B_0=0` with daily independent increments of standard deviation `s*0.12/sqrt(7)`. Corresponding case/death shocks have correlation 0.65, representing shared reporting conditions. Separate shock families are independent. The correlation is a retained judgment and cannot be identified precisely from this series. Level SD 0.12, weekly slope SD 0.10 and process SD 0.12 per square-root week allow uncertain initial reporting rate, persistence and future conditions; calibration rescales them jointly. The log shocks are zero-centered without a lognormal mean correction, producing right-skewed counts.

Given each daily rate, draw a Gamma random rate with shape `12/s²` and scale `rate/(12/s²)`, then a Poisson count from that rate, independently conditional on the latent case/death paths. Base shape 12 allows extra daily reporting variation and is another retained judgment. Daily deaths are capped at cumulative cases after that day's case addition minus previous cumulative deaths, preserving logical count bounds. The cap affected **{sim['capped_path_days']:,} of {sim['path_days']:,} path-days**. There is no daily requirement that new deaths be less than new cases, since deaths can refer to earlier reports.

`extra_intervention_log_effect_per_week=0` adds no identifiable national effect beyond the dynamics already present in reported counts. It does not exclude benefits of ongoing response. The coverage and supply evidence supports retaining uncertainty, not inventing effectiveness coefficients or a turning point. There is no independent reporting-backlog amount, ascertainment multiplier or clinical parameter.

On every path, `cumulative[m,h]=anchor[m]+sum(new[m,j],j<=h)`. Level and slope shocks persist across all four horizons, while the random walk transmits new shocks forward. Observational variation is conditionally independent. Sample new-count correlations are:

{correlations}

Marginal quantiles are taken separately from new and cumulative paths. They are never obtained by adding marginal weekly quantiles. Quantiles use NumPy `inverted_cdf`, namely the order statistic at `ceil(N*p)` for `p=0.05,0.10,…,0.95`. This gives integer endpoints; central interval X has percentiles `50-X/2` and `50+X/2`. At +1 only, every cumulative quantile equals the anchor plus the matching new quantile. Nonnegative path increments ensure cumulative quantiles cannot decrease across horizons.

**Calibration and limitations.** Candidate Saturday origins run from {p['calibration_first_origin']} through {p['calibration_last_origin']}, with exactly the present 8/15/22/29-day geometry. Retained origins: {', '.join(cal['origins'])}. Skipped origins: {json.dumps(cal['skipped_origins'])}. August 1 starts a recent calibration window after the most irregular early reporting period, while retaining the July reporting jump in the earliest fitting windows. September 26 is the latest Saturday with an observed eight-day Sunday target; the October 3 origin would require the missing October 11 outcome. These window limits are explicit design choices. Fits use only observations dated through each origin, and targets require exact observed endpoints. Missing endpoints are skipped, not interpolated. Only targets available by the cutoff are evaluated. The two recent calibration origins are September 19 and 26; they are part of scale selection, not an independent holdout.

For interval `[l,u]` at miscoverage alpha, `IS=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0)`. With nine intervals, `WIS=(0.5*abs(y-median)+sum((alpha/2)*IS))/9.5`. Divide each new-count WIS by its origin's latest weekly increment. Within each metric/horizon cell, average using a six-week recency half-life, then average the eight cells equally. This avoids dominance by larger case counts and more numerous short-horizon outcomes. The six-week half-life balances recent reporting conditions against the need to retain several historical origins; it is a retained judgment, not a fitted biological parameter. Calibration uses {p['calibration_paths']:,} simulated paths per origin and candidate scale with fixed origin-specific seeds.

Eligibility requires at least 90% observed coverage of the central 90% interval separately for new and cumulative counts, both pooled and in the recent subset. A retained uncertainty floor `s>=1` prevents narrowing below the delivered prior's scale while its first full target remains unavailable and current reporting has gaps. This is a conservative judgment, not an empirical optimum or a guarantee of calibration. The 0.5 and 0.75 scales are shown diagnostically but cannot be selected. Among eligible scales select minimum normalized WIS; if none qualify, the code stops. Selected scale: **{cal['selected_scale']}**.

{calibration_table}

The selected scale has {selected['coverage']['all_new']['n']} pooled new and {selected['coverage']['all_cumulative']['n']} pooled cumulative metric/horizon outcomes; the recent subset has {selected['coverage']['recent_new']['n']} and {selected['coverage']['recent_cumulative']['n']}, respectively. Coverage at all nine requested levels is:

{coverage_table}

These are pseudo-retrospective diagnostics using the present revised series, not real-time data vintages. Origins and outcomes overlap; cases and deaths are correlated, and recent outcomes also select the scale. Structural choices come from the prior forecast rather than a pre-specified independent validation exercise. The floor and coverage guards may make bands conservative. Nine probability levels cannot be separately established as calibrated from this small, dependent sample. The intervals are empirically checked and calibrated in the limited scale-selection sense above; reliable nominal coverage across every future regime, metric and horizon cannot be claimed. No apparent narrow-band coverage result is treated as independent validation.

**Mounted prior comparison.** The latest mounted reasoning, `reasoning/2026-10-06_numbers-forecast-full_v2.md`, identifies `prior_forecasts/numbers/2026-10-06_full_v2.csv` as the delivered prior. The unsuffixed draft was also inspected. The October 11 target has passed by issuance, but the present reference series ends October 10, so no prior Sunday target has a fully observed outcome. Consequently no complete-target error, WIS or interval hit/miss is assigned. The eight-day partial diagnostic is:

{prior_table}

For the delivered v2 prior, the remaining additions needed to reach its nine-day medians after October 10 would be **18 cases and 22 deaths**: 554−536 and 278−256. The observed eight-day case increase of 536 is somewhat above the simple 8/9 constant-rate diagnostic of 492.44; the death increase of 256 is close to 247.11. Scaling a median by time is not a valid probabilistic partial-interval forecast and does not prove the prior missed. These diagnostics support refitting the level to the new anchor while retaining the cautious trend damping and uncertainty floor, rather than tightening uncertainty or introducing a new structural trend. The bridge changes from nine to eight days, weekly calibration is realigned to Saturday origins, and scale selection is rerun. Prior code was not mounted, so this implementation is independently written from the documented statistical specification.

**Forecast and uncertainty.** All nine intervals are in the labelled CSV; selected values are:

{summary}

The first new-count interval is eight days and later intervals are seven, so a smaller later new total need not indicate a falling daily rate. Persistent rate and trend uncertainty, additional process shocks and accumulation generally widen relative uncertainty in later new counts and absolute uncertainty in cumulative counts. The distribution forecasts reported counts only. It neither estimates hidden infections nor produces a spillover or curve-change forecast. The available aggregate data are too thin to separate reporting artifacts from transmission changes or quantify independent national intervention effects.

**Reproduction and checks.** Run from `/work`:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_10_13.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/validate_numbers_2026_10_13.py {d['diagnostics_path']}
```

Runtime: Python {d['environment']['python']}, NumPy {d['environment']['numpy']}. Dependencies and caches are below `tmp/`. The generator chooses a shared next-free `_vN` suffix for CSV, reasoning and diagnostics on reruns. The diagnostics `{d['diagnostics_path']}` contain exact coefficients, calibration targets and quantiles, selection results, path correlations, all final CSV rows, named parameters and provenance hashes. Every CSV value follows from `load_data` → `fit` → `simulate` → `quantiles` → `rows_from_paths` with the recorded seed. No forecast value is manually entered.

The generator checks nonnegative integer counts, the exact header, 16 unique rows, calendar/bridge definitions, ordered quantiles, cumulative lower bounds and monotonicity, exact +1 translation, pathwise cumulative identities and cumulative deaths no greater than cases. The standalone validator additionally checks source/code/CSV hashes and reproduces all final quantiles from the seed and stored fit. These establish numerical coherence, not perfect predictive calibration.

Reference-series SHA-256: `{d['hashes']['data/processed/DRC_numerical_data_daily.csv']}`.

All judgments and numerical settings are named below. Window, recency and trend settings follow the prior's cautious short-window specification; uncertainty components and cross-metric dependence are retained baseline judgments; only the scale is selected on the available rolling calibration. Seeds and sample sizes control reproducibility and simulation precision, not epidemiological assumptions. Missing endpoints are omitted and negative revisions would stop a fit rather than silently converting them into incidence.

```json
{json.dumps(p,indent=2)}
```
'''
    Path(d['report_path']).write_text(report)


if __name__=='__main__':
    import sys
    write_report(json.loads(Path(sys.argv[1]).read_text()))
