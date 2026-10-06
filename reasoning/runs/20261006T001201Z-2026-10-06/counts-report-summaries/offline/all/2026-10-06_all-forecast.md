# DRC Bundibugyo Ebola outbreak: reconciled population-level forecast

This is the 2026-10-06 offline forecast under the issue time 2026-10-06T14:39:38Z. It is a non-actionable population-level estimate of reported confirmed surveillance counts, reporting completeness, reporting delay, and cross-border event probabilities. No operational biological, laboratory, diagnostic, clinical, treatment, or pathogen-handling detail was used.

## Evidence and cutoff

I read the complete current national series in `data/processed/DRC_numerical_data_daily.csv`, its metadata, all three Uganda processed files, the latest repository summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, plus the prior combined forecast `reasoning/2026-09-29_all-forecast.md` and its five mounted CSVs under `prior_forecasts/all/`. The DRC processed series is the authority for all DRC case and death counts. Its metadata identifies 2026-10-02 as the latest date and gives 8,442 confirmed cases and 4,080 confirmed deaths; those are the only count anchors used below.

The Uganda case file runs through 2026-07-28 and records 20 cumulative confirmed cases; the Uganda numerical-values snapshot records 2 cumulative deaths, 15 imported cases, and 5 local cases. I use this older Uganda episode only as importation precedent for spread, never as a DRC count input. The qualitative summaries through reports published by 2026-10-03 describe continuing activity in North Kivu, Ituri, Haut-Uele and other affected areas, incomplete community and ambulance reporting, access and logistics constraints, community refusals around some events, and continuing follow-up and response activity. These are uncertainty and interpretation signals, not extra national counts.

The NPI summary supports allowing response-associated plateau or decline scenarios: it records continuing surveillance, contact listing, triage/IPC, water and community-engagement activity, including recent activity in North Kivu and Ituri. The evidence does not provide a quantitative effect size that can be applied to this four-week national series. The pharmaceutical summary likewise does not provide a separately estimable in-window population-level effect for this forecast. I therefore include intervention-compatible plateau/decline paths, but do not impose a pharmaceutical multiplier or claim a measured intervention effect.

## Shared frame

`forecast_date` is 2026-10-06. The latest DRC date on or before the cutoff with both required cumulative fields is `anchor_date=2026-10-02`; the anchors are cases 8,442 and deaths 4,080. The first four Sundays strictly after the forecast date are 2026-10-11, 2026-10-18, 2026-10-25, and 2026-11-01. Their `days_from_anchor` values are 9, 16, 23, and 30. The latest Sunday on or before the forecast date is `current_week_ending=2026-10-04`.

The common land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. `source_countries=DRC` in the spread file. All CSVs carrying the shared frame use the same forecast date, anchor date, days-from-anchor, and horizon dates.

## Current dynamics and the numbers ensemble

The hand calculations from the DRC series are:

| comparable seven-day window ending | cases | deaths |
|---|---:|---:|
| 18 Sep | 7,614 - 7,113 = 501 | 3,676 - 3,437 = 239 |
| 25 Sep | 7,989 - 7,614 = 375 | 3,852 - 3,676 = 176 |
| 02 Oct | 8,442 - 7,989 = 453 | 4,080 - 3,852 = 228 |

Thus the latest reported weekly ratios are 453/375 = 1.208 for cases and 228/176 = 1.295 for deaths. The corresponding weekly log growth rates are approximately ln(1.208)=0.189 and ln(1.295)=0.258, giving crude reported-series doubling times of 0.693/0.189 = 3.7 weeks and 0.693/0.258 = 2.7 weeks if sustained. This is a reported-series growth proxy, not an Rt estimate: the repository does not supply a serial interval. The last three case increments are 76, 76, and 66 (30 September–2 October); the last three death increments are 36, 24, and 38.

I used one hand-set joint scenario ensemble for the two reported metrics. It has a near-term high-count/rebound component because the latest two comparable weeks accelerated, a plateau component because response activity and follow-up can reduce onward reporting, and peak/decline components because the current source series may turn after the recent rise. Stable permanent ascertainment is assumed over the four forecast weeks; recoverable reporting delay is allowed in the near-term paths. The displayed percentile rows in `forecasts/all/numbers/2026-10-06.csv` are marginal summaries of these same path scenarios, not independently added quantiles.

The central path is cases new = 600, 520, 460, 400 and deaths new = 310, 245, 205, 175. The central cumulative arithmetic is:

- cases: 8,442+600=9,042; 9,042+520=9,562; 9,562+460=10,022; 10,022+400=10,422;
- deaths: 4,080+310=4,390; 4,390+245=4,635; 4,635+205=4,840; 4,840+175=5,015.

