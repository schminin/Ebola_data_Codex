# Recoverable reporting-delay nowcast — 2026-08-12

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for the occurrence-week cohort. It is not a four-week incidence forecast and it does not estimate permanent ascertainment. The frozen issue time is 2026-08-12T15:46:48Z and the forecast date is 2026-08-12. I use completed Sunday-ended reporting weeks: the most recent completed reporting-week cohort is **2026-08-09**. The DRC source anchor is **2026-08-10** and the Uganda source anchor is **2026-07-28**.

DRC and Uganda are retained as the active/ongoing-transmission countries specified in the task. No medevac-only or single imported/recovered country is included. Each `unreported_this_week` value is the share of the 2026-08-09 cohort absent from that week's contemporaneous report. Each `late_report_fraction` is the incremental share of that identical cohort expected to be added in the following completed reporting week; `still_unreported_fraction` is its cumulative remainder. The +4 remainder is only a bridge to a separately assessed permanent-undercount tail, not an estimate of that tail.

## Sources and extraction

All current-outbreak figures below came from the frozen repository, read 2026-08-12; no web outbreak counts were substituted.

- `data/processed/DRC_numerical_data_daily.csv` (through 2026-08-10) and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies the upstream INRB/UMIE processed daily series for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each latest at 2026-08-10 (4,449 cases; 2,061 deaths). Metadata also records the [INSP 7 August situation report](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/), used only as source provenance.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard snapshot is dated 2026-07-28 and has 20 cumulative confirmed cases and 2 cumulative deaths. Its source URL is not retained in this counts-only bundle, so no external replacement was used.
- `reasoning/2026-08-11_future-underreporting-full_v2.md` and `prior_forecasts/future_underreporting/2026-08-11_full.csv` were read as prior calibration only. This output is independently recalculated from the newer frozen series and is not a copied prior output.
- `tmp/build_future_underreporting_2026-08-12.py`, run 2026-08-12, constructs the CSV and checks schema, 36-row count, fraction bounds, interval ordering, and median backfill arithmetic.
- Method context only: McGough et al., 2020, [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), accessed 2026-08-12. It supports explicitly representing an incomplete report-by-delay structure and allowing delay distributions to vary. This bundle has report-date cumulative values, not linked occurrence/report dates or a revision triangle, so a fitted reporting-delay model is not identified; the following is therefore a conservative, evidence-elicited discrete delay PMF rather than a claimed fitted NobBS model.

## Recent reporting signal

For DRC, the latest completed-week endpoint increments are **579 cases** (4,381 on 9 August minus 3,802 on 2 August) and **304 deaths** (2,011 minus 1,707). The preceding completed-week endpoint changes were 540 cases and 270 deaths (2–9 August compared with the 26 July endpoints), indicating rapid report-date flow. However, the daily source has gaps on 28–29 July; a 22 July addition of 369 cases and 236 deaths; and a major discontinuity over 6–9 August: cases 4,053 (5 August), 4,120 (6 August), 3,636 (7 August), 4,209 (8 August), 4,381 (9 August). Deaths are missing on 6 August, then read 1,551 on 7 August, 1,916 on 8 August, and 2,011 on 9 August. The 10 August values add a further 68 cases and 50 deaths. These patterns establish recent source correction/backfill and right-edge incompleteness, but are not treated as real one-day changes in occurrence. The death PMF has more initial missing mass and a longer tail, given the missing endpoint and retrospective attribution/revision signal.

For Uganda, the last dashboard value is 28 July, while the target cohort is 3–9 August. Its case series had been flat at 20 since 21 June, and the numerical snapshot shows 2 deaths, 15 imported cases and 5 local cases at 28 July. There are no observations for the target week, so its zero reported increment is treated as severe **publication right-truncation**, not evidence that the true target-week cohort was zero. This ambiguity merits much wider intervals and shifts a material part of recoverable delay into +2 through +4.

## Delay PMF and mapping

The central missing mass is allocated to later report weeks and a residual after +4:

| Country / metric | Missing in target-week report | +1 | +2 | +3 | +4 | Still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.350 | 0.165 | 0.090 | 0.055 | 0.025 | 0.015 |
| DRC deaths | 0.455 | 0.185 | 0.120 | 0.075 | 0.040 | 0.035 |
| Uganda cases | 0.840 | 0.270 | 0.220 | 0.140 | 0.080 | 0.130 |
| Uganda deaths | 0.890 | 0.260 | 0.230 | 0.160 | 0.100 | 0.140 |

For every country-metric pair, `unreported_this_week = sum(late_report_fraction +1...+4) + still_unreported_fraction at +4`. For example, DRC cases are `0.350 = 0.165 + 0.090 + 0.055 + 0.025 + 0.015`, producing cumulative remaining fractions of 0.185, 0.095, 0.040, and 0.015 at +1 through +4. The same sequential subtraction supplies every `still_unreported_fraction` in the CSV. The DRC distributions concentrate recovery in the first two weeks; the Uganda distributions retain a later recovery tail because the source has not published the entire target-week period.

Contextual DRC conversion uses only the completed-week report-date endpoint flows, and is **not** a case-count forecast. The 579 contemporaneously reported cases divided by `(1 - 0.350)` imply roughly 891 eventual reported cohort events: approximately 147, 80, 49, and 22 recoverable late reports in +1...+4, with about 13 remaining after +4. Similarly, 304 deaths divided by `(1 - 0.455)` imply roughly 558 eventual reported cohort events: approximately 103, 67, 42, and 22 late at +1...+4, with about 20 remaining after +4. Uganda has no observed target-week report count for this conversion; per 100 true cohort events, its recoverable case allocations are 27/22/14/8 and death allocations are 26/23/16/10 at +1...+4.

## Uncertainty and checks

Because the source lacks a linked onset/occurrence-by-report-date revision triangle, true incidence change cannot be separated from addition or correction of older records. The DRC discontinuity could be a source correction rather than a usual backlog, and the stale Uganda snapshot could reflect either an unobserved data-publication delay or genuinely quiet reporting. The 50% and 90% intervals are correspondingly broad, especially for Uganda and deaths; they are bounded away from exact zero and one.

`forecasts/future_underreporting/2026-08-12_full.csv` has 36 rows (18 per country), the requested header and quantity/horizon layout. The build-script assertions verified that all values lie in [0,1], `lo90 <= lo50 <= median <= hi50 <= hi90`, all median identities hold to machine precision before three-decimal output, and cumulative remaining medians are non-increasing.
