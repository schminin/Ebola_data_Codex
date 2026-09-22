# 2026-09-22 Ebola underreporting nowcast (offline, counts-only)

## Scope, frozen inputs, and anchors

This is a present-state estimate of the **permanent** surveillance shortfall: reported confirmed total divided by estimated true total after ordinary late reporting has finished.  It is neither a future-count forecast nor an estimate of ordinary reporting/backfill delay.  The run context fixes `forecast_date = 2026-09-22`, issue time `2026-09-22T00:29:23Z`, frozen commit `5d8c5f60beb980063a5fc21c652e4582461adfe0`, offline mode, and counts-only setting.

I read only these repository inputs:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- prior companion `reasoning/2026-09-15_underreporting.md` plus `prior_forecasts/underreporting/2026-09-15.csv`, for comparison/calibration only.  Their prior quantiles were not copied into this result.

**Countries included.** The task frame specifies DRC and Uganda as currently affected with ongoing reported transmission, so both are included.  Uganda is not treated as a medevac-only event: the latest snapshot records 5 local of 20 confirmed cases, `5 / 20 = 0.250` (25.0%), in addition to 15 imported cases.  No other currently transmitting country is identified in these processed inputs.

**DRC anchor: 2026-09-19.** The final national-series row is 7,672 cumulative confirmed cases and 3,699 confirmed deaths.  The DRC metadata independently records 2026-09-19 as the latest date and these same two latest values for the national confirmed case and death series.  This is the latest reliable matching-date pair; no dates or sources are mixed.

**Uganda anchor: 2026-07-28.** The final case-series date, numerical snapshot date, and dashboard-as-of date match.  They record 20 cumulative confirmed cases and 2 deaths.  The metadata calls the snapshot “Updated 56 days ago” on this run.  I do not extend its counts through 2026-09-22: the estimate applies only to this stated anchor.

## Evidence signals and synthesis

No file read supplies a numerical expected BDBV CFR benchmark.  Therefore no remembered or external benchmark, and no CFR-to-reporting-rate conversion, is used.  Observed CFR is directional evidence only.  The files likewise contain no current numerical community-death share, unsafe-burial share, lab/testing backlog, care-seeking/distrust/abscondment measure, insecurity/access-gap measure, or count-harmonization audit.  Those signals are explicitly **not quantified**; their absence widens uncertainty rather than creating a numerical adjustment.

### DRC — anchor 2026-09-19

**Cases.** The observed confirmed CFR is `3,699 / 7,672 = 0.482142857`, or **48.214%**.  In the absence of an in-repo comparator it supports only the direction that nonfatal or less-severe disease could be less completely captured; it supplies no numeric multiplier.  The most recent under-investigation value is stale (13,393 on 2026-08-04, alongside 3,973 confirmed cases): `13,393 / 3,973 = 3.370500881`, or **3.371** records per confirmed case.  It is not a positivity denominator or an unreported-case count, but supports a broad low-reporting tail.  The current isolation count is 886: `886 / 7,672 = 0.115485`, or **11.548%** of confirmed cases.  It describes workload, not additional cases.  Since the preceding complete matching-date count (2026-09-12), cases increased by `7,672 - 7,200 = 472`; `472 / 7,200 = 0.065556`, or **6.556%**.  This shows continuing reporting activity but does not identify permanent omissions.

**Deaths.** The same observed CFR cannot identify death completeness because missing nonfatal disease changes the ratio.  The only suspected-death quantity is stale: 91 on 2026-07-11 when confirmed deaths were 702, `91 / 702 = 0.129629630`, or **12.963%**.  It is neither a present community-death share nor an increment to deaths.  Confirmed deaths rose by `3,699 - 3,475 = 224` from 2026-09-12 to the anchor; `224 / 3,475 = 0.064460`, or **6.446%**.  The observed reporting pathway supports a higher death-reporting centre than for cases, while unobserved deaths and the missing community-death/access evidence retain a material lower tail.

**Combination.** I re-elicit the quantiles from the current signals rather than copy the prior forecast.  Compared with the 2026-09-15 comparison forecast, the new matching-date counts show a further week of coherent case/death updating and a slightly lower isolation-to-case ratio (previously `923 / 7,200 = 12.819%`; now 11.548%), which modestly raises the centres.  Persistent high apparent CFR, the stale `3.371` unresolved-workload ratio, and missing direct ascertainment measures keep case reporting low and wide.  Deaths are centred higher because they are more visible in the measured pathway, but are still uncertain.

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cases, reporting rate `r` | 0.150 | 0.270 | 0.430 | 0.570 | 0.720 |
| deaths, reporting rate `r` | 0.280 | 0.410 | 0.580 | 0.710 | 0.850 |

