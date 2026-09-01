# Turning-point forecast: 2026-09-01

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the shape of reported case or death incidence changes at each weekly endpoint over the next four weeks. It is not a forecast of case or death counts, spillover, under-ascertainment, or operational response. Each endpoint is compared with the current country anchor; probabilities are not cumulative and are not forced to be monotone.

Run context: forecast date 2026-09-01 UTC; shared issue time 2026-09-01T16:01:42Z; frozen source commit db1d6c81512cfb49f3f95bc5558c64430c33bd41; task turning-points; online/all-data mode.

The next Sunday reporting week-endings are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. The horizon dates and lead times are recorded in the CSV.

## Countries included and excluded

- DRC is included: the latest in-repository national series is active through 2026-08-30.
- Uganda is retained because the task explicitly requests the cross-border country. Its in-repository series is quiescent through 2026-07-28 and local surveillance summaries record the Ministry of Health declaration that the outbreak was over on 2026-07-28. Under a strict active-only rule Uganda would be excluded; here it is treated as a formally closed, zero-incidence baseline whose salient possible change is renewed sustained reported transmission. This is not a spillover probability.
- No other country is included. Single imported/recovered cases and countries without active or requested cross-border episode evidence are excluded.

## Data and sources

Outbreak figures come only from the repository. DRC anchors and series are from data/processed/DRC_numerical_data_daily.csv, whose metadata links the confirmed-case and confirmed-death series to the INSP/INRB processed files and gives the latest source values and report fallback for INSP Situation Report 108 (reporting date 2026-08-30): case-series raw source https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv, death-series raw source https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv, and INSP report page for 2026-08-30 https://insp.cd/sitrep-n108-mvebdb-30-08-2026/. Uganda figures are from data/processed/uganda/numerical_data_uganda_cases.csv and data/processed/uganda/numerical_data_uganda_numerical_values.csv, with the repository metadata stating dashboard-as-of 2026-07-28.

Qualitative evidence was read from the newest local context, spread, NPI and web-research summaries and screened report histories, especially INSP reports through 2026-08-30/31 and WHO/Africa CDC summaries. The local context summary records persistent gaps in contact follow-up and point-of-entry/control reporting, refusals and access constraints; these are used only as high-level surveillance and reporting-quality context. The local spread summary records active DRC transmission through the 2026-08-28 report history. The prior solution prior_forecasts/turning_points/2026-08-25_full.csv was reviewed for calibration/continuity and was not copied.

Bounded method/context sources already screened in the repository:

- WHO IHR Emergency Committee meeting report, published 2026-08-28, gives a surveillance-adjusted case-based doubling time of 52 days and Rt 1.24 and a mortality-based doubling time of 21 days and Rt 1.55 as of 2026-08-12, while warning that low ascertainment can understate transmission: https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report.
- Bouhentala, medRxiv, posted 2026-07-17, reconstructed symptom-onset surveillance and reported Rt 1.28 on 2026-07-07, while cautioning that a flat reported series can reflect a detection ceiling rather than a true transmission plateau: https://doi.org/10.64898/2026.07.16.26358218.
- INRB Kinshasa genomic-epidemiology summary, posted 2026-07-09, reported an 11.7-day phylodynamic epidemic doubling estimate through 2026-06-23 and possible early-June deceleration; it is used only as historical growth context, not as an anchor: https://virological.org/t/genomic-epidemiology-of-the-ongoing-2026-bundibugyo-virus-disease-outbreak-in-the-democratic-republic-of-the-congo/1045.
- WHO/Africa CDC summaries in the repository record Uganda's 2026-07-28 closure and continued cross-border readiness because of DRC transmission; the official WHO event page is https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026.

No operational biological or clinical-method details were used.

## Calculation and anchor read

For each DRC metric, the reported cumulative-series growth rate was calculated as r_n = ln(C_t/C_(t-n))/n, with cumulative-report doubling time T2 = ln(2)/r_n. A simple 14-day-generation-time proxy was calculated as exp(14 r_n); this is a transparent directional proxy, not a fitted Rt model. Weekly incidence windows are exact differences between cumulative values seven calendar days apart; missing dates were not interpolated.

### DRC

- Cases anchor: 6,100 cumulative confirmed cases on 2026-08-30.
- Deaths anchor: 2,950 cumulative confirmed deaths on 2026-08-30.
- Cases: the latest seven-day window is 6,100 - 5,584 = 516, versus 563 in the preceding window (516/563 = 0.92 most recently; the earlier 563/640 = 0.88). The seven-day cumulative ratio is 6,100/5,584 = 1.092, giving r = 0.0126/day and T2 = 54.9 days; over 14 days, 6,100/5,021 = 1.215, r = 0.0139/day, T2 = 49.9 days, proxy Rt = 1.21; over 28 days, 6,100/3,802 = 1.604, r = 0.0169/day, T2 = 41.1 days. Read: still growing cumulatively, with decelerating reported incidence; no confirmed peak.
- Deaths: the latest seven-day window is 2,950 - 2,680 = 270, versus 302 in the preceding window (270/302 = 0.89 most recently; the earlier 302/367 = 0.82). The seven-day cumulative ratio is 2,950/2,680 = 1.101, r = 0.0137/day, T2 = 50.5 days; over 14 days, 2,950/2,378 = 1.241, r = 0.0154/day, T2 = 45.0 days, proxy Rt = 1.24; over 28 days, 2,950/1,707 = 1.728, r = 0.0195/day, T2 = 35.5 days. Read: positive but decelerating reported death accumulation, with the expected lag behind cases.

