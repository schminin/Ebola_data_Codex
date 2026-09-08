# 2026-09-08 Ebola underreporting nowcast (offline, counts-only)

## Scope, inputs, and anchors

This is a present-state estimate of the **permanent** surveillance shortfall: reported confirmed total divided by the estimated true total after ordinary late reporting has finished. It is not a forecast of future counts, a four-week forecast, a transmission/regime/spillover forecast, or a measure of late-reporting backfill.

The run context fixes `forecast_date = 2026-09-08`, issue time `2026-09-08T00:39:10Z`, frozen commit `79d81d2ebb870673624d6aebb4733bad9988cfda`, offline mode, and counts-only setting. I read these in-repository inputs:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- prior companion `reasoning/2026-09-01_underreporting_v2.md` and `prior_forecasts/underreporting/2026-09-01.csv`, used only as prior comparison/calibration material. The current distributions below were chosen afresh and no prior output values were copied.

**Included countries.** DRC and Uganda are included because the task frame identifies both as having active/ongoing reported transmission. Uganda is not a single imported/recovered medevac-only event: the 2026-07-28 snapshot gives 20 cumulative confirmed cases, 15 imported and 5 local. Arithmetic: `5 / 20 = 0.250`, so 25.0% are local. No other country with active transmission appears in the processed inputs.

**DRC anchor: 2026-09-05.** The DRC metadata identifies national cumulative confirmed cases and deaths as current through 2026-09-05 at 6,604 and 3,175, respectively; the final row of the daily series matches both figures. This is the latest common reliable reported-count anchor.

**Uganda anchor: 2026-07-28.** Both Uganda processed series and the metadata end at this dashboard as-of date, with 20 cumulative confirmed cases and 2 cumulative deaths. The metadata marks the dashboard as updated 42 days earlier. The forecast date is later, but no count is extrapolated: this nowcast applies only to the available source anchor.

## Evidence signals and their direction

### DRC — anchor 2026-09-05

**Cases.** The reported CFR is `3,175 / 6,604 = 0.480769231`, or **48.077%**. (Equivalently, both values divide by 127, giving `25 / 52`.) No read repository file provides an expected BDBV CFR band, so no external or remembered CFR benchmark or CFR-derived numerical multiplier is applied. The high apparent CFR is directional evidence compatible with preferential ascertainment of severe illness and hence lower case reporting; it does not by itself identify the reporting rate.

The 2026-08-04 under-investigation workload was 13,393 alongside 3,973 confirmed cases: `13,393 / 3,973 = 3.370500881`, or 3.371 records per reported confirmed case. It is stale and is not a positivity denominator or an unreported-case count, but it supports a wide lower-reporting tail. The latest isolation count is 851: `851 / 6,604 = 0.128861296`, or **12.886%** of reported confirmed cases. This is also not added to the case total. From 2026-08-30 to the anchor, reported cases rose from 6,100 to 6,604: `(6,604 - 6,100) / 6,100 = 504 / 6,100 = 0.082622951` (**8.262%**); this documents continued count accrual but cannot separate permanent under-ascertainment from ordinary updating.

**Deaths.** The reported CFR above cannot quantify death completeness: missed nonfatal disease can raise it. The latest cumulative suspected-death value is 91 on 2026-07-11, alongside 702 confirmed deaths: `91 / 702 = 0.129629630`, or **12.963%**. This stale cumulative indicator is not a current community-death share and is not converted into missed deaths. Reported deaths rose from 2,950 on 2026-08-30 to 3,175 at the anchor: `(3,175 - 2,950) / 2,950 = 225 / 2,950 = 0.076271186` (**7.627%**); as for cases, this establishes continuing accrual only. Deaths are centred as more completely reported than cases because fatal events are more observable within the documented reporting pathway, while stale death information and unknown off-pathway access retain a substantial lower tail.

The read DRC files contain no quantitative current community-death share, unsafe-burial measure, contact-follow-up gap, laboratory-backlog measure, care-seeking/distrust/abscondment measure, insecurity/M23-zone access measure, or validated permanent count-harmonization measure. Those absent signals widen uncertainty; they are not numerically imputed.

