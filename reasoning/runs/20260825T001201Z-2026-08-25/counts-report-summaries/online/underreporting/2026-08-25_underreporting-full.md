# Present-state underreporting nowcast — 25 August 2026

## Scope, dates, and sources

This is a country-specific nowcast of **permanent non-ascertainment**: the proportion of events at the stated anchor that will never enter the reported confirmed totals.  It is not a forecast of future infections or deaths, a four-week forecast, or an estimate of late reporting backfill.  `forecast_date` is 2026-08-25 and the frozen issue time is 2026-08-25T00:24:36Z.

The included countries are **DRC** and **Uganda**, the task-specified countries with active/ongoing reported transmission.  A medically evacuated case in Germany is excluded because it is not domestic transmission there; no other country is included on the basis of an importation alone.

* **DRC anchor: 20 August 2026 — 5,375 confirmed cases and 2,557 confirmed deaths.**  These are the last internally coherent paired national observations in `data/processed/DRC_numerical_data_daily.csv`.  The metadata file, `data/processed/DRC_numerical_data_daily_metadata.json`, independently identifies 20 August as the latest date and value for both series.  The 22 August fallback row (2,642 cases, 2,065 deaths) is excluded because it is a non-monotonic partial fallback and the metadata marks it as such; it cannot be treated as a new cumulative national total.
* **Uganda anchor: 28 July 2026 — 20 confirmed cases and 2 deaths.**  `data/processed/uganda/numerical_data_uganda_metadata.json` marks this as the dashboard as-of date, and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` supplies the paired counts plus 831 contacts listed, 821 completing follow-up, zero active contacts, 594 verified alerts, and 3,525 persons tested.  The older country-specific anchor is retained rather than inventing a common-date count.

The outbreak-specific qualitative evidence comes only from the supplied repository summaries: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, which record INSP, WHO, and Africa CDC report histories.  No web count was used.  The sole external calibration is WHO's published historical BVD case-fatality range of approximately 30–50% in the 2007 and 2012 outbreaks ([WHO Disease Outbreak News, 29 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON605)).  It is only a diagnostic benchmark, not an assumed current true CFR or a replacement for surveillance data.

## Estimand and combination

For each country and metric, `r = reported / true` is the permanent reporting rate.  I elicited one five-quantile distribution for `r` after triangulating the signals below.  I did **not** multiply separate penalties: contact, alert, access, community-death, and reconciliation signals describe overlapping parts of the same detection system, and the repository has no independent lists for capture–recapture.

For the ordered reporting-rate quantiles `[p05, p25, p50, p75, p95]`, CSV transforms are evaluated before display rounding: `underreporting_rate = 1-r` and `underreporting_factor = 1/r`.  Thus the lower/upper quantiles reverse under both transforms.  The implied corrected counts shown below are only an aid to interpretation, not output forecasts.

## Evidence, arithmetic, and elicitation

### DRC

The observed confirmed CFR is `2,557 / 5,375 = 0.4757` (47.6%).  The selected medians give a diagnostic corrected CFR of `0.4757 × (r_case / r_death) = 0.4757 × (0.500 / 0.600) = 0.3964` (39.6%).  It lies within WHO's broad historical 30–50% benchmark and supports lower case than death capture, but the benchmark is not used as a stand-alone estimator.

**Cases — downward signals and joint rate.**

* The 9 August national surveillance-quality summary (Africa CDC data through 10 August) says that 82.7% follow-up covers only listed contacts.  About eight contacts were listed per confirmed case against an expected 40–60, corresponding to an estimated **12–18% actual contact-tracing coverage**.  Follow-up was still 84.2%, 82.6%, 83.2%, and 85.3% on 12–15 August; Haut-Uele was 69.7%, then 61.8%, with four health zones absent from its final consolidated report.  This is the strongest downward-pressure signal for case reporting, but it does not imply that only 12–18% of all cases are reported because cases also arise through alerts and care.
* The 5 July national summary records that only **32.4%** of cumulative confirmed infections had been detected through registered-contact follow-up; it attributes infections outside known lists to insecurity, displacement and mobility, delayed detection, community resistance, incomplete investigations, and movement of ill people and bodies.  The 20 July Tshopo summary additionally documents alert-investigation rates as low as **18.2% (4/22)**, with uninvestigated alerts carried forward.
* Care access and data quality widen the low-reporting tail: an escapee was reported in Tshopo on 5 August; the 15 August Tshopo security summary records worsening insecurity; and the national summaries document ongoing harmonisation/reclassification.  These are treated as correlated with the tracing/alert deficit, not additional multiplicative losses.
* The broad national response and a large observed count keep the upper tail below perfect capture rather than supporting an extreme hidden multiplier.

Joint case distribution: `r_case = [0.270, 0.380, 0.500, 0.630, 0.760]`.  Median implied total: `5,375 / 0.500 = 10,750` cases.

**Deaths — downward signals and joint rate.**

* Deaths are more visible to communities and alerts than nonfatal infections, placing their central reporting rate above the case rate.  However, the 1 July national summary records **397/430 (92.3%)** confirmed deaths occurring in the community or before admission as of 5 July, and **400/673 (59.4%)** outside designated treatment centres between 24 June and 19 July.  This makes permanent missed deaths plausible, not merely delayed reporting.
* The 10 August Mangala summary reports that insecurity and a stockout blocked **10** safe-and-dignified-burial operations.  In Bas-Uele, families removed a body before safe-burial procedures and prevented procedures for another suspected death (17–19 August); Haut-Uele also records community removal of bodies and disruption of burial services.  The 17 July Nyankunde summary explicitly links attacks on burial teams with delayed confirmation and under-estimation.
* These mechanisms are counterbalanced by the visibility of a death and continuing death-alert/burial activity, so they lower death capture less than case capture.  Harmonisation affects precision and is not reclassified as permanent undercount.

Joint death distribution: `r_death = [0.340, 0.470, 0.600, 0.720, 0.820]`.  Median implied total: `2,557 / 0.600 = 4,262` deaths (rounded).

### Uganda

The observed confirmed CFR is `2 / 20 = 0.100` (10.0%).  WHO's historical 30–50% BVD benchmark is not imposed on this 20-case, two-death cohort: doing so would confuse a small observed outcome count with permanent missed deaths and manufacture a result unsupported by the country data.

**Cases — upward and residual downward signals.**

* At the 28 July source snapshot, `821 / 831 = 0.9880` (98.8%) of listed contacts had completed follow-up, zero contacts remained active, 594 alerts had been verified, and 3,525 persons had been tested.  The supplied prior country summaries record that contact lists had closed with no new linked case, supporting high ascertainment.
* The residual blind spot remains non-zero: `10 / 831 = 1.2%` of listed contacts lack a recorded completed follow-up, the event total is small, and documented cross-border movement means not all potentially exposed people are necessarily in a recorded list.  These concerns set uncertainty rather than adding a separate penalty.

Joint case distribution: `r_case = [0.680, 0.790, 0.880, 0.940, 0.980]`.  Median implied total: `20 / 0.880 = 22.7` cases.

**Deaths — upward and residual downward signals.**

Deaths are more likely to become an alert than nonfatal infections.  The closed contact lists, high documented follow-up, and alert coverage therefore support a slightly higher central death reporting rate than case reporting.  The two-death denominator, the residual 1.2% uncompleted-contact record, and cross-border/access uncertainty retain a material lower tail and preclude perfect ascertainment.

Joint death distribution: `r_death = [0.720, 0.840, 0.920, 0.965, 0.985]`.  Median implied total: `2 / 0.920 = 2.17` deaths.

## Validation

The CSV has the required header and **12 rows**: six rows each for DRC and Uganda.  Every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least one.  Every country–metric group was transformed from one unrounded reporting-rate distribution, so `u = 1-r` and `f = 1/r` hold for the median and all reported bounds within the specified three-decimal rate and two-decimal factor rounding.  Each row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.

The DRC case/death difference follows the higher visibility of deaths but the large and persistent community-death/burial blind spot.  The DRC–Uganda difference follows the documented incomplete DRC contact/alert/access system versus Uganda's near-closed tracked-contact snapshot, while Uganda's small denominator widens its residual uncertainty.  These estimates exclude known-event processing delay and reconciliation backfill; they concern only events permanently absent from confirmed surveillance.