The balance is mixed. Downward/turning forces are the two consecutive reductions in seven-day reported increments and lower current log-growth than the 28-day comparison. Upward/persistence forces are still-positive growth, the WHO committee's Rt estimates above one, ongoing geographic activity in DRC, and qualitative evidence of incomplete surveillance, access disruption and strained capacity that can sustain transmission and also delay reporting. The recent fall is therefore treated as a possible soft inflection, not a validated peak. The CSV gives cases a higher endpoint-change probability than deaths at every horizon; death probabilities are additionally moderated by the 1-3 week reporting lag.

### Uganda

- Cases anchor: 20 cumulative confirmed cases on 2026-07-28.
- Deaths anchor: 2 cumulative confirmed deaths on 2026-07-28.
- The Uganda case file records 20 cumulative cases from 2026-06-21 through 2026-07-28, with zero new confirmed cases on every listed date in that interval. The numerical-values snapshot is also 20 cases and 2 deaths on 2026-07-17, 20, 21 and 28 July. Thus the reported read is quiescent/closed, not growing; r = 0 over the available late window and no meaningful doubling/halving time or Rt proxy is estimable.

The dominant endpoint regime is continued trend (continued absence of reported cases/deaths). Small, rising probabilities of reacceleration represent renewed sustained reported transmission during a long horizon in the context of ongoing DRC transmission and documented cross-border readiness concerns; they are not probabilities of a particular importation event. Because the Uganda anchor is stale by the run date, the probabilities retain more uncertainty than a contemporaneous closed-outbreak series would. A zero report could also be a surveillance gap, but the local summaries record closure and completed follow-up, so the baseline remains low-change.

## Probability rationale by horizon

The tables show probabilities in the CSV order: continued trend / any substantial change / plateau / peak-decline / reacceleration.

| Country, metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| DRC cases | 0.44 / 0.56 / 0.29 / 0.10 / 0.17 | 0.38 / 0.62 / 0.31 / 0.16 / 0.15 | 0.34 / 0.66 / 0.32 / 0.20 / 0.14 | 0.30 / 0.70 / 0.33 / 0.24 / 0.13 |
| DRC deaths | 0.52 / 0.48 / 0.25 / 0.12 / 0.11 | 0.45 / 0.55 / 0.27 / 0.18 / 0.10 | 0.40 / 0.60 / 0.29 / 0.21 / 0.10 | 0.35 / 0.65 / 0.30 / 0.25 / 0.10 |
| Uganda cases | 0.96 / 0.04 / 0.01 / 0.01 / 0.02 | 0.94 / 0.06 / 0.01 / 0.01 / 0.04 | 0.92 / 0.08 / 0.01 / 0.01 / 0.06 | 0.90 / 0.10 / 0.01 / 0.01 / 0.08 |
| Uganda deaths | 0.97 / 0.03 / 0.01 / 0.01 / 0.01 | 0.95 / 0.05 / 0.01 / 0.01 / 0.03 | 0.93 / 0.07 / 0.01 / 0.01 / 0.05 | 0.91 / 0.09 / 0.01 / 0.01 / 0.07 |

For DRC cases, endpoint any-substantial-change is 0.56, 0.62, 0.66, 0.70 at +1 through +4. The plateau share grows as the recent deceleration has time to persist; peak-decline rises more slowly because cumulative growth remains positive and reporting/access confounding makes a clear sustained decline harder to call; reacceleration stays material because surveillance incompleteness, mobility and response constraints leave upward pressure. Continued trend remains the single largest case regime at +1, while plateau becomes the largest single regime by +4.

For DRC deaths, endpoint any-substantial-change is 0.48, 0.55, 0.60, 0.65. The change probability is below cases at each matching horizon, while plateau/peak-decline weights rise later to reflect lagged deaths. Reacceleration is lower than for cases because a same-horizon death resurgence would normally require a preceding case resurgence and because death reporting is more vulnerable to backfill.

For Uganda cases, any-substantial-change is 0.04, 0.06, 0.08, 0.10, dominated by reacceleration. Uganda deaths are 0.03, 0.05, 0.07, 0.09, always no higher than cases and with a further lag constraint. The tiny plateau and peak-decline allocations preserve the mutually exclusive endpoint taxonomy even though a closed zero-incidence trajectory is substantively continued trend.

## Confounders, leading indicators, and uncertainties

The principal confounder is ascertainment rather than biology: retrospective reconciliation, delayed reporting, incomplete contact and point-of-entry/control reporting, access/security interruptions, care-capacity strain, refusal of response activities, and right-truncation can make a reported curve appear to plateau, peak, or rebound without a corresponding change in transmission. The latest DRC context summaries specifically document incomplete reporting and persistent access/response constraints through late August; the latest DRC anchor is Sunday 2026-08-30, so the first endpoint will still be sensitive to revisions.

Leading indicators for a genuine DRC turn are repeated declines in exact seven-day incidence windows across successive reporting weeks, followed by stabilization or decline in deaths after the expected lag, together with improved completeness and fewer retrospective revisions. Leading indicators for reacceleration are a renewed rise in case windows across more than one week, spread into active health zones accompanied by consistent reporting, and a later aligned rise in deaths. For Uganda, the leading indicator is any confirmed case after the closed zero-incidence baseline, with corroborating consistency across successive reports; the main uncertainty is the long gap between the repository's 2026-07-28 snapshot and the 2026-09-01 forecast date.

All output probabilities are rounded to two decimals. The CSV was generated by tmp/turning_points_generate.py and checked for 80 rows total (40 per country), header/field validity, probability bounds, both coherence identities, and the death-change constraint.

