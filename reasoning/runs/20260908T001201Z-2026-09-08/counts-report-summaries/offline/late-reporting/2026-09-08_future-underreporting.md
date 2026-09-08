# Reporting-delay / backfill nowcast — 8 September 2026

## Scope and frame

- **Forecast date:** 2026-09-08, from the supplied pipeline run context.
- **Frozen issue time / commit:** 2026-09-08T00:39:10Z / `79d81d2ebb870673624d6aebb4733bad9988cfda`.
- **Current reporting-week cohort:** Monday 31 August–Sunday **6 September 2026**. The anchor precedes the close because the newest DRC numerical observation is 5 September; the week is therefore right-truncated by one reporting day.
- **Anchors:** DRC 2026-09-05; Uganda 2026-07-28.
- **Countries:** DRC and Uganda, as specified for the current affected-country scope. Uganda is retained because its numerical snapshot records five local cases as well as imports, so it is not a medevac-only observation. No other country is included.
- **Horizons:** +1 through +4 end on 13, 20 and 27 September, and 4 October 2026.

This is a reporting-delay nowcast for a single occurrence-week cohort. It is not a forecast of total future notifications or incidence. `still_unreported_fraction` at +4 is only the residual after the four-week recoverable-delay window, and is a bridge to, not an estimate of, permanent undercount.