### Uganda — anchor 2026-07-28

**Cases.** The observed confirmed CFR is `2 / 20 = 0.100`, or **10.0%**.  With no in-repository expected-CFR benchmark, this is not converted to an ascertainment adjustment.  The snapshot records 831 contacts listed all time and 821 completing 21-day follow-up: `821 / 831 = 0.987966306`, or **98.797%**.  It records 604 total alerts and 594 verified alerts: `594 / 604 = 0.983443709`, or **98.344%**.  It also records 3,525 persons tested, `3,525 / 604 = 5.836092715` per alert.  These are strong observed-pathway signals for high case reporting, but cannot measure illness that never became an alert or contact.  No case accrued after 2026-06-21 in the available daily series through the 2026-07-28 anchor; this corroborates the observed response trajectory but is not an extrapolation through the stale period.

**Deaths.** The same high contact-follow-up and alert-verification measures support higher death capture within observed pathways.  Only two deaths are reported; absent a community-death or unsafe-burial measure, this small denominator leaves a wider lower reporting tail than a high apparent completeness alone would imply.  No laboratory-backlog or access-barrier series is available to quantify a countervailing signal.

**Combination.** High 98.797% contact completion and 98.344% alert verification shift both distributions well above DRC.  No rate reaches 1.0 because the dashboard cannot observe people outside its alert/contact pathways.  The dated, small death total motivates the widest Uganda uncertainty interval.  The following are judgmental reporting-rate quantiles, not a fitted biological, clinical, transmission, or delay model:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cases, reporting rate `r` | 0.600 | 0.740 | 0.840 | 0.920 | 0.980 |
| deaths, reporting rate `r` | 0.480 | 0.650 | 0.840 | 0.930 | 0.990 |

## Transforms, arithmetic, and context totals

For every country and metric, reporting rate is `r = reported / true`; underreporting rate is `u = 1 - r`; and underreporting factor is `f = 1 / r`.  Because both transformations reverse tails, CSV `lo90` for `u` and `f` is based on reporting-rate p95, while their `hi90` is based on p05.  Rates are displayed to three decimals and factors to two decimals.

- **DRC cases:** `u_median = 1 - 0.430 = 0.570`; `f_median = 1 / 0.430 = 2.325581... = 2.33`.  Factor 90% interval: `[1 / 0.720, 1 / 0.150] = [1.388889..., 6.666667...] = 1.39–6.67`.  Context-only median corrected total: `7,672 / 0.430 = 17,841.860...` cases.
- **DRC deaths:** `u_median = 1 - 0.580 = 0.420`; `f_median = 1 / 0.580 = 1.724138... = 1.72`.  Factor 90% interval: `[1 / 0.850, 1 / 0.280] = [1.176471..., 3.571429...] = 1.18–3.57`.  Context-only median corrected total: `3,699 / 0.580 = 6,377.586...` deaths.
- **Uganda cases:** `u_median = 1 - 0.840 = 0.160`; `f_median = 1 / 0.840 = 1.190476... = 1.19`.  Factor 90% interval: `[1 / 0.980, 1 / 0.600] = [1.020408..., 1.666667...] = 1.02–1.67`.  Context-only median corrected total: `20 / 0.840 = 23.809524...` cases.
- **Uganda deaths:** `u_median = 1 - 0.840 = 0.160`; `f_median = 1 / 0.840 = 1.190476... = 1.19`.  Factor 90% interval: `[1 / 0.990, 1 / 0.480] = [1.010101..., 2.083333...] = 1.01–2.08`.  Context-only median corrected total: `2 / 0.840 = 2.380952...` deaths.

The corrected totals are context only.  They do not forecast incidence and do not estimate ordinary reporting lag.

## Self-check

`forecasts/underreporting/2026-09-22.csv` has the requested exact header and 12 rows: six per country.  Every reporting-rate value is in `(0,1]`, every underreporting-rate value is in `[0,1)`, every factor is at least 1, and no reporting rate is 1.0.  For all four country/metric combinations, medians and bounds are reverse-tail transforms of the stated reporting-rate quantiles (`u = 1-r`, `f = 1/r`) within display rounding; each row follows `lo90 <= lo50 <= median <= hi50 <= hi90`.  Differences by country follow the observed pathway measures and DRC workload evidence; differences by metric follow the distinct visibility and small-death-total limitations documented above.  All observed numerical figures trace to the listed in-repository files; the reporting-rate quantiles are the explicitly identified judgmental synthesis of those figures and missing measures.
