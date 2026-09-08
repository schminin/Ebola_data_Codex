# Turning-point forecast — 8 September 2026

## Scope and interpretation

This offline, population-level forecast estimates the probability that the *reported* cases or deaths curve is in a different regime at each specified Sunday endpoint than at its anchor. It is a curve-shape classification, not a forecast of case or death counts, spillover, reporting completeness, or under-ascertainment. `forecast_date` is `2026-09-08`; the frozen issue time is `2026-09-08T00:39:10Z`, and the frozen source commit is `79d81d2ebb870673624d6aebb4733bad9988cfda`.

The countries assessed are **DRC** and **Uganda**, as specified for the currently affected outbreak footprint. DRC has ongoing reported transmission. Uganda is retained as the cross-border, contained-but-not-formally-closed chain in the task scope; its last numerical observation is much older and is therefore interpreted as a quiescent surveillance baseline, not evidence that risk is zero. France and Germany are excluded: qualitative material describes isolated imported/medically evacuated cases rather than an ongoing national transmission chain.

The newest INSP numerical DRC report is dated 5 September 2026; the screened qualitative-report indexes also contain INSP material through 5 September and Africa CDC material through 4 September. The situation-report history supports Sunday as the weekly endpoint convention. Therefore the endpoint snapshots after 8 September are 13, 20, and 27 September and 4 October. These are net states at the endpoint relative to the anchor: a transient departure that returns near the anchor trajectory is classified as `plateau`, not as a cumulative event.

## Sources and safe-use filter

I read the latest numerical files `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and its metadata. I also read the latest report indexes and high-level epidemiological summaries in `data/{context,spread,npi,pharma}-summaries/`, and the acceptance, effectiveness, and other-finding summaries in `data/web_research/`. The prior 1 September reasoning artifact and prior forecast CSV were used only as a calibration comparator, not copied.

For mobility context I read `data/processed/README_bdbv2026_mobility_data.md` and the cross-border-movements material under `data/raw/bdbv2026_mobility_data/`. Its seven mapped points of entry total **4,357 mean daily** and **30,500 mean weekly** passengers. These are static, unevenly observed background-connectivity estimates rather than a current time series, so they support only a non-zero Uganda reacceleration tail and are not used as a time-varying forcing variable. I used only high-level surveillance, transmission-context, response, acceptance, and mobility findings; no operational biological, clinical, diagnostic, or laboratory material was used.

## Anchors, timing, and arithmetic

### DRC

The DRC anchor is **5 September 2026: 6,604 cumulative reported confirmed cases and 3,175 cumulative reported confirmed deaths**. The metadata independently records those target-series dates and values. It notes a fallback on the latest date because some non-target columns were unavailable; the target case and death values are present. This makes the latest edge usable but increases reconciliation caution.

Case additions from the daily cumulative series are:

- 8–15 August: `4,945 − 4,294 = 651` in 7 days = `93.0/day`;
- 15–22 August: `5,514 − 4,945 = 569` = `81.3/day`; ratio `569/651 = 0.87`;
- 22–29 August: `6,041 − 5,514 = 527` = `75.3/day`; ratio `527/569 = 0.93`;
- 29 August–5 September: `6,604 − 6,041 = 563` = `80.4/day`; ratio `563/527 = 1.07`.

The 14-day cumulative ratio is `6,604/5,514 = 1.198`; `r = ln(1.198)/14 = 0.0129/day`; the doubling-time proxy is `ln(2)/0.0129 = 53.8 days`; and the 14-day generation-interval Rt proxy is `exp(0.0129 × 14) = 1.20`. Thus reported cases remain **increasing**, with an earlier three-week slowing that is interrupted by a modest latest-week rebound. This is not sufficient evidence of a marked reacceleration or of a peak.

Death additions are:

- 8–15 August: `2,325 − 1,960 = 365` in 7 days = `52.1/day`;
- 15–22 August: `2,642 − 2,325 = 317` = `45.3/day`; ratio `317/365 = 0.87`;
- 22–29 August: `2,911 − 2,642 = 269` = `38.4/day`; ratio `269/317 = 0.85`;
- 29 August–5 September: `3,175 − 2,911 = 264` = `37.7/day`; ratio `264/269 = 0.98`.

The death 14-day ratio is `3,175/2,642 = 1.202`; `r = ln(1.202)/14 = 0.0131/day`; the doubling-time proxy is `ln(2)/0.0131 = 52.9 days`; and the Rt proxy is `exp(0.0131 × 14) = 1.20`. Deaths are still increasing but **decelerating**, with the expected lagged and more revision-prone read. The DRC leads are `+1=8`, `+2=15`, `+3=22`, and `+4=29` days from the anchor.

### Uganda

The newest Uganda numerical snapshot is **28 July 2026: 20 cumulative reported confirmed cases and 2 cumulative reported deaths**; the metadata confirms that the case series ends on that date. Cases were `20` on both 14 and 28 July: `20 − 20 = 0` additions over 14 days; the cumulative ratio is `20/20 = 1.00`; `r = ln(1.00)/14 = 0/day`; the doubling/halving time is undefined (flat series); and the 14-day Rt proxy is `1.00`. Deaths were `2` on both available snapshots of 17 and 28 July: `2 − 2 = 0` over 11 days, with ratio `1.00` and `r = 0/day`.

Uganda is consequently **quiescent/flat in the observed series**, but the long observation gap is material uncertainty. Its leads are `+1=47`, `+2=54`, `+3=61`, and `+4=68` days from the 28 July anchor. At this near-zero baseline, reacceleration is the substantive upward change regime.

## Evidence balance and confounders

For DRC, the positive growth proxy, active surveillance and response reporting, documented incomplete/uneven follow-up and reporting, community-resistance signals, and recent response interruptions retain meaningful mass on continued growth and reacceleration. Countervailing high-level evidence is ongoing surveillance, contact-follow-up, community-engagement, and other response activity. The recent decline in reported weekly additions raises `plateau` above `peak_decline`, but the latest case-week rebound and still-positive cumulative growth mean a clear sustained decline is not yet the leading endpoint state.

The primary confounders are right-edge reconciliation, the latest-row fallback for non-target variables, reporting completeness that differs across areas, and changes in surveillance intensity or timeliness. These can make a reporting lull, backlog release, or sharper confirmation cadence resemble a transmission turn; the apparent DRC slowing is therefore explicitly not treated as proof of a biological peak. Death reporting has additional lag and revision/backfill exposure, which is why its regime-change probability never exceeds the matched case probability.

For Uganda, zero additions and completed follow-up in the last snapshot support continued quiescence. Ongoing DRC transmission, static cross-border connectivity, and the stale Ugandan observation justify small, increasing reacceleration tails, but none establishes new Ugandan transmission. The leading uncertainty is the absence of a newer dated Uganda surveillance update.

## Probability assignment

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`. Values are endpoint probabilities, not probabilities accumulated through the horizon.

