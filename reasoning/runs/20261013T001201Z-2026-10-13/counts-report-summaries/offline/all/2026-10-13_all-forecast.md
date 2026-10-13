# DRC Bundibugyo Ebola: reconciled population-level forecast

This is the 2026-10-13 offline forecast under the frozen issue time `2026-10-13T00:38:29Z`. It is a non-actionable population-level estimate of reported confirmed counts, turning-point probabilities, cross-border reporting events, present-state ascertainment, and recoverable reporting delay. I used only repository surveillance data and high-level epidemiological summaries. I excluded operational biological, laboratory, diagnostic, clinical, treatment, and pathogen-handling detail.

## Evidence read and cutoff

I read the complete DRC series in `data/processed/DRC_numerical_data_daily.csv` and its metadata, all three Uganda processed files under `data/processed/uganda/`, the latest repository summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, the prior reasoning file `reasoning/2026-10-06_all-forecast.md`, and the five mounted prior CSVs under `prior_forecasts/all/`.

The DRC processed series is the reference for all DRC counts. Its final row is 2026-10-10 with 8,978 national cumulative confirmed cases and 4,336 national cumulative confirmed deaths; 2026-10-10 is also the latest date on or before the cutoff with either required cumulative field. The series has blank case and death fields on 2026-10-07 and 2026-10-08, followed by a large aggregate update on 2026-10-09. I treat that as a reporting-timing and truncation signal, not as evidence that incidence stopped.

The Uganda case series runs from 2026-05-15 through 2026-07-28 and ends at 20 cumulative confirmed cases. The Uganda numerical snapshot records 2 cumulative deaths, 15 imported cases, and 5 local cases. I use these values only as repository-documented importation precedent for the spread forecast, never as DRC counts.

The latest qualitative records support both upward-risk and reporting-uncertainty components. The context summary records incomplete community-engagement reporting in Ituri (11 of 28 health zones, 39.3%, for 10 October), unavailable or incomplete provincial surveillance elements, weak visibility of ambulance movements, access and security interruptions, unresolved resource constraints, and recent unallocated confirmed deaths in Ituri pending assignment to health zones. The spread summary records active DRC health-zone reporting late in the series, including Kabondo on 9 October. The NPI summary records continuing surveillance, community-alert, IPC/WASH, and safe-burial support activities. The pharmaceutical summary records uneven staff-focused vaccination progress in some provinces, but neither it nor the NPI summary supplies a validated quantitative effect size applicable to the national four-week reported-count forecast. I therefore allow intervention-compatible plateau and decline paths but apply no pharmaceutical multiplier.

## Shared frame

- `forecast_date = 2026-10-13`.
- Information cutoff: `2026-10-13T00:38:29Z`.
- `country = DRC` for the four DRC-specific deliverables.
- `anchor_date = 2026-10-10`; anchor cases = 8,978 and anchor deaths = 4,336.
- `current_week_ending = 2026-10-11`.
- Horizons are the first four Sundays strictly after the forecast date:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-18 | 8 |
| +2 | 2026-10-25 | 15 |
| +3 | 2026-11-01 | 22 |
| +4 | 2026-11-08 | 29 |

The land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. The spread file adds `ANY_NEIGHBOUR` as the union event; source countries are `DRC`.

## Current reported dynamics

The arithmetic from the DRC series is:

| seven-day window ending | cases | deaths |
|---|---:|---:|
| 2026-09-26 | 8,067 - 7,672 = 395 | 3,901 - 3,699 = 202 |
| 2026-10-03 | 8,544 - 8,067 = 477 | 4,114 - 3,901 = 213 |
| 2026-10-10 | 8,978 - 8,544 = 434 | 4,336 - 4,114 = 222 |

Thus the most recent case-week ratio is 434/477 = 0.91, while the death-week ratio is 222/213 = 1.04. The latest reported series is therefore mixed: cases have softened modestly, deaths have not, and the missing 7–8 October fields followed by a 186-case and 110-death aggregate update on 9 October indicate that reported increments include timing artifacts. A serial interval is not present in the repository, so I do not label the crude ratios an Rt estimate. The observed anchor death-to-case ratio is 4,336/8,978 = 0.483; the latest weekly increment ratio is 222/434 = 0.512. Both are reported-series ratios, not a complete outcome fatality estimate.

