# Turning-point forecast — 12 August 2026

## Scope and framing

This is an offline, population-level forecast of the probability that the *reported* curve changes shape. It does not forecast counts, true burden, importation, or under-ascertainment. The run date and forecast date are 2026-08-12; the frozen issue time is 2026-08-12T15:46:48Z.

Included countries are DRC and Uganda. DRC has sustained, expanding transmission. Uganda remains included because its surveillance series records 5 local cases among 20 confirmed cases and the chain is not documented as formally closed, even though it is currently quiescent. No other country is included: the qualitative evidence describes South Kivu as having an imported death from Tshopo with no new confirmed case over the preceding 21 days, not a separate country-level ongoing chain. No single imported-and-recovered event was counted as an affected country.

The weekly endpoints are Sundays: 16 August, 23 August, 30 August, and 6 September 2026. This convention is supported by the newest WHO/AfroWHO situation-report dates represented in `data/context-summaries/context_summary.json` (for example 2026-08-02, a Sunday). Each endpoint is a point-in-time comparison with the anchor trajectory, not the probability that a change has happened at any time by then.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: national DRC cumulative confirmed cases and deaths through 10 August; the metadata identifies INRB/INSP-derived indicators and the 10 August latest values.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda cases through 28 July and the 28 July snapshot (20 confirmed, 2 deaths, 5 local and 15 imported cases, zero active contacts).
* The newest material in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. I used only high-level epidemiological and response context; no operational biomedical detail was used.
* `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`. These support the assessment of incomplete contact coverage, access constraints, and reporting uncertainty. The numerical forecast remains anchored to the processed surveillance series.
* `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`. The border data are static and limited: seven Uganda-entry PoEs, 4,357 mean daily passengers in total, with an unknown averaging window; they are used only as a qualitative reason not to assign zero Uganda re-acceleration risk.
* `prior_forecasts/turning_points/2026-08-03.csv` was inspected as a prior calibration reference only. No prior reasoning note under the required current filename was available, and no prior output was copied.

## Anchors and recent trajectory

### DRC — anchor 10 August 2026

The reliable national anchor is 4,449 cumulative confirmed cases and 2,061 cumulative confirmed deaths on 10 August in `DRC_numerical_data_daily.csv`.

**Cases.** The last two complete seven-day additions are 514 (3,874 minus 3,360, 27 July–3 August) and 575 (4,449 minus 3,874, 3–10 August). The week-on-week ratio is `575 / 514 = 1.12`: recent reported incidence is still increasing and modestly accelerating. Over 14 days, cumulative cases rose from 3,360 to 4,449: `4,449 / 3,360 = 1.324`; `r = ln(1.324) / 14 = 0.2808 / 14 = 0.0201 per day`; implied doubling time `ln(2) / 0.0201 = 34.5 days`; 14-day Rt proxy `exp(0.0201 × 14) = 1.32`. The current read is sustained growth, not a plateau.

**Deaths.** Seven-day additions are 264 (1,751 minus 1,487, 27 July–3 August) and 310 (2,061 minus 1,751, 3–10 August), a ratio of `310 / 264 = 1.17`. Across 14 days, `2,061 / 1,487 = 1.386`; `r = ln(1.386) / 14 = 0.3264 / 14 = 0.0233 per day`; implied doubling time `ln(2) / 0.0233 = 29.8 days`; 14-day Rt proxy `exp(0.0233 × 14) = 1.39`. Reported deaths remain in an increasing regime. Because deaths lag cases by roughly 1–3 weeks, their probability of a regime change is constrained below the corresponding case probability at each horizon despite the currently faster reported death growth.

The current daily path is noisy: the file has a downward cumulative revision on 7 August (3,636 cases and 1,551 deaths), missing deaths on 6 August, and then 4,209 cases/1,916 deaths on 8 August. These are incompatible with a literal daily-incidence read and are treated as revision/backfill artifacts, not evidence of a true dip or peak.

