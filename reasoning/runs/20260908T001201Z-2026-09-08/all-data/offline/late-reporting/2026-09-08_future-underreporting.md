# Recoverable reporting-delay nowcast — 8 September 2026

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for an occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent undercount. `still_unreported_fraction` at +4 is the portion not yet present after four report weeks; it is a bridge to, but not an estimate of, permanent undercount.

`forecast_date` is 2026-09-08 and the frozen issue time is 2026-09-08T00:39:10Z. The most recent reporting week ends Sunday **2026-09-06** (31 August–6 September). DRC's numerical series ends **2026-09-05**, so the DRC anchor is 2026-09-05 and the final day of the reporting week is not observed. Uganda's own dashboard series and metadata end **2026-07-28**, so its country-specific anchor is 2026-07-28, 40 days before this cohort ends.

The requested cross-border scope is DRC and Uganda. The DRC outbreak is active in the reporting stream. The frozen Uganda evidence says that its Ministry of Health declared the episode over on 28 July, with 20 confirmed cases, two deaths, no patient in isolation, and no contact under follow-up; no later country data are present. It is nevertheless retained because the task specifies DRC and Uganda. Uganda rows are therefore **conditional on a true current-week Ugandan case/death cohort** and must not be read as evidence or a forecast of renewed Ugandan transmission. France is excluded: the summaries describe one recovered imported case without secondary transmission.

## Sources read and usable evidence

Only repository material was used:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` supplied the DRC national cumulative report-date series through 5 September. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` supplied Uganda's series and its 28 July dashboard date.
- `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` supplied high-level reporting-quality, reconciliation, active/ended-country, and incomplete-reporting evidence. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were checked but offered no numerical occurrence-to-report delay distribution.
- `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, and `other_findings_summary.json` were reviewed. The only usable delay signal in the effectiveness file is a single-outlet account of some results waiting more than four days and a responder statement that hundreds of samples awaited analysis; it expands uncertainty but is not treated as a measured delay distribution.
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` were reviewed. The border product is static, incomplete passenger exposure information rather than a dated surveillance/reporting series, so it supports cross-border framing only and receives no numerical delay parameter.
- The prior companion reasoning note and prior forecast under `prior_forecasts/` were read as calibration context only. No output rows or parameters were copied.

## DRC: latest movement, truncation, and delay shape

The DRC series is a cumulative reporting stream, not an onset-date line list or a vintage database, so its increments cannot identify a cohort delay PMF. They are used only to establish endpoint completeness and the scale of recent report movement.

| Week ending | Cases cumulative | Cases movement | Deaths cumulative | Deaths movement |
|---|---:|---:|---:|---:|
| 09 Aug | 4,381 | `4,381 - 3,802 = 579` | 2,011 | `2,011 - 1,707 = 304` |
| 16 Aug | 5,021 | `5,021 - 4,381 = 640` | 2,378 | `2,378 - 2,011 = 367` |
| 23 Aug | 5,584 | `5,584 - 5,021 = 563` | 2,680 | `2,680 - 2,378 = 302` |
| 30 Aug | 6,100 | `6,100 - 5,584 = 516` | 2,950 | `2,950 - 2,680 = 270` |
| 05 Sep (six reporting days of current week) | 6,604 | `6,604 - 6,100 = 504` | 3,175 | `3,175 - 2,950 = 225` |

For the last three complete weeks, the case mean is `(640 + 563 + 516) / 3 = 573.0` and the death mean is `(367 + 302 + 270) / 3 = 313.0`. The current endpoint represents six of seven calendar days: its simple seven-day-rate equivalents are `504 × 7 / 6 = 588.0` cases and `225 × 7 / 6 = 262.5` deaths. Thus case movement is `588.0 - 573.0 = 15.0` (2.6%) above the recent mean, whereas death movement is `313.0 - 262.5 = 50.5`, or `50.5 / 313.0 = 0.161` (16.1%), below it. The data therefore show a missing week-end point and a modest death shortfall, but not a mechanical estimate of cohort completeness.

