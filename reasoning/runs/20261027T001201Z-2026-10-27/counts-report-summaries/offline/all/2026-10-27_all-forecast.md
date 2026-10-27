# DRC Bundibugyo Ebola: reconciled population-level forecast

This is the complete offline, non-actionable population-level forecast issued on 2026-10-27. It estimates reported confirmed DRC counts, reported-series turning points, cross-border reporting events, present permanent underreporting, and recoverable recent-week reporting delay. I used only repository surveillance data and high-level epidemiological summaries. Mixed-content source passages were used only for safe population-health findings; laboratory, diagnostic, clinical-treatment, trial-protocol, pathogen-handling, and other operational details were excluded.

## Evidence read and cutoff

The frozen issue time is `2026-10-27T00:39:54Z`; all evidence used was available by that time. I read and reused:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata JSON. The DRC processed national series is the reference for every DRC count in the CSVs.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and the Uganda metadata JSON. These are used only as cross-border precedent.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, including entries reported through 24 October and published by 25 October.
- The prior same-setting forecast `reasoning/2026-10-20_all-forecast.md` and its five mounted CSVs under `prior_forecasts/all/`.

The DRC series has its latest nonblank national cumulative confirmed values on 2026-10-24: 9,964 cases and 4,841 deaths. The metadata records these as the 2026-10-24 INSP fallback update. The Uganda processed case series ends 2026-07-28 at 20 cumulative confirmed cases; the numerical snapshot records 15 imported cases, 5 local cases, and 2 cumulative deaths. I do not substitute the Uganda totals for DRC counts.

The newest high-level context records continued activity in eastern and northeastern DRC, the Wapinda/Nord Ubangi episode, a confirmed patient leaving isolation in Wapinda, refusal of isolation in Yakoma, and response/access gaps including weak triage, mobility/resource shortfalls, security incidents and facility limitations. The NPI summary records ongoing risk communication, school and community IPC/WASH activity, and some strengthened triage and surveillance activity. The pharma summary records uneven staff vaccination and supply/readiness constraints, and reports the launch of the TUMAINI project in Ituri without a validated national effect size. These findings support both intervention-compatible plateau/decline paths and continued/reaccelerating paths; I apply no pharmaceutical or NPI multiplier to counts.

## Shared frame

- `forecast_date = 2026-10-27`.
- Information cutoff: `2026-10-27T00:39:54Z`.
- `country = DRC`.
- `anchor_date = 2026-10-24`.
- Anchors: cases `9,964`; deaths `4,841`.
- `current_week_ending = 2026-10-25`.

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-11-01 | 8 |
| +2 | 2026-11-08 | 15 |
| +3 | 2026-11-15 | 22 |
| +4 | 2026-11-22 | 29 |

The land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. `ANY_NEIGHBOUR` is the union event across those nine countries.

## Current reported dynamics and prior comparison

I use complete endpoint differences over seven-day windows, which avoids treating the blank case/death fields on 7–8 October as zero:

| seven-day window | cases | deaths | hand arithmetic |
|---|---:|---:|---|
| 2026-10-03 to 2026-10-10 | 8,978 − 8,544 = 434 | 4,336 − 4,114 = 222 | repository cumulative endpoints |
| 2026-10-10 to 2026-10-17 | 9,455 − 8,978 = 477 | 4,561 − 4,336 = 225 | repository cumulative endpoints |
| 2026-10-17 to 2026-10-24 | 9,964 − 9,455 = 509 | 4,841 − 4,561 = 280 | repository cumulative endpoints |

The latest weekly reported case ratio is `509/477 = 1.067`, and the death ratio is `280/225 = 1.244`. These are crude reported-series growth proxies, not Rt estimates: the repository supplies no serial interval, and reporting delay and backlog can change the ratios. A doubling time is not estimated because the recent series is short, irregular and confirmation-date based rather than onset based. The latest six-day change from 18 to 24 October was `9,964 − 9,552 = 412` cases and `4,841 − 4,602 = 239` deaths, with daily variation (cases 85, 67, 61, 51, 60, 88; deaths 44, 41, 40, 30, 46, 38) that supports a broad predictive distribution.

The current cumulative reported death-to-case ratio is `4,841/9,964 ≈ 0.486`; the latest seven-day increment ratio is `280/509 ≈ 0.550`. Neither is a complete outcome-fatality estimate because cases and deaths have different ascertainment and delay. The increase in weekly deaths is therefore allowed to be a reporting/lag effect as well as a dynamic change.

