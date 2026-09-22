# Recoverable reporting-delay nowcast — 2026-09-22

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for the most recent occurrence-week cohort. It is not a four-week incidence forecast and it does not estimate permanent ascertainment. `unreported_this_week` is the fraction of the 2026-09-20 cohort absent from that week's report. `late_report_fraction` apportions the fraction expected to arrive in each of the next four reporting weeks; `still_unreported_fraction` is the cumulative fraction still absent at each horizon. Its +4 value is an unresolved reporting-delay tail and only a bridge to—not an estimate of—permanent undercount.

The pipeline issue time is 2026-09-22T00:29:23Z and the frozen source commit is `5d8c5f60beb980063a5fc21c652e4582461adfe0`. `forecast_date` is 2026-09-22. The latest Sunday-ended reporting/occurrence week is **2026-09-20**. The active-transmission countries requested for this run are **DRC** and **Uganda**; no medevac-only or single imported/recovered-only country is included. The country-specific data anchors are **2026-09-19 (DRC)** and **2026-07-28 (Uganda)**. The DRC endpoint is one day short of the cohort week-end; Uganda's endpoint is 54 days before it and must not be interpreted as zero current incidence or complete reporting.

## Sources, limits, and reproducibility

All current-outbreak figures are from the frozen repository, inspected 2026-09-22. No web source supplied outbreak counts.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The national cumulative series reaches 19 September at 7,672 confirmed cases and 3,699 confirmed deaths. The metadata identifies the underlying INRB-UMIE [confirmed-case](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) series, and the national [INSP sitrep 128, 19 September 2026](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/). The metadata also documents use of reconciliation/fallback for incomplete indicators. The WHO [alert-and-response page](https://www.who.int/emergencies/alert-and-response) (accessed 2026-09-22) likewise flags that daily figures can undergo retrospective revision; this supports preserving substantial latest-week uncertainty but is not used for any count.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard series/snapshot end 28 July at 20 cumulative confirmed cases and 2 deaths; metadata records 66 case-series rows and its stale dashboard status. The final snapshot separates 15 imported and 5 local cases. It contains no current report-date count or revision triangle.
- Prior calibration only: `reasoning/2026-09-15_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-15_full.csv` were read as priors, not copied. They provide a transparent immediately preceding elicitation; the date frame, Uganda gap, PMFs, and output here were re-evaluated from the newer frozen data.
- Method context only: McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-09-22. It models time-stamped reporting using a delay distribution and makes clear why low/variable delay-0 reporting requires wide uncertainty. A fitted delay model is not possible here because the repository does not retain an occurrence-date by report-date revision triangle. The PMFs below are therefore transparent evidence-elicited reporting-delay assumptions, not fitted biological or clinical parameters.

`reasoning/code/build_validate_future_underreporting_2026-09-22.py` builds `forecasts/future_underreporting/2026-09-22_full.csv` and re-reads it to validate format, ranges, interval ordering, median closure, and monotonically declining residuals. Run from repository root with `python3 reasoning/code/build_validate_future_underreporting_2026-09-22.py`.

## Reporting-dynamics evidence

**DRC.** The latest full Sunday-ended week, 13 September, added 572 cases and 284 deaths (6,686/3,226 on 6 September to 7,258/3,510 on 13 September). The current cohort has six observed reporting days after that: the 19 September anchor is 414 cases and 189 deaths higher. Case additions on 14–19 September are 87, 59, 71, 66, 73, and 58. Death notifications are 35 and 32 on 14–15 September, a combined 62 across the 16–17 September gap caused by the missing 16 September death field, then 37 and 23 on 18–19 September. This is continuous daily reporting with no isolated backlog dump; the partial-week average is modestly below recent full weekly flow, but the missing Sunday and absent linkage between occurrence and report dates leave a material delay-0 gap. The five preceding full Sunday weeks added 640, 563, 516, 586, and 572 cases, and 367, 302, 270, 276, and 284 deaths. I retain a primarily +1 to +2 week recovery, with deaths less complete at delay 0 and a heavier +2 to +4 tail because retrospective attribution can lag notification.

**Uganda.** The retained case series has been flat at 20 since 21 June and ends on 28 July; the retained snapshot also holds at 2 deaths. That endpoint is 54 days before the 20 September cohort and 56 days before the issue time. This is a severe publication-availability/timeliness gap, not evidence that the current-week cohort has no events or that reports have arrived promptly. Relative to the immediately prior elicitation, the additional week without a retained update shifts more median mass beyond +4. There is no in-repository current report-date count, so no implied-count conversion is defensible for Uganda.

## Delay PMFs and mapping to CSV quantities

Each line is a fraction of that metric's true 20 September cohort. `P0` is on-time reporting, +1 through +4 are incremental late reports, and `>+4` is the remaining late-reporting tail after four weeks. Every median PMF sums to 1.000.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.715 | 0.125 | 0.055 | 0.022 | 0.010 | 0.073 |
| DRC deaths | 0.625 | 0.155 | 0.085 | 0.047 | 0.023 | 0.065 |
| Uganda cases | 0.003 | 0.035 | 0.085 | 0.145 | 0.165 | 0.567 |
| Uganda deaths | 0.002 | 0.025 | 0.060 | 0.115 | 0.155 | 0.643 |

Thus DRC cases have `0.285 = 0.125 + 0.055 + 0.022 + 0.010 + 0.073` missing at horizon 0. Their residuals by +1 to +4 are 0.160, 0.105, 0.083, and 0.073. DRC deaths have `0.375 = 0.155 + 0.085 + 0.047 + 0.023 + 0.065`, with residuals 0.220, 0.135, 0.088, and 0.065. Uganda cases have `0.997 = 0.035 + 0.085 + 0.145 + 0.165 + 0.567`, with residuals 0.962, 0.877, 0.732, and 0.567; Uganda deaths have `0.998 = 0.025 + 0.060 + 0.115 + 0.155 + 0.643`, with residuals 0.973, 0.913, 0.798, and 0.643. Horizon week-ends are 27 September, 4 October, 11 October, and 18 October.

For scale-only DRC context, treating the 414 case and 189 death report-date increments between 13 and 19 September as if they were all on-time reports for this cohort gives approximately 579 true cases (`414 / 0.715`) and 302 true deaths (`189 / 0.625`). The median PMFs then correspond to about 72, 32, 13, and 6 late cases at +1 through +4, with 42 remaining after +4; and 47, 26, 14, and 7 late deaths, with 20 remaining. These are not incidence forecasts: the available series cannot connect report-date increments to the cohort's occurrence dates.

## Uncertainty and self-check

DRC uncertainty reflects the unobserved Sunday endpoint, one missing daily death value, possible retrospective revision, and no delay triangle; stable daily flow constrains the immediate tail. Uganda uncertainty is substantially larger: the prolonged publication gap can combine quiet reporting, delayed publication, delayed reports, or unobserved events. Intervals are deliberately broad, especially for the beyond-four-week residual, and avoid exact 0 or 1.

The CSV has the requested header and 36 rows (18 per country). The validation script confirms every fraction lies in [0,1], every interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`, median identities close at displayed precision, and `still_unreported_fraction` is non-increasing. The +4 residual remains a recoverable-delay tail at this issue date, not a permanent-undercount estimate.