| country | metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.72, 0.28, 0.13, 0.05, 0.10) | (0.65, 0.35, 0.17, 0.08, 0.10) | (0.60, 0.40, 0.20, 0.10, 0.10) | (0.58, 0.42, 0.20, 0.12, 0.10) |
| DRC | deaths | (0.78, 0.22, 0.09, 0.05, 0.08) | (0.72, 0.28, 0.12, 0.07, 0.09) | (0.67, 0.33, 0.15, 0.09, 0.09) | (0.63, 0.37, 0.17, 0.11, 0.09) |
| Uganda | cases | (0.86, 0.14, 0.02, 0.01, 0.11) | (0.83, 0.17, 0.03, 0.01, 0.13) | (0.80, 0.20, 0.03, 0.02, 0.15) | (0.78, 0.22, 0.03, 0.02, 0.17) |
| Uganda | deaths | (0.92, 0.08, 0.01, 0.01, 0.06) | (0.90, 0.10, 0.01, 0.01, 0.08) | (0.88, 0.12, 0.02, 0.01, 0.09) | (0.86, 0.14, 0.02, 0.02, 0.10) |

## Leading indicators and checks

Key leading indicators are a revision-stable DRC weekly addition series; whether currently reported active areas continue to add cases after the reporting delay; a sustained fall that distinguishes a true peak-decline from a reporting lull; changes in surveillance completeness, access, response continuity, and community cooperation; and any new dated Uganda surveillance signal. No output probability is 0 or 1.

Output is `forecasts/turning_points/2026-09-08.csv`: 80 data rows (40 per country), with the requested header and all required events. At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`; all values are within `[0,1]` to two decimals. Death change probabilities are no greater than the matched case values at all horizons. This is a reported-curve regime forecast, not a count-level, spillover, or under-ascertainment forecast.
