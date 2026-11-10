# DRC reported confirmed counts — 10 November 2026

CSV: `{{CSV}}`. Generator: `reasoning/code/numbers_forecast_2026_11_10.py`.
Numerical diagnostics and every retrospective scoring record: `{{DIAG}}`.
Independent output checker: `reasoning/code/validate_numbers_forecast_2026_11_10.py`.
This template is `reasoning/code/numbers_reasoning_2026_11_10_template.md`.

Forecast date **2026-11-10** and information cutoff **2026-11-10T06:09:12Z** come from the pipeline contract. The forecast concerns reported national confirmed cases and confirmed deaths only. It does not estimate infections, ascertainment, spillover or the probability of a curve-shape change.

## Evidence and provenance

The sole source of outbreak count inputs is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. All arithmetic, training, evaluation and anchors use these columns. Its companion `DRC_numerical_data_daily_metadata.json` supplies provenance and discrepancy information. The latest observation is **7 November**, attributed to [INSP SitRep 177](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/), published **8 November 2026**, as recorded in the local report histories. This URL was obtained from the repository and was not fetched. No current-outbreak counts were taken from the web.

Directory discovery identified consolidated `context_summary.json`, `spread_summary.json`, `npi_summary.json` and `pharma_summary.json` in the four respective `data/*-summaries/` directories as the newest summaries. Each has dated report histories through **8 November 2026**; September run logs are older. Null history dates were excluded when identifying the latest publication. Only separable population-level surveillance, access, community outreach and intervention-coverage findings were used. No operational biological or clinical information contributes to this forecast. Selected findings are all published before the cutoff; the metadata's older `checked_at` is not treated as a reliable latest-information timestamp. The frozen input contract and dated report histories establish eligibility.

Relevant evidence (zero-based entry indices):

