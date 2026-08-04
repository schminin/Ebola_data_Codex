# 2026-08-04 Ebola underreporting nowcast (offline, counts-only)

## Scope, date, and evidence

This is a present-state estimate of the permanent undercount: the fraction of infections or deaths that will never be captured as reported confirmed counts.  It is keyed to the country-specific `anchor_date`, is not a count forecast at +1 to +4 weeks, and excludes late-reporting backfill.  The run contract supplies `forecast_date = 2026-08-04`, frozen issue time `2026-08-04T07:57:49Z`, and offline/counts-only mode.

I read the latest processed numerical time series and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the required companion prior, `reasoning/2026-08-03_underreporting.md`, as a prior only; its distributions were not copied.  `prior_forecasts/underreporting/2026-08-03.csv` was inspected only as the prior solution for calibration.  A repository search found no other processed, current numerical source containing a matching-date conflicting count, no repository-cited expected BDBV CFR band, and no quantified community-burial, access, or laboratory-backlog indicator.

The latest DRC row is dated **2026-08-02**, with 3,802 cumulative confirmed cases and 1,707 cumulative confirmed deaths.  The metadata's `insp_fallback` records the same date and values, identifies it as INSP SitRep 80, and is the more authoritative national source; therefore DRC has `anchor_date = 2026-08-02`.  Uganda's case series and metadata end at **2026-07-28**, with 20 cumulative confirmed cases; the matching numerical snapshot reports two cumulative deaths.  Thus Uganda has `anchor_date = 2026-07-28`.

DRC and Uganda are included as the currently affected countries specified in the task.  Uganda is not excluded as a single imported/recovered medevac-only event: its final snapshot records five local cases and 15 imported cases.  No other country with ongoing reported transmission is represented in the frozen repository.

## Signals and hand arithmetic

### DRC: 2026-08-02 anchor

**Cases.** The reported all-case CFR is `1,707 / 3,802 = 0.448974...`, or **44.9%**.  No expected BDBV CFR range occurs in any read repository file, so this cannot be translated mechanically into a case-ascertainment multiplier; descriptively, it is compatible with preferential capture of severe illness and hence a lower case reporting rate.  The current national INSP row has 14,466 suspected cases under investigation and 707 suspected cases in isolation.  The hand calculations are `14,466 / 3,802 = 3.80484...` under-investigation records per reported confirmed case and `707 / 3,802 = 0.185955...` isolated suspected cases per reported confirmed case.  Between the recorded 2026-07-25 and 2026-08-02 rows, investigation records rose from 12,010 to 14,466 while confirmed cases rose from 3,200 to 3,802: `(14,466 - 12,010) / (3,802 - 3,200) = 2,456 / 602 = 4.07973...` additional investigation records per additional confirmed case.  This is strong evidence of an unresolved detection/investigation burden, pulling the case reporting distribution down and giving it a substantial low-reporting tail.  These are records, not confirmed persons or a positivity measure, so none is added to true cases.

**Deaths.** The same 44.9% observed CFR has the same non-diagnostic limitation: there is no repository benchmark or outcome-delay information.  The latest available suspected-death value is 91 on 2026-07-11 according to the DRC metadata; the current field is missing, so `91` is neither a current community-death share nor a missed-death count and is not used arithmetically.  Fatal infections are structurally more likely than mild infections to enter clinical or mortality detection, so death reporting is centred higher than case reporting, but its unmeasured out-of-facility component gives a low-reporting tail.

For both metrics, the read DRC numerical files contain no current community-death share, unsafe-burial count, contact-follow-up denominator/coverage, testing turnaround or laboratory backlog, care-seeking/distrust, abscondment, insecurity/M23-zone access, or count-harmonization measure.  Their absence is not assigned an invented point adjustment; it broadens uncertainty, especially for deaths outside the surveillance system.

### Uganda: 2026-07-28 anchor