The prior forecast was anchored at 18 October (9,552 cases, 4,602 deaths). Through the latest six-day comparable portion, the observed increases are 412 cases and 239 deaths, versus the prior +1 medians of 490 cases and 225 deaths through 25 October. Cases are below that median and deaths above it, both within the prior intervals; the missing 25 October row prevents a full endpoint score. The new forecast moves the central path upward because the latest complete week is 509/280 and the first bridge is eight days, but it retains a substantial plateau/decline mass and broad tails. It lowers the case reporting-rate median from 0.430 to 0.420 and the death reporting-rate median from 0.560 to 0.540 because the newly read evidence adds hidden illness, access and facility gaps without providing a new denominator. It also raises recent-week unreported medians from 0.320/0.340 to 0.340/0.370 and raises spillover probabilities because active transmission is geographically broader and the repository now includes more eastern/northern movement and response-risk signals.

Deliverable-specific comparison with the prior set is: case turning-point +1 changes from continued/reacceleration `.52/.18` to `.43/.27`, and deaths from `.55/.17` to `.46/.24`; the new weekly increases support more near-term rebound mass. The prior `ANY_NEIGHBOUR` imported/local +1 probabilities were `.230/.055`, compared with `.550/.210` now, reflecting the new active border-adjacent source picture and Uganda precedent; the positive-dependence assumption is unchanged. The underreporting and late-reporting changes are the median shifts just stated, while their broad uncertainty and partition structure are retained because no new truth denominator or delay-history series appeared.

## Numbers: reported confirmed counts

I constructed one joint hand-built ensemble of 100 equal-weight scenario paths. It has four endpoint regimes: current reported pace persists (`continued_trend`), net upward rebound (`reacceleration`), near-zero endpoint change (`plateau`), and a peak followed by sustained lower endpoint (`peak_decline`). Cases and deaths have separate marginal paths but share the broad source-side regime context. Stable permanent ascertainment is assumed over the four-week window; the counts are reported-confirmed counts, so the present underreporting distribution is not multiplied into them. Recoverable late reports are included in the reported-count paths, especially in the upper near-term tail.

The displayed new-count quantiles are the marginal quantiles of those joint paths. The displayed cumulative quantiles after +1 are anchor plus the same-path new-count quantiles, as required. Hand checks include:

- Cases: +1 median `9,964 + 570 = 10,534`; +1 lo90 `9,964 + 300 = 10,264`; +1 hi90 `9,964 + 1,400 = 11,364`. Median cumulative values then are 10,534, 11,084, 11,610 and 12,150, while median new values are 570, 550, 550 and 550.
- Deaths: +1 median `4,841 + 300 = 5,141`; +1 lo90 `4,841 + 150 = 4,991`; +1 hi90 `4,841 + 850 = 5,691`. Median cumulative values then are 5,141, 5,441, 5,735 and 6,030, while median new values are 300, 300, 295 and 295.

At +2 to +4, cumulative quantiles were read from the same joint nondecreasing paths, not obtained by adding displayed marginal quantiles. For example, case median cumulative +2 is 11,084 and +3 is 11,610; those values are not asserted to equal a sum of independently selected displayed quantiles. All new values are nonnegative integers; all cumulative values are at least the anchor and nondecreasing by horizon. Cases’ lo90-to-hi90 cumulative width grows from `11,364 − 10,264 = 1,100` at +1 to `15,900 − 11,080 = 4,820` at +4. Deaths’ corresponding width grows from 700 to 2,730. This widening represents accumulated regime uncertainty, geographic extension, and delayed reporting rather than a claim that incidence must accelerate.

## Turning points

Turning points classify endpoint new reported cases or new reported deaths, never cumulative counts. A path that rises and returns to its starting level is classified as plateau. The 100-path endpoint weights, written directly as probabilities, are:

| metric | horizon | continued | plateau | peak/decline | reacceleration | any change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .43 | .18 | .12 | .27 | .57 |
| cases | +2 | .39 | .21 | .16 | .24 | .61 |
| cases | +3 | .36 | .22 | .19 | .23 | .64 |
| cases | +4 | .34 | .23 | .22 | .21 | .66 |
| deaths | +1 | .46 | .18 | .12 | .24 | .54 |
| deaths | +2 | .42 | .20 | .15 | .23 | .58 |
| deaths | +3 | .39 | .22 | .17 | .22 | .61 |
| deaths | +4 | .36 | .24 | .20 | .20 | .64 |