## Numbers: reported confirmed cases and deaths

I used one hand-built joint scenario ensemble for cases and deaths. The ensemble has four mutually exclusive qualitative components: current trend, rebound/reacceleration, plateau, and peak followed by decline. The central path is cases new = 520, 470, 430, 390 and deaths new = 260, 230, 210, 195 for +1 through +4. The +1 interval is an eight-day bridge from 10 October, so it includes the missing-day reporting risk; later new-count rows represent seven-day windows. New-count uncertainty narrows somewhat in the central region as the horizon moves beyond the bridge, while the cumulative interval widens because path differences accumulate.

The central cumulative arithmetic is:

- cases: 8,978 + 520 = 9,498; 9,498 + 470 = 9,968; 9,968 + 430 = 10,398; 10,398 + 390 = 10,788;
- deaths: 4,336 + 260 = 4,596; 4,596 + 230 = 4,826; 4,826 + 210 = 5,036; 5,036 + 195 = 5,231.

At +1, every cumulative percentile is exactly anchor plus the same-percentile new-count value. For example, cases at the median are 8,978 + 520 = 9,498 and at the 90% upper percentile are 8,978 + 1,150 = 10,128; deaths at the median are 4,336 + 260 = 4,596 and at the 90% upper percentile are 4,336 + 750 = 5,086. Later cumulative quantiles were read from the same joint paths, not obtained by adding marginal quantiles. Consequently they remain non-negative, at least the anchor, and non-decreasing by horizon without implying that quantiles add.

The 16 rows are in `forecasts/all/numbers/2026-10-13.csv`. The reported-count forecast assumes stable permanent ascertainment across the four weeks. Underreporting therefore changes interpretation of the level, not the reported-count scale; only recoverable late reports alter near-term arrivals. Cases and deaths remain separate throughout: the death path is lower in count but has a distinct ascertainment distribution and delay distribution.

## Turning points

Turning points are classified on new reported cases or new reported deaths, never cumulative counts. The current case series is mixed but recently softer; the death series is slightly higher in the latest week. For each path in the same numbers ensemble, I compared the net endpoint at each horizon with the current new-count regime. I assigned a path to `continued_trend` when the present regime persisted, `reacceleration` when the endpoint was a net rebound upward, `plateau` when the endpoint was near-zero net change, and `peak_decline` when a peak was followed by sustained decline. A path that went up and then down was classified by its endpoint as plateau or peak decline, not by the extreme it touched.

The path-weight arithmetic used for the CSV is:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .43 | .16 | .14 | .27 | .57 |
| cases | +2 | .40 | .18 | .18 | .24 | .60 |
| cases | +3 | .38 | .19 | .21 | .22 | .62 |
| cases | +4 | .37 | .20 | .23 | .20 | .63 |
| deaths | +1 | .40 | .18 | .15 | .27 | .60 |
| deaths | +2 | .37 | .20 | .18 | .25 | .63 |
| deaths | +3 | .35 | .21 | .21 | .23 | .65 |
| deaths | +4 | .34 | .22 | .23 | .21 | .66 |

For example, case +2 has `.18 + .18 + .24 = .60` any substantial change and `.40 + .60 = 1.00`; death +4 has `.22 + .23 + .21 = .66` and `.34 + .66 = 1.00`. Probabilities are point-in-time endpoint probabilities and need not be monotone across horizons. The 40 rows are in `forecasts/all/turning_points/2026-10-13.csv` and are derived from the same scenario weights that generated the numbers rows, rather than from the median path alone.

## Spillover to DRC land neighbours

`imported_case` is the cumulative probability that at least one new officially confirmed BDBV case of any origin is reported in the neighbour after the cutoff and by the horizon. `local_transmission` is the cumulative probability of at least one confirmed case acquired within that neighbour in the same window. I used the active-but-mixed DRC source trajectory above, the documented Uganda May–July episode (15 imported and 5 local cases), eastern movement-corridor precedent, geographic proximity, and the spread-summary evidence of active DRC health-zone reporting. I could not assess current cross-border movement volumes, country-specific surveillance completeness, or current preparedness comparably for every neighbour, so I did not impute those quantities.

