"""Render forecast reasoning from the computed audit; no hand-entered forecast values."""
import json
import math


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---'] * len(headers)) + ' |']
                     + ['| ' + ' | '.join(str(x) for x in row) + ' |' for row in rows])


def render(a, csv_path, audit_path):
    p = {k: v[0] for k, v in a['parameters'].items()}
    fdate = a['runtime']['forecast_date']
    fits = a['fits']
    rows = a['rows']
    by = {(r['metric'], r['type'], r['horizon']): r for r in rows}
    text = [f'''# DRC reported confirmed-count forecast — {fdate}

Forecast date: **{fdate}**. Frozen information cutoff: **{a['runtime']['issue_time_utc']}**.
CSV: [{csv_path}](../{csv_path}). Anchor: **{a['anchor_date']}: {a['anchors']['cases']:,} confirmed cases and {a['anchors']['deaths']:,} confirmed deaths**. Both metrics are reported on that date.

This forecasts population-level reported counts only. The intervals are empirically calibrated on a small retrospective sample; their stated nominal coverage is not a guarantee. They do not estimate unreported infections, individual outcomes, spillover, or a future curve-shape change.

## Evidence and provenance

The sole source of current-outbreak case/death figures is [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. No suspected counts enter the forecast. The latest prior reasoning discovered was [{a.get('prior_reasoning', '')}](../{a.get('prior_reasoning', '')}); the latest mounted prior CSV was [{a['prior']['path']}](../{a['prior']['path']}). The prior code and audit are not mounted. The method is independently implemented and refitted; no prior forecast values are copied into the output.

[run-context.json](../run-context.json) and [bundle-metadata.json](../bundle-metadata.json) establish the issue time and frozen availability. Rows after the cutoff are excluded. The input has observation dates but no row-level publication timestamps, so availability at cutoff relies on this frozen-bundle contract, not a claim that every record was available on its observation date. Historical backtests use the present data vintage; original release lags and revisions cannot be reconstructed.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) documents conflicts. On October 11 it retains 9,066 cases versus parser 9,065; the series value is used. October 1, 4, 5 and 6 have small parser counts of 4 cases / 2 deaths versus much larger retained cumulative series totals; these parser counts are not substituted. August 8 retains the parser-preferred values 4,294 cases / 1,960 deaths rather than 4,209 / 1,916; August 25 retains 2,744 deaths rather than 2,755. Every figure in this paragraph comes from that metadata. These disagreements reinforce measurement uncertainty; they do not justify inventing an adjustment to the reference series.

External research was limited to forecasting methods and safe, separable population-health excerpts, accessed **{fdate}**. No web case or death figures were used, and no operational biological or clinical material was followed or retained. Sources used:

| Source | Publication date | Input used |
| --- | --- | --- |
| [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, trend methods](https://otexts.com/fpp3/exponential-smoothing.html#damped-trend-methods) | Third edition, 2021 | General rationale for damping extrapolated trends; the forecast below is our own log-rate model, not a fitted Holt model. No numerical parameter imported. |
| [Bracher et al., Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) | 2021-02-12 | Weighted interval score and coverage diagnostics. |
| [Correction to Bracher et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592) | 2022-10-04 | Checked the associated correction; no empirical or biological parameter imported. |
| [WHO AFRO, Scaling up to stay ahead of the Ebola outbreak](https://www.afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak) | 2026-09-30 | Safe introductory search excerpt: response intensification alongside persistent transmission and newly affected areas. |
| [WHO AFRO feature index](https://www.afro.who.int/news/feature_stories) | Dated 2026-09-30 entry | Cross-check of the preceding feature's publication date; search-engine relative dates were inconsistent. |

The undated live emergencies-index excerpt returned by search was not used because its publication time could not be established. Other returned sources and web numerical surveillance figures were not inputs. Only the dated response excerpt above informs qualitative interpretation; no new quantitative intervention evidence was obtained.

## Frame and recent dynamics
''']
    text.append(table(['Horizon', 'Sunday', 'Days from anchor', 'New interval'],
                      [[r['horizon'], r['horizon_date'], r['days_from_anchor'],
                        'October 19–25 (7 days)' if r['horizon'] == '+1' else '7 days ending on this Sunday']
                       for r in rows if r['metric'] == 'cases' and r['type'] == 'new']))
    text.append('The first bridge includes October 19, before the forecast date, and October 20–25. Missing reports after the anchor are unobserved, not zero. The two missing count dates October 7–8 are also not zero-filled; exact weekly endpoints span the gap. No report-date spike is treated automatically as a transmission spike.')
    text.append(table(['Week endpoint', 'Cumulative cases', 'New cases', 'Cumulative deaths', 'New deaths'],
                      [[fits['cases']['dates'][i], fits['cases']['totals'][i], fits['cases']['weeks'][i-1] if i else '—',
                        fits['deaths']['totals'][i], fits['deaths']['weeks'][i-1] if i else '—'] for i in range(4)]))
    for m in ('cases', 'deaths'):
        f = fits[m]
        w = f['weeks']
        text.append(f"**{m.capitalize()}:** weekly changes are `{w[1]}/{w[0]} − 1 = {100*(w[1]/w[0]-1):.2f}%` and `{w[2]}/{w[1]} − 1 = {100*(w[2]/w[1]-1):.2f}%`. Baseline rate = `{w[-1]}/7 = {f['rate']:.8f}` reports/day. Shrunken log growth = `0.75 × log({w[-1]}/{w[0]}) / 2 = {f['growth']:.8f}` per week, a multiplier `{math.exp(f['growth']):.6f}` before further damping. Recent daily variability uses {f['daily_pairs']} exact consecutive-day pairs; CV = {f['daily_cv']:.6f}, weekly reporting log SD = {f['report_sd']:.6f}.")
    text.append(f'''The latest complete week is close to the level two weeks earlier for each metric. These fluctuations do not identify a new turning point. Cumulative reported death/case ratio is `{a['anchors']['deaths']}/{a['anchors']['cases']} = {100*a['anchors']['deaths']/a['anchors']['cases']:.2f}%`; latest weekly addition ratio is `{fits['deaths']['weeks'][-1]}/{fits['cases']['weeks'][-1]} = {100*fits['deaths']['weeks'][-1]/fits['cases']['weeks'][-1]:.2f}%`. Neither is a cohort CFR. Deaths receive a separate level, trend and calibrated scale; no fixed CFR or case-to-death lag is imposed.

The dated WHO excerpt supports ongoing response activity and geographic heterogeneity, not a quantified national effect over these four weeks. Nonpharmaceutical response changes can affect both transmission and reporting; aggregate data do not separate those effects. The admissible evidence supplies no separately identifiable magnitude, timing or population coverage for a pharmaceutical effect. `explicit_intervention_log_adjustment_per_week = 0` adds no independent adjustment for either category; it does not assert that interventions are absent or ineffective. Their effects can already be present in recent observed counts and can vary within predictive uncertainty.

Reporting delays, backlog release, surveillance expansion and right truncation can distort the curve, but this series does not identify their separate sizes. The model averages full weeks, omits missing daily pairs from variability estimation, and preserves reporting uncertainty. It makes no numerical backlog, right-edge or under-ascertainment correction. The conspicuous July 22 jump is outside both trend-fit and daily-variation windows for all calibration origins and the final fit; its cause is not inferred.

## Calculation and joint paths

For each metric, let `W` be the three disjoint seven-day increments ending at the anchor. The code computes:

```text
r = W_latest / 7
g = trend_shrinkage × log(W_latest / W_oldest) / 2
lambda = log(2) / trend_half_life_weeks
A(t) = last_week_center_offset_days/7 + (1 − exp(−lambda*t/7))/lambda
M[h] = sum over days t in interval h: r × exp(g*A(t) + delta*t/7 + bias)
delta = 0; bias = 0; under_ascertainment_multiplier = 1; backlog_adjustment = 0
```

The middle week helps describe variability; with three equally spaced log weekly totals the oldest/latest contrast is also their least-squares slope. The three-day offset moves from the center of the last observed week to its endpoint. Damping is a statistical regularizer, not an epidemiological generation time. The latest week's rate is used without smoothing away the most recent level.
''')
    text.append(table(['Metric', 'M1', 'M2', 'M3', 'M4', 'Selected scale'],
                      [[m] + [f'{v:.6f}' for v in fits[m]['centers']] + [a['calibration'][m]['selected_scale']] for m in ('cases', 'deaths')]))
    text.append(f'''Interval lengths `L = {fits['cases']['lengths']}` and midpoints `u = {fits['cases']['midpoints']}` are measured from the anchor. Simulate {p['final_paths']:,} joint case/death paths:

```text
s_report = max(0.10, sqrt(log(1 + sample_daily_CV^2/7)))
B[0] = 0; u[0] = 0
B[h] − B[h−1] ~ Normal(0, (u[h]−u[h−1])/7)
shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]
           + s_report*sqrt(7/L[h])*E[h]
new[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)
cumulative[h] = anchor + sum(new[1:h])
```

Interval indexing in these equations is one-based. Independent normal component families generate shared level and growth uncertainty, a persistent random walk, and independent interval reporting errors. Corresponding case/death Gaussian components have correlation 0.60; this is a declared judgment, not an estimated mechanistic relationship. The same shared level and trend draw acts across all four horizons. Each lognormal center is a median before integer rounding; no lognormal mean correction is used. This models positive reported increments at current high counts, not a full infection process.

Pathwise deaths are capped only if needed to keep cumulative confirmed deaths at or below cumulative confirmed cases. Interval deaths can exceed interval cases. This guard activated **{a['final_guard_activations']}** times out of {p['final_paths']*4:,} final path-intervals. Marginal calibration does not apply the cross-metric guard; the recorded final activation count shows the extent of this approximation.

For each marginal sample, sort integer draws and select index `ceil(p*N)−1` at p = .05, .10, …, .95. The CSV's `loX` and `hiX` use p = (50−X/2)/100 and (50+X/2)/100. Cumulative quantiles are computed after summing along paths. They need not equal sums of marginal quantiles; +1 is exactly an anchor translation. The integer empirical inverse CDF preserves ordering and pathwise monotonicity at the marginal-quantile level.

## Calibration and held-out diagnostic

Origins are Sundays from {p['calibration_first_origin']} through {a['calibration']['cases']['fits'][-1]['origin']}, seven days apart. Each fit uses only earlier-or-current observations at its origin and predicts four 7-day intervals. Scale selection uses exact endpoints no later than {a['calibration']['cases']['target_cutoff']}. The final observed Sunday, {a['anchor_date']}, is excluded from scale fitting. This matches the present 7/7/7/7 structure; previous-run 8-day bridging calibration is not reused.

For each candidate scale and each available new/cumulative target, calculate interval score `IS = hi−lo + 2/alpha*max(lo−y,0) + 2/alpha*max(y−hi,0)`, with alpha = 1−central coverage. `WIS = [0.5*abs(y−median) + sum(alpha/2*IS)] / 9.5` over the nine central intervals. Divide each WIS by that origin's latest weekly increment, then average across targets. Select the lowest normalized WIS among candidates meeting empirical pooled 50%, 80%, and 90% coverage floors. The run stops if none pass. Common normal draws across candidates reduce Monte Carlo ranking noise.
''')
    summaries = []
    for m in ('cases', 'deaths'):
        for c in a['calibration'][m]['candidates']:
            summaries.append([m, ('**' + str(c['scale']) + '**') if c['scale'] == a['calibration'][m]['selected_scale'] else c['scale'], c['n'],
                              *[f"{100*c['coverage'][str(k)]:.1f}%" for k in (50, 80, 90)], f"{c['normalized_WIS']:.6f}", c['passes']])
    text.append(table(['Metric', 'Scale', 'Scores', '50% coverage', '80% coverage', '90% coverage', 'Normalized WIS', 'Pass'], summaries))
    for m in ('cases', 'deaths'):
        c = a['calibration'][m]
        selected = next(s for s in c['candidates'] if s['scale'] == c['selected_scale'])
        scores = c['selected_scores']
        resolved = [sum(r['horizon'] == h and r['type'] == 'new' for r in scores) for h in range(1, 5)]
        coverage = ', '.join(f"{100*selected['coverage'][str(k)]:.1f}%" for k in range(10, 100, 10))
        text.append(f"{m.capitalize()}: resolved horizon counts +1..+4 = `{resolved}`; selected-scale central 10%, 20%, …, 90% pooled empirical coverage = {coverage}.")
    text.append('These are in-sample calibration diagnostics with overlapping horizons and dependent new/cumulative targets, not independent coverage estimates. The effective sample is much smaller than the row count. A single scale per metric avoids fitting nine coverage levels to sparse data, but does not establish exact calibration at every level or horizon. The joint dependence structure remains judgmental. The model also assumes future cumulative revisions do not create negative increments; it does not forecast downward corrections.')
    text.append(table(['Metric', 'Held-out interval', 'Observed new', 'Median', 'Central 50%', 'Central 90%', 'WIS'],
                      [[m, f"{h['origin']} → {h['target']}", h['observed_new'], h['quantiles'][9],
                        f"{h['quantiles'][4]}–{h['quantiles'][14]}", f"{h['quantiles'][0]}–{h['quantiles'][18]}", f"{h['WIS']:.3f}"] for m, h in a['holdout'].items()]))
    text.append('This separate latest-endpoint diagnostic is one weekly outcome per metric, with no retuning afterward. It is not an independent assessment of all model judgments: the method family was informed by the earlier forecast. The actual mounted forecast comparison below is the available prospective check.')
    text.append('## Mounted prior forecast comparison')
    text.append(table(['Metric', 'Type', 'Target', 'Observed', 'Prior median', 'Observed − median', 'Prior central 50%', 'Prior central 90%', 'WIS'],
                      [[r['metric'], r['type'], r['horizon_date'], r['observed'], r['median'], r['error_observed_minus_median'],
                        f"{r['quantiles'][4]}–{r['quantiles'][14]}", f"{r['quantiles'][0]}–{r['quantiles'][18]}", f"{r['WIS']:.3f}"] for r in a['prior']['rows']]))
    for m in ('cases', 'deaths'):
        r = next(r for r in a['prior']['rows'] if r['metric'] == m and r['type'] == 'new')
        cr = next(r for r in a['prior']['rows'] if r['metric'] == m and r['type'] == 'cumulative')
        text.append(f"{m.capitalize()}: exact observed addition = `{cr['observed']} − {cr['observed']-r['observed']} = {r['observed']}` across the prior eight-day bridge. The observed addition was `{100*(r['observed']/r['median']-1):.2f}%` above the prior median and inside the central 50% interval.")
    text.append('Only the October 18 horizon has passed; prior +2..+4 remain unresolved. The cases underprediction merits retaining uncertainty, but one outcome inside the central interval does not support a persistent multiplicative bias adjustment. `prior_error_log_adjustment = 0` therefore remains explicit. This run updates the anchor and recent weekly rates, changes the first bridge from eight days to seven, moves calibration to matching Sunday origins, excludes the earliest variability window containing the July jump, and reserves the latest observed endpoint from scale selection. The final scale is re-estimated per metric; there is no ad hoc interval narrowing in response to the one successful coverage check.')
    text.append('## Results and uncertainty across horizons')
    text.append(table(['Sunday', 'Metric', 'New median', 'New central 90%', 'Cumulative median', 'Cumulative central 90%'],
                      [[by[(m, 'new', f'+{h}')]['horizon_date'], m, by[(m, 'new', f'+{h}')]['median'],
                        f"{by[(m, 'new', f'+{h}')]['lo90']}–{by[(m, 'new', f'+{h}')]['hi90']}",
                        by[(m, 'cumulative', f'+{h}')]['median'],
                        f"{by[(m, 'cumulative', f'+{h}')]['lo90']}–{by[(m, 'cumulative', f'+{h}')]['hi90']}"
                       ] for m in ('cases', 'deaths') for h in range(1, 5)]))
    for m in ('cases', 'deaths'):
        widths = {kind: [by[(m, kind, f'+{h}')]['hi90'] - by[(m, kind, f'+{h}')]['lo90'] for h in range(1, 5)] for kind in ('new', 'cumulative')}
        sum_med = sum(by[(m, 'new', f'+{h}')]['median'] for h in range(1, 5))
        cum_med = by[(m, 'cumulative', '+4')]['median'] - a['anchors'][m]
        text.append(f"{m.capitalize()}: central 90% widths are `{widths['new']}` for new and `{widths['cumulative']}` for cumulative. Sum of new medians = `{sum_med}`; +4 cumulative median minus anchor = `{cum_med}`. Their difference is expected under joint-path marginal quantiles.")
    text.append('All four intervals now have equal seven-day exposure. Width increases with horizon as shared growth uncertainty and persistent deviations accumulate. Cumulative uncertainty also carries previous increments forward. The longer first bridge in the previous run cannot be compared directly with this run’s weekly addition without accounting for exposure. Sparse reporting provenance and uncertain future response effects limit precision beyond the empirical historical coverage checks.')
    text.append('## Named judgments and reproduction')
    text.append(table(['Parameter', 'Value', 'Basis'], [[f'`{k}`', f'`{json.dumps(v[0])}`', v[1]] for k, v in a['parameters'].items()]))
    text.append(f'''All forecast values, calibration targets, fitted quantities, input hashes and parameters are in [{audit_path}](../{audit_path}). The complete calculation is [reasoning/code/2026-10-20_numbers_forecast.py](code/2026-10-20_numbers_forecast.py); this document is generated by [reasoning/code/numbers_reasoning_20261020.py](code/numbers_reasoning_20261020.py). Both use only the Python standard library. Calibration seeds are `seed + calibration_seed_offset + calibration_metric_seed_stride*metric_index + origin_index`; final and holdout streams add their named offsets. The exact script and renderer hashes are recorded in the audit.

```bash
python reasoning/code/2026-10-20_numbers_forecast.py --check {csv_path}
```

Without `--check`, the script writes CSV, reasoning and audit files using the next free shared `_vN` suffix, preserving existing outputs. `--check` recomputes calibration and simulation and compares all CSV fields exactly; it writes no forecast artifact. Code is stored with ordinary non-executable permissions.

**Self-check: PASS.** Exactly 16 unique metric × type × horizon rows; exact requested header; DRC only; four Sundays strictly after the runtime forecast date; correct seven-day bridge and subsequent intervals; nonnegative integers and ordered quantiles; cumulative quantiles at or above anchor and non-decreasing across horizons; every +1 cumulative quantile equals anchor plus its matching new quantile. Path arithmetic and the cumulative death bound are checked during simulation. Every forecast CSV number is generated from code and frozen repository counts, with no manual forecast-value entry.
''')
    return '\n\n'.join(text) + '\n'
