# DRC Bundibugyo outbreak: consolidated forecast

Forecast date: **2026-09-29**.  Frozen information cutoff: **2026-09-29T08:48:40Z**.  This is a non-actionable, population-level forecast of reported confirmed counts, reporting completeness, late reporting, turning-point probabilities, and cross-border risk.

## Shared frame

I used the runtime contract in `run-context.json` and `bundle-metadata.json`.  The reference count source was `data/processed/DRC_numerical_data_daily.csv`; the latest row on or before the cutoff is 2026-09-26, with `national_cumulative_confirmed_cases = 8067` and `national_cumulative_confirmed_deaths = 3901`.  Thus:

- `forecast_date = 2026-09-29`.
- `anchor_date = 2026-09-26`.
- `anchor cases = 8067`; `anchor deaths = 3901`.
- The first four Sundays strictly after the forecast date are 2026-10-04, 2026-10-11, 2026-10-18 and 2026-10-25.
- The corresponding `days_from_anchor` values are 8, 15, 22 and 29.
- `current_week_ending = 2026-09-27`; the late-reporting cohort is 2026-09-21 through 2026-09-27 by onset/date of death.

The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**.  `ANY_NEIGHBOUR` is the union over these nine countries.  Imported or medically evacuated cases in non-neighbours are not used as neighbour events.

All five CSVs use the same dates and anchor.  The current-outbreak counts are taken from the DRC numerical file, not from a competing source.  Qualitative files are used to interpret reporting, dynamics, interventions and border risk.

## Repository evidence read

