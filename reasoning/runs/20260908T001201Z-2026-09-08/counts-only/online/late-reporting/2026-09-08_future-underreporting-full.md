# Recoverable reporting-delay nowcast — 2026-09-08

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for the most recent occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent ascertainment. `unreported_this_week` is the fraction of the 2026-09-06 cohort absent from that week's report. `late_report_fraction` apportions the fraction expected to arrive in each of the next four reporting weeks, while `still_unreported_fraction` is the cumulative fraction still absent at each horizon. The `+4` quantity is an unresolved reporting-delay tail: a bridge to, but not an estimate of, permanent undercount.

The frozen issue time is 2026-09-08T00:39:10Z and source commit is `79d81d2ebb870673624d6aebb4733bad9988cfda`; `forecast_date` is 2026-09-08. The most recent Sunday-ended reporting week is **2026-09-06**. The active-transmission countries in scope are **DRC** and **Uganda**. No medevac-only or single imported/recovered country is included. The country-specific anchors are **2026-09-05 (DRC)** and **2026-07-28 (Uganda)**: retaining the latter exposes, rather than hides, the Uganda publication lag.

## Sources and method

All outbreak counts are from the frozen repository, inspected 2026-09-08. No web source supplied current-outbreak figures.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the daily national cumulative confirmed series ends 2026-09-05 at 6,604 cases and 3,175 deaths. Metadata identifies the source as the INRB-UMIE processed [national confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both last dated 2026-09-05. It also records parser/fallback reconciliation and leaves some non-confirmed fields unavailable; no unavailable fields were used.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the retained dashboard case series and snapshot end 2026-07-28, at 20 cumulative confirmed cases and 2 deaths. The metadata states the case series has 66 rows, from 2026-05-15 through 2026-07-28.
- `reasoning/2026-09-01_future-underreporting-full_v2.md` and `prior_forecasts/future_underreporting/2026-09-01_full.csv` were reviewed as prior calibration only; the current PMFs below are re-elicited from the newer DRC endpoint and the one-week-longer Uganda feed gap, not copied.
- Method context only: McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-09-08. The paper describes report-by-delay probabilities, reports that reporting delays can make surveillance incomplete for weeks or months, and emphasizes wider uncertainty where delay-0 reporting is low or delay is variable. A fitted reporting-delay model is not identifiable here because the repository does not provide a linked occurrence-date/report-date revision triangle; the PMFs are therefore evidence-elicited, not fitted epidemiological parameters.

The output is `forecasts/future_underreporting/2026-09-08_full.csv`. All calculations below are simple arithmetic on that file's displayed medians; no generated code or external current-outbreak data was used.

## Reporting-dynamics evidence

**DRC.** The confirmed cumulative feed runs daily through Saturday 5 September, one day short of the 6 September week-end. From the prior Sunday (30 August) to the anchor it increased from 6,100 to 6,604 cases and 2,950 to 3,175 deaths: **504 cases and 225 deaths in six reported days**. The daily increments for 31 August–5 September were 86/57, 64/32, 92/33, 94/23, 86/39, and 82/41 (cases/deaths), so there is neither a zero-reporting break nor a conspicuous single-day backlog dump. The preceding full Sunday-ended weekly report-date increments were 540/270 (2 August), 579/304 (9 August), 640/367 (16 August), 563/302 (23 August), and 516/270 (30 August). The steady current flow supports mostly early, one-to-two-week catch-up; the missing Sunday right edge and absence of a report-date/occurrence-date linkage warrant a larger delay-0 gap than the fully observed prior week. Deaths have lower same-week completeness and a heavier 2–4 week tail than cases because their current weekly report stream is smaller and retrospective attribution can lag case confirmation.

**Uganda.** The processed case series is flat at 20 from 21 June through its 28 July endpoint, and the snapshot retains 2 deaths. This endpoint is **40 days before the 6 September cohort** and 42 days before issue time. It is not evidence that the current-week cohort has no events or is complete; it is a publication-availability signal. The nowcast consequently assigns almost all of the current-week cohort to missingness at horizon 0, spreads recovery broadly through weeks +2 to +4, and retains a substantial beyond-four-week residual. Death attribution is given an even smaller delay-0 probability and wider later tail. There is no current Uganda report-date count for an implied-count conversion.

## Delay PMFs and arithmetic

Each entry is a fraction of that metric's true current-week cohort. `P0` is the report fraction present in the week itself; +1 through +4 are incremental late reports; `>+4` is the residual still absent after four subsequent weeks. Each row sums to 1.000.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.700 | 0.135 | 0.060 | 0.025 | 0.012 | 0.068 |
| DRC deaths | 0.610 | 0.165 | 0.090 | 0.050 | 0.025 | 0.060 |
| Uganda cases | 0.006 | 0.060 | 0.150 | 0.215 | 0.190 | 0.379 |
| Uganda deaths | 0.004 | 0.050 | 0.120 | 0.200 | 0.190 | 0.436 |

For DRC cases, `0.300 = 0.135 + 0.060 + 0.025 + 0.012 + 0.068`; the cumulative still-missing fractions at +1 through +4 are 0.165, 0.105, 0.080, and 0.068. For deaths, `0.390 = 0.165 + 0.090 + 0.050 + 0.025 + 0.060`, giving remaining fractions 0.225, 0.135, 0.085, and 0.060. The horizons end 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.

For scale-only context, treating DRC's six-day report-date additions as though they were same-week reports from a matching occurrence-week cohort gives approximately 720 cases (`504 / 0.700`) and 369 deaths (`225 / 0.610`). The PMFs then correspond to about 97, 43, 18, and 9 late case reports, and 61, 33, 18, and 9 late death reports, with about 49 cases and 22 deaths still absent after +4. These are explicitly **not** count forecasts, because the observed additions are report-date counts rather than linked occurrence-week counts. Per 100 true Uganda cohort events, the PMFs imply 6/15/21.5/19 late case reports and 5/12/20/19 late death reports across the four horizons.

## Uncertainty and validation

For DRC, uncertainty chiefly reflects the unobserved occurrence-to-report mapping and the unreported final Sunday; the regular daily feed constrains but does not remove it. Uganda's uncertainty is far greater because a prolonged dashboard gap can represent quiet transmission, a publication interruption, or both. Intervals are deliberately wider in the latter case and avoid exact 0 or 1.

Validation command run after writing the CSV:

```bash
awk -F, 'NR==1 {next} { if (NF!=13 || $9<0 || $9>1 || $12>$10 || $10>$9 || $9>$11 || $11>$13) exit 1; key=$4 FS $5; if ($6=="unreported_this_week") u[key]=$9; else if ($6=="late_report_fraction") l[key]+=$9; else if ($6=="still_unreported_fraction") { if ((key in prev) && $9>prev[key]+0.0005) exit 1; prev[key]=$9; if ($7=="+4") r[key]=$9 } n[key]++ } END {for (key in n) if(n[key]!=9 || (u[key]-l[key]-r[key]>0.0005) || (l[key]+r[key]-u[key]>0.0005)) exit 1}' forecasts/future_underreporting/2026-09-08_full.csv
```

The file has the requested header and 36 rows (18 per country), all values are in [0,1], all intervals are ordered, median identities close at displayed precision, and cumulative remaining fractions are non-increasing. The `+4` residual remains a recoverable-delay tail, not a permanent-undercount estimate.