### Uganda — anchor 28 July 2026

The newest Uganda series and snapshot both anchor at 20 cumulative confirmed cases and 2 deaths on 28 July. The series shows 19 cases on 20 June, 20 on 21 June, and 20 on every recorded day from 22 June through 28 July. Thus the most recent two seven-day reported additions are `20 − 20 = 0` and `20 − 20 = 0`; over 37 days `r = ln(20 / 20) / 37 = 0`, so the cumulative-growth Rt proxy `exp(0 × 14) = 1.00` is a mathematical flat-line descriptor, **not** evidence that transmission has Rt=1. The 28 July numerical snapshot repeats 2 deaths from 17 to 28 July: `r = ln(2 / 2) / 11 = 0`; again, this is a reported-data plateau rather than a transmission estimate.

The 28 July snapshot has 5 local cases, 15 imported cases, 18 recoveries, and zero active contacts under follow-up. This supports a quiescent, contained-but-not-closed reported trajectory, so the salient substantial change is re-acceleration. The 15-day lag from the anchor to the forecast date means that absence of reported additions is less informative than in DRC, widening the modest re-acceleration tail. A change in deaths is kept lower than the corresponding case-change probability because of the expected lag and the very small death series.

## Forces, confounders, and probability judgement

For DRC, upward/re-acceleration pressure is supported by the increasing 14-day reported additions, expanding geographic spread and incomplete contact coverage. The effectiveness summary reports a declining follow-up-of-listed-contacts measure (77.7% at 5 August) and substantial detection outside listed contacts, while the latest context summary records access, community-acceptance, and response-capacity constraints in newly affected areas. Static border-mobility evidence supports regional exposure but is not used as a time-series predictor.

Countervailing forces are active risk communication, community engagement, and response scale-up documented in the NPI and context summaries. They make a plateau or peak/decline progressively more plausible over four weeks, but do not yet outweigh the observed national growth. Reporting scale-up, delayed confirmation, backlog clearing, and death backfill can inflate reported growth or make a one-week plateau spurious; the 6–8 August missing/revised values make this especially important. Therefore DRC's most likely endpoint regime remains `continued_trend` at every horizon, with `peak_decline` becoming the leading change mode by +4.

For Uganda, the reported curve has been flat for weeks, the most likely regime is continued quiescence, and any substantial change is mainly re-acceleration. The static Uganda-entry PoE dataset and DRC's continuing growth prevent a zero tail probability, while zero active follow-up contacts and the long stale series support a high continued-quiescence probability. The key uncertainty is reporting recency: its latest official snapshot is 28 July, so a later report could reveal either delayed reporting or a real change; neither is assumed here.

The assigned probabilities are calibrated interior values. At each endpoint, `continued_trend + any_substantial_change = 1`, and `any_substantial_change = plateau + peak_decline + reacceleration`. They are deliberately not forced to be monotone because the classification is the net state at each endpoint.

## Output and manual checks

The CSV has 80 data rows: 40 for each country (2 metrics × 5 events × 4 horizons), with the requested header and two-decimal probabilities. For every country/metric/horizon block, the two identities hold exactly to 0.01 or better; all values are in [0,1]. DRC death any-change probabilities are 0.18, 0.25, 0.33, 0.40 versus case values 0.20, 0.28, 0.37, 0.45. Uganda death values are 0.05, 0.07, 0.10, 0.13 versus cases 0.07, 0.10, 0.13, 0.16. No event probability is a count forecast.

## Leading indicators for the next update

* Revision-stable DRC seven-day confirmed case and death additions, rather than individual daily cumulative changes.
* The share of new DRC cases among already known contacts, and a consistently defined contact follow-up denominator.
* Whether reports from the newly affected areas continue to add health zones or show sustained fall in additions after reporting-delay adjustment.
* Uganda's next dated national surveillance update, new local cases, active contacts, and deaths; distinguish a report-date backlog from a sustained renewed chain.
