# DRC Bundibugyo Ebola forecast set — 2026-11-10

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities. The information cutoff is **2026-11-10 06:09:12 UTC** and the forecast date is **2026-11-10**. I used only high-level surveillance, epidemiological summaries, movement/cross-border context, and reporting-system evidence; operational biological and clinical material was excluded.

## Frame, anchor, and source evidence

The common anchor is **2026-11-07**, the latest date with a DRC national cumulative report available before the cutoff. INSP/MoH SitRep 177 was reported on 7 November and published on 8 November: **10,920 confirmed cases and 5,323 confirmed deaths**, with 67 health zones in eight provinces, 2,940 recoveries, 1,010 patients in isolation, 48.7% crude CFR, and 69.8% of identified contacts seen that day. The same report records 41 new confirmed cases and 21 confirmed deaths on 7 November, including 12 community deaths and nine in treatment centres. The national bulletin is the authoritative anchor; a secondary WHO/ECDC presentation was treated as a cross-check rather than a replacement for the INSP cumulative series.

Sources used, with publication dates:

- [DRC MoH/INSP SitRep 177, situation 7 Nov 2026, published 8 Nov 2026](https://administration.sante.gouv.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N177_07-11-2026.pdf). Used for the anchor, latest daily pair, provincial distribution, health-zone status, contact follow-up, CFR, and community-death share.
- [DRC MoH SitRep archive](https://sante.gouv.cd/documents/sitreps), rolling archive retrieved 10 Nov 2026. The archive lists the daily INSP/MoH bulletins through 7 November. I used the cumulative values in these national bulletins to calculate the recent reported increments, rather than taking counts from an aggregator.
- [INSP SitRep 173, situation 3 Nov 2026, published 4 Nov 2026](https://administration.sante.gouv.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_173_03-11-2026.pdf), [SitRep 172, situation 2 Nov 2026, published 3 Nov 2026](https://administration.sante.gouv.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_172_02-11-2026.pdf), [SitRep 171, situation 1 Nov 2026, published 2 Nov 2026](https://administration.sante.gouv.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026.pdf), and [SitRep 169, situation 30 Oct 2026, published 31 Oct 2026](https://administration.sante.gouv.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_169_30-10-2026.pdf). These provide direct checks on the daily cumulative changes around the most recent week; the archive supplies the intervening SitRep 174–176 entries.
- [ECDC multi-country outbreak assessment, published 9 Nov 2026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09). Used as an independent cross-check of the DRC total through data up to 7 November, affected provinces, continuing data harmonisation, contact follow-up, and the neighbouring-country context. It also notes that the last Ugandan confirmed case was in June and that Uganda declared the outbreak over after its monitoring period.
- [WHO rapid risk assessment v4, published 20 Aug 2026](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--the-democratic-republic-of-the-congo-v4). Used only for the high-level findings that transmission had expanded geographically, surveillance/contact-tracing gaps remained, and insecurity and limited capacity made the data difficult to complete.
- [WHO/Africa CDC statement on Uganda’s outbreak ending, published 27 Aug 2026](https://afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown). Used for the population-level spillover precedent: Uganda reported 20 confirmed cases, 15 imported from DRC and five locally acquired, and the statement describes close social/economic ties, movement, and cross-border trade.
- [WHO DRC outbreak situation page](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), living page retrieved 10 Nov 2026. Used for the high-level context of humanitarian/insecurity constraints, population and trade movement, cross-border preparedness, and the absence of a licensed BDBV-specific vaccine or specific treatment at the cutoff.

The recent official reported increments used in `reasoning/code/generate_forecast.py` are, in order, 28 October through 7 November:

| date | cases | deaths |
|---|---:|---:|
| 28 Oct | 81 | 32 |
| 29 Oct | 77 | 34 |
| 30 Oct | 63 | 32 |
| 31 Oct | 53 | 45 |
| 1 Nov | 65 | 23 |
| 2 Nov | 71 | 37 |
| 3 Nov | 65 | 35 |
| 4 Nov | 73 | 32 |
| 5 Nov | 62 | 37 |
| 6 Nov | 76 | 35 |
| 7 Nov | 41 | 21 |

The latest seven-day means are 64.7 reported cases/day and 31.4 reported deaths/day. The latest bulletin summary describes approximately 65 cases and 31 deaths/day in the week, down from approximately 72 and 37 in the previous week, with no new health zone since 28 October. Thus the current reported curve is declining but noisy, and the 7 November dip is treated as partly vulnerable to reporting-day variation rather than as proof of a completed peak. A simple growth proxy is the ratio of the current seven-day mean to the preceding-week mean: about 0.90 for cases and 0.85 for deaths per week. These are descriptive reporting-rate proxies, not a mechanistic estimate of transmission or a formal Rt.

The first four Sundays strictly after the forecast date are 15, 22, and 29 November and 6 December 2026. Their `days_from_anchor` values are 8, 15, 22, and 29. The latest Sunday on or before the forecast date is `current_week_ending = 2026-11-08`; the late-reporting cohort is therefore the seven days ending 8 November.

## Reproducible method

All five CSVs were generated by [the runtime contract script](code/generate_forecast.py) with NumPy seed `20261110`, `N = 200000` simulated paths, and the stated issue time. No forecast values were typed into a data file. The script writes the `_v3` files below because two earlier same-date runs produced `_full` and `_v2` files before the final daily-series transcription correction; `_v3` is the corrected set.

### Numbers

The model is a joint scenario distribution for reported notifications. Each path first samples one of four latent regimes with probabilities:

- continued trend 0.46;
- plateau 0.20;
- peak then decline 0.19;
- reacceleration 0.15.

These are named judgment parameters, not observed probabilities. They reflect the recent fall and absence of a new zone, balanced against continued transmission in Ituri/North Kivu/Haut-Uélé, high movement, and incomplete contact follow-up. The case baseline is the recent seven-day mean, 64.7/day. A gamma draw with shape 12 gives path-level level uncertainty. Death starts are tied to the same case level through a lognormal reported death-to-case ratio with median 0.50 and log-scale SD 0.10; this keeps the death forecast linked to the observed recent relationship while allowing metric-specific noise.

The named log/day drifts are −0.009 for continued trend, −0.001 for plateau, +0.025 for the first four days followed by −0.045 for peak-then-decline, and +0.011 for reacceleration. Daily reported counts are then gamma-Poisson draws, with dispersion 18 for cases and 16 for deaths. This creates non-negative integer increments and one joint path for all four horizons. The +1 increment sums days 1–8 after the anchor; later increments sum days 9–15, 16–22, and 23–29. Cumulative counts are the anchor plus the pathwise cumulative sum, so cumulative quantiles are obtained from the same paths rather than by adding marginal quantiles. The code retains a named bookkeeping split of 16% of case notifications and 12% of death notifications as a backlog component; it is included inside the calibrated reported intensity, not added a second time.

The resulting median reported counts are:

| metric | new +1 | new +2 | new +3 | new +4 | cumulative +4 |
|---|---:|---:|---:|---:|---:|
| cases | 498 | 404 | 376 | 356 | 12,558 |
| deaths | 248 | 201 | 187 | 177 | 6,140 |

Intervals widen with horizon because each additional week adds a new stochastic increment, regime uncertainty, and overdispersion; the cumulative distribution is nevertheless non-decreasing path by path. The latest day’s low count is not extrapolated as a deterministic step-down: it shifts the scenario mixture toward continuation/plateau but leaves an explicit reacceleration branch.

### Turning points

Turning points use the same simulated daily paths as Numbers. At each horizon, the endpoint is the three-day mean ending on that horizon. Relative to the observed recent seven-day baseline, an endpoint above 110% is `reacceleration`; an endpoint within 90–110% is `plateau`; an endpoint below 90% is `continued_trend` unless the same path had previously exceeded 110% and then ended below 90%, in which case it is `peak_decline`. This implements the required endpoint rule: a path that rises and then ends near baseline is plateau, not peak decline. Probabilities are path fractions, rounded to two decimals with a sum-preserving rounding step. Deaths and cases are classified independently from their own simulated series, even though their levels share a reporting relationship.

The probabilities show substantial-change risk rising slightly over the horizon because more paths have time to either turn up or complete a peak/decline: for cases, `any_substantial_change` is 0.61, 0.62, 0.63, 0.64 at +1…+4; for deaths it is 0.66, 0.68, 0.69, 0.70. These are point-in-time probabilities and are not required to be monotone. Every row is derived from the Numbers paths, not from the median curve.

### Underreporting nowcast

The reporting-rate distributions are present-state estimates through 7 November, not forecast counts. I used Beta distributions as an explicit uncertainty layer: cases Beta(6, 6.5), deaths Beta(11, 6). Their centers were selected by triangulating the observed 48.7% confirmed CFR, the larger recent community-death component (12 of 21 deaths on 7 November), the 69.8% contact-follow-up figure, official alert/suspect workflow gaps, and WHO’s high-level assessment that transmission chains remained unidentified. The higher death reporting rate reflects the expectation that deaths are more likely to enter mortality surveillance than milder or unrecognised cases; it is not a claim that all deaths are captured. I could not directly assess a complete independent mortality registry, individual onset line list, the fraction of suspected cases never tested, or care-seeking barriers by health zone, so those are represented only through wider distributions rather than as measured inputs.

The medians are case reporting rate 0.480, case underreporting rate 0.520, factor 2.09; and death reporting rate 0.653, death underreporting rate 0.347, factor 1.53. The three quantities are generated from the same rate draws: underreporting rate is `1 - reporting_rate` and factor is `1 / reporting_rate`, with quantile sides reversed where appropriate. The numbers forecast is for reported counts; ascertainment is assumed stable over the four-week window except for the explicit reporting-delay component below. The reported death-to-case relationship remains the linked ratio used in the joint paths, while the different present-state ascertainment rates are kept separate from reported-count generation.

### Late reporting

For the cohort ending 8 November, `unreported_this_week` is the recoverable share not yet reported by that week end. It is Beta(25, 30) for cases and Beta(25, 45) for deaths. Conditional on being recoverable but delayed, a Dirichlet delay profile allocates reports to weeks +1 through +4 and to a post-+4 tail. The median case values are 0.454 initially unreported, then late-report fractions 0.209, 0.102, 0.060, 0.039, leaving 0.028 still unreported after +4. For deaths the corresponding medians are 0.355, 0.172, 0.085, 0.041, 0.027, leaving 0.019 after +4. Cases are given a slightly longer tail because onset-based case confirmation can lag community detection; deaths are given a somewhat faster recovery profile. I could not assess an individual-level delay histogram or the exact amount of right truncation on 8 November, so the delay distribution is deliberately uncertain.

The scenario construction makes the partition exact before quantiling:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k` is the initial missing share minus the first k late-report allocations. Quantile medians therefore need not satisfy the identity exactly after marginal quantiling, but each quantile is non-increasing for still-unreported. Assuming the cohort’s ascertainment matches the present-state estimate, the implied share of the true cohort eventually reported by +k is `reporting_rate × (1 − still_unreported_+k)`. Using medians, this is approximately 0.36, 0.42, 0.45, 0.47 for cases and 0.54, 0.59, 0.62, 0.64 for deaths. Those values converge toward, but do not exceed, the corresponding present-state reporting-rate estimates and are therefore internally plausible.

Late reports are part of the reported series forecast, not an extra count added after Numbers. In the Numbers model, the calibrated reported intensity includes a named backlog component; in the late-reporting model, that same idea is expressed as a partition of the current cohort’s eventual reports. Thus a recent notification dip can be partly right-truncation/reporting-day noise, while the Numbers path still allows a genuine decline.

### Cross-border spillover

The neighbour set is exactly: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. The source country is DRC; Kenya, Nigeria, and France were not included because they are not DRC land-border neighbours. The model uses cumulative discrete hazards. First-week baseline importation probabilities are explicit code parameters, ordered by active-border proximity, movement corridors, prior importation, and preparedness. They are scaled by the simulated DRC case trajectory with an exponent of 0.60, so a higher DRC trajectory increases risk but not one-for-one. Local transmission is imported-case probability multiplied by a neighbour-specific local-transmission-given-import parameter. These are population-level scenario assumptions, not operational advice.

The strongest risks are Uganda, South Sudan, and the Central African Republic because active DRC burden is concentrated in eastern/northern provinces and the Uganda precedent included 15 imported and five locally acquired cases. Uganda’s outbreak had ended by the cited WHO statement, which lowers the local-transmission conversion relative to an uncontrolled active outbreak, but cross-border movement and the eastern DRC corridor keep importation non-trivial. Rwanda, Burundi, and Tanzania receive intermediate values through the North/South Kivu movement corridor; Angola, Zambia, and Republic of the Congo are lower because the current hotspot read is more remote from their DRC borders. I could not assess current border-specific passenger volumes, informal crossing flows, or neighbour-specific surveillance completeness, so those drivers are folded into the hazard priors rather than measured.

For `ANY_NEIGHBOUR`, I assume conditional independence of country-level importation events given the shared DRC trajectory and multiply survival probabilities: `1 − product(1 − p_i)`. This is a transparent dependence assumption with a common-source adjustment through the DRC incidence multiplier; it satisfies `max(p_i) ≤ ANY_NEIGHBOUR ≤ min(1, sum(p_i))`. The resulting any-neighbour imported probabilities are 0.451, 0.656, 0.780, 0.858 for +1…+4; local-transmission probabilities are 0.170, 0.273, 0.356, 0.423. Local probabilities are below imported probabilities for every neighbour and horizon.

## Reconciliation and self-checks

- **Numbers ↔ turning points:** both are read from the same 200,000 path arrays; regimes are counted pathwise from new-count endpoints, never from cumulative quantiles.
- **Numbers ↔ underreporting:** Numbers forecasts reported counts with stable ascertainment as the default. Underreporting is a present-state latent transform and changes the forecast only through the modeled reporting/backlog uncertainty, not by multiplying the reported forecast into a true-incidence forecast.
- **Late reporting ↔ underreporting:** never-reported reports are excluded from the late-delay partition. The implied reported-by-+k shares above use the reporting-rate distribution and remain coherent with its medians.
- **Late reporting ↔ Numbers:** delayed reports are included in the reported notification intensity and are not added twice. The 7 November dip is therefore interpreted as compatible with right truncation while the forecast still permits a continued decline.
- **Spillover ↔ the rest:** the same anchor, recent hotspot read, and simulated DRC case trajectory drive all neighbour hazards; the border-specific priors encode which DRC provinces are adjacent or connected to each neighbour.
- **CSV structural checks:** the corrected `_v3` set has 16, 40, 80, 6, and 18 data rows respectively; exact headers match the requested schemas; interval columns are ascending; cumulative values are at least the anchor and non-decreasing; +1 cumulative equals anchor plus +1 new at every quantile; turning-point totals close after two-decimal sum-preserving rounding; spillover is cumulative, local is no greater than imported, and `ANY_NEIGHBOUR` obeys the stated bounds; late still-unreported values are non-increasing and bounded by the initial missing share. The checks were rerun after the final source-series correction.

## Comparison with the mounted prior forecast

The mounted 27 October forecast had a November 1 median of 10,546 cases and 5,119 deaths. The official November 1 report was 10,532 cases and 5,126 deaths, so that near-term comparison was close (errors +14 and −7). Its November 8 median was 11,065 cases and 5,381 deaths; the November 7 observed values, one day earlier, were 10,920 and 5,323 and remained inside the prior forecast intervals. The current forecast therefore lowers the near-term growth read relative to that prior scenario, reflecting the new week’s lower means and stable health-zone count, while retaining meaningful peak/reacceleration and border-spillover probability because contact follow-up remains incomplete and transmission remains active in multiple eastern provinces. There was no mounted prior reasoning file to preserve or supersede.

## Deliverable paths

- [numbers CSV](../forecasts/all/numbers/2026-11-10_full_v3.csv)
- [turning-points CSV](../forecasts/all/turning_points/2026-11-10_full_v3.csv)
- [spillover CSV](../forecasts/all/spread/2026-11-10_full_v3.csv)
- [underreporting CSV](../forecasts/all/underreporting/2026-11-10_full_v3.csv)
- [late-reporting CSV](../forecasts/all/future_underreporting/2026-11-10_full_v3.csv)
- [reproducibility code](code/generate_forecast.py)