**Cases.** The matching numerical snapshot gives 20 confirmed cases, 2 deaths, 5 local cases, 15 imported cases, 18 recoveries, zero current admissions, 831 contacts listed all time, 821 contacts completing 21-day follow-up, 604 total alerts, 594 verified alerts, and 2,482 persons tested.  The arithmetic is: observed CFR `2 / 20 = 0.100` (**10.0%**); local-case share `5 / 20 = 0.250` (**25.0%**); completed follow-up `821 / 831 = 0.987966...` (**98.8%**); verified alerts `594 / 604 = 0.983444...` (**98.3%**); and tests per alert `2,482 / 604 = 4.10927...`.  As for DRC, no read source provides an expected BDBV CFR benchmark, so no CFR multiplier is applied.  High recorded contact completion, alert verification, and testing intensity pull reported-case coverage substantially higher than in DRC.  They do not measure infections that never generated an alert or listed contact, so they do not support perfect case reporting.

**Deaths.** The two reported deaths give only a very small denominator.  The same high recorded surveillance process measures support relatively high death capture, and fatal disease is more visible than mild disease; nevertheless, two deaths cannot establish completeness.  Death reporting is therefore centred slightly above case reporting but retains a wider lower tail than the apparently orderly process measures alone would imply.

The Uganda numerical files provide no community-death or unsafe-burial measure, laboratory-backlog/turnaround measure, care-seeking or access/distrust measure, abscondment measure, insecurity measure, or count-harmonization measure.  These absent signals widen the lower tail rather than supplying unobserved counts.

## Combination and transforms

I combined the directional signals into transparent, judgemental five-point distributions for reporting rate `r = reported / true`, in percentile order `[p05, p25, p50, p75, p95]`.  This is triangulation, not a fitted model.  Relative to the prior, DRC's investigation burden is now `3.805` rather than `3.733` records per confirmed case; that modest deterioration supports a small reduction in the DRC centres.  Uganda's processed snapshot is unchanged, so its distribution is reassessed as unchanged from the same evidence, not extrapolated.

* DRC cases: `r = [0.210, 0.360, 0.510, 0.660, 0.810]` — the high unresolved-investigation burden is dominant.
* DRC deaths: `r = [0.370, 0.520, 0.670, 0.800, 0.910]` — greater fatal-event visibility raises the centre, while unknown community mortality keeps the low tail.
* Uganda cases: `r = [0.740, 0.850, 0.910, 0.955, 0.985]` — high observed follow-up, alert verification, and testing support high but imperfect capture.
* Uganda deaths: `r = [0.700, 0.840, 0.940, 0.975, 0.995]` — high presumed visibility with uncertainty from only two deaths.

For every country-metric, `u = underreporting_rate = 1 - r` and `f = underreporting_factor = 1 / r`.  Both transforms decrease as `r` rises, so each interval reverses reporting-rate tails: `u_q = 1 - r_(1-q)` and `f_q = 1 / r_(1-q)`.  For example, DRC cases has median `u = 1 - 0.510 = 0.490` and median `f = 1 / 0.510 = 1.96078...` (shown as 1.96); its 90% factor interval is `[1 / 0.810, 1 / 0.210] = [1.23457..., 4.76190...]` (shown as [1.23, 4.76]).  This exact reversal is used for all CSV rows.

For context only, the median implied corrected totals are DRC cases `3,802 / 0.510 = 7,454.90...` (about 7,455), DRC deaths `1,707 / 0.670 = 2,547.76...` (about 2,548), Uganda cases `20 / 0.910 = 21.978...` (about 22), and Uganda deaths `2 / 0.940 = 2.12766...` (about 2.1).  They are not forecasts of future counts.

## Self-check

`forecasts/underreporting/2026-08-04.csv` has the specified header and exactly 12 rows: six for each country.  On every row, reporting rate is in `(0, 1]`, underreporting rate is in `[0, 1)`, and underreporting factor is at least 1.  For each country-metric, median and interval bounds use the reversed-tail identities `u = 1 - r` and `f = 1/r`, within the required display rounding.  All rows obey `lo90 <= lo50 <= median <= hi50 <= hi90`; rates are shown to three decimals and factors to two.  Country and metric differences follow the numerical investigation burden and surveillance-process evidence above, while absent indicators are explicitly treated as uncertainty rather than as data.
