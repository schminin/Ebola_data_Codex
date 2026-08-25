# Recoverable reporting-delay nowcast — 2026-08-25

## Scope and frame

This is a population-level estimate of recoverable reporting delay/backfill for a single occurrence-week cohort. It is **not** a four-week incidence or count forecast, and it does not estimate permanent ascertainment. `unreported_this_week` is the fraction of the 2026-08-23 cohort absent from that week's report; `late_report_fraction` allocates the recoverable missing share among the next four weekly reporting steps. The `still_unreported_fraction` at +4 is the unresolved tail after four weeks—a bridge to, not an estimate of, permanent undercount.

The frozen issue time is 2026-08-25T00:24:36Z and the forecast date is 2026-08-25. The most recent Sunday-ended reporting week is **2026-08-23**. DRC and Uganda are the active/ongoing-transmission countries specified in the task; no medevac-only or single imported/recovered country is included. Country-specific anchors are **2026-08-20 for DRC** and **2026-07-28 for Uganda**. A common anchor would conceal the materially different feed lags.

## Sources and reproducible method

All current-outbreak figures below come only from frozen repository files, inspected 2026-08-25. No web outbreak count was used.

- `data/processed/DRC_numerical_data_daily.csv`, plus `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies the source daily [confirmed-case](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) series, both latest at 2026-08-20 (5,375 cases; 2,557 deaths). Its 2026-08-22 INSP fallback is [Situation Report 100](https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/) (22 August 2026); the fallback values (2,642 cases; 2,065 deaths) regress below the 20 August cumulatives and are excluded from the numerical anchor.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard snapshot is dated 2026-07-28 and shows 20 cumulative cases and 2 deaths.
- `reasoning/2026-08-18_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-08-18_full.csv` were read as prior calibration only; their values were not copied.
- Method context only: McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-08-25. It supports explicitly modelling report-by-delay incompleteness, including time-varying delays. This bundle has cumulative/report-date totals but no linked occurrence-date/report-date revision triangle, so a fitted delay model is not identifiable; the PMFs below are deliberately conservative, evidence-elicited allocations rather than fitted parameters.

The output was created and checked by `tmp/generate_late_reporting.py`. That script writes `forecasts/future_underreporting/2026-08-25_full.csv`, checks all bounds and quantile ordering, verifies each median accounting identity before formatting, and verifies 36 rows (18 per country).

## Reporting dynamics evidence

**DRC.** The valid paired cumulative values resume at 5,105 cases / 2,420 deaths on 17 August, 5,290 / 2,516 on 19 August, and 5,375 / 2,557 on 20 August. Thus the internally consistent 17-to-20 August report-date change is +270 cases and +137 deaths, but the target week has no usable observation for 21–23 August. The case field is missing on 21 August; the 22 August fallback regresses and is excluded; there is no 23 August observation. This gives appreciable right truncation (at least the final three target-week days), though less than the prior run's five days without a usable confirmation feed.

The delay shape is uncertain rather than simply a three-day calendar gap. The series contains major recent revisions/feed discontinuities: cases fall from 4,120 on 6 August to 3,636 on 7 August, cases are recorded as `1` on 12–14 August, deaths fall from 2,128 on 11 August to 1,726 on 12 August, and values resume at 4,945 / 2,325 on 15 August. These are evidence that an occurrence-week cohort can be re-expressed across later reports. Deaths have an extra missing daily observation on 18 August and the more irregular recent revision pattern, so they receive greater immediate missingness and a somewhat longer tail than cases.

**Uganda.** The case series is flat at 20 from 21 June through its 28 July endpoint; the numerical snapshot gives 2 deaths. The 23 August cohort is therefore 26 days after the last dated observation (and the run date is 28 days after it), with no target-week observation at all. The flat old series cannot establish zero current transmission or on-time completeness. This prolonged publication gap raises current missingness and spreads recoverable reporting into +2 through +4, while retaining very wide uncertainty and a material unresolved tail.

## Delay PMF and arithmetic

Each row below is a fraction of the week's **true cohort**. `P0` is the reported-in-current-week share (`1 - unreported_this_week`); +1 through +4 are the incremental late-report fractions; `>+4` is the residual still missing at four weeks. The components in every row sum to 1.000.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.380 | 0.290 | 0.160 | 0.085 | 0.045 | 0.040 |
| DRC deaths | 0.300 | 0.305 | 0.170 | 0.100 | 0.060 | 0.065 |
| Uganda cases | 0.030 | 0.180 | 0.245 | 0.205 | 0.135 | 0.205 |
| Uganda deaths | 0.020 | 0.160 | 0.235 | 0.210 | 0.145 | 0.230 |

For each country/metric, `unreported_this_week = sum(+1..+4) + >+4`, and `still_unreported_k = unreported_this_week - sum(+1..+k)`. For example, DRC cases are `0.620 = 0.290 + 0.160 + 0.085 + 0.045 + 0.040`; the cumulative remains are 0.330, 0.170, 0.085, and 0.040. DRC's restored daily stream moves its median case missingness down from the prior 0.700 to 0.620; it remains high because the week ends after the usable anchor and the 22 August cumulative is unusable. Uganda's additional week of unchanged stale coverage raises missingness from 0.950/0.970 to 0.970/0.980.

For a scale-only DRC illustration, treating the internally consistent 17-to-20 August report-date additions (+270 cases and +137 deaths) as the available on-time component implies about 711 true cases (`270 / 0.380`) and 457 true deaths (`137 / 0.300`) for the cohort. Applying the PMFs gives approximately 206, 114, 60, and 32 late case reports in +1...+4 (28 still unresolved after +4), and 139, 78, 46, and 27 late death reports (30 unresolved). These are conditional conversions for context—not a count forecast—because report date is not linked to occurrence date and the target-week endpoint is missing. Uganda has no target-week observations suitable for this conversion; per 100 true cohort events its PMFs imply 18/24.5/20.5/13.5 late case reports and 16/23.5/21/14.5 late death reports in +1...+4.

## Uncertainty and checks

The DRC endpoint issue could reflect late publication, extraction/restructuring error, or revisions; cumulative report-date data cannot allocate reported increments to occurrence weeks. For Uganda, the stale snapshot is consistent with a reporting gap but may also include a quiet period. The 50% and 90% intervals therefore widen materially for Uganda, and for deaths, and avoid exact 0/1 endpoints.

The generated CSV has the requested header and 36 rows. All fractions are in [0,1]; every interval satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`; medians obey the accounting identity within the displayed 0.001 precision; and the median `still_unreported_fraction` is non-increasing through +4. The +4 residual is not a permanent-undercount estimate: it is the portion not expected to be recovered inside the four-week reporting-delay window.
