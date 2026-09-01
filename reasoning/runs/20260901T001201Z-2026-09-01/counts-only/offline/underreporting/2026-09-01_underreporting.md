# 2026-09-01 Ebola underreporting nowcast (offline, counts-only)

## Scope, inputs, and anchors

This is a present-state nowcast of the **permanent** ascertainment shortfall at each stated anchor: reported confirmed total divided by the estimated true total after ordinary late reporting has finished.  It is not a count forecast, a four-week forecast, a transmission/regime/spillover forecast, or an estimate of routine reporting backfill.

The run context fixes `forecast_date = 2026-09-01`, issue time `2026-09-01T00:41:05Z`, frozen commit `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`, offline mode, and counts-only setting.  I read the newest processed numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- the eligible offline/counts-only companion prior, `reasoning/2026-08-25_underreporting.md`, and `prior_forecasts/underreporting/2026-08-25.csv`, as a comparison/calibration reference only.  Current output values were independently selected from the current anchors and were not copied from the prior output.

**Included countries.** DRC and Uganda are included because the task identifies them as the countries with active/ongoing reported transmission.  Uganda is not excluded as a single imported/recovered medevac-only event: its 2026-07-28 numerical snapshot contains 20 cumulative cases, split into 15 imported and 5 local.  Arithmetic: `5 / 20 = 0.250`, so 25.0% are local.  No other country with active transmission appears in the frozen processed inputs.

**DRC anchor: 2026-08-28.** The metadata identifies the primary daily confirmed-case and confirmed-death series as current through 2026-08-28, and the combined series gives **5,945 reported confirmed cases** and **2,862 reported confirmed deaths** on that common date.  The later 2026-08-29 and 2026-08-30 fallback rows are sharply non-monotone (2,911/61 and 39/44 cases/deaths) and the metadata labels the 2026-08-30 values as fallback-derived.  They are count-harmonization artifacts, not a credible cumulative-count anchor.  As a basic continuity check, the primary totals rose from 5,713/2,755 on 2026-08-25 to 5,945/2,862 on 2026-08-28: `232 / 5,713 = 0.04061` (4.061%) for cases and `107 / 2,755 = 0.03884` (3.884%) for deaths.

**Uganda anchor: 2026-07-28.** Both Uganda processed series and the metadata end at the dashboard as-of date of 2026-07-28, with **20 reported confirmed cases** and **2 reported deaths**.  The forecast date is later, but no count is extrapolated: this nowcast applies strictly to that source anchor.

## Evidence signals and direction

### DRC — anchor 2026-08-28

**Cases.** The reported CFR is `2,862 / 5,945 = 0.481413`, or **48.141%**.  No read repository file supplies an expected BDBV CFR band; therefore no external or remembered CFR benchmark/multiplier was applied.  The elevated apparent CFR is only directional evidence compatible with preferential capture of severe illness and missed milder cases.  The latest under-investigation workload is 13,393 on 2026-08-04 beside 3,973 confirmed cases: `13,393 / 3,973 = 3.371`, or 3.371 records per reported confirmed case.  The latest isolation count, on the anchor, is 896: `896 / 5,945 = 0.150715`, or **15.071%** of reported confirmed cases.  These are not positivity denominators or unreported-confirmed-case counts, and are not added to the total; jointly they support a lower case-reporting centre and a wide low-reporting tail.

**Deaths.** The reported CFR cannot identify death completeness, because missed nonfatal disease can produce the same signal.  The latest national cumulative suspected-death value is 91 on 2026-07-11; same-date confirmed deaths are 702, so `91 / 702 = 0.129630` (**12.963%**).  This is not a current community-death share and is not converted to confirmed or permanently missed deaths.  Death reporting is nevertheless centred above case reporting because deaths are more observable in the observed surveillance frame, with a material lower-reporting tail retained for access and ascertainment uncertainty.