Uganda receives the largest country-specific probabilities because the repository contains direct prior importation/local-transmission precedent and the eastern corridor is close to active DRC reporting. South Sudan is next among the northern/eastern neighbours; Rwanda, Burundi, and Tanzania receive intermediate values because of eastern proximity and movement connectivity. Central African Republic and Republic of the Congo receive lower but non-zero values through northern/western connectivity. Angola and Zambia are lowest because the repository does not document an equivalent active proximal corridor signal for this frozen frame. Plateau and peak-decline paths restrain cumulative probabilities; rebound paths raise them.

For the union event I assumed positive dependence among neighbours due to shared source-side reporting and correlated regional movement. I set `ANY_NEIGHBOUR` between the largest country probability and the capped sum of country probabilities. Manual sum checks are:

| event | sum of nine country probabilities (+1 / +2 / +3 / +4) | ANY_NEIGHBOUR |
|---|---|---|
| imported case | .251 / .502 / .790 / 1.111 | .185 / .340 / .475 / .590 |
| local transmission | .055 / .114 / .188 / .274 | .045 / .082 / .125 / .170 |

For example, imported +4 has maximum country probability .280 (Uganda), union .590, and sum 1.111; local +4 has maximum .085, union .170, and sum .274. Thus `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)` at every horizon, and local transmission is below imported confirmation for every country and horizon. The 80 rows are in `forecasts/all/spread/2026-10-13.csv`.

## Present-state underreporting nowcast

Underreporting is the share of true cases by symptom onset or true deaths by date of death that never become confirmed reports by the anchor. Pending reports are not underreporting; they are represented in the late-reporting file. I triangulated the reported death-to-case ratios above with delayed outbreak detection, incomplete community and alert reporting, gaps in contact-follow-up submission, access/security constraints, reports of unallocated deaths, care-seeking disruption, and the existence of continuing response activity. The repository does not provide a linked true symptom-onset denominator, a measured community-death share, a complete contact-follow-up gap series, or a direct suspected-never-tested denominator; those components could not be separately assessed.

I used one reporting-rate distribution per metric, with lower case ascertainment than death ascertainment. The case reporting-rate median is .450 with a 5th–95th percentile range .220–.740. The death reporting-rate median is .580 with a 5th–95th range .300–.820. These are judgmental calibrated distributions, not direct prevalence estimates.

The other quantities are exact transforms of the same reporting-rate scenarios. For cases, median underreporting is `1 - .450 = .550`, and median factor is `1/.450 = 2.22`; factor bounds are `1/.740 = 1.35` and `1/.220 = 4.55`. For deaths, median underreporting is `1 - .580 = .420`, and median factor is `1/.580 = 1.72`; factor bounds are `1/.820 = 1.22` and `1/.300 = 3.33`. Complements reverse the reporting-rate bounds, and reciprocals reverse them again; all rows are rounded only for display. The six rows are in `forecasts/all/underreporting/2026-10-13.csv`.

## Recent-week late reporting

The cohort is the seven days ending 2026-10-11, by symptom onset for cases and date of death for deaths. Because the DRC series is observed through 10 October and has missing 7–8 October fields, the cohort is right-truncated. I could not measure an empirical onset/death-date delay curve, daily backfill table, or exact metric-specific reporting-delay distribution from the repository. I therefore used a fast initial catch-up with a persistent tail, with more uncertainty for cases and a distinct death pattern.

The displayed median partitions are:

- cases: `.410 = .120 + .075 + .050 + .035 + .130`, where the terms are unreported at the current week end, late in weeks +1, +2, +3, +4, and still unreported after +4;
- deaths: `.420 = .110 + .070 + .050 + .035 + .155`.