The +1 cumulative rows use anchor plus the same-quantile +1 new row exactly. Later cumulative rows are read from the joint paths, so later marginal cumulative quantiles are not obtained by adding marginal new-count quantiles. They are nevertheless at least the anchor and non-decreasing across horizons. New-count uncertainty is intentionally widest at +1 because it includes a nine-day bridge and possible backlog catch-up; cumulative uncertainty widens with horizon because scenario differences accumulate. All numbers are non-negative integers.

## Turning points

Turning points use new reported cases or new reported deaths, never cumulative counts. The current reported regime is upward/reaccelerating: the latest weekly cases and deaths exceed their immediately preceding windows. Each scenario path was classified by its net endpoint at the horizon: continued trend means the current upward regime persists, reacceleration means a stronger rebound, plateau means near-zero net change, and peak decline means a peak followed by sustained decline. The probability masses used from the same numbers ensemble are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .35 | .15 | .10 | .40 | .65 |
| cases | +2 | .32 | .17 | .15 | .36 | .68 |
| cases | +3 | .29 | .18 | .20 | .33 | .71 |
| cases | +4 | .27 | .19 | .24 | .30 | .73 |
| deaths | +1 | .38 | .14 | .10 | .38 | .62 |
| deaths | +2 | .34 | .16 | .15 | .35 | .66 |
| deaths | +3 | .31 | .18 | .19 | .32 | .69 |
| deaths | +4 | .29 | .19 | .23 | .29 | .71 |

For example, cases at +2 have any substantial change = .17+.15+.36=.68 and continued trend + any substantial change = .32+.68=1.00. Deaths at +4 have .19+.23+.29=.71 and .29+.71=1.00. The CSV contains all 40 rows at two-decimal precision; the probabilities come from path weights, not from classifying only the median. They are not required to be monotone in horizon.

## Cross-border spillover

For each neighbour, `imported_case` is the cumulative probability of at least one new officially confirmed BDBV case reported after the cutoff and by the horizon, regardless of where acquired; `local_transmission` is the cumulative probability of at least one confirmed case acquired within that country. Local transmission is set below imported confirmation for every country and horizon.

The country-level probabilities in the CSV rise cumulatively with horizon. Uganda is highest because the Uganda processed snapshot documents the earlier episode (15 imported and 5 local cases) and the summaries record movement/corridor relevance. South Sudan, Republic of the Congo, Rwanda, Burundi, Tanzania, and Central African Republic receive intermediate probabilities reflecting land-border proximity and the active DRC source picture. Angola and Zambia are lower because the repository does not document an equivalent active proximal corridor signal. Exact current cross-border movement volumes, country-specific surveillance completeness, and readiness were not available and were not imputed.

The DRC numbers and turning-point read enters every neighbour through a slowing-but-active source trajectory: the latest acceleration raises the near-term spread probabilities, while plateau/decline scenarios prevent them from rising as if growth were certain. The Uganda path is most sensitive to eastern activity; northern and river-connected source uncertainty informs South Sudan, Rwanda, Burundi, Tanzania, Central African Republic and Republic of the Congo; low-signal western/southern borders receive smaller values.

For `ANY_NEIGHBOUR`, I assume positive dependence from shared regional movement and shared source-side reporting conditions. Therefore the aggregate is below the sum but above the maximum country probability. Manual checks using country sums are:

| event | country-probability sum +1/+2/+3/+4 | ANY +1/+2/+3/+4 |
|---|---|---|
| imported case | .374 / .714 / 1.111 / 1.537 | .290 / .500 / .690 / .820 |
| local transmission | .094 / .196 / .327 / .485 | .085 / .170 / .260 / .390 |

For example, the imported +4 ANY value .820 is at least Uganda's .395 and at most the sum 1.537; the local +4 value .390 is at least Uganda's .155 and at most .485. The same bounds hold at each earlier horizon. The 80 spread rows are in `forecasts/all/spread/2026-10-06.csv`.

## Present-state underreporting

Underreporting here means true cases by symptom onset or deaths by date of death that never become confirmed reports by the anchor. Pending reports are excluded and handled in the late-reporting file. The observed anchor death/case ratio is 4,080/8,442 = 0.484; the latest weekly increment ratio is 228/453 = 0.503. These high reported ratios cannot be read as a complete outcome CFR because deaths among recent cases may be pending and because case and death ascertainment differ.

The qualitative evidence supports lower case ascertainment than death ascertainment: delayed outbreak detection in the context summary, weak Ituri community-engagement submission (9 of 28 zones on 1 October), weak ambulance-movement visibility, access/logistics constraints, and community reporting barriers all permit missed symptomatic cases. Some contact-follow-up and response activity supports a non-zero death reporting rate. The repository does not provide a linked onset-to-confirmation distribution, a measured community-death share, a true symptom-onset denominator, or a directly quantified suspected-never-tested fraction; those signals could not be separately assessed.