For example, case +2 `any_substantial_change = .21 + .16 + .24 = .61`, and `.39 + .61 = 1.00`. Death +4 is `.24 + .20 + .20 = .64`, and `.36 + .64 = 1.00`. These weights are summed over the same scenario paths that generate the Numbers quantiles, so they do not classify only the median path. They are point-in-time endpoint probabilities and need not be monotone across horizons. The current upward weekly ratios increase the near-term reacceleration mass; response activity and the absence of a validated intervention effect size leave plateau and peak-decline mass material.

## Spillover to DRC land neighbours

`imported_case` is the cumulative chance of at least one new officially confirmed BDBV case of any origin being reported in a neighbour after the cutoff and by the horizon. `local_transmission` is the cumulative chance of at least one confirmed case acquired within that country. The repository’s Uganda episode is the strongest precedent: the processed snapshot records 20 confirmed cases, 15 imported and 5 local, with 2 deaths by 28 July. Uganda therefore has the highest country-specific risk, with Rwanda next because of the active North Kivu corridor. Burundi and Tanzania receive eastern-border risk; South Sudan receives risk from the Haut-Uele side; Central African Republic receives elevated northern risk from the Nord Ubangi/Bas-Uele geography. Angola, Zambia and Republic of the Congo are lower because the repository does not provide an equivalent recent, proximal source signal for those borders. Exact contemporary movement volumes, neighbour-specific surveillance sensitivity, and preparedness are not measured uniformly, so those drivers could not be directly assessed and were not imputed.

For `ANY_NEIGHBOUR`, I assume positive dependence: a source-side DRC expansion or movement pulse can raise several border risks together, so independent-country multiplication would overstate the union. The hand checks on the country probabilities are:

| event | sum of nine country probabilities (+1 / +2 / +3 / +4) | ANY_NEIGHBOUR (+1 / +2 / +3 / +4) |
|---|---|---|
| imported case | 1.165 / 1.980 / 2.730 / 3.410 | .550 / .700 / .820 / .900 |
| local transmission | .241 / .494 / .780 / 1.080 | .210 / .340 / .460 / .560 |

Thus the imported union satisfies `max_i p_i ≤ ANY ≤ min(1, sum_i p_i)`, including `.340 ≤ .550 ≤ 1.165` at +1 and `.770 ≤ .900 ≤ 1` at +4. The local union satisfies `.100 ≤ .210 ≤ .241` at +1 and `.330 ≤ .560 ≤ 1` at +4. Every country’s local probability is no greater than its imported probability, and every country/event series is cumulative nondecreasing.

The country-level assignments, in horizon order `+1 / +2 / +3 / +4`, are shown here so each spread row is traceable to the border judgment:

| neighbour | imported case | local transmission |
|---|---|---|
| Angola | .035 / .070 / .110 / .150 | .005 / .012 / .020 / .030 |
| Burundi | .120 / .210 / .300 / .380 | .020 / .045 / .075 / .110 |
| Central African Republic | .140 / .250 / .360 / .460 | .025 / .055 / .090 / .130 |
| Republic of the Congo | .045 / .085 / .130 / .180 | .006 / .015 / .025 / .040 |
| Rwanda | .180 / .300 / .400 / .490 | .035 / .070 / .110 / .150 |
| South Sudan | .170 / .290 / .400 / .500 | .030 / .070 / .120 / .170 |
| Tanzania | .100 / .180 / .260 / .340 | .015 / .035 / .060 / .090 |
| Uganda | .340 / .530 / .670 / .770 | .100 / .180 / .260 / .330 |
| Zambia | .035 / .065 / .100 / .140 | .005 / .012 / .020 / .030 |

## Present-state underreporting nowcast

This file covers permanent non-reporting through the anchor, not reports still pending. The reporting-rate distributions are judgmental but calibrated to the available signals. The high reported death-to-case ratio is compatible with relatively greater ascertainment of severe/death events, while the summaries document hidden sick people, interrupted or weak triage, care-seeking/access barriers, unsafe or incomplete service capacity, and community resistance. These signals support incomplete case ascertainment and wide uncertainty. I could not directly assess a current symptom-onset truth denominator, a complete community-death share, a quantified contact-follow-up gap, or the number of suspected cases never tested; those unavailable signals are not filled in from memory.

The case reporting-rate median is 0.420 with a 5th–95th range 0.190–0.710. The death reporting-rate median is 0.540 with a 5th–95th range 0.270–0.810. Deaths are assigned higher ascertainment because deaths are more likely to enter a formal confirmation pathway than less severe community cases; this is an ascertainment judgment, not a clinical fatality claim.

The other quantities are exact monotone transforms of the same scenario distribution before rounding:

- Cases: median underreporting rate `1 − .420 = .580`; median factor `1/.420 = 2.38`; outer factor bounds use `1/.710 = 1.41` and `1/.190 = 5.26`.
- Deaths: median underreporting rate `1 − .540 = .460`; median factor `1/.540 = 1.85`; outer factor bounds use `1/.810 = 1.23` and `1/.270 = 3.70`.

Complement bounds reverse sides, and reciprocal bounds reverse sides; the CSV preserves ascending interval order and uses three decimals for rates and two for factors.

## Recent-week late reporting

The cohort is cases by symptom onset and deaths by date of death in the seven days ending 2026-10-25. The DRC series is complete only through 24 October, so the cohort is right-truncated by approximately one day. The repository does not provide linked onset/death dates, revision history, or an empirical delay distribution; I therefore use a broad hand-built recoverable-delay ensemble. Never-reported events remain in the underreporting file.

The median scenario partitions are:

- Cases: `.340 = .115 + .070 + .050 + .035 + .070`, where the terms are unreported at the current week end, late reports in +1, +2, +3, +4, and still unreported after +4.
- Deaths: `.370 = .110 + .070 + .050 + .035 + .105` with the same ordering.

Consequently, median still-unreported fractions are cases `.225, .155, .105, .070` and deaths `.260, .190, .140, .105`. On every underlying scenario, the identity is exact; displayed quantiles are marginal quantiles, so the identity need not hold after independently rounding and quantiling each row. Still-unreported values are nonincreasing by horizon and no greater than the horizon-0 value at every displayed percentile.

Assuming the cohort has the same permanent ascertainment as the nowcast, the implied share of the true cohort reported by +k is `reporting_rate × (1 − still_unreported_k)`:

- Cases: `.420 × (.775, .845, .895, .930) = (.326, .355, .376, .391)`.
- Deaths: `.540 × (.740, .810, .860, .895) = (.400, .437, .464, .483)`.

These rise toward, but do not exceed, the corresponding permanent reporting-rate medians. The +1 arrival fractions are part of the Numbers reported-count intervals; a recent dip or spike is therefore not interpreted as a pure incidence change.

## Cross-deliverable reconciliation

1. **Numbers and turning points.** Both use the same 100-path reported-count ensemble. Regimes are assigned from endpoint new-count paths for each metric separately, and the displayed probabilities are path-weight sums.
2. **Numbers and underreporting.** Numbers forecast reported confirmed counts. Stable permanent ascertainment means the nowcast changes interpretation, not the count scale; case and death paths retain their different reporting rates and observed death-to-case relationship.
3. **Late reporting and underreporting.** Permanent non-reporting and recoverable delay are disjoint. The implied cohort reporting shares above are monotone, remain below the permanent reporting rates, and use the same case/death-specific ascertainment assumptions.
4. **Late reporting and Numbers.** The latest cohort’s recoverable arrivals are included in the +1 to +4 reported-count paths. The one-day truncation and recent daily variation justify the explicit upper tail rather than a deterministic backfill correction.
5. **Spillover and the rest.** Every spread probability uses the 24 October anchor and the same active-but-uncertain DRC source trajectory. The eastern North Kivu signal drives Uganda/Rwanda/Burundi/Tanzania risk; Haut-Uele and Nord Ubangi signals drive South Sudan/Central African Republic risk; weaker direct source evidence keeps the western and southern low-risk neighbours lower.

## Self-check

- Numbers: 16 rows; exact required header; +1 cumulative equals anchor plus +1 new at every displayed quantile; cumulative values are at least the anchor and nondecreasing; all intervals are ordered.
- Turning points: 40 rows; for every metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`; classifications use new counts.
- Spillover: 80 rows; 9 neighbours plus `ANY_NEIGHBOUR`, two events and four horizons; all are cumulative nondecreasing, local is below imported, and the union bounds are satisfied.
- Underreporting: 6 rows; complements and reciprocals are coherent transforms of the reporting-rate scenarios.
- Late reporting: 18 rows; horizon-0, four incremental late-report rows and four residual rows for each metric; residuals are nonincreasing and the scenario identities are documented.

The five output paths are:

- `forecasts/all/numbers/2026-10-27.csv`
- `forecasts/all/turning_points/2026-10-27.csv`
- `forecasts/all/spread/2026-10-27.csv`
- `forecasts/all/underreporting/2026-10-27.csv`
- `forecasts/all/future_underreporting/2026-10-27.csv`

The five deliverables use the same forecast date, anchor date, horizon dates and days-from-anchor wherever those fields apply, and are mutually coherent.