The qualitative evidence supplies the delay signal. WHO's weekly report with data to 26 July (as summarized in `spread_summary.json`) says that 272 of 839 additional confirmed cases and 174 of 470 confirmed deaths were identified through retrospective data reconciliation/batch reporting: `272 / 839 = 0.324` and `174 / 470 = 0.370`. It also marks the latest epidemiological week as incomplete because of reporting delays. The context summary documents continued cleaning, national–provincial harmonisation, retrospective attachment/reclassification of deaths, and late-August/early-September surveillance gaps: on 5 September, point-of-entry/control reporting was 55.0% in Haut-Uele because five sites did not transmit, and national contact follow-up was 85.7% but substantially lower in North Kivu (83.5%), Bas-Uele (70.4%), Haut-Uele (70.1%), and Tshopo (69.6%). These justify a substantial fast catch-up, an explicit death tail, and wide uncertainty. They do not establish a precise delay distribution.

## Uganda: stale-observation conditional profile

Uganda's metadata gives 28 July as the dashboard date. Its case series has no confirmed case after 22 June through that endpoint, and the numerical snapshot records 20 cumulative confirmed cases and two deaths on 28 July. The spread summary records the national end-of-outbreak declaration on that date. The gap is `6 Sep - 28 Jul = 40` days, and no August/September occurrence-date, report-date, revision, or backlog stream is available. Consequently, the Uganda entries represent the reporting of a hypothetical current cohort if one existed, not the probability of a cohort or a claim that one exists. The staleness warrants a near-complete initial missing fraction, very broad intervals, and a larger residual after four weeks.

## Chosen median delay PMF and mapping

All values are fractions of the true 31 August–6 September cohort. `u` is the fraction absent from the current week's report; `+k` is the incremental fraction that arrives in that later reporting week; residual is the fraction still absent after +4.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.600 | 0.270 | 0.140 | 0.075 | 0.045 | 0.070 |
| DRC deaths | 0.680 | 0.250 | 0.180 | 0.095 | 0.060 | 0.095 |
| Uganda cases (conditional) | 0.965 | 0.350 | 0.230 | 0.140 | 0.090 | 0.155 |
| Uganda deaths (conditional) | 0.980 | 0.300 | 0.220 | 0.170 | 0.105 | 0.185 |

Median coherence arithmetic:

- DRC cases: `0.270 + 0.140 + 0.075 + 0.045 + 0.070 = 0.600`; still missing is `0.330, 0.190, 0.115, 0.070`.
- DRC deaths: `0.250 + 0.180 + 0.095 + 0.060 + 0.095 = 0.680`; still missing is `0.430, 0.250, 0.155, 0.095`.
- Uganda cases (conditional): `0.350 + 0.230 + 0.140 + 0.090 + 0.155 = 0.965`; still missing is `0.615, 0.385, 0.245, 0.155`.
- Uganda deaths (conditional): `0.300 + 0.220 + 0.170 + 0.105 + 0.185 = 0.980`; still missing is `0.680, 0.460, 0.290, 0.185`.

For DRC, the documented batch-reconciliation share and current missing Sunday support a higher initial missing fraction than a fully closed week, while continued daily reporting prevents assuming all reports are absent. Most recoverable late reporting is allocated to +1 and +2; retrospective death attachment and harmonisation motivate a higher death missing fraction and longer tail. Uganda's hypothetical profile is intentionally dominated by missingness because the country data do not observe the cohort at all; it is not a transmission estimate.

## Implied counts for context only

These are mechanical scale illustrations, not independent count forecasts. Treating the six-day DRC report-date movements (504 cases and 225 deaths) as if all were on-time reports for the current occurrence cohort gives `504 / (1 - 0.600) = 1,260` cases and `225 / (1 - 0.680) = 703.125` deaths. The median PMFs then correspond to approximately 340, 176, 95, and 57 later case reports at +1 through +4 (88 still absent) and 176, 127, 67, and 42 later death reports (67 still absent). Because report-date movement mixes current reports, older backfill, and reclassification, these illustrations are not count forecasts. No Uganda count illustration is appropriate.

## Uncertainty and self-checks

The core uncertainty is that no onset-to-report microdata or dated snapshot/vintage series is present. Reconciliation, partial provincial submissions, testing backlog evidence, and potentially mixed report-date increments make the DRC PMF uncertain; Uganda's closure and 40-day stale dashboard make its conditional profile much more uncertain. The CSV has 18 rows per country; fractions are in `[0,1]`, interval endpoints are ordered `lo90 <= lo50 <= median <= hi50 <= hi90`, median residuals are non-increasing, and each median PMF sums exactly to `unreported_this_week`. This is recoverable reporting-delay/backfill nowcasting, distinct from permanent undercount.
