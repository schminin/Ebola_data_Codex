# Recoverable reporting-delay nowcast — 2026-08-18

## Scope and frame

This is a population-level nowcast of recoverable reporting delay/backfill for the occurrence-week cohort. It is not a four-week incidence forecast, and it does not estimate permanent ascertainment. The frozen issue time is 2026-08-18T00:22:18Z; forecast date is 2026-08-18. The most recent completed Sunday-ended reporting-week cohort is **2026-08-16**. The DRC anchor is **2026-08-15** (although the last internally consistent confirmed case/death pair is 2026-08-11); the Uganda anchor is **2026-07-28**.

DRC and Uganda are retained as the active/ongoing-transmission countries specified for this task. No medevac-only or single-imported/recovered country is included. `unreported_this_week` is the share of the 16 August cohort absent from its contemporary report. `late_report_fraction` is the incremental share of that same cohort expected to arrive in each following week. `still_unreported_fraction` is the cumulative remainder; its +4 value is a bridge to, and not an estimate of, a separately assessed permanent-undercount tail.

## Sources and method

All current-outbreak counts are from the frozen repository, inspected 2026-08-18; no web outbreak counts were used.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata names the processed INRB/UMIE daily [confirmed-case](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) series, both last internally coherent at 2026-08-11 (4,566 cases; 2,128 deaths). The metadata records an INSP fallback for 2026-08-15, from [Situation Report 93](https://insp.cd/sitrep-n093-mvebdb-15-08-2026/) (15 August 2026); its paired fields are structurally inconsistent and are used only as evidence of the current feed break, not as count increments.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard snapshot is 2026-07-28, with 20 cumulative cases and 2 deaths; it contains no target-week observation.
- `reasoning/2026-08-12_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-08-12_full.csv` were used only to compare the previous delay judgement. This forecast is recalibrated from the newer frozen data and does not copy the prior values.
- Method context only: McGough et al. (2020), [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), accessed 2026-08-18, supports modelling report-by-delay incompleteness and allowing the delay distribution to change. This bundle has cumulative report-date values but no linked occurrence/report-date revision triangle, so it cannot identify a fitted delay model. The discrete PMFs below are therefore conservative, evidence-elicited reporting-delay allocations.

## Reporting signal, PMF, and arithmetic

The DRC's last two completed weekly endpoint additions were 540 cases/270 deaths (26 July–2 August) and 579/304 (2–9 August). It then added 185 cases and 117 deaths between 9 and 11 August. The series has gaps on 28–29 July, a 369-case/236-death addition on 22 July, and a large 6–9 August discontinuity (cases 4,053, 4,120, 3,636, 4,209, 4,381; deaths missing, 1,551, 1,916, 2,011). On 12–15 August the purported paired confirmed values become impossible (e.g., a case field of 1 next to death values 1,726–4,194), showing a current publication/parser break. Thus the 16 August cohort has five days without usable confirmation data after 11 August, far greater right truncation than the prior run. Deaths receive both more missing mass and a longer tail because their recent series has the missing/revision pattern.

Uganda's case series was flat at 20 from 21 June through the 28 July dashboard snapshot; the numerical snapshot records 2 deaths, 15 imported and 5 local cases. It has no observations for the 10–16 August target week, so zero target-week additions cannot be interpreted as zero transmission. The approximately 19-day publication gap motivates very high current missingness, a broad interval, and recovery spread into weeks +2 to +4; it is not evidence of a numerical outbreak increase.

| Country / metric | Missing in target-week report | +1 | +2 | +3 | +4 | Still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.700 | 0.330 | 0.180 | 0.095 | 0.060 | 0.035 |
| DRC deaths | 0.780 | 0.350 | 0.205 | 0.105 | 0.055 | 0.065 |
| Uganda cases | 0.950 | 0.220 | 0.260 | 0.190 | 0.120 | 0.160 |
| Uganda deaths | 0.970 | 0.200 | 0.260 | 0.200 | 0.140 | 0.170 |

For each row, `still_unreported_k = unreported_this_week - sum(late_1...late_k)`. For example, DRC cases are `0.700 = 0.330 + 0.180 + 0.095 + 0.060 + 0.035`, leaving 0.370, 0.190, 0.095, and 0.035 after +1 through +4. DRC recovery is mainly in +1/+2 after the feed recovers; Uganda's modal recovery is +2 because the publication gap predates the cohort.

For context only, if the 9–11 August DRC report-date additions were provisionally treated as the observed on-time portion of the incomplete target week, 185 cases divided by 0.300 gives about 617 ultimately reported cohort events: approximately 204, 111, 59, and 37 late in +1...+4, with 22 still absent after +4. The comparable 117 deaths divided by 0.220 gives about 532: 186, 109, 56, and 29 late, with 35 remaining. These are conditional illustrations, not a count forecast, because the target-week endpoint is unavailable. Uganda has no observed target-week count for this conversion; its PMFs mean, per 100 true cohort events, 22/26/19/12 cases and 20/26/20/14 deaths are expected to arrive late in +1...+4.

## Uncertainty and checks

The DRC feed break could be an extraction fault, a report restructuring, or delayed publication; the report-date series also cannot separate genuine incidence from late additions or revisions. For Uganda, the stale snapshot could represent delayed publication or a quiet period. Accordingly, the 90% intervals are deliberately broad, particularly for Uganda and deaths, and no interval uses an exact 0 or 1.

`forecasts/future_underreporting/2026-08-18_full.csv` contains 36 rows (18 per country), with the requested header and horizons. Validation checks verify every fraction is in [0,1], every interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`, the median identities hold before rounding, and each cumulative remaining median is non-increasing.