### Uganda — anchor 2026-07-28

**Cases.** The numerical snapshot gives 831 contacts listed all time, 821 completing 21-day follow-up, 604 total alerts, 594 verified alerts, and 3,525 persons tested. Arithmetic: contact completion is `821 / 831 = 0.987966306` (**98.797%**); verified-alert share is `594 / 604 = 0.983443709` (**98.344%**); and persons tested per alert is `3,525 / 604 = 5.836092715`. These high observed-pathway measures support a materially higher case-reporting centre than DRC. They do not measure infections that never made an alert or contact list, so they cannot establish complete ascertainment.

**Deaths.** The reported CFR is `2 / 20 = 0.100`, or **10.0%**. No read repository file provides an expected-CFR benchmark, so none is applied. The same documented follow-up and alert-verification pathway supports high death reporting. However, only two reported deaths make permanent death ascertainment intrinsically uncertain; the death distribution therefore retains a broad low-reporting tail despite a slightly higher centre than the case distribution.

The read Uganda files contain no quantitative community-death/unsafe-burial measure, laboratory-backlog measure, care-seeking/access/distrust or abscondment measure, insecurity gap, or count-harmonization measure. These absences are uncertainty, not numerical corrections.

## Reporting-rate synthesis, transforms, and implied totals

I combined the signals judgmentally into reporting-rate quantiles for `r = reported / true`. This is a transparent population-surveillance synthesis, not a fitted biological, clinical, transmission, or reporting-delay model. DRC's high apparent CFR, large stale unresolved workload, and unmeasured access/harmonization mechanisms support low and wide case reporting; the greater visibility of deaths raises their reporting centre. Uganda's 98.8% observed contact completion and 98.3% alert verification support much higher centres, but unobserved pathways and a small number of deaths prevent an assumption of perfect ascertainment.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.150, 0.270, 0.410, 0.560, 0.720]` |
| DRC deaths | `[0.260, 0.400, 0.560, 0.700, 0.850]` |
| Uganda cases | `[0.640, 0.760, 0.860, 0.930, 0.980]` |
| Uganda deaths | `[0.520, 0.700, 0.870, 0.950, 0.990]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`; interval tails reverse. The following arithmetic gives the displayed CSV transforms:

- DRC cases: median `u = 1 - 0.410 = 0.590`; median `f = 1 / 0.410 = 2.439024...` (2.44). Factor 90% interval: `[1 / 0.720, 1 / 0.150] = [1.388888..., 6.666666...]` (1.39–6.67).
- DRC deaths: median `u = 1 - 0.560 = 0.440`; median `f = 1 / 0.560 = 1.785714...` (1.79). Factor 90% interval: `[1 / 0.850, 1 / 0.260] = [1.176470..., 3.846153...]` (1.18–3.85).
- Uganda cases: median `u = 1 - 0.860 = 0.140`; median `f = 1 / 0.860 = 1.162790...` (1.16). Factor 90% interval: `[1 / 0.980, 1 / 0.640] = [1.020408..., 1.562500]` (1.02–1.56).
- Uganda deaths: median `u = 1 - 0.870 = 0.130`; median `f = 1 / 0.870 = 1.149425...` (1.15). Factor 90% interval: `[1 / 0.990, 1 / 0.520] = [1.010101..., 1.923076...]` (1.01–1.92).

Implied median corrected totals are context only, not forecasts: DRC cases `6,604 / 0.410 = 16,107.317...`; DRC deaths `3,175 / 0.560 = 5,669.643...`; Uganda cases `20 / 0.860 = 23.256...`; Uganda deaths `2 / 0.870 = 2.299...`.

## Output validation

`forecasts/underreporting/2026-09-08.csv` has the exact required header and 12 rows: six for each included country. Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; and every factor is at least 1. For each country/metric, median and bounds are reverse-tail transforms of the reporting-rate quantiles (`u = 1 - r`, `f = 1 / r`) within requested display rounding. Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; country and metric differences follow the signals documented above; and every numerical input traces to an in-repository file actually read.