I therefore used one reporting-rate distribution per metric. Case reporting rate has median .480 and 5th–95th range .250–.720; death reporting rate has median .600 and 5th–95th range .340–.800. The other two quantities are exact monotone transforms of those same percentile points. For cases, the median underreporting rate is 1-.480=.520 and the median factor is 1/.480=2.08. Case factor bounds include 1/.720=1.39 at the low end and 1/.250=4.00 at the high end. For deaths, the median underreporting rate is 1-.600=.400 and the median factor is 1/.600=1.67; the factor bounds are 1/.800=1.25 and 1/.340=2.94. Endpoint reversal is used for complements and reciprocals. The six rows are in `forecasts/all/underreporting/2026-10-06.csv`.

## Recent-week late reporting

The late-report cohort is the seven days ending 2026-10-04, using symptom onset for cases and date of death for deaths. The DRC series is observed through 2 October, so this cohort is right-truncated at the cutoff. The source contains no linked onset/death-date backfill table; I could not measure an empirical delay curve, daily backlog, or exact case/death delay matching. I used a fast initial catch-up distribution with a substantial tail, reflecting recent high counts, weak community/ambulance reporting, and incomplete field access.

For cases, the median partition in the CSV is unreported this week .410, then late reports .115, .070, .045, and .030 in weeks +1 through +4, leaving .150 still unreported after four weeks: .410=.115+.070+.045+.030+.150. For deaths, the median is .395=.110+.065+.045+.030+.145. Every percentile row was formed by choosing the four incremental late fractions and a non-increasing residual, then setting unreported this week to their sum, so the scenario identity holds exactly before marginal quantile display. The residual still-unreported rows are non-increasing over +1 to +4 and are no larger than the initial unreported fraction.

Under the stable-ascertainment reconciliation, the implied share of a cohort's true reports available by +k is `reporting_rate × (1 − still_unreported_+k)`. At the medians this is approximately:

- cases: .480×(.705,.775,.820,.850) = (.338,.372,.394,.408) by +1 through +4;
- deaths: .600×(.715,.780,.825,.855) = (.429,.468,.495,.513) by +1 through +4.

These remain below the eventual reporting rates (.480 and .600), as required: the rest is permanent non-reporting. The 18 late-report rows are in `forecasts/all/future_underreporting/2026-10-06.csv`.

## Cross-deliverable reconciliation and prior comparison

Numbers are reported confirmed counts. Stable ascertainment means underreporting changes the interpretation of the observed level but does not multiply future reported counts; only the modeled recoverable delay changes near-term reported arrivals. Late reports arriving within the horizon are included in the numbers paths, especially in the high +1 tails. Thus the latest acceleration is not treated as pure incidence: it can include report catch-up, but it is also reflected in the higher +1 central reported increments.

The reported death/case relationship is kept distinct by metric: deaths have a lower central new-count path than cases but a higher assumed eventual reporting rate. The turning-point probabilities use the same new-count scenario weights as the numbers file. Spillover uses the same anchor and the same active-but-uncertain DRC trajectory; the higher current weekly increments lift the border probabilities relative to a pure-decline frame, with Uganda receiving the largest movement-precedent adjustment.

The prior 2026-09-29 forecast was anchored at 8,067 cases and 3,901 deaths and had central +1 values of 360 cases and 182 deaths for its 8-day bridge. The observed 2 October anchor is 8,442 and 4,080, while the latest seven-day increments are 453 and 228, above the prior central near-term rate. I therefore raised the new-count central paths, moved turning-point mass toward continued upward/reacceleration in the near term, and retained wide plateau/decline tails because reporting completeness and response implementation remain uncertain. The current forecast keeps the prior forecast's qualitative separation of permanent underreporting from recoverable delay but widens the high-side late-report and count scenarios to reflect the new acceleration.

## Self-check

- Numbers: 16 rows; all intervals are ordered; +1 cumulative equals anchor plus +1 new at every displayed percentile; cumulative rows are at least the anchor and non-decreasing by horizon.
- Turning points: 40 rows; for every metric and horizon, continued trend + any substantial change = 1.00 and any substantial change = plateau + peak decline + reacceleration; regimes are based on new cases/deaths.
- Spread: 80 rows; all country probabilities are cumulative, local transmission is no greater than imported confirmation, and each ANY value is between the largest country probability and the country-probability sum capped at 1.
- Underreporting: 6 rows; complements and reciprocals are monotone transforms of the reporting-rate rows with reversed bounds where required.
- Late reporting: 18 rows; each percentile's residual construction gives the required partition, residuals are non-increasing over horizons, and all fractions lie in [0,1].

The five outputs are mutually coherent under one shared frame: rising recent reported counts with substantial turning-point uncertainty, permanent incomplete ascertainment separated from recoverable delay, and cumulative neighbour risks driven by the same active but uncertain DRC source trajectory.
