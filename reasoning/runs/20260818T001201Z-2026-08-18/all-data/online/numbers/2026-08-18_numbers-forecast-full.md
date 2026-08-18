# Reported confirmed counts: four-week forecast, 18 August 2026

## Scope and time frame

This is a non-actionable, population-level probabilistic forecast of **reported confirmed case and death counts**. It is not a forecast of infections, under-ascertainment, a curve-shape change, spillover, or operational response outcomes. The run uses the frozen issue time `2026-08-18T00:22:18Z`, source commit `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`, UTC forecast date `2026-08-18`, and affected-country scope DRC and Uganda.

The next reporting week-endings are Sundays: 23 August, 30 August, 6 September, and 13 September 2026. The DRC anchor is 11 August, so the first horizon is 12 days after the anchor and later horizons are 19, 26, and 33 days after it. The Uganda anchor is 28 July, giving 26, 33, 40, and 47 days from anchor.

## Sources and data decisions

Outbreak counts were taken from the frozen repository, not from current-outbreak web searches:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata. The metadata links the underlying INRB/INSP processed [daily confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [daily confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). In the frozen combined file, the latest complete pair is 11 August 2026. The 12–15 August fallback rows are structurally unusable as cumulative case/death values (for example, the metadata records 1 case and 4,194 deaths on 15 August), so they were excluded from the anchor and trend calculation. The fallback provenance is the [INSP 15 August situation-report page](https://insp.cd/sitrep-n093-mvebdb-15-08-2026/) (published/report date 15 August 2026; frozen metadata inspected 18 August 2026).
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json`. The dashboard snapshot is as of 28 July 2026; its metadata contains no source URL, so no external Uganda count was substituted. The case series is unchanged at 20 from 21 June through 28 July, and the numerical-values snapshot reports 2 cumulative deaths on 28 July.
- Qualitative interval calibration used the frozen `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/web_research/` summaries, plus `data/processed/README_bdbv2026_mobility_data.md`. These document active affected zones, reporting discrepancies, surveillance and access constraints, and incomplete/static mobility covariates. Mobility files were not used as incidence inputs. The latest high-level surveillance context also includes [AP's 15 August report](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d) (published 15 August, accessed in the frozen summaries 18 August), which describes surveillance gaps and a temporary local service interruption; it supplied no count input.
- For method context only, the high-level scenario framing in the [CDC MMWR model report](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) (published 11 June 2026) supports using scenario-dependent uncertainty for an evolving outbreak. Its model outputs and parameters were not copied into this forecast, and no operational biological or clinical material was used.

The build/check script is `tmp/build_numbers_forecast_2026-08-18.py`. It reads and validates the two local anchor files, constructs the stated quantiles, checks row counts, ordering, non-negativity, cumulative arithmetic, and widening widths, and writes [the forecast CSV](../forecasts/numbers/2026-08-18_full.csv).

## Anchors and recent reported-count read

| Country | Anchor date | Confirmed cases | Confirmed deaths | Anchor CFR | Read of frozen series |
|---|---:|---:|---:|---:|---|
| DRC | 2026-08-11 | 4,566 | 2,128 | 2,128 / 4,566 = 46.6% | Sunday-to-Sunday increments were +339/+198 (cases/deaths), +460/+248, +839/+470, +540/+270, and +579/+304 for 12 July–9 August. The series has missing dates, a lower retrospective 7 August entry (3,636 cases; 1,551 deaths), and then a malformed 12–15 August fallback tail. From 5–11 August the usable increase was +513 cases and +278 deaths in six days; from 9–11 August it was +185/+117 in two days. |
| Uganda | 2026-07-28 | 20 | 2 | 2 / 20 = 10.0% | The frozen case series has no new reported case after the +1 on 21 June and remains at 20 through 28 July. The snapshot reports 0 active contacts under follow-up and 18 recoveries, but Uganda is retained because the task defines it as an affected country with a contained-but-not-closed chain. |

For DRC, the five recent Sunday-to-Sunday increments sum to 2,757 cases and 1,490 deaths, a reported weekly ratio of 54.0%; the six-day 5–11 August ratio is 278 / 513 = 54.2%. The forecast therefore keeps the central death path near one-half of central case additions while allowing broader death uncertainty. For Uganda, the 10.0% observed cumulative ratio is retained at the median and the upper tail is allowed to reach 13 / 51 = 25.5% at the final matching 90th-percentile cumulative values; this is a count uncertainty band, not a biological-CFR claim.

## Forecast construction

The projection is an empirical, reported-count continuation rather than a mechanistic transmission model. Central DRC weekly additions are 1,000 cases and 500 deaths for the 12-day first horizon, followed by 650/345, 670/355, and 690/365 cases/deaths for the three subsequent seven-day horizons. The first-horizon case value is consistent with the recent +513 cases in six usable days; later central case additions are modestly above the recent 540–579 Sunday-week increments. No turning point is imposed: active-zone summaries, missing/revised count fields, access constraints, and surveillance gaps support a wide, widening interval rather than a confident decline.

The DRC central cumulative paths are therefore:

| Horizon date | New cases | Cumulative cases | New deaths | Cumulative deaths | Central cumulative CFR |
|---|---:|---:|---:|---:|---:|
| 2026-08-23 | 1,000 | 5,566 | 500 | 2,628 | 47.2% |
| 2026-08-30 | 650 | 6,216 | 345 | 2,973 | 47.8% |
| 2026-09-06 | 670 | 6,886 | 355 | 3,328 | 48.3% |
| 2026-09-13 | 690 | 7,576 | 365 | 3,693 | 48.7% |

Every cumulative quantile is the anchor plus the running sum of the corresponding weekly-new quantiles, and all cumulative lower bounds remain at or above the anchor. DRC 50% and 90% bands widen at every horizon. Uganda medians remain at zero new counts and at the anchor cumulative totals; its small nonzero upper bounds preserve uncertainty that a new reported confirmed count could appear in a later snapshot, without attributing a cause.

Intervals are reported as 25th/75th percentiles for 50% and 5th/95th percentiles for 90%. They are deliberately wider for DRC because the usable series contains backlog/revision artifacts, missing dates, unresolved surveillance discrepancies, and documented access and service constraints. No under-ascertainment correction or reporting-delay adjustment is applied.

## Checks

The generated CSV has the exact requested header, 32 rows total and 16 rows per country. It has one row per country × metric × type × horizon, non-negative integer values, ascending quantiles, Sunday horizon dates, and `days_from_anchor` equal to the calendar difference. Cumulative medians and bands are anchor-plus-running-sum paths; cumulative bands never fall below the anchor; and interval widths are nondecreasing by horizon. The forecast covers reported counts only.
