# Turning-point forecast — 2026-08-12

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *reported* cases or deaths curve has a different endpoint regime at each weekly horizon than at the anchor. `continued_trend`, `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive endpoint classifications; `any_substantial_change` is the sum of the latter three. These are probabilities of curve-shape change, not count forecasts, spillover probabilities, or estimates of under-ascertainment.

Forecast date is 2026-08-12, with frozen issue time 2026-08-12T15:46:48Z and source commit 59a55cc42b97df638d8a414001e7f8b1fd45199b. The newest situation-report dates represented in the repository summaries reach 2026-08-09, a Sunday. The next Sunday reporting week-endings are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. `days_from_anchor` is measured from each country/metric anchor to those endpoint dates.

## Countries included and excluded

DRC is included because the repository summaries describe ongoing national transmission. Uganda is included because the task explicitly requests the cross-border country even though the repository summary records its national outbreak as formally ended on 2026-07-28; its rows are therefore a closed-chain surveillance scenario in which the salient substantial change is reacceleration/reintroduction, not an assertion that Uganda is currently transmitting. The latest Uganda snapshot records no active contacts and no admissions.

No other country is included. Single imported or recovered detections in other countries, and formally closed or silent subnational chains, are excluded from the country-level forecast. Uganda's inclusion is the explicit task exception and is flagged here so it is not mistaken for ongoing national transmission.

## Sources and reproducibility

### Outbreak data (repository source of all numerical values)

- `data/processed/DRC_numerical_data_daily.csv`, with its accompanying `data/processed/DRC_numerical_data_daily_metadata.json`, supplies the DRC cumulative confirmed case and death series through 2026-08-10. The metadata traces the series to INSP/INRB processed national daily files: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv).
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json`, supply Uganda's dashboard snapshot through 2026-07-28.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` were reviewed for active/ended status, reporting quality, geographic spread, response context, and the Uganda closure. Operational biological or clinical details were not used.
- The preceding solution `prior_forecasts/turning_points/2026-08-11_full.csv` and `reasoning/2026-08-11_turning-point-forecast-full.md` were used only for comparison and calibration, not copied as current output.

### High-level method context

