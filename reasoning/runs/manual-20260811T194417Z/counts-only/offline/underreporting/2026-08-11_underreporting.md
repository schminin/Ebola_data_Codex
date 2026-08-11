# 2026-08-11 Ebola underreporting nowcast (offline, counts-only)

## Scope, sources, and anchors

This is a present-state nowcast of the **permanent** undercount at each anchor: reported confirmed totals divided by the estimated true total after routine late reporting has completed, with the gap representing cases or deaths never captured.  It is not a forecast of future counts, transmission regime, spillover, or delayed-reporting backfill.  The run contract fixes `forecast_date = 2026-08-11`, frozen issue time `2026-08-11T20:16:00Z`, frozen source commit `06f36b347e4fdac7aeeee9dac65ae9a605d30113`, offline mode, and counts-only setting.

I read the newest processed numerical sources: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the available same-date companion prior, `reasoning/2026-08-11_underreporting_v2.md`, and its previous forecast CSV solely to compare/calibrate the assessment; it was not copied as an output.  All quantities below trace to the listed repository files.

The newest complete DRC confirmed-count record is **2026-08-09: 4,381 cases and 2,011 deaths**, which is independently confirmed by the DRC metadata; this is the DRC anchor.  Uganda's case series and metadata end **2026-07-28** at **20 confirmed cases**, and the same-date numerical snapshot records **2 deaths**; this is the Uganda anchor.  The included affected countries are DRC and Uganda, as stipulated.  Uganda is retained because its snapshot has 5 local cases as well as 15 imported cases: `5 / 20 = 0.250` local share, so it is not a single imported/recovered medevac-only case.  The frozen processed files contain no other country with active reported transmission.

## Evidence signals and their use

### DRC — anchor 2026-08-09

**Cases.** The observed national CFR is `2,011 / 4,381 = 0.459027...` (**45.903%**).  No repository-cited expected BDBV CFR benchmark appears in the read sources, so no external expected-CFR multiplier is applied.  The elevated apparent CFR is used only directionally: it is compatible with preferential capture of severe illness and therefore a lower case-reporting centre, but does not identify a numerical completeness rate.

The last under-investigation value is 13,393 on 2026-08-04, against 3,973 confirmed cases on that same date: `13,393 / 3,973 = 3.371257...` unresolved records per reported case.  The current anchor records 704 suspected cases in isolation: `704 / 4,381 = 0.160694...`.  These are neither confirmed infections nor a positivity denominator and are not added to cases.  They show a large unresolved surveillance workload, supporting lower case ascertainment and a broad low-reporting tail.  The 2026-08-07 lower incomplete/fallback row (3,636 cases, 1,551 deaths) followed by higher 2026-08-08/09 values is count-harmonization/backfill uncertainty, not evidence of a permanent undercount and is not added.

**Deaths.** The same observed CFR can signal missed nonfatal disease but is not a death-completeness estimator.  The most recent suspected-death value is 91 on 2026-07-11, which is not contemporaneous with the anchor and lacks a matching current denominator; it is therefore not converted to a community-death share.  Death reporting is centred higher than case reporting because a fatal event is more observable, but its lower tail remains substantial because the data provide no current community-death or unsafe-burial measure.

The DRC files have no quantified contact-follow-up coverage, laboratory turnaround/backlog, care-seeking/distrust, abscondment, insecurity/M23-access, or mortality-harmonization measure.  Those absences enlarge uncertainty rather than justify invented directional increments.

### Uganda — anchor 2026-07-28

**Cases.** The same-date snapshot has 20 cases, 2 deaths, 18 recoveries, 5 local cases, 15 imported cases, 831 contacts listed, 821 completing follow-up, 604 alerts, 594 verified alerts, and 2,482 persons tested.  Arithmetic: observed CFR `2 / 20 = 0.100` (10.0%); contact completion `821 / 831 = 0.987966...` (98.797%); verified-alert share `594 / 604 = 0.983444...` (98.344%); tests per alert `2,482 / 604 = 4.109272...`; and recovered share `18 / 20 = 0.900`.

The very high documented contact completion, alert verification, and testing intensity support much higher case reporting than DRC.  They do not observe infections that never generated an alert or were not listed as contacts.  The 14-day-old snapshot also cannot support perfect permanent ascertainment, so the upper reporting tail stays below 1.

**Deaths.** `2 / 20 = 0.100` observed CFR.  The same surveillance-process measures support reporting a little higher for deaths than cases, but only two deaths are reported; that denominator cannot establish death completeness.  Consequently, death reporting has a wider low-rate tail than the process measures alone might imply.

The Uganda data contain no community-death/unsafe-burial, laboratory-backlog, care-seeking/access/distrust, abscondment, insecurity, or count-harmonization metric.  These unmeasured mechanisms are represented as uncertainty only.

## Combined reporting distributions and transforms

I combined the signals judgementally into reporting-rate (`r = reported / true`) quantiles in `[p05, p25, p50, p75, p95]`.  This is transparent surveillance triangulation, not a fitted model.  The DRC case centre and width are driven by the unresolved workload and high apparent CFR; DRC deaths have higher event visibility but no direct death-completeness measure.  Uganda's documented follow-up and alert coverage dominate, moderated by the small local and death counts and the stale snapshot.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.180, 0.320, 0.470, 0.620, 0.780]` |
| DRC deaths | `[0.320, 0.480, 0.630, 0.780, 0.890]` |
| Uganda cases | `[0.700, 0.820, 0.890, 0.940, 0.980]` |
| Uganda deaths | `[0.660, 0.800, 0.910, 0.960, 0.990]` |

For every row, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`.  Both transforms reverse the reporting-rate tails: `u_p05 = 1 - r_p95`, `u_p25 = 1 - r_p75`, `f_p05 = 1/r_p95`, and similarly for the upper tails.  Example, DRC cases: median `u = 1 - 0.470 = 0.530`; median `f = 1 / 0.470 = 2.127659...`, displayed 2.13; 90% factor interval `[1 / 0.780, 1 / 0.180] = [1.282051..., 5.555556...]`, displayed [1.28, 5.56].

Implied median corrected totals are context only, not forecasts: DRC cases `4,381 / 0.470 = 9,321.276...` (about 9,321); DRC deaths `2,011 / 0.630 = 3,192.063...` (about 3,192); Uganda cases `20 / 0.890 = 22.4719...` (about 22.5); Uganda deaths `2 / 0.910 = 2.1978...` (about 2.2).

## Output checks

`forecasts/underreporting/2026-08-11.csv` has the required header and 12 rows: six for each country.  Each reporting rate is in `(0,1]`; each underreporting rate is in `[0,1)`; and every factor is at least 1.  For every country and metric, the median and interval bounds follow the two stated transforms with reversed tails within display rounding; all rows are ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.  Rates are displayed to three decimals and factors to two.  The case/death and country differences follow the above repository evidence; unmeasured mechanisms are expressed as uncertainty rather than unsupported numerical corrections.