- Context entry **18**, corroborated by NPI entry **3**, reports falling contact follow-up: 84.0% on 1 November, 75.4% on 6 November and 69.8% on 7 November. The latest report also records missing data from South Ubangi and insecurity-related unavailability in Bafwasende. These findings motivate additional uncertainty; they are not converted into an ascertainment multiplier. Source: SitRep 177, activity 7 November, publication 8 November, URL above.
- Context entry **19** records point-of-entry/control reporting completeness of 84.1% on 5 November, with uneven provincial coverage. NPI entry **24** records continuing community outreach on that date. Source: [INSP SitRep 175](https://insp.cd/sitrep-n175-mve-bdbv-05-11-2026/), publication 6 November 2026; local histories identify `2026-11-05_INSP_report.pdf`. These measures concern distinct surveillance activities and are not denominators for national confirmed-count adjustments.
- Spread entries **0, 38 and 59** record continuing national activity, renewed reporting in Fataki after a period without reports, and continuing reporting in Kalunguta on 7 November (SitRep 177, publication 8 November). They inform uncertainty about a sustained decline; no local count is substituted for the national reference series.
- Pharma entry **66** records ongoing vaccination and partial coverage in North Kivu; entry **67** reports heterogeneous coverage and inconsistent denominators in Tshopo, with some reported local percentages exceeding 100%. The latter's newest history cites [INSP SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), activity 6 November, publication 7 November 2026. These coverage summaries establish ongoing response activity, but do not establish an effective nationwide coverage fraction, effect magnitude or effect onset within this forecast window. Potential benefits may already contribute to the fitted reported trend. No additional numerical effect is imposed; uncertainty permits better or worse net reporting trajectories. This is an assessment of insufficient effect-identification evidence, not an assumption of no benefit.

The additional INSP links above identify local report provenance; they were not opened. Historical background was limited to a methods reference: Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, third edition (2021), [damped trend methods](https://otexts.com/fpp3/exponential-smoothing.html) and [rolling-origin evaluation and distributional scores](https://otexts.com/fpp3/toolbox.html), accessed **2026-11-10**. Only longstanding methods published before the cutoff were used. These sources motivate moderating extrapolated trends and evaluating past-only fits; they supply no outbreak figures, biological parameters or numerical model settings. The simulation is a custom reported-count model, not the textbook ETS model.

## Anchor, calendar and reporting artifacts

The common anchor is **2026-11-07: 10,920 confirmed cases and 5,323 confirmed deaths**. Both metrics are reported that day; neither has a stale separate anchor.

| Horizon | Sunday | Days from anchor | New-count reporting interval |
|---|---|---:|---|
| +1 | 2026-11-15 | 8 | 8–15 November inclusive, eight days |
| +2 | 2026-11-22 | 15 | 16–22 November inclusive, seven days |
| +3 | 2026-11-29 | 22 | 23–29 November inclusive, seven days |
| +4 | 2026-12-06 | 29 | 30 November–6 December inclusive, seven days |

The bridge includes days already elapsed at issue time but absent from the frozen series. No zero counts are assigned to those days. Missing confirmed observations on 7–8 October and the absent 2 November row are not zero; exact observed weekly endpoints avoid attributing a multi-day catch-up report to a single day. No strong isolated weekly backlog jump is visible in the fitting window. Reporting-delay distributions, backlog sizes and changing detection intensity cannot be separately identified from these aggregate data; no invented correction is applied.

The current metadata reports a 30 October death discrepancy: the reference value is **5,058**, whereas the parser alternative is **5,372**. The reference value is retained. Unlike the mounted prior's description of its earlier vintage, this field is now populated. A 6 November case discrepancy is **10,878** in the reference versus **10,879** in the parser; the reference is retained. Metadata also records older large parser discrepancies on 1, 4, 5 and 6 October. None overrides the required CSV. Numerical model inputs never come from qualitative summary counts. There is no complete vintage archive to distinguish later corrections from original reports; retrospective evaluation therefore has revision-related limitations.

## Growth and death arithmetic

Four complete seven-day increments ending at the anchor are fitted:

{{WEEKS}}

Latest cases changed by `(453/503 - 1) × 100 = -9.94%`; latest deaths by `(220/262 - 1) × 100 = -16.03%`. Four-week increases are `10,920 - 8,978 = 1,942` cases and `5,323 - 4,336 = 987` deaths. The latest death/case increment ratio is `220/453 = 0.486`, compared with `987/1,942 = 0.508` across four weeks. These are reporting ratios, not individual fatality probabilities. Deaths receive a separate fitted level and trend; no CFR multiplier or outcome-delay assumption enters the forecast.

The recent easing supports a modest downward central tendency after refitting. It does not establish a persistent turning point: surveillance follow-up has also deteriorated and reported activity continues. The model estimates its slope from the data, dampens its extrapolation and does not impose a date on which that slope changes sign.

For each metric, weighted least squares fits `log(W_j) = a + b*x_j` to weekly increments with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. Set `A=0.25*a+0.75*log(W_latest)` and `g=0.30*b`:

{{FIT}}

At future day `d=1,...,29`, use `t=(d-0.5)/7`, `lambda=-log(0.80)` and `H(t)=(1-exp(-lambda*t))/lambda`. Conditional daily rates and counts follow:

```
log(rate[m,d]) = A[m] - log(7) + g[m]*H(t)
                + extra_intervention_log_effect_per_week*t
                + s*0.13*Zlevel[m] + s*0.10*H(t)*Zslope[m]
                + Walk[m,d]
Walk daily increment = s*0.12/sqrt(7) * Zwalk[m,d]
daily intensity ~ Gamma(shape=12/s**2, scale=rate/(12/s**2))
daily reported increment ~ Poisson(daily intensity)
```

`Zlevel`, `Zslope` and daily `Zwalk` families are mutually independent standard Gaussian pairs with case/death correlation **0.65** within each pair. Level and slope shocks persist over all horizons; the walk accumulates. Conditional Gamma/Poisson reporting draws are independent across days and metrics. Thus both metrics share plausible epidemic/reporting pressures without a fixed proportional relation. Lognormal mixing makes rates asymmetric; the deterministic rate is not asserted to equal the marginal count median.

The fitted retrospective uncertainty scale is **{{BASE}}**. A named judgmental multiplier of **1.15** allows for the latest deterioration in surveillance and the prior's limited central-interval coverage evidence, giving final `s={{SCALE}}`. This modest increment is a sensitivity allowance, not a measured causal relationship between follow-up and forecast error. It increases level, slope and process standard deviations and Gamma extra-Poisson variation. No point estimate is adjusted for hidden infections.

Daily deaths are capped only if they would make cumulative confirmed deaths exceed cumulative confirmed cases. This constraint affected **{{CAP}} path-days**. All increments are non-negative integers. On every path, daily counts are aggregated into **8/7/7/7-day** intervals and `cumulative[h] = anchor + sum(new[0:h+1])`. Each reported quantile is an inverse-empirical-CDF order statistic from **250,000** joint paths with seed **20261110**. Quantile probabilities are 5%, 10%, ..., 95%; central widths map to `(50-width/2)%` and `(50+width/2)%`. Quantiles are not added to construct later cumulative quantiles. At +1, exact translation by the anchor holds for all 19 quantiles.

## Calibration and explicit judgments

Every numerical modeling choice is in the parameter dictionary below. Four weekly observations, recency weights 1–4, latest-week log-level weight 0.75, trend retention 0.30 and damping 0.80 favor stable local extrapolation of a thin, revised series. Base log-level SD 0.13, slope SD 0.10, weekly process SD 0.12 and Gamma shape 12 encode uncertain levels, persistence and noisy reporting; they are judgments inherited as a model structure from the prior, then refitted and empirically tuned. Cross-metric correlation 0.65 is judgmental and not well identified. The intervention coefficient is zero for lack of identifiable additional effect. The 1.15 context multiplier reflects the specific new surveillance concern described above. There are no imported biological numerical assumptions.

The common base scale minimizes mean normalized weighted interval score (WIS) over candidates 0.75, 1, 1.25, 1.5 and 2, using 20,000 paths per origin. The minimum candidate 0.75 is a judgmental uncertainty floor: smooth processed data should not remove reporting uncertainty. Calibration origins are 1, 8, 15 and 22 August. Every origin fit uses only its preceding four weekly increments. Targets use the exact 8/15/22/29-day geometry and all end by 20 September. Missing endpoints are omitted; no imputation is used. WIS for each row is

`(0.5*abs(y-median) + sum(alpha/2 * IS_alpha)) / 9.5`,

where `alpha=1-width/100`, and `IS_alpha = hi-lo + 2/alpha*max(lo-y,0) + 2/alpha*max(y-hi,0)`. Normalization is by the origin's latest weekly increment times the relevant exposure divided by seven; cumulative rows use total exposure. Metrics, types and horizons then have equal weight. This score balances sharpness and coverage, but does not guarantee exact coverage at each nominal level.

{{CAL}}

Later-origin evaluation uses 26 September and 3, 10, 17 and 24 October, 40,000 paths per origin, and only available target endpoints through 7 November. The earliest later target is 4 October, after the latest calibration target. There are **{{NVALID}}** scored metric/type/horizon rows. Both the chosen base scale and the delivered 1.15 inflation are evaluated:

{{VALID}}

These are retrospective checks on the frozen current series, not a real-time vintage backtest. Outcomes overlap and new/cumulative scores are dependent. The base scale is selected only on the August-origin scores. The context multiplier was selected using qualitative evidence and knowledge of the mounted prior's imperfect interval coverage; the later-origin table is consequently a diagnostic assessment, not a wholly untouched holdout claim. Few independent weeks and unresolved reporting artifacts mean exact central 10%–90% calibration cannot be established. The intervals are empirically tuned predictive quantiles with their observed coverage disclosed.

Level and slope uncertainty persist across horizons and process uncertainty accumulates, so cumulative intervals widen and weekly increments generally become more uncertain in relative terms. The first interval has eight days, versus seven thereafter; its raw width can exceed +2's despite its nearer date. No narrowing is forced to compensate for the bridge. The output table below makes the resulting widths visible.

## Mounted prior comparison

Read `reasoning/2026-11-03_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-11-03_full.csv`. That forecast anchored on 31 October at **10,467 cases / 5,103 deaths** and targeted **8 November** first. The target has passed in calendar time, but the current frozen series ends on **7 November**. Thus no completed prior horizon can yet be scored.

The observed partial bridge through 7 November is `10,920-10,467 = 453` cases and `5,323-5,103 = 220` deaths over seven of the prior bridge's eight days. The prior full-bridge medians were **580 cases / 305 deaths**, with central 90% intervals **452–740 / 235–392**. These partial counts are not valid final-horizon errors or coverage tests, including the death partial total below the prior lower bound. No numerical bias correction is fitted to that incomplete target.

The newly observed lower weekly increments replace the prior's fitted levels of **505.308 cases/week / 264.402 deaths/week** and retained positive slopes **0.012037 / 0.019075** with the newly estimated values above. The prior later-origin central 50% coverage was **32.5%**, with 90% coverage **100%**; this counsels caution about claiming exact calibration. This run repeats explicit scale selection, expands the later-origin diagnostic assessment through the newest available observations, and adds the named 1.15 uncertainty allowance for deteriorating surveillance. The current populated 30 October death entry is used as supplied, while no prior text is copied as an observation. There is too little information for defensible separate estimates of reporting-delay shifts, backlog releases, intervention causal effects or lag-adjusted mortality.

## Output and reproduction

{{OUTPUT}}

The CSV includes all nine central intervals for each of the 16 rows. All values come from the code, not hand-entered forecasts. Diagnostics contain the complete parameter dictionary, fit arithmetic, every scoring record, count-input and prior hashes, software versions and a SHA-256 hash of the final joint increment paths. The summary files are qualitative evidence, not numeric count inputs.

From the repository root, using NumPy **{{NUMPY}}** (installed only under `tmp/python_deps` in this run):

```sh
PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_11_10.py
python reasoning/code/validate_numbers_forecast_2026_11_10.py {{CSV}}
```

The generator selects the next free coordinated `_vN` suffix for CSV, reasoning and diagnostics. Existing files are preserved. Repeating the same input, code, parameters, seed and NumPy version reproduces the numerical values. The validator reopens the saved CSV and the reference data, checks the exact header and 16 unique combinations, four Sundays, calendar exposures, DRC scope, integer/non-negative/ordered quantiles, cumulative monotonicity and anchor lower bounds, and every +1 translation. The generator separately asserts joint-path non-negativity, cumulative accounting and the death/case constraint. Structural verification does not establish forecast accuracy.

```json
{{PARAMS}}
```
