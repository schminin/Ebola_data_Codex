# Recoverable reporting-delay nowcast — 2026-09-01

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for the most recent occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent ascertainment. `unreported_this_week` is the share of the 2026-08-30 cohort absent from that week's report. `late_report_fraction` allocates the subsequent recovery across the next four reporting weeks, while `still_unreported_fraction` is the cumulative share still absent at each horizon. The `+4` quantity is an unresolved reporting-delay tail—a bridge to, but not an estimate of, permanent undercount.

The frozen issue time is 2026-09-01T16:01:42Z (source commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`); `forecast_date` is 2026-09-01. The latest Sunday-ended reporting week is **2026-08-30**. The active-transmission countries in scope are **DRC** and **Uganda**. No medevac-only or single imported/recovered country is included. Country-specific anchors are **2026-08-30 (DRC)** and **2026-07-28 (Uganda)**, because a common as-of date would conceal Uganda's publication lag.

## Sources and method

All outbreak counts are from the frozen repository, inspected 2026-09-01; no web source supplied current-outbreak figures.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the valid daily national cumulative confirmed series ends 2026-08-30 at 6,100 cases and 2,950 deaths. Its provenance is the linked [INRB-UMIE processed national case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). The metadata records same-date parser/source conflict resolution, including a 25 August death correction, which is retained in the processed file.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the retained dashboard snapshot ends 2026-07-28 at 20 cases and 2 deaths.
- `reasoning/2026-09-01_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-01_full.csv` were read solely as earlier calibration. This run independently re-estimates the PMFs from the newer frozen DRC endpoint and does not copy those outputs.
- Method context only: McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-09-01. It supports explicitly modelling report-by-delay probabilities and widening uncertainty when same-week reporting is low or delay is variable. These inputs lack a linked occurrence-date/report-date revision triangle, so a fitted delay model is not identifiable; the PMFs below are evidence-elicited reporting-delay distributions, not biological or clinical parameters.

The pre-existing reasoning filename is mounted read-only; this current-run note therefore uses `_v2`. The output was written to `forecasts/future_underreporting/2026-09-01_full.csv` and checked with the inline `awk` validation command recorded below.

## Reporting-dynamics evidence

**DRC.** The valid cumulative feed covers every day of the target week: cases / deaths were 5,584 / 2,680 on 23 August and 6,100 / 2,950 on 30 August, a report-date increase of **516 cases and 270 deaths**. Daily additions within 24–30 August were 72, 57, 81, 69, 82, 96, 59 cases and 35, 29, 42, 38, 38, 49, 39 deaths. Weekly additions had eased but remained continuously reported: 579 / 304 (week ending 9 August), 640 / 367 (16 August), 563 / 302 (23 August), and 516 / 270 (30 August). Thus, the prior two-day right-edge gap is resolved in this frozen run and there is no target-week backlog dump. Nonetheless, report date is not occurrence date; documented source/parser corrections and the absence of a revision triangle justify a non-zero one-to-four-week tail. Death attribution receives a lower same-week share and heavier tail than cases because the death series has fewer target-week reports, and retrospective attribution can differ from initial case reporting.

**Uganda.** The cases series remains flat at 20 from 21 June through its 28 July endpoint; the numerical snapshot has 2 deaths. The endpoint is 33 days before the 30 August cohort and 35 days before the issue date. This stale feed does not establish zero current transmission or high completeness. It instead supports near-complete current-week missingness, a slow broad recovery extending through +4, and a material residual. The case distribution is marginally faster than deaths, whose delayed attribution tail is wider. There is no target-week Uganda observation from which to construct an implied-count conversion.

## Delay PMFs and arithmetic

Each cell below is a fraction of the week's true cohort: `P0` is same-week reporting, `+1` through `+4` are incremental late reports, and `>+4` is the unresolved residual at the end of the fourth following reporting week. Components sum to 1.000 on each row.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.760 | 0.110 | 0.045 | 0.020 | 0.010 | 0.055 |
| DRC deaths | 0.690 | 0.135 | 0.065 | 0.030 | 0.015 | 0.065 |
| Uganda cases | 0.012 | 0.090 | 0.160 | 0.210 | 0.170 | 0.358 |
| Uganda deaths | 0.008 | 0.065 | 0.135 | 0.200 | 0.170 | 0.422 |

For example, DRC cases obey `0.240 = 0.110 + 0.045 + 0.020 + 0.010 + 0.055`; remaining fractions at +1 through +4 are 0.130, 0.085, 0.065, and 0.055. The corresponding DRC death identity is `0.310 = 0.135 + 0.065 + 0.030 + 0.015 + 0.065`. Horizons end 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

For scale-only context, treating DRC's target-week report-date additions as if they represented `P0` of a matching occurrence-week cohort yields approximately 679 cases (`516 / 0.760`) and 391 deaths (`270 / 0.690`). The PMFs would correspond to roughly 75, 31, 14, and 7 late case reports and 53, 25, 12, and 6 late death reports, with about 37 cases and 25 deaths unresolved after +4. These are not count forecasts: the input totals are report-date additions and are not linked to occurrence dates. Per 100 true Uganda cohort events, the PMFs imply 9/16/21/17 late cases and 6.5/13.5/20/17 late deaths in the respective horizons.

## Uncertainty and validation

The principal uncertainty for DRC is the unobserved mapping from report date to occurrence week and the size of later revisions; continuous current-week reporting narrows, but cannot eliminate, that uncertainty. Uganda's uncertainty is much greater because its long publication gap may represent a quiet interval, a reporting interruption, or both. The intervals deliberately avoid exact 0 or 1 and are wider for Uganda and deaths.

Validation command (run after writing the CSV):

```bash
awk -F, 'NR==1 {next} { if (NF!=13 || $9<0 || $9>1 || $12>$10 || $10>$9 || $9>$11 || $11>$13) exit 1; key=$4 FS $5; if ($6=="unreported_this_week") u[key]=$9; else if ($6=="late_report_fraction") l[key]+=$9; else if ($6=="still_unreported_fraction") { if ((key in prev) && $9>prev[key]+0.0005) exit 1; prev[key]=$9; if ($7=="+4") r[key]=$9 } n[key]++ } END {for (key in n) if(n[key]!=9 || (u[key]-l[key]-r[key]>0.0005) || (l[key]+r[key]-u[key]>0.0005)) exit 1}' forecasts/future_underreporting/2026-09-01_full.csv
```

The file has the requested header and 36 rows (18 per country), all fractions are in [0,1], all intervals are ordered, each median identity closes to displayed precision, and cumulative remaining fractions are non-increasing. Again, the +4 residual is recoverable-delay uncertainty remaining beyond four weeks, not a permanent-undercount estimate.
