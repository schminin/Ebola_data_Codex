# 2026-08-11 Ebola underreporting nowcast (offline, counts-only)

## Scope, date, and evidence

This is a present-state estimate of the **permanent** undercount: the fraction of infections or deaths that will never be captured in reported confirmed counts.  It is keyed to the country-specific `anchor_date`; it excludes late-reporting backfill and is not a +1 to +4 week forecast of counts, transmission regime, or spillover.  The run contract supplies `forecast_date = 2026-08-11`, frozen issue time `2026-08-11T06:55:07Z`, frozen source commit `45f18d8d70712cf565e23e7fccb4fc11f2ef8013`, and offline/counts-only mode.

I read the latest processed numerical series and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the required offline companion prior, `reasoning/2026-08-04_underreporting.md`, and its corresponding `prior_forecasts/underreporting/2026-08-04.csv`, as prior/comparison evidence only; the present distributions below were independently reassessed from the current frozen series.

The DRC national INSP-derived series has its latest complete confirmed case/death row on **2026-08-08**, with **4,209 cases and 1,916 deaths**.  The metadata independently records those same latest values and dates for the INSP national case and death indicators, so this authoritative national source is used and DRC has `anchor_date = 2026-08-08`.  The 2026-08-07 row is lower (3,636 cases, 1,551 deaths), but is a separate date and the metadata identifies it as an INSP fallback report with a limited indicator grid; it does not override the later 2026-08-08 national values.  Uganda's case series and metadata end on **2026-07-28** with **20 confirmed cases**; the matching 2026-07-28 numerical snapshot reports **2 deaths**, so Uganda has `anchor_date = 2026-07-28`.

DRC and Uganda are included as the currently affected countries stipulated in the task.  Uganda is not excluded as a single imported/recovered medevac-only case: the matching snapshot reports 5 local and 15 imported cases.  No other country with active reported transmission appears in the frozen data.  I found no repository-cited expected BDBV CFR band; therefore **no external CFR benchmark or CFR-derived multiplier was applied**.

## Signals and hand arithmetic

### DRC — 2026-08-08 anchor

**Cases.** The observed national CFR is `1,916 / 4,209 = 0.455215...`, or **45.5%**.  With no in-repository expected BDBV CFR band, this is only a directional signal compatible with preferential capture of severe disease; it is not converted into a mechanical multiplier.  The latest available under-investigation indicator is 14,673 on 2026-08-05, while its matching confirmed-case count is 4,053: `14,673 / 4,053 = 3.62077...` investigation records per reported confirmed case.  On the same date 694 suspected cases were in isolation: `694 / 4,053 = 0.171231...`.  These records are neither confirmed infections nor a positivity denominator, so they are not added to true cases.  They do indicate a large unresolved detection/investigation burden, which pulls permanent case reporting down and leaves a substantial low-reporting tail.  The indicator is three days older than the case/death anchor, which adds uncertainty.

**Deaths.** The same 45.5% observed CFR is directionally consistent with missed less-severe disease but cannot identify death completeness without an expected CFR or outcome-delay series.  The latest suspected-death value is 91 on 2026-07-11 (metadata and series): because it is stale and lacks a matching current denominator, it is not a current community-death share and is not used as a count adjustment.  Deaths are generally more visible to surveillance than milder infections, so the death-reporting distribution is centred above the case-reporting distribution; the lack of a current community-death measure preserves a material low-reporting tail.

The read DRC numerical sources contain no quantified community-death share, unsafe-burial count, contact-follow-up denominator or coverage, test turnaround/laboratory backlog, care-seeking/distrust, abscondment, insecurity/M23-zone access, or count-harmonization measure.  Each absent signal is treated as uncertainty, not assigned an invented point adjustment.  The visible 2026-08-07 downward revision/fallback and incomplete indicators near the anchor also support wider rather than narrower intervals.

### Uganda — 2026-07-28 anchor

**Cases.** The matching numerical snapshot reports 20 confirmed cases, 2 deaths, 5 local cases, 15 imported cases, 18 recoveries, zero current admissions, 831 contacts listed all time, 821 contacts completing 21-day follow-up, 604 total alerts, 594 verified alerts, and 2,482 persons tested.  Hand arithmetic: observed CFR `2 / 20 = 0.100` (**10.0%**); local-case share `5 / 20 = 0.250` (**25.0%**); completed follow-up `821 / 831 = 0.987966...` (**98.8%**); verified alerts `594 / 604 = 0.983444...` (**98.3%**); and tests per alert `2,482 / 604 = 4.10927...`.  High recorded contact completion, alert verification, and testing intensity support much higher reported-case coverage than DRC.  They do not capture infections that never created an alert or listed contact, and the latest snapshot is dated 2026-07-28, so they do not support perfect reporting.

**Deaths.** Only two deaths are reported: `2 / 20 = 0.100`.  The recorded surveillance-process measures and greater visibility of fatal illness support reporting marginally higher than for cases, but a denominator of two cannot establish completeness; accordingly the death distribution has a wider low-reporting tail than the process measures alone might suggest.

The Uganda numerical sources contain no community-death or unsafe-burial measure, laboratory backlog/turnaround measure, care-seeking/access/distrust measure, abscondment measure, insecurity measure, or count-harmonization measure.  These missing signals broaden the lower tail rather than supply unobserved counts.

## Combination, transforms, and contextual corrected totals

I combined the directional evidence above into transparent judgemental five-quantile distributions for reporting rate `r = reported / true`, ordered `[p05, p25, p50, p75, p95]`.  This is triangulation rather than a fitted model.  The DRC unresolved-investigation ratio and elevated observed CFR dominate case uncertainty; deaths have higher expected event visibility but no direct community-mortality measure.  Uganda's high observed surveillance-process completion dominates both metrics, moderated by the small number of local cases/deaths and the stale snapshot.

* DRC cases: `r = [0.200, 0.350, 0.500, 0.650, 0.800]`.
* DRC deaths: `r = [0.350, 0.500, 0.650, 0.790, 0.900]`.
* Uganda cases: `r = [0.720, 0.840, 0.900, 0.950, 0.980]`.
* Uganda deaths: `r = [0.680, 0.820, 0.920, 0.970, 0.990]`.

For each country and metric, `u = underreporting_rate = 1 - r` and `f = underreporting_factor = 1 / r`.  These transformations decrease as `r` rises, so interval endpoints use the reversed reporting tails: `u_q = 1 - r_(1-q)` and `f_q = 1 / r_(1-q)`.  For example, DRC cases has median `u = 1 - 0.500 = 0.500` and median `f = 1 / 0.500 = 2.00`; its 90% factor interval is `[1 / 0.800, 1 / 0.200] = [1.25, 5.00]`.  The same calculation generated every CSV row.

For context only, the median implied corrected totals are DRC cases `4,209 / 0.500 = 8,418`; DRC deaths `1,916 / 0.650 = 2,947.692...` (about 2,948); Uganda cases `20 / 0.900 = 22.222...` (about 22); and Uganda deaths `2 / 0.920 = 2.17391...` (about 2.2).  These are not future count forecasts.

## Self-check

`forecasts/underreporting/2026-08-11.csv` has the exact requested header and 12 rows: six per included country.  Every reporting rate is in `(0, 1]`, every underreporting rate is in `[0, 1)`, and every factor is at least 1.  For every country-metric, the median and both interval bounds follow `u = 1 - r` and `f = 1/r` with reversed tails, within display rounding; all rows satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`.  Rates are shown to three decimal places, factors to two; case/death and country differences follow the observed numerical signals and explicitly identified uncertainty above.
