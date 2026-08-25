# 2026-08-25 Ebola underreporting nowcast (offline, counts-only)

## Scope, inputs, and anchor dates

This is a present-state nowcast of the **permanent** ascertainment shortfall at each stated anchor: reported confirmed total divided by the estimated true total after routine late reporting has finished.  It is not a count forecast, a four-week forecast, a transmission/regime/spillover forecast, or an estimate of ordinary reporting backfill.

The run context in `run-context.json` sets `forecast_date = 2026-08-25`, issue time `2026-08-25T00:24:36Z`, frozen source commit `ba6be5703853bc3ad61de0b043758df6e326a461`, offline mode, and counts-only setting.  I read the current processed numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- the eligible offline/counts-only companion prior, `reasoning/2026-08-18_underreporting.md`, plus `prior_forecasts/underreporting/2026-08-18.csv`, for comparison only.  Its output values were not copied.

**Included countries.** DRC and Uganda are included because the task identifies them as the current affected countries with active/ongoing reported transmission.  Uganda is not a single imported/recovered medevac-only record: its 2026-07-28 snapshot records 20 cumulative cases, of which 5 are local and 15 imported; `5 / 20 = 0.250` local share.  No other country with active transmission is represented in the frozen processed inputs.

**DRC anchor: 2026-08-20.** The metadata's primary numerical-source entries give 5,375 confirmed cases and 2,557 confirmed deaths on 2026-08-20.  The combined series has a 2026-08-21 case-only fallback row (5,458; no death) and a 2026-08-22 fallback row (2,642 cases and 2,065 deaths), which is non-monotone against the primary series.  I therefore use the latest reliable *simultaneous* case/death values, 5,375 and 2,557 on 2026-08-20, rather than treating those later fallback artifacts as transmission or permanent undercount.

**Uganda anchor: 2026-07-28.** Both Uganda processed series and metadata end on 2026-07-28, with 20 confirmed cases and 2 deaths.  The metadata identifies this as the dashboard as-of date.  The forecast date is later, but no count is extrapolated: the nowcast applies strictly to that anchor.

## Evidence signals and their direction

### DRC — 2026-08-20 (5,375 reported cases; 2,557 reported deaths)

**Case signal: apparent CFR.** `2,557 / 5,375 = 0.4757209`, or **47.572%** reported CFR.  No repository file that was read supplies an expected BDBV CFR band, so there is no external/remembered benchmark and no CFR-derived numerical correction.  The high apparent CFR is directionally compatible with preferential capture of severe illness and hence lower case reporting, but it is not itself an identified reporting rate.

**Case signal: unresolved surveillance workload.** The latest under-investigation value is 14,673 on 2026-08-05, alongside 4,053 confirmed cases: `14,673 / 4,053 = 3.620035`, or 3.62 under-investigation records per reported confirmed case.  The latest isolation value is 737 at the anchor: `737 / 5,375 = 0.137116`, or **13.712%** of reported confirmed cases.  Neither quantity is a positivity denominator or confirmed infection count, so neither is added to the case total.  Together they support a lower case-reporting centre and a broad low-reporting tail.

**Death signal.** The reported CFR can reflect missed nonfatal illness, so it is not a death-completeness estimator.  The latest `national_cumulative_suspected_deaths` value is 91 on 2026-07-11; using the same-date 702 confirmed deaths gives `91 / 702 = 0.129630`, or **12.963%**.  This is a national suspected-death count, not a current community-death share, and it is not converted to confirmed or permanently missed deaths.  Deaths are nonetheless centred at higher reporting than cases because a death is more observable in this surveillance frame; its low-reporting tail remains material.

The read DRC files contain no quantitative community-death share, unsafe-burial measure, contact-follow-up gap, testing/laboratory backlog, care-seeking/distrust/abscondment measure, insecurity or M23-zone access gap, or validated mortality-harmonization measure.  The non-monotone fallback records establish count-harmonization uncertainty, but do not quantify a permanent undercount.  These absent signals widen the intervals rather than supplying invented adjustments.

### Uganda — 2026-07-28 (20 reported cases; 2 reported deaths)

**Case signals: follow-up, alert verification, and testing coverage.** The snapshot records 831 listed contacts, 821 with completed 21-day follow-up, 604 alerts, 594 verified alerts, and 3,525 persons tested.  The arithmetic is: contact completion `821 / 831 = 0.987966`, or **98.797%**; verified-alert share `594 / 604 = 0.983444`, or **98.344%**; and persons tested per alert `3,525 / 604 = 5.836093`.  These measures support high case reporting among the surveillance pathways observed.  They do not quantify infections that created no alert or were never listed as contacts, so they do not imply 100% completeness.

**CFR and death signal.** `2 / 20 = 0.100`, or **10.0%** reported CFR.  Again, no read repository file provides an expected-CFR benchmark, so no CFR multiplier is applied.  The high documented follow-up and alert verification support a somewhat higher death-reporting centre than in DRC, while the very small number of reported deaths (`n = 2`) justifies a wider lower reporting tail than the process measures alone would suggest.

The Uganda files contain no quantitative community-death/unsafe-burial measure, laboratory backlog, care-seeking/access/distrust or abscondment measure, insecurity gap, or count-harmonization measure.  Missing measures are uncertainty, not numerical corrections.

## Combined reporting distributions, transforms, and context totals

I combined the signals judgmentally into reporting-rate quantiles `[p05, p25, p50, p75, p95]` for `r = reported / true`.  This is a transparent evidence synthesis, not a fitted biological, clinical, transmission, or delay model.  The DRC high apparent CFR and sizeable unresolved-workload signal set a lower and broader case distribution; the slightly higher DRC death distribution reflects death observability but retains uncertainty.  Uganda's documented 98% contact completion and 98% alert verification set a high-reporting centre; unobserved pathways and the small death numerator maintain nonzero undercount and broad tails.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.160, 0.290, 0.440, 0.590, 0.740]` |
| DRC deaths | `[0.280, 0.430, 0.580, 0.730, 0.860]` |
| Uganda cases | `[0.650, 0.790, 0.870, 0.930, 0.980]` |
| Uganda deaths | `[0.550, 0.740, 0.880, 0.950, 0.990]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`; therefore the interval tails reverse.  For example, DRC cases: median `u = 1 - 0.440 = 0.560`; median `f = 1 / 0.440 = 2.272727...` (2.27 displayed); and 90% factor interval `[1 / 0.740, 1 / 0.160] = [1.351351..., 6.25]` (1.35--6.25 displayed).  Uganda deaths: median `u = 1 - 0.880 = 0.120`; median `f = 1 / 0.880 = 1.136363...` (1.14 displayed); and 90% factor interval `[1 / 0.990, 1 / 0.550] = [1.010101..., 1.818181...]` (1.01--1.82 displayed).

Implied **median** corrected totals are context only, not forecasts: DRC cases `5,375 / 0.440 = 12,215.909...`; DRC deaths `2,557 / 0.580 = 4,408.621...`; Uganda cases `20 / 0.870 = 22.988...`; and Uganda deaths `2 / 0.880 = 2.2727...`.

## Output validation

`forecasts/underreporting/2026-08-25.csv` has the required header and 12 rows, six for each included country.  Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; and every factor is at least 1.  At the median and every displayed interval bound, the rate and factor rows are the required reverse-tail transforms of the reporting-rate quantiles: `u = 1 - r` and `f = 1 / r`, within rounding (rates three decimals; factors two).  Every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.  Each input quantity used above is traced to a read repository file; no external benchmark was applied.