The evidence loaded and reused across the deliverables was:

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
3. Latest context material in `data/context-summaries/context_summary.json` and `data/context-summaries/context_run_2026-09-26.json`.
4. `data/spread-summaries/spread_summary.json` and `data/spread-summaries/run_output_2026-09-28.json`.
5. `data/npi-summaries/npi_summary.json`.
6. `data/pharma-summaries/pharma_summary.json` and `data/pharma-summaries/run_output_2026-09-28.json`.
7. `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`.
8. `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, `metadata.yaml`, and the processed border-passenger vector.
9. The mounted prior forecast CSVs in `prior_forecasts/all/` dated 2026-09-15.  No prior consolidated reasoning file was present in `reasoning/`.

Relevant evidence from those files includes the following.  The DRC series increased from 7258 cases on 13 September to 7672 on 19 September, then to 8067 on 26 September: the two complete seven-day increments are `7672 - 7258 = 414` and `8067 - 7733 = 334`.  Deaths increased from 3510 to 3699, then from 3732 to 3901: `3699 - 3510 = 189` and `3901 - 3732 = 169`.  The case increment therefore fell by 80, about 19% of the preceding 414; the death increment fell by 20, about 11% of the preceding 189.  Within the latest observed run, case increments were 40, 47, 70, 56, 43 and 78 on the available 21-26 September steps; death increments were 27, 20, 20, 34, 19 and 49.  The 16 September death cell is missing in the numerical file and was not filled in.

The qualitative summaries repeatedly warn that the latest week is incomplete, that figures are revised through harmonisation, and that backlog data can create large one-day jumps.  They also record persistent gaps in community-death ascertainment: a retrospective review in Mongbwalu found 45 additional community deaths beside 57 hospital deaths in the reviewed records; on 22 September, 18.3% of bodies associated with burial alerts in Ituri were reported as not swabbed; and a further intercepted body could not be assessed on 26 September.  The summaries also record low or inconsistent point-of-entry reporting, low data entry in Ituri, incomplete household/contact follow-up, community resistance, weak access in some areas, and substantial care outside standard treatment structures.  These signals widen the intervals and prevent interpreting the recent decrease as a clean incidence decline.

The DRC series is the count authority even where other repository summaries disagree.  For example, the spread summary contains historical WHO/INSP health-zone discrepancies and records large harmonisation additions in July; those are treated as evidence of reporting artefact, not substituted into the national anchor.

## Common predictive construction

I used a hand-built 100-path scenario distribution for each metric.  The starting level for cases was the observed latest complete weekly rate `334 / 7 = about 48 reports/day`; for deaths it was `169 / 7 = about 24 reports/day`.  Paths allow a gradual reduction in transmission/reporting intensity, a near-flat plateau, a rebound, and a peak followed by sustained decline.  They also allow catch-up of recent reports.  The central path is a modest decline, not a disappearance: median new cases are 340 over the eight-day bridge, then 300, 280 and 270 in the successive seven-day windows; median new deaths are 205, 185, 165 and 155.  The right tails remain wide because of backlog harmonisation, access constraints and the possibility of renewed reporting from active hotspots.

The median case/death relationship is consistent with recent reporting rather than interpreted as a biological fatality estimate.  The latest complete weekly reported ratio is `169 / 334`, about 0.51; the first forecast-window median is `205 / 340`, about 0.60, reflecting the fact that deaths are often reported later and that the death series has known community and harmonisation artefacts.  The cumulative observed ratio at the anchor is `3901 / 8067`, about 0.48, and is not treated as a true CFR.

For every path, cumulative values were made by adding that path's new counts to the previous cumulative value.  Quantiles were then read from the resulting cumulative path distribution.  Therefore the cumulative quantiles are not obtained by adding marginal quantiles, except at +1 where the required identity is exact.  Examples from the exported table are:

- cases at +1: `8067 + 340 = 8407` for the median;
- deaths at +1: `3901 + 205 = 4106` for the median;
- cases at +2 have median cumulative 8710, while `8407 + 300 = 8707`; the small difference is the expected effect of taking a quantile after pathwise addition and rounding;
- deaths at +2 have median cumulative 4310, while `4106 + 185 = 4291`, again showing why marginal quantiles were not added.

The central and outer intervals widen with horizon because both the number of reporting opportunities and the number of possible regime changes increase.  All new-count quantiles are non-negative integers, all cumulative quantiles are at least the anchor and non-decreasing across horizons, and the +1 cumulative row is anchor plus the +1 new row at every listed quantile.

The response evidence supports some mitigation but not a quantified, near-term step change.  The effectiveness summaries describe a late-September official downtrend that still requires verification, some improvement in North Kivu standardized-structure occupancy, and ongoing surveillance, burial, screening and community-response work.  They also document continuing gaps: patients managed outside standard structures, incomplete data entry and point-of-entry reporting, limited IPC readiness, community refusal and insecurity.  The pharmaceutical summary records ongoing research and vaccination activity, but no interim population-level efficacy result for the therapeutic trial; vaccine candidate evaluation remains early-stage, and deployment/coverage is heterogeneous.  I therefore allow a modest declining central trajectory and a small intervention-compatible probability of stronger decline, but do not assume a sudden pharmaceutical effect within these four weeks.

## 1. Numbers: `forecasts/all/numbers/2026-09-29.csv`

This file has 16 rows: cases/deaths, new/cumulative, at each of the four horizons.  The bridge to +1 is eight days from 26 September to 4 October; later `new` values refer to the seven days ending on the horizon Sunday.  The reported-count paths include expected late reports that arrive during those intervals.  They do not add an unobserved true burden to the reported series and they do not replace the DRC national series with WHO or media estimates.

The manual central arithmetic is:

| metric | +1 new | +2 new | +3 new | +4 new | anchor | median cumulative +1/+2/+3/+4 |
|---|---:|---:|---:|---:|---:|---|
| cases | 340 | 300 | 280 | 270 | 8067 | 8407 / 8710 / 8990 / 9250 |
| deaths | 205 | 185 | 165 | 155 | 3901 | 4106 / 4310 / 4470 / 4630 |

The apparent death intensity is deliberately not forced to equal a fixed fraction of cases.  Death reports have different ascertainment and delay, so the death paths have a high central level and broader upper tail while remaining separate from case paths.

## 2. Turning points: `forecasts/all/turning_points/2026-09-29.csv`

Turning points were classified on each of the same 100 paths using new reported cases or new reported deaths, never cumulative counts.  The endpoint at +k determines the regime; a path that rises and then returns to its starting level is classified as plateau, as required.  The current reported regime is a declining-but-still-high trend: cases are around 48/day in the latest complete week versus 59/day in the prior complete week, and deaths are around 24/day versus 27/day.  Daily variability and the missing 16 September death value make the death classification less certain.

The exported probabilities are the corresponding path weights, rounded to two decimals.  In path-count form, cases have `(continued, plateau, peak_decline, reacceleration)` weights of `(42,25,22,11)` at +1, `(36,27,26,11)` at +2, `(33,28,29,10)` at +3, and `(31,29,31,9)` at +4.  Deaths use `(48,28,20,4)`, `(42,30,24,4)`, `(38,32,26,4)`, and `(35,33,28,4)`, respectively.  Thus, for example, case +1 `any_substantial_change = 0.25 + 0.22 + 0.11 = 0.58`, and `continued_trend + any_substantial_change = 0.42 + 0.58 = 1.00`.  The same identity holds at every horizon and for deaths.  The probabilities are allowed to be non-monotone in principle; their upward case and downward death changes here reflect the longer opportunity for a plateau or decline, not a cumulative-probability constraint.

## 3. Cross-border spillover: `forecasts/all/spread/2026-09-29.csv`

The spread rows are cumulative event probabilities over the information-cutoff-to-horizon window.  `imported_case` means at least one new officially confirmed BDBV case reported in the neighbour, regardless of origin; `local_transmission` means at least one confirmed case acquired within that country.  Local transmission is set below imported risk in every row.

The strongest evidence is the Uganda corridor.  The Uganda case file records 20 cumulative confirmed cases by 28 July, including 15 imported and 5 local cases, with 2 cumulative deaths; no later Uganda cases are present in the repository snapshot.  The cross-border mobility documentation says its seven mapped Uganda PoEs total 4357 mean daily passengers and 30,500 mean weekly passengers, with especially large mapped flows at Kamango (1308/day), Mutwanga (1047/day), Mahagi (593/day), Aru (566/day) and Ariwara (448/day).  The measure is a static, partial snapshot of passengers entering Uganda, not a complete DRC departure inventory, so I use it only as a relative exposure signal.

The spread summaries identify the Ariwara-Aru-Mahagi corridor as linking affected Ituri with Uganda's West Nile region and onward to South Sudan; they also identify a Bunia-Nizi-Mahagi route and continued active transmission in North Kivu near Rwanda.  Dungu, newly affected in September, borders South Sudan and triggered a renewed cross-border-surveillance concern.  South Kivu has been comparatively quiet, reducing but not eliminating risk to Burundi and Tanzania.  The repository does not provide comparable current flow volumes or preparedness indicators for Angola, Central African Republic, Republic of the Congo or Zambia; their probabilities are correspondingly low and explicitly uncertain.

As an external-to-the-counts calibration signal, the repository's published 12-week modelling summary gave earlier importation probabilities of 94.2% for Uganda, 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi.  Those values were calibrated much earlier in the outbreak and over a longer window, so I use their ordering and precedent, not their magnitudes.  The present four-week values are lower for Uganda than that old 12-week value but remain dominant because the current DRC curve is slowing and Uganda's chain had no cases after its July endpoint.

For `ANY_NEIGHBOUR`, I assume conditional independence of country-specific export/establishment events after conditioning on the common DRC trajectory, a practical overlap-adjustment rather than perfect positive dependence.  I used `1 - product(1 - p_i)` and rounded to three decimals.  Hand checks for imported events are:

- +1 marginal sum `0.456`, union `0.399`;
- +2 marginal sum `0.704`, union `0.570`;
- +3 marginal sum `0.942`, union `0.704`;
- +4 marginal sum `1.150`, union `0.796`.

For local transmission the corresponding sums are `0.067, 0.133, 0.216, 0.306`, producing unions `0.065, 0.125, 0.197, 0.268`.  These values satisfy `max_i p_i <= ANY_NEIGHBOUR <= min(1, sum_i p_i)` at every horizon, are non-decreasing by horizon, and local transmission is no greater than importation.

## 4. Present underreporting nowcast: `forecasts/all/underreporting/2026-09-29.csv`

This nowcast concerns true cases by onset and true deaths by date of death up to the anchor that will never be confirmed.  Reports that are pending are not put here; they are in the late-reporting deliverable.

The reporting-rate distributions combine the following signals.  The observed crude death-to-case ratio is high but is distorted by death-report delay and by the different ascertainment of cases and deaths.  The context summaries document community deaths discovered retrospectively, untested or unsuccessfully sampled bodies, suspected cases not reaching standard care, contact-list denominator problems, missing point-of-entry reports, access and security barriers, and health-facility/household IPC gaps.  Against that, alert verification and investigation can be high on some days and free-care, vaccination and response-support activities continue.  There is no repository-wide denominator that would justify a single precise reporting rate, so the intervals are intentionally wide.

I assume ascertainment is broadly stable over the four forecast weeks, with only modest improvement already reflected in the count scenarios.  The case reporting-rate distribution has median 0.370; the death reporting-rate distribution has median 0.470.  Deaths are given higher ascertainment because death surveillance and burial alerts can identify some deaths that never enter routine case finding, but the wide tail preserves the documented community-death gaps.

The exported rows are monotone transforms of those same reporting-rate distributions.  For cases, median underreporting is `1 - 0.370 = 0.630` and median factor is `1 / 0.370 = 2.70`.  The outer-rate bounds map as `lo90 underreporting = 1 - 0.660 = 0.340`, `hi90 underreporting = 1 - 0.120 = 0.880`, `lo90 factor = 1 / 0.660 = 1.52`, and `hi90 factor = 1 / 0.120 = 8.33`.  For deaths, median underreporting is `1 - 0.470 = 0.530` and median factor is `1 / 0.470 = 2.13`; the corresponding outer factor bounds are `1 / 0.760 = 1.32` and `1 / 0.180 = 5.56`.  These transforms explain every value in the six-row CSV.

Signals I could not assess directly from the repository are a complete onset-to-confirmation line list, a complete denominator for community deaths, the fraction of all contacts truly enumerated rather than followed, and a national care-seeking/access survey.  Those omissions are represented by the interval width rather than filled from memory or analogy.

## 5. Recent-week late reporting: `forecasts/all/future_underreporting/2026-09-29.csv`

This file partitions current-week missingness from never-reported burden.  The case cohort is onset in 21-27 September and the death cohort is death date in the same seven days.  The latest DRC row is 26 September, so 27 September is right-truncated.  The context and web summaries also describe incomplete recent epidemic curves, delayed notification, retrospective consolidation and weak report transmission.  Cases are assigned a median `unreported_this_week` fraction of 0.700; deaths 0.600.  The death fraction is lower because death alerts can be detected through mortality surveillance, despite substantial community-death gaps.

The median scenario arithmetic is exact:

- cases: `0.700 = 0.250 + 0.170 + 0.120 + 0.080 + 0.080`, where the first four terms are incremental late reports at +1 through +4 and the final term is still unreported after +4.  The implied still-unreported fractions are 0.450, 0.280, 0.160 and 0.080.
- deaths: `0.600 = 0.230 + 0.150 + 0.100 + 0.070 + 0.050`, with still-unreported fractions 0.370, 0.220, 0.120 and 0.050.

These identities hold on each underlying scenario.  The CSV reports quantiles of each scenario-derived component, so the displayed medians/quantiles need not add exactly after separate rounding.  At every exported quantile, still-unreported fractions are non-increasing over +1 to +4 and no greater than the current-week unreported fraction.

Using the median present-state reporting rates from the underreporting file, the implied share of each true current-week cohort reported as confirmed by +k is:

- cases: `0.370*(1-0.450) = 0.2035`, `0.370*(1-0.280) = 0.2664`, `0.370*(1-0.160) = 0.3108`, and `0.370*(1-0.080) = 0.3404`;
- deaths: `0.470*(1-0.370) = 0.2961`, `0.470*(1-0.220) = 0.3666`, `0.470*(1-0.120) = 0.4136`, and `0.470*(1-0.050) = 0.4465`.

These are plausible precisely because the cohort is only partly ascertained by four weeks; the remaining never-reported share belongs to the present-state underreporting distribution.  The cases/deaths delay distinction is also why a recent dip in reported counts is not treated as a proportional dip in true incidence.

Late reports that arrive in +1 to +4 are already part of the reported-count paths in the Numbers file.  They are not added a second time.  In particular, the high current-week missingness supports a broad upper tail for +1 and +2 reported counts even though the central trajectory declines.

## Cross-deliverable coherence and prior comparison

The 2026-09-15 prior forecast used anchor 2026-09-12.  It projected median case new counts of 600 and 620 for its first two horizons and median death new counts of 290 and 300.  The observed series reached 7733 cases and 3732 deaths by 20 September, so the first prior bridge observed 533 cases and 257 deaths; by 26 September the increases from the prior anchor were 867 cases and 426 deaths.  Those are below the prior two-horizon central totals of 1220 cases and 590 deaths, although within the prior broad ranges after allowing for the different horizon definitions.  The new forecast lowers the central reported-count path and widens it for unresolved reporting artefact.

The prior DRC reporting-rate medians were 0.350 for cases and 0.450 for deaths.  I move them only slightly to 0.370 and 0.470 because some surveillance and response capacity continues, while the latest summaries still show important gaps.  The prior late-reporting medians were 0.780 cases and 0.700 deaths unreported in the latest week; the current values 0.700 and 0.600 reflect the additional observed reporting through 26 September but retain a large right-truncation allowance.  The prior spillover table used `DRC;Uganda` as sources; this run follows the requested schema and uses `DRC` as the sole source-country value while retaining Uganda as the dominant neighbour because the Uganda case file documents importation precedent and the mobility file documents the largest measured border flows.

The reconciliation is therefore:

1. Numbers and turning points use one scenario distribution; turning-point probabilities are path labels, not median-only judgments.
2. Numbers are reported confirmed counts, with stable baseline ascertainment and only modest reporting change; underreporting is not added to the counts.
3. Underreporting is the never-reported partition; late reporting is the recoverable delay partition.  Their median identities and implied reported-by-+k shares are shown above.
4. Backlog arrivals are included once in the Numbers paths and once in the late-reporting partition; a recent dip is interpreted in light of right truncation and notification delay.
5. Spillover uses the same DRC anchor, current declining-but-active trajectory and border-hotspot evidence.  Uganda and South Sudan are highest because of the Ariwara-Aru-Mahagi/Dungu corridors and precedent; Rwanda, Burundi and Tanzania are lower but non-zero because of proximity and mobility; the remaining neighbours have low values because comparable current exposure evidence was not available.

## Self-check

- Numbers: 16 data rows; new values are non-negative integers; cumulative values are above 8067/3901, non-decreasing by horizon, and +1 cumulative equals anchor plus +1 new at every quantile.
- Turning points: 40 data rows; every row is for new cases or new deaths; the five-event partitions sum to one at every metric/horizon.
- Spread: 80 data rows; each country/event is non-decreasing; local transmission is no greater than imported risk; the `ANY_NEIGHBOUR` values satisfy the maximum/sum bounds.
- Underreporting: 6 data rows; rates and factors are monotone transforms with correctly reversed interval sides.
- Late reporting: 18 data rows; scenario identities are stated above; exported still-unreported quantiles are non-increasing over the four horizons and bounded by the current-week unreported quantiles.
- All required headers and shared-frame fields are identical across their applicable files, and all current-outbreak numerical figures cited here trace to files read in this repository.