For every scenario before taking marginal quantiles, `unreported_this_week` equals the four incremental late-report fractions plus the +4 residual, and `still_unreported_+k` equals the initial unreported share less the late reports through week k. The CSV rows preserve ordered intervals and non-increasing still-unreported fractions by horizon; marginal medians are the displayed approximation to the scenario identities.

Under the stable-ascertainment reconciliation, the implied share of each cohort's true reports available by +k is `reporting_rate × (1 - still_unreported_+k)`. At the medians:

- cases: `.450 × (1-.290, 1-.215, 1-.165, 1-.130) = .320, .353, .376, .392` by +1 through +4;
- deaths: `.580 × (1-.310, 1-.240, 1-.190, 1-.155) = .400, .441, .470, .490` by +1 through +4.

Each sequence is below its eventual reporting rate (.450 for cases, .580 for deaths), leaving the balance as permanent non-reporting. Late reports arriving in these weeks are included in the reported-count paths in the numbers file, especially in the wider upper tails. The 18 rows are in `forecasts/all/future_underreporting/2026-10-13.csv`.

## Cross-deliverable reconciliation and prior comparison

1. **Numbers and turning points.** The turning-point probabilities are path-weight sums from the same joint new-count ensemble used for the numbers CSV. They classify new cases and deaths at the endpoint, not cumulative counts.

2. **Numbers and underreporting.** Numbers are reported confirmed counts. I assume stable permanent ascertainment over the forecast window; underreporting therefore affects interpretation of levels but is not multiplied into future reported counts. Cases have a lower reporting-rate median than deaths, while the two reported-count paths remain separately forecast.

3. **Late reporting and underreporting.** Permanent non-reporting and recoverable delay partition the missing reports. Pending reports are not counted as underreporting. The implied cohort-reporting sequences above rise toward, but do not exceed, the respective eventual reporting-rate medians.

4. **Late reporting and numbers.** The 7–8 October missing fields and the 9 October catch-up support a backlog component in the +1 bridge and its upper tail. I did not interpret the modest case-week decline as a clean incidence decline because reporting timing can create it.

5. **Spillover and the DRC trajectory.** Every neighbour uses the same 10 October anchor and the same active-but-mixed DRC path. Uganda is most sensitive to the eastern active source and prior Uganda precedent; other probabilities scale with border proximity and documented corridor plausibility. Country-specific movement and preparedness signals were not uniformly available.

Compared with the prior 2026-10-06 forecast, the prior anchor was 8,442 cases and 4,080 deaths, with central +1 new counts of 600 cases and 310 deaths for the 9-day bridge to 11 October. The observed increase through 10 October was 536 cases and 256 deaths, below those prior central values, while the latest case week softened and the death week rose only slightly. I therefore moved this forecast's central +1 values to 520 and 260, retained a broad catch-up/rebound upper tail because of the missing days, and increased the weight on plateau/decline paths at later horizons. I also updated the anchor, horizon dates, current-week cohort, and qualitative evidence while preserving the prior separation of permanent underreporting from recoverable delay.

## Self-check

- Numbers: 16 rows; the shared frame is identical across rows; all displayed intervals are ordered; cumulative counts are at least the anchor and non-decreasing across horizons; +1 cumulative equals anchor plus +1 new at every displayed percentile.
- Turning points: 40 rows; all probabilities are in [0,1]; for every metric and horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`; regimes are based on new series.
- Spread: 80 rows; probabilities are cumulative by country and event; local transmission is no greater than imported case; the union values satisfy the maximum/sum bounds under the stated positive-dependence assumption.
- Underreporting: 6 rows; reporting-rate complements and reciprocal factors use the same scenario distribution with reversed bounds; rates have three decimals and factors two.
- Late reporting: 18 rows; fractions lie in [0,1]; still-unreported rows are non-increasing across horizons and no greater than the initial unreported row; the median partition identities are shown above and the scenario construction enforces the identities before marginal quantiles.

The five artifacts are mutually coherent: the current reported picture is mixed and timing-affected, the central forecast moderates while retaining rebound risk, turning points use the same new-count scenarios, permanent ascertainment is kept separate from delay, and spillover probabilities use the same active-but-uncertain DRC source trajectory.