- Cori et al. (2013), [time-varying reproduction-number framework](https://pubmed.ncbi.nlm.nih.gov/24043437/), supports using recent incidence growth as a descriptive transmissibility-oriented signal. No fitted Rt estimate is claimed here.
- The EpiNowcast [reporting-delay guide](https://www.epinowcast.org/GuideToSTLTReportingDelays/paper/) (accessed 2026-08-12) and its [package documentation](https://epinowcast.org/) support treating recent right-truncation, reporting delays, missing data, and sharp reporting-practice changes as uncertainty rather than automatically as transmission turns.
- WHO's [emergency situation-report archive](https://www.who.int/emergencies/situation-reports) (accessed 2026-08-12) is used only as general context for official situation-report revision and surveillance reporting; no outbreak count was taken from the web.

The generation-time proxy requested in the task is calculated descriptively as `exp(14r)`, where `r = ln(C_t/C_{t-n})/n`; doubling time is `ln(2)/r` when r is positive. These are report-date cumulative-series diagnostics, not causal transmission estimates. Because deaths lag cases by approximately 1–3 weeks, death regime-change probabilities are constrained below matching case probabilities.

## Anchors and dynamics

### DRC

- Cases anchor: **4,449 cumulative confirmed cases on 2026-08-10**. The latest values are monotonic after the 2026-08-07 reconciliation point: 4,209 on 2026-08-08, 4,381 on 2026-08-09, and 4,449 on 2026-08-10.
- Cases arithmetic: 2026-08-03 (3,874) to 2026-08-10: +575 in 7 d (82.1/d; ratio 1.148; r=0.0198/d; doubling 35.1 d; descriptive exp(14r)=1.32); 2026-07-27 (3,360) to 2026-08-10: +1089 in 14 d (77.8/d; ratio 1.324; r=0.0201/d; doubling 34.6 d; descriptive exp(14r)=1.32); 2026-07-20 (2,473) to 2026-08-10: +1976 in 21 d (94.1/d; ratio 1.799; r=0.0280/d; doubling 24.8 d; descriptive exp(14r)=1.48).
  Read: sustained reported growth, with the 7–14 day rate broadly steady near r=0.020/day and the 21-day rate lower than the preceding longer-run rate. This is deceleration in growth rate, not a plateau or decline.
- Deaths anchor: **2,061 cumulative confirmed deaths on 2026-08-10**. The series has a missing death value on 2026-08-06 and a sharp 2026-08-07 drop to 1,551 before 1,916 on 2026-08-08, 2,011 on 2026-08-09, and 2,061 on 2026-08-10.
- Deaths arithmetic: 2026-08-03 (1,751) to 2026-08-10: +310 in 7 d (44.3/d; ratio 1.177; r=0.0233/d; doubling 29.8 d; descriptive exp(14r)=1.39); 2026-07-27 (1,487) to 2026-08-10: +574 in 14 d (41.0/d; ratio 1.386; r=0.0233/d; doubling 29.7 d; descriptive exp(14r)=1.39); 2026-07-20 (999) to 2026-08-10: +1062 in 21 d (50.6/d; ratio 2.063; r=0.0345/d; doubling 20.1 d; descriptive exp(14r)=1.62).
  Read: sustained reported growth, but with a lagged and more revision-sensitive signal than cases.

### Uganda

- Cases anchor: **20 cumulative confirmed cases on 2026-07-28**. The in-repository daily case series reports 0 new confirmed cases on each day from 2026-07-21 through 2026-07-28; over 7 and 14 days the cumulative increment is 0, r=0.000/day, and the nominal `exp(14r)` is 1.00 but is not a meaningful transmission estimate for a quiescent closed chain. The latest numerical snapshot records 15 imported cases, 5 local cases, 18 recoveries, and 0 active contacts under follow-up.
- Deaths anchor: **2 cumulative deaths on 2026-07-28**. The numerical snapshot is unchanged over its reported dates from 2026-07-17 through 2026-07-28, with 0 current admissions and 0 active contacts. The reported death curve is flat; the relevant change is a future reacceleration signal, and the death-change probabilities are kept below the case-change probabilities.

## Confounders and probability balance

### DRC

The 2026-08-07 fall in cumulative cases/deaths is not interpreted as a biological peak: it reverses immediately in the next two observations, the death series has a missing value immediately before it, and the repository summaries describe harmonisation/reclassification, intermittent provincial reporting, incomplete contact and alert follow-up, and retrospective death updates. These features can mimic a turn through backlog release, reconciliation, death backfill, or right-edge truncation. The anchor therefore uses the latest reliable post-reconciliation observation, 2026-08-10, while retaining reporting uncertainty in all horizons.

Upward forces are the positive recent growth, continued spread across multiple DRC provinces/health zones, mobility-linked geographic extension, and incomplete surveillance in some newly affected areas. Downward/turning forces are the broadly lower recent growth rate than the earlier 21–28 day rate, ongoing case finding and contact follow-up, and the possibility that a large early wave is reaching a reporting plateau. The later-horizon change mass is consequently split mainly between plateau and peak_decline, with a smaller but material reacceleration component. The single-report apparent drop is treated as an artifact unless sustained across reconciled reporting weeks.

Deaths receive less change mass than cases at every same-date horizon because the death curve is lagged and more exposed to backfill; the remaining mass is not a forecast of mortality level.

### Uganda

The strong downward/steady forces are 0 reported cases for the latest repository run, 0 active contacts, 0 admissions, 18 recoveries, and the formal 2026-07-28 closure. The upward alternative is a renewed linked/cross-border chain from the still-ongoing DRC outbreak and mobility corridors described in the repository spread summary. Hence the small non-continued mass is concentrated in `reacceleration`, with only small plateau/peak-decline mass to preserve calibrated interior probabilities. Because the snapshot is 15 days older than the forecast date, the probabilities are not driven to zero.

## Endpoint probability summary

The following values are endpoint snapshots, not cumulative probabilities of a change having occurred by that week. A transient rise then return to the anchor trajectory is classified by its net endpoint as `plateau`, as specified in the task.

| Country / metric | +1 (16 Aug) C/A/P/D/R | +2 (23 Aug) C/A/P/D/R | +3 (30 Aug) C/A/P/D/R | +4 (6 Sep) C/A/P/D/R |
|---|---|---|---|---|
| DRC cases | .69/.31/.13/.08/.10 | .60/.40/.17/.11/.12 | .52/.48/.20/.15/.13 | .45/.55/.22/.18/.15 |
| DRC deaths | .74/.26/.11/.07/.08 | .66/.34/.14/.10/.10 | .58/.42/.17/.13/.12 | .51/.49/.19/.16/.14 |
| Uganda cases | .86/.14/.03/.02/.09 | .83/.17/.03/.02/.12 | .80/.20/.04/.03/.13 | .77/.23/.05/.03/.15 |
| Uganda deaths | .91/.09/.02/.01/.06 | .88/.12/.03/.02/.07 | .85/.15/.03/.03/.09 | .82/.18/.04/.03/.11 |

C/A/P/D/R means `continued_trend` / `any_substantial_change` / `plateau` / `peak_decline` / `reacceleration`.

## Leading indicators and key uncertainties

For DRC, the leading indicators are several reconciled weekly increments, persistence or reversal of the recent growth-rate slowdown, geographic concentration versus new affected areas, completeness of alert investigation and contact follow-up, and whether death increments continue to follow case increments after the lag. For Uganda, the leading indicator is a newly reported linked cluster that persists across successive reconciled reports, together with any return of active contacts or admissions.

Key uncertainties are report-date rather than onset-date data, retrospective reclassification, backlog and death backfill, missing values, right-truncation at the reporting edge, uneven subnational reporting, and the dated Uganda snapshot. The artifact should therefore be read as a calibrated regime-probability assessment, not as a prediction of counts or of hidden transmission.

## Script and validation

The output was generated by `tmp/turning_points_forecast.py` from the repository CSVs and the probability table above. The validation run checks exact header, 40 rows per country, probability bounds, event identities, horizon dates, and the death-versus-case constraint.
