# 2026-08-11 Ebola underreporting nowcast (offline, counts-only; rerun v2)

## Scope, source discipline, and anchor

This is a present-state estimate of the **permanent** undercount: reported confirmed counts divided by the infections or deaths that will ultimately never be captured.  It is not a forecast of future counts, transmission regime, spillover, or delayed-reporting backfill.  The run contract fixes `forecast_date = 2026-08-11`, frozen issue time `2026-08-11T12:54:48Z`, source commit `a4c3addf743740108407d3f95c872b15bcb3e7c1`, offline mode, and counts-only setting.

I read `data/processed/DRC_numerical_data_daily.csv` and its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`; `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and the mounted same-date prior `reasoning/2026-08-11_underreporting.md` plus `prior_forecasts/underreporting/2026-08-11.csv`.  The prior was comparison/calibration context only and was not copied.  Every numeric input below is from one of those files.

The newest complete DRC national confirmed-count row is **2026-08-09: 4,381 cases and 2,011 deaths**.  The DRC metadata independently records `latest_date = 2026-08-09` and the same values for the case and death series.  It is therefore the DRC anchor.  Uganda's case series and metadata end on **2026-07-28**, with **20 confirmed cases**; the same-date Uganda numerical snapshot gives **2 deaths**.  It is the Uganda anchor.

The affected countries are DRC and Uganda, as stipulated in the task.  Uganda is retained because its snapshot shows **5 local cases** as well as 15 imported cases (`5 / 20 = 0.250` local share), so it is not a single imported/recovered medevac-only event.  No other country with active reported transmission is present in the frozen processed data.

## Evidence signals and manual arithmetic

### DRC, anchor 2026-08-09

**Cases.**  National observed CFR is `2,011 / 4,381 = 0.459027...` (**45.903%**).  I found no repository-cited expected BDBV CFR band in the files read, so no external benchmark or CFR-derived multiplier is applied.  The high apparent CFR is retained only as a directional indication compatible with preferential capture of severe disease, and cannot independently quantify missed cases.

The latest under-investigation count is 14,673 on 2026-08-05, with 4,053 confirmed cases on that matching date: `14,673 / 4,053 = 3.620281...` investigation records per reported case.  The same row records 694 suspected cases in isolation.  At the current anchor, the 704 suspected cases in isolation give `704 / 4,381 = 0.160694...`.  Neither indicator is a confirmed infection, positivity denominator, or permanent-miss count, so neither is added to cases.  Together they show a large unresolved surveillance workload, pulling the DRC case-reporting centre down and supporting a broad low-reporting tail.  The 2026-08-07 lower incomplete/fallback row and the subsequent higher 2026-08-08/09 rows are treated as evidence of count-harmonization/backfill uncertainty, not as an added permanent undercount.

**Deaths.**  The same 45.903% apparent CFR is compatible with missed nonfatal disease but is not a death-completeness estimator.  The series' most recent suspected-death value is 91 on 2026-07-11, far before the anchor; without a matching current denominator it is not a current community-death share.  It is excluded from any numerical adjustment.  Deaths are assigned higher central reporting than cases because fatal events are generally more observable, while retaining a substantial lower tail because no current community-death/unsafe-burial measure is available.

The read DRC numerical files provide no quantified community-death share, unsafe-burial count, contact-follow-up coverage, laboratory turnaround/backlog, care-seeking/distrust measure, abscondment measure, insecurity/M23-access measure, or a harmonized count audit.  These absent signals increase uncertainty; they do not justify invented directional increments.

### Uganda, anchor 2026-07-28

**Cases.**  The same-date numerical snapshot reports 20 cases, 2 deaths, 18 recoveries, 5 local cases, 15 imported cases, 831 contacts listed, 821 completing 21-day follow-up, 604 alerts, 594 verified alerts, and 2,482 persons tested.  Manual checks are: observed CFR `2 / 20 = 0.100` (10.0%); completed contact follow-up `821 / 831 = 0.987966...` (98.797%); verified alerts `594 / 604 = 0.983444...` (98.344%); tests per alert `2,482 / 604 = 4.109272...`; and recovered share `18 / 20 = 0.900`.

The high recorded contact completion, alert verification, and testing intensity support much higher reported-case coverage than DRC.  They do not measure infections that never generated an alert or were never listed as contacts.  The 2026-07-28 snapshot is also 14 days before the run date, so it cannot support perfect permanent ascertainment.

**Deaths.**  With only two reported deaths, the observed CFR is again `2 / 20 = 0.100`.  The process measures support reporting a little higher for deaths than cases, but a denominator of two cannot establish death completeness.  The death distribution consequently has a wider low-reporting tail than the recorded follow-up process alone would imply.

The Uganda files read contain no community-death/unsafe-burial, laboratory-backlog, care-seeking/access/distrust, abscondment, insecurity, or count-harmonization measure.  As in DRC, their absence broadens lower ascertainment tails rather than creating a numerical correction.

## Combined distributions, transforms, and context

I combined the above signals judgementally into reporting-rate quantiles `r = reported / true`, ordered `[p05, p25, p50, p75, p95]`.  This is transparent triangulation, not a fitted model.  DRC's unresolved-investigation burden and high apparent CFR dominate the case distribution; deaths have higher event visibility but no direct mortality-completeness measure.  Uganda's high documented surveillance-process coverage dominates, moderated by the small local/death counts and stale snapshot.

* DRC cases: `r = [0.180, 0.320, 0.470, 0.620, 0.780]`.
* DRC deaths: `r = [0.320, 0.480, 0.630, 0.780, 0.890]`.
* Uganda cases: `r = [0.700, 0.820, 0.890, 0.940, 0.980]`.
* Uganda deaths: `r = [0.660, 0.800, 0.910, 0.960, 0.990]`.

For each country and metric, `u = 1 - r` and `f = 1 / r`.  Because both transforms reverse the ordering, their `p05` uses `r_p95`, their `p25` uses `r_p75`, their median uses `r_p50`, and so on.  For example, DRC cases: median `u = 1 - 0.470 = 0.530`; median `f = 1 / 0.470 = 2.127659...`, displayed as 2.13; 90% factor interval `[1 / 0.780, 1 / 0.180] = [1.282051..., 5.555556...]`, displayed as [1.28, 5.56].  The identical transform was applied to every row of the CSV.

Median implied corrected totals are context only, not forecasts: DRC cases `4,381 / 0.470 = 9,321.276...` (about 9,321); DRC deaths `2,011 / 0.630 = 3,192.063...` (about 3,192); Uganda cases `20 / 0.890 = 22.4719...` (about 22.5); and Uganda deaths `2 / 0.910 = 2.1978...` (about 2.2).

## Self-check

`forecasts/underreporting/2026-08-11.csv` has the required header and 12 rows, six for each included country.  Every reporting rate is in `(0, 1]`, each underreporting rate is in `[0, 1)`, and each factor is at least 1.  For every country and metric, all displayed medians and interval bounds follow `u = 1 - r` and `f = 1/r` with reversed tails within rounding; each quantity satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.  Rates use three decimal places and factors two.  Country and metric differences follow only the data signals described above, with unmeasured signals represented by uncertainty rather than unsupported adjustments.
