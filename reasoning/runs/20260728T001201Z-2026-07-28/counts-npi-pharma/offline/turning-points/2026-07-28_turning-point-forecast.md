# Turning-point forecast — 28 July 2026

## Scope, source discipline, and frame

This offline forecast uses only files read in this repository and the supplied run date, **2026-07-28**. It estimates the probability that the *reported* curve at each future Sunday snapshot has a different endpoint regime from its anchor trajectory; it does not forecast count levels, true incidence, spillover, or under-ascertainment. The 27 July reasoning note was read as a prior only; the calculations and probability elicitation below were made from the current frozen data.

Countries assessed are **DRC** and **Uganda**, as specified for currently affected countries. DRC has continuing reported growth. Uganda is retained: its dashboard has a contained but not formally closed chain. France is excluded: `data/npi-summaries/npi_summary.json` describes one imported traveller and reports that all five flight contacts completed 21-day monitoring by 19 July, rather than an ongoing national chain. No other ongoing country numerical series is available in the repository.

Sources actually read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: national INSP-confirmed series through 25 July (SitRep 72) and source provenance.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda dashboard series and status through 21 July.
- `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: response measures and their report dates. The former includes an INSP report dated 26 July for the 25 July sitrep and AFRO-WHO reports dated Sundays, including 19 July; this supports Sunday week-endings.
- `reasoning/2026-07-27_turning-point-forecast.md`: prior only.

`data/context-summaries/`, `data/spread-summaries/`, `data/web_research/`, and acceptance/effectiveness summaries are absent in this frozen workspace. They were not reconstructed from external information. There is no positivity series, so no positivity trend is estimated.

The Sundays on or after the forecast date are 2, 9, 16, and 23 August. All horizons are point-in-time endpoint comparisons, not probabilities that a change has occurred at any time before the horizon.

| Horizon | Snapshot date | DRC lead from 25 Jul | Uganda lead from 21 Jul |
|---|---:|---:|---:|
| +1 | 2026-08-02 | 8 days | 12 days |
| +2 | 2026-08-09 | 15 days | 19 days |
| +3 | 2026-08-16 | 22 days | 26 days |
| +4 | 2026-08-23 | 29 days | 33 days |

## Current reported dynamics

### DRC — anchor: 25 July, 3,200 confirmed cases and 1,405 confirmed deaths

The national INSP series is the anchor. It gives 1,926 cases and 702 deaths on 11 July, 2,344 and 930 on 18 July, and 3,200 and 1,405 on 25 July.

For cases, reported additions are `2,344 − 1,926 = 418` in 11–18 July and `3,200 − 2,344 = 856` in 18–25 July. The week-over-week addition ratio is `856 / 418 = 2.05`. The 14-day cumulative growth calculation is `r = ln(3,200 / 1,926) / 14 = ln(1.6615) / 14 = 0.0363/day`; doubling time is `ln(2) / 0.0363 = 19.1 days`; the requested 14-day-generation Rt proxy is `exp(14 × 0.0363) = 1.66`. For the latest seven days, `r = ln(3,200 / 2,344) / 7 = ln(1.3652) / 7 = 0.0445/day`, doubling time `0.6931 / 0.0445 = 15.6 days`, and proxy `exp(14 × 0.0445) = 1.86`. Unadjusted reported cases are accelerating.

For deaths, additions are `930 − 702 = 228` and `1,405 − 930 = 475`; the addition ratio is `475 / 228 = 2.08`. Over 14 days, `r = ln(1,405 / 702) / 14 = ln(2.0014) / 14 = 0.0496/day`; doubling time is `0.6931 / 0.0496 = 14.0 days`; the analogous proxy is `exp(14 × 0.0496) = 2.00`. Over the latest seven days, `r = ln(1,405 / 930) / 7 = ln(1.5108) / 7 = 0.0589/day`, doubling time `0.6931 / 0.0589 = 11.8 days`, and proxy `exp(14 × 0.0589) = 2.28`. Thus the reported death curve also accelerates, but its interpretation must lag cases by roughly 1–3 weeks.

There is a material reporting-artifact warning. On 22 July, the source adds 369 of the 856 latest-week cases: `369 / 856 = 43.1%`; and 236 of the 475 deaths: `236 / 475 = 49.7%`. Removing that day leaves `856 − 369 = 487` cases and `475 − 236 = 239` deaths, for adjusted week-on-week addition ratios of `487 / 418 = 1.17` and `239 / 228 = 1.05`. The common-date jump in both outcomes, combined with lack of onset dates, is consistent with a partial backlog/reclassification rather than a same-day transmission change. The residual additions still support growth, so the modal endpoint is continued growth, but a plateau or peak becomes more plausible with lead time.

Upward pressure is represented by persistent non-backlog additions and 12,010 suspected cases under investigation at the anchor (from the same 25 July INSP row). Downward pressure is the documented active case finding, retrospective and mortality surveillance, contact follow-up, screening in Ituri/North Kivu/Tshopo, 22 treatment/care facilities and about 841 beds by 19 July, 16 diagnostic units by 19 July, IPC expansion, and community engagement (`npi_summary.json`). The EBO-PEP obeldesivir study and an Ebola vaccine clinical trial remained ongoing through 24 July (`pharma_summary.json`); they are supportive response signals, not assumed immediate population effects. These opposing forces motivate substantial-change probabilities for cases of 0.29, 0.38, 0.45, and 0.51 at +1 to +4; deaths are deliberately lower (0.23, 0.32, 0.39, 0.45) because of the lag and death-backfill uncertainty.

### Uganda — anchor: 21 July, 20 confirmed cases and 2 deaths

The Uganda dashboard values on 17, 20, and 21 July are identical: 20 confirmed cases, 2 deaths, 0 active contacts under follow-up, and 0 current admissions. The case series rises from 19 to 20 on 21 June and then lists zero new cases on every date from 22 June through 21 July: `20 − 20 = 0` additions over 29 days. Weekly additions are consequently zero; a ratio `0 / 0`, positive cumulative growth rate, doubling/halving time, and Rt proxy are undefined and are not fabricated. The late death snapshots are also unchanged at 2, so no positive death-growth interval is available. The present regime is contained/quiescent reported transmission, not a declining DRC-like curve.

The endpoint change of practical interest is therefore `reacceleration`: renewed, sustained detected transmission. The strong downward signals are completed 21-day follow-up for contacts, zero active contacts/admissions, designated isolation, enhanced surveillance including non-trauma deaths, risk communication, airport/border screening and movement restrictions (`npi_summary.json`). Continuing exposure pressure from the active DRC outbreak and imperfect visibility of cross-border movement are the principal upward uncertainties, not numerical forecasts. The case change probability is centred on reacceleration (0.11, 0.13, 0.15, 0.16 from +1 to +4); a smaller plateau/peak allocation retains the full endpoint taxonomy for a short detected cluster that has resolved by the snapshot. Death change remains below the matching case change probability (0.10, 0.13, 0.15, 0.17), reflecting both small numbers and the case-to-death lag.

## Probability construction and checks

Each cell in `forecasts/turning_points/2026-07-28.csv` is an elicited, calibrated endpoint probability. `continued_trend` means the current regime persists; `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive endpoint regimes. A path that reverses before the snapshot and nets near zero is classified as `plateau`, so probabilities are not constrained to be monotone in time.

Manual audit of every country/metric/horizon uses the displayed two-decimal arithmetic: in every cell, `any_substantial_change = plateau + peak_decline + reacceleration`, and `continued_trend + any_substantial_change = 1.00`. All values are within [0,1]. Death `any_substantial_change` is no greater than the paired case value at every horizon. The CSV has 40 rows per country (2 metrics × 5 events × 4 horizons), with the required header.

Leading update indicators are DRC daily additions separated from revisions/backfills; onset-date and reporting-delay data; testing denominators/positivity if supplied; DRC contacts, investigations and geographic spread; and any Ugandan local case, active contact, admission or death. The principal uncertainties are right-truncation/reporting delays, the 22 July apparent backlog, lack of onset and positivity data, and the lack of context/spread/web-research source directories in this frozen run.