The read DRC files contain no quantitative community-death share, unsafe-burial measure, contact-follow-up gap, testing/laboratory backlog, care-seeking/distrust/abscondment measure, M23/insecurity access gap, or validated mortality-harmonization measure.  The non-monotone fallback records do demonstrate harmonization uncertainty but cannot quantify permanent undercount.  These missing signals widen the uncertainty rather than being replaced with invented numerical adjustments.

### Uganda — anchor 2026-07-28

**Cases.** The numerical snapshot records 831 listed contacts, 821 completing 21-day follow-up, 604 alerts, 594 verified alerts, and 3,525 persons tested.  Arithmetic: contact completion `821 / 831 = 0.987966` (**98.797%**); verified-alert share `594 / 604 = 0.983444` (**98.344%**); persons tested per alert `3,525 / 604 = 5.836093`.  These high observed-pathway measures support a higher case-reporting centre than DRC but do not measure infections creating no alert or never appearing as a listed contact, so they do not support perfect ascertainment.

**Deaths.** The observed CFR is `2 / 20 = 0.100`, or **10.0%**.  No read repository file provides an expected-CFR benchmark, so none is used.  The documented follow-up and alert verification support high death reporting, but only two reported deaths make the permanent death-ascertainment distribution meaningfully uncertain and preserve its lower-reporting tail.

The read Uganda files contain no quantitative community-death/unsafe-burial measure, laboratory backlog, care-seeking/access/distrust or abscondment measure, insecurity gap, or count-harmonization measure.  These are recorded as uncertainty rather than numerical corrections.

## Reporting-rate distributions, transforms, and context totals

I combined the signals above judgmentally into reporting-rate quantiles `[p05, p25, p50, p75, p95]` for `r = reported / true`.  This is a transparent population-surveillance synthesis, not a fitted biological, clinical, transmission, or delay model.  DRC's apparent CFR, unresolved workload, and unquantified access/harmonization uncertainty set a lower and wider case distribution; death observability raises the DRC death centre but not to complete reporting.  Uganda's observed 98.8% contact completion and 98.3% alert verification set high centres, while unobserved pathways and the two-death denominator keep nonzero and uncertain undercount.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.170, 0.300, 0.450, 0.600, 0.750]` |
| DRC deaths | `[0.300, 0.450, 0.600, 0.750, 0.870]` |
| Uganda cases | `[0.660, 0.800, 0.880, 0.940, 0.985]` |
| Uganda deaths | `[0.560, 0.750, 0.885, 0.955, 0.992]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`; interval tails therefore reverse.  Example, DRC cases: median `u = 1 - 0.450 = 0.550`; median `f = 1 / 0.450 = 2.222222...` (2.22 displayed); 90% factor interval `[1 / 0.750, 1 / 0.170] = [1.333333..., 5.882352...]` (1.33--5.88 displayed).  Uganda deaths: median `u = 1 - 0.885 = 0.115`; median `f = 1 / 0.885 = 1.129943...` (1.13 displayed); 90% factor interval `[1 / 0.992, 1 / 0.560] = [1.008064..., 1.785714...]` (1.01--1.79 displayed).

Implied median corrected totals are context only, not forecasts: DRC cases `5,945 / 0.450 = 13,211.111...`; DRC deaths `2,862 / 0.600 = 4,770`; Uganda cases `20 / 0.880 = 22.727...`; Uganda deaths `2 / 0.885 = 2.259887...`.

## Output validation

`forecasts/underreporting/2026-09-01.csv` has the required header and 12 rows: six per included country.  Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; and every factor is at least 1.  At the median and all displayed interval bounds, the rate and factor rows are reverse-tail transforms of the reporting-rate quantiles, `u = 1 - r` and `f = 1 / r`, within specified rounding (rates three decimals; factors two).  Every row has `lo90 <= lo50 <= median <= hi50 <= hi90`; country and metric differences follow the signals above; and every numerical input is traced to a file read in this repository.  No external benchmark was applied.
