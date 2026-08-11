# Recoverable reporting-delay nowcast — 11 August 2026

## Scope and frame

This is an offline, population-level reporting-delay nowcast from the frozen issue time `2026-08-11T12:54:48Z`. `forecast_date` is 2026-08-11. The most recent common reporting cohort week ends Sunday 2026-08-09; the four arrival weeks end 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. The DRC anchor is 2026-08-09, the newest national numerical observation. Uganda's dashboard is stale relative to that common cohort, so its country-specific anchor is 2026-07-28, the newest Ugandan observation.

The requested countries are DRC and Uganda. DRC had active domestic transmission. Uganda is retained as the specified cross-border affected country, although the in-repository spread summary says its last confirmed case was 2026-06-21 and that the Ministry of Health declared the outbreak over on 2026-07-28. Germany (a medical-evacuation case) and France (one imported case with no detected secondary transmission) are not included: neither is a country with an ongoing domestic transmission cohort in scope.

The target is the share of an occurrence-week's **true** cases/deaths not entered in that week and the recoverable share that enters in each of the following four reporting weeks. It is not a four-week incidence forecast and does not estimate the permanent undercount.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` — national INSP cumulative confirmed cases/deaths through 9 August. The metadata identifies 7 August as a gap-fallback observation with only cases, deaths, and recoveries available; it is not treated as a coherent full national report.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` — Uganda had 20 cumulative confirmed cases and 2 deaths; the case series has zero new cases from 11 through 28 July, and the latest dashboard date is 28 July.
* `data/context-summaries/context_summary.json` — the current DRC summary says local diagnostic capacity and laboratory reporting remained insufficient, North Kivu results were incompletely reported, and Tshopo sent no laboratory data by 7 August. A separate Tshopo summary records missing laboratory, alert, contact, points-of-entry and IPC/burial information. It also reports contact follow-up of 83.4% nationally on 7 August, versus 50.1% in Haut-Uélé and 77.1% in North Kivu.
* `data/npi-summaries/npi_summary.json` — on 7 August laboratories analysed 326 samples in Ituri, North Kivu and Haut-Uélé; Tshopo did not report laboratory data. The summary describes decentralised mobile/point-of-care diagnostics and expanded PCR/GeneXpert testing, and reports retrospective review of cases and community deaths.
* `data/spread-summaries/spread_summary.json` — INSP reported 89 new confirmed cases on 7 August in DRC, with continuing transmission in 53 health zones across five provinces. It records Uganda's last case on 21 June and the 28 July declaration of the end of its outbreak.
* `prior_forecasts/future_underreporting/2026-08-04.csv` was inspected only as an earlier forecast for calibration. No matching prior companion reasoning file was present under `reasoning/`, so no prior reasoning was copied.

No in-repository file supplies a current onset-date/report-date linked line list, a numeric test-turnaround distribution, or a quantified recent backlog dump. Those quantities are therefore not imputed as observations.

## Hand calculations and truncation signal

DRC reported cumulative cases/deaths of 3,802/1,707 on 2 August and 4,381/2,011 on 9 August. Thus the current-week reported increments are:

* cases: `4,381 - 3,802 = 579`;
* deaths: `2,011 - 1,707 = 304`.

For comparison, the preceding week (27 July to 2 August) was `3,802 - 3,360 = 442` cases and `1,707 - 1,487 = 220` deaths. The current reported increments are therefore `579 / 442 = 1.31` times and `304 / 220 = 1.38` times the previous week's values. This increase is not evidence that the latest cohort is complete: it occurs alongside missing provincial laboratory reporting and the series' irregular gap-fallback record. Specifically, 6 August listed 4,120 cases and 1,850 deaths, the partial 7 August fallback listed 3,636 and 1,551 (differences `-484` and `-299`), and the 8 August record listed 4,209 and 1,916. These non-monotone, incomplete-source observations are a revision/assembly warning, not a defensible backlog size; I do not count the differences as late cases.

The 326 tested samples on 7 August show active laboratory flow in three provinces, while no Tshopo laboratory data and incomplete North Kivu results leave a material current-week right tail. Decentralised testing supports appreciable catch-up in the first two weeks; incomplete reporting across multiple provinces and retrospective community-death review support a smaller weeks-3-to-4 tail, especially for deaths.

Uganda's numerical series is flat at 20 cumulative cases from 21 June through its 28 July endpoint; 11–28 July each have zero new cases. Its snapshot has 2 deaths on 17, 20, 21 and 28 July. This prolonged flat line and formal end declaration support a low conditional reporting-delay fraction, but the stale dashboard makes the 90% upper tails wider than the medians suggest. There is no reported current-week case count from which to derive a meaningful Uganda implied count.

## Chosen delay allocation and mapping

Medians are fractions of the true 2–9 August cohort. The chosen recoverable delay PMFs (arrival increments) are:

| Country | Metric | Missing in week 0 | +1 | +2 | +3 | +4 | residual after +4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.500 | 0.225 | 0.135 | 0.085 | 0.035 | 0.020 |
| DRC | deaths | 0.590 | 0.220 | 0.165 | 0.120 | 0.055 | 0.030 |
| Uganda | cases | 0.045 | 0.024 | 0.012 | 0.005 | 0.002 | 0.002 |
| Uganda | deaths | 0.065 | 0.030 | 0.019 | 0.010 | 0.004 | 0.002 |

For every row, `still_unreported(+k) = missing in week 0 - cumulative late arrivals through +k`. For example, DRC cases have `0.500 - 0.225 = 0.275` still missing after +1, then `0.275 - 0.135 = 0.140`, `0.140 - 0.085 = 0.055`, and `0.055 - 0.035 = 0.020`. The other three median rows follow the same arithmetic and close exactly at three decimal places.

For DRC context only, interpreting the 579 current reported case increment as the on-time 50% gives an illustrative true cohort of `579 / (1 - 0.500) = 1,158`; the median late arrivals would then be about 261, 156, 98, and 41 cases, with about 23 still missing after +4. Similarly, interpreting 304 reported deaths as the on-time 41% gives `304 / 0.410 = 741.5` true deaths; approximate late arrivals are 163, 122, 89, and 41 deaths, with 22 still missing. These are context conversions of fractions, not forecasts of future case/death counts, and they should not be used to overwrite the observed report-date increments.

## Uncertainty and interpretation

The broad DRC intervals reflect absent onset/report linkage, no quantified backlog, incomplete regional laboratory reporting, irregular source completeness, and uncertainty over how much retrospective review applies to the current cohort rather than older events. Death attribution has the larger and slower tail because the summaries explicitly include retrospective community-death review and because confirmation/attribution can follow death reporting. Uganda's small median tail reflects its stable close-out series, while its upper tail retains uncertainty from the two-week stale data endpoint.

`still_unreported_fraction` at +4 is the residual after the **recoverable four-week reporting window**. It is a bridge to, but not an estimate of, the permanent undercount: some residual reports may still arrive later and some true events may never be captured. No permanent-undercount estimate is folded into the late-report fractions.

## Checks

The CSV has 36 data rows: 18 for each country (9 per metric). All fractions lie strictly between 0 and 1, each interval is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`, and the median still-unreported values are non-increasing. Median closure holds exactly: DRC cases `0.225+0.135+0.085+0.035+0.020=0.500`; DRC deaths `0.220+0.165+0.120+0.055+0.030=0.590`; Uganda cases `0.024+0.012+0.005+0.002+0.002=0.045`; Uganda deaths `0.030+0.019+0.010+0.004+0.002=0.065`.