## Repository evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` provide the current national endpoint: 6,604 confirmed cases and 3,175 confirmed deaths on 5 September 2026. The metadata identifies 5 September as the latest series date. The previous Sunday (30 August) was 6,100 cases and 2,950 deaths.
2. `data/context-summaries/context_summary.json`, in its newest INSP entries, reports national contact follow-up of 85.7% on 5 September but lower values in North Kivu (83.5%), Bas-Uele (70.4%), Haut-Uele (70.1%) and Tshopo (69.6%). It also records incomplete point-of-entry/control reporting in Haut-Uele (55.0%, with five sites not transmitting owing to connectivity), inactive coverage in Tshopo (18 of 30 planned sites), missing Bas-Uele reporting, and no South Kivu alert submission for the period ending 5 September. These are evidence of incomplete surveillance visibility, not direct cohort-completion measurements.
3. `data/spread-summaries/spread_summary.json` identifies active DRC confirmations through 5 September and documents historical data cleaning, harmonisation and retrospective reclassification. It also records a North Kivu backlog of unanalysed samples and delayed diagnosis in early July. A separately stated date relation in the same file has a Bas-Uele case with estimated onset on 1 August and confirmation reported on 12 August: **11 calendar days**. This is an illustrative documented report/onset gap, not a sample used to infer a national delay distribution.
4. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were read for their newest dated entries. They describe response context but contain no linked occurrence-to-report-date records or report vintages, and so were not used to quantify a delay PMF.
5. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` show a final 28 July snapshot of 20 cases, two deaths, five local cases and zero active contacts; the case series is flat from 21 June through 28 July. Thus the Uganda anchor is **40 days** before the 6 September cohort end: 6 September − 28 July = 40 days.
6. `reasoning/2026-09-01_future-underreporting_v2.md` and `prior_forecasts/future_underreporting/2026-09-01.csv` were read only as preceding calibration material. They were not copied; this run instead uses the new DRC endpoint and current-week framing.

There are no linked occurrence/report dates or frozen report vintages in the supplied numerical data for either country. An empirical reporting-delay PMF is therefore not identifiable; the intervals explicitly represent this limitation.

## Hand arithmetic: current-week truncation and revision signal

### DRC

The observable portion of the current reporting week is Monday 31 August through Saturday 5 September:

- Cases: 6,604 − 6,100 = **504** reports.
- Deaths: 3,175 − 2,950 = **225** reports.

For the matched six reporting days in the prior week (Monday 24–Saturday 29 August):

- Cases: 6,041 − 5,584 = **457** reports.
- Deaths: 2,911 − 2,680 = **231** reports.

The observed current-six-day increment is therefore 504 / 457 = **1.1039** of the matched prior case increment and 225 / 231 = **0.9740** of the matched prior death increment. The omitted Sunday is an explicit end-of-series truncation. A purely mechanical, non-cohort extrapolation from the observed six-day mean would add 504 / 6 = **84.0** reports or 225 / 6 = **37.5** deaths, giving about 588.0 and 262.5 report-date notifications for a seven-day week. This is used only to show the scale of the one-day missing report-date window; it does not identify occurrence-week completeness because report-date increments contain older cohorts.

The historical reconciliation/backlog evidence means that neither those daily increments nor the one-day extrapolation can be treated as on-time occurrence-week reports. The 11-day documented onset-to-confirmation example and current provincial surveillance gaps support substantial near-term recovery; the absence of a large visible national dump in the last six days supports a front-loaded +1/+2 allocation rather than a dominant multi-week dump. Death attribution is assigned a higher and slower missing share than cases, consistent with retrospective attribution and the historical death reclassifications documented in the summaries.

### Uganda

The last four dashboard snapshots (17, 20, 21 and 28 July) remain at 20 cumulative cases and two deaths, while the case series has zero new cases from 21 June onward. This flat, stale series provides no observation of the current cohort and no reporting vintages. It supports a small conditional recoverable-delay allocation, but not a claim of contemporary completeness. The 40-day stale anchor is why the Uganda 90% intervals are broad despite lower medians. No country-specific count conversion is appropriate because the reported current-week increment is unavailable and the latest observed series is zero.

## Chosen median delay PMFs and mapping

All values are fractions of the true 31 August–6 September occurrence-week cohort. `Late` is incremental: reports first arriving during the stated subsequent reporting week. `Still` is cumulative unreported by that week’s end.

| Country / metric | Missing at week close | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.550 | 0.240 | 0.135 | 0.075 | 0.035 | 0.065 |
| DRC deaths | 0.630 | 0.235 | 0.160 | 0.105 | 0.060 | 0.070 |
| Uganda cases | 0.180 | 0.080 | 0.045 | 0.025 | 0.012 | 0.018 |
| Uganda deaths | 0.240 | 0.100 | 0.065 | 0.035 | 0.015 | 0.025 |

Median coherence arithmetic:

- DRC cases: 0.240 + 0.135 + 0.075 + 0.035 + 0.065 = **0.550**; still = 0.310, 0.175, 0.100, 0.065.
- DRC deaths: 0.235 + 0.160 + 0.105 + 0.060 + 0.070 = **0.630**; still = 0.395, 0.235, 0.130, 0.070.
- Uganda cases: 0.080 + 0.045 + 0.025 + 0.012 + 0.018 = **0.180**; still = 0.100, 0.055, 0.030, 0.018.
- Uganda deaths: 0.100 + 0.065 + 0.035 + 0.015 + 0.025 = **0.240**; still = 0.140, 0.075, 0.040, 0.025.

## Implied DRC scale for context only

Using the observed partial-week report-date increment only as an on-time proxy (not as an incidence forecast), the median implied cohort denominators are 504 / (1 − 0.550) = **1,120.0 cases** and 225 / (1 − 0.630) = **608.1 deaths**.

- Cases: 1,120.0 × (0.240, 0.135, 0.075, 0.035) = about **269, 151, 84 and 39** late reports in +1 through +4; 1,120.0 × 0.065 = about **73** still missing at +4.
- Deaths: 608.1 × (0.235, 0.160, 0.105, 0.060) = about **143, 97, 64 and 36** late at +1 through +4; 608.1 × 0.070 = about **43** still missing at +4.

These contextual conversions do not forecast future counts: they simply translate the cohort fractions using a report-date proxy. They must not be interpreted as permanent undercount.

## Validation and uncertainty

- The CSV has 36 data rows (18 per country) and the required header.
- Every value is in [0,1], each interval obeys `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and median still-unreported fractions are non-increasing.
- For every country/metric, the initial median missing fraction equals the four incremental late fractions plus the +4 residual to three decimals; each intermediate still fraction is initial missing minus cumulative late recovery.
- The principal uncertainty is the absence of report vintages and national occurrence/report linkage. DRC’s unobserved final reporting day and uneven provincial surveillance add completion uncertainty; Uganda’s 40-day-old, flat snapshot makes a present-week estimate especially weakly identified.
