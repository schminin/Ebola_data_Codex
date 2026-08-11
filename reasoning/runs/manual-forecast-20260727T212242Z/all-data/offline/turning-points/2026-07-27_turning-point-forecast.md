# Turning-point forecast — 27 July 2026

## Scope and forecast frame

This is an offline, repository-only forecast issued on **2026-07-27**. It estimates the probability that the *reported* case or death curve will have a different net regime at each stated Sunday endpoint than its current trajectory; it does not forecast counts, the true burden, spillover, or ascertainment. A brief search found no prior `reasoning/2026-07-27_turning-point-forecast.md` in this mounted workspace, so no prior was carried forward.

I included **DRC** and **Uganda**. The country record in `data/spread-summaries/spread_summary.json` calls DRC active through 25 July, with active transmission in five provinces and 48 health zones. It calls Uganda silent rather than ended: its last case was 21 June, its last patient was discharged on 16 July, and the country had entered the 42-day countdown. A contained-but-not-closed chain therefore remains in scope. I excluded **France**: the same file describes a single imported case linked to the DRC outbreak, no secondary transmission, monitored contacts completing follow-up, and a silent episode; it is not an ongoing transmission setting.

The latest national numerical anchors are:

| Country | anchor date | reported cases | reported deaths | source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`; provenance/recency in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; recency in `data/processed/uganda/numerical_data_uganda_metadata.json` |

The newest WHO weekly entries recorded in `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` are dated Sundays 5, 12, and 19 July. I therefore use the following Sunday reporting endpoints: +1 2026-08-02, +2 2026-08-09, +3 2026-08-16, and +4 2026-08-23. The DRC leads are 8, 15, 22, and 29 days; Uganda's are 12, 19, 26, and 33 days. Every horizon is an endpoint classification, not a cumulative probability of a turn happening by then.

## Numerical read and hand calculations

### DRC

The DRC reported curve is accelerating, although its single-day movements are not clean transmission measurements.

**Cases.** From 11 to 18 July, cumulative cases rose from 1,926 to 2,344: 7-day increment = `2,344 - 1,926 = 418`; weekly ratio = `2,344 / 1,926 = 1.217`; exponential growth rate `r = ln(1.217) / 7 = 0.196 / 7 = 0.028/day`; doubling time `ln(2) / 0.028 = 24.8 days`; 14-day-generation Rt proxy `exp(14 × 0.028) = exp(0.392) = 1.48`. From 18 to 25 July, the increment was `3,200 - 2,344 = 856`; ratio `3,200 / 2,344 = 1.365`; `r = ln(1.365) / 7 = 0.311 / 7 = 0.044/day`; doubling time `0.693 / 0.044 = 15.8 days`; Rt proxy `exp(14 × 0.044) = exp(0.616) = 1.85`. The week-on-week incidence ratio is `856 / 418 = 2.05`. Across 11–25 July, `3,200 / 1,926 = 1.661`, so `r = ln(1.661) / 14 = 0.508 / 14 = 0.036/day`, doubling time about 19.2 days, and Rt proxy about `exp(0.508) = 1.66`.

**Deaths.** From 11 to 18 July, the death total rose from 702 to 930: increment `930 - 702 = 228`; ratio `930 / 702 = 1.325`; `r = ln(1.325) / 7 = 0.281 / 7 = 0.040/day`; doubling time `0.693 / 0.040 = 17.3 days`; Rt proxy `exp(14 × 0.040) = exp(0.562) = 1.75`. From 18 to 25 July, it rose by `1,405 - 930 = 475`; ratio `1,405 / 930 = 1.511`; `r = ln(1.511) / 7 = 0.413 / 7 = 0.059/day`; doubling time `0.693 / 0.059 = 11.8 days`; Rt proxy `exp(0.826) = 2.28`. Across 11–25 July, `1,405 / 702 = 2.001`, `r = ln(2.001) / 14 = 0.693 / 14 = 0.050/day`, a 14-day doubling time and Rt proxy about 2.00. Thus deaths are also accelerating; because fatal outcomes lag infections by roughly 1–3 weeks, they are treated as a lagged and less timely indication, not proof of a contemporaneous extra transmission acceleration.

The 22 July daily jump (369 cases and 236 deaths in the same series, compared with 62/42 on 14 July and 125/51 on 25 July) is too large and synchronized to read mechanically as a same-day epidemic acceleration. The processed series has irregular report dates, and `data/context-summaries/context_summary.json` documents delayed results, weak data integration, incomplete investigations, and inadequate laboratory logistics. I therefore treat part of the apparent late-week steepening—and any short apparent plateau after it—as a probable reporting/batch artifact, not a demonstrated biological turning point.

Forces favouring continuation or re-acceleration are strong: active spread reached 48 health zones in five provinces; the spread summary documents newly affected zones through 25 July. The context summary reports only 32.4% of infections detected through contact follow-up, 121.3% North Kivu bed occupancy, 75.1% Ituri occupancy, functional triage in only 175/1,170 assessed facilities, persistent insecurity, and high out-of-facility deaths (65.4% for 13–19 July). The web-research summaries add roughly 77% monitored contacts, safe-burial/care-seeking resistance, and a late-July response-worker strike disrupting care.

Countervailing forces make plateau/decline plausible but not dominant: `data/npi-summaries/npi_summary.json` documents surveillance, contact work, RCCE, screening, and safe-burial response; `data/pharma-summaries/pharma_summary.json` records about 841 isolation/treatment beds in 22 facilities by 19 July, Rwampara's 100 beds by 25 July, and ongoing therapeutic/post-exposure/vaccine trials. Their coverage and operational continuity remain uncertain; trials are not assumed to alter population transmission within four weeks.

### Uganda

Uganda's current reported regime is quiescent/contained, so the material change category is re-acceleration rather than another plateau. The case series gives 19 cumulative cases on 20 June, 20 on 21 June, and 0 new cases on every day from 22 June through the 21 July anchor: `20 - 20 = 0` cases over the last 30 complete days in the supplied series, hence recent weekly incidence ratios are `0 / 0` and a growth rate, doubling time, and Rt proxy are **not estimable** (not zero) from zero incidence. The numerical snapshot gives 2 deaths, 0 current admissions, 0 active contacts under follow-up, 831 contacts listed all time, and 821 completing 21-day follow-up on 21 July. The latest 14-day cumulative case and death changes are both `0`; the appropriate descriptive read is continued zero incidence, not a calculated Rt.

The main upward uncertainty is importation/reintroduction from the expanding DRC epidemic: the spread summary specifically identifies the previous Uganda chain as imported DRC cases followed by linked infections, and the context summary highlights movement at the Ariwara Uganda-border area. Downward evidence is more direct for the currently silent chain: all listed contacts completed follow-up, the last patient was discharged, and `data/npi-summaries/npi_summary.json` records active border screening, contact tracing/quarantine, isolation, IPC, and cross-border transport controls. The dashboard is seven days behind the forecast date (latest 21 July), so a very recent event could be absent; this is why re-acceleration probabilities remain interior and rise with lead time. A new reported case would be a re-acceleration; death re-acceleration is kept lower at each endpoint because deaths lag cases.

## Probability construction and interpretation

For every country/metric/horizon, `any_substantial_change = plateau + peak_decline + reacceleration`; `continued_trend = 1 - any_substantial_change`. For DRC, the modal regime at all horizons is continued reported growth/acceleration; the chance of a net change grows from 0.18/0.15 (cases/deaths) at +1 to 0.37/0.33 at +4, with plateau and peak-decline receiving the largest components of that change probability because operational scale-up could start to bite and reporting could normalize. For Uganda, the modal regime is continued quiescence; its 0.07→0.18 case and 0.04→0.12 death change probabilities are overwhelmingly re-acceleration risk, not a forecast of a count.

Deaths' `any_substantial_change` probabilities are never higher than the corresponding case probabilities at the same horizon. The non-monotonicity rule was retained conceptually: the values are endpoint snapshots, and none are interpreted as a cumulative event probability. The published rows are rounded to two decimals, remain strictly inside 0–1, and use only data read from the listed repository files.

## Leading indicators and key uncertainties

Watch: dated onset/confirmation (rather than report) curves; the share detected through known contacts; contact follow-up completeness; occupancy and admission delay; treatment-centre strike resolution; safe-burial access; new health-zone and border alerts; Uganda active contacts/admissions and cross-border investigations; and whether the 22 July DRC reporting pulse is revised or repeated. The principal uncertainty is the difference between reported and transmission dynamics: official DRC reports are affected by delayed confirmation, incomplete investigation, deaths outside treatment centres, access constraints, and potential batch reporting. Therefore an apparent DRC peak or plateau in the next reports should not be taken as evidence of reduced transmission without supporting onset, contact, laboratory, and geographic data.
