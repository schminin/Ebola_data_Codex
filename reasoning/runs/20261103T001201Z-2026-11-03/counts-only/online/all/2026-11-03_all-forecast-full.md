# DRC Bundibugyo Ebola forecast set — 2026-11-03

## Shared frame and evidence

Issue time was `2026-11-03T00:50:55Z`; `forecast_date` is `2026-11-03`. Current-outbreak numbers were read only from `data/processed/DRC_numerical_data_daily.csv`, with Uganda's May–July 2026 series read from `data/processed/uganda/` for the cross-border precedent. The latest DRC date on or before the cutoff with either confirmed cumulative metric present is `anchor_date=2026-10-31`: `anchor_cases=10467` and `anchor_deaths=5103`. The DRC file has missing values on some dates (including deaths on 2026-10-30), so the model uses the latest non-missing snapshot on each side of a seven-day interval and treats the late 2026-10-31 death increase as a reporting-gap signal rather than a sustained new level.

The first four Sundays strictly after the forecast date are 2026-11-08, 2026-11-15, 2026-11-22, and 2026-11-29. Their `days_from_anchor` values are 8, 15, 22, and 29. `current_week_ending` is 2026-11-01, and the late-reporting week ends are 2026-11-08, 2026-11-15, 2026-11-22, and 2026-11-29. The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia.

Public, non-operational context used:

- WHO's 17 May 2026 PHEIC notice describes the need for strengthened surveillance, community-death surveillance, and cross-border readiness: [WHO, 17 May 2026](https://www.who.int/news/item/17-05-2026-epidemic-of-ebola-disease-caused-by-bundibugyo-virus-in-the-democratic-republic-of-the-congo-and-uganda-determined-a-public-health-emergency-of-international-concern).
- WHO's 26 May 2026 rapid risk assessment identifies cross-border movement, delayed detection/reporting, and limited epidemiological information as uncertainty drivers: [WHO rapid risk assessment, 26 May 2026](https://cdn.who.int/media/docs/default-source/_sage-2026/20260526_public-rra_bvd_democratic-republic-of-the-congo_v2---finalaa5ebe4a-1d41-401d-96aa-89cd766743cb.pdf?sfvrsn=d14d41a3_4).
- WHO's 9 June 2026 member-state information session places South Sudan, Rwanda, and Burundi in the immediate-neighbour high-risk group and the other land-border countries in broader readiness/risk-monitoring groups: [WHO member-state information session, 9 June 2026](https://apps.who.int/gb/MSPI/pdf_files/2026/06/Item1_09-06.pdf).
- For a high-level reporting-delay method check, I used the open-source nowcasting validation for this outbreak, which notes that compiled cumulative totals do not provide a full individual reporting triangle and that a seven-day stale-data window is a useful default: [medRxiv nowcasting validation, posted 5 September 2026](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1.full).
- For the broad CFR calibration only, the pooled Bundibugyo estimate is 32.8% (95% CI 25.8–40.2): [global Ebola CFR meta-analysis, 2023](https://pubmed.ncbi.nlm.nih.gov/37992431/).

No web source supplied a current DRC count. No operational biological or clinical details were used. Border-specific flows, onset/death line lists, community-death share, contact-follow-up gaps, suspected-case testing gaps, and care-seeking denominators could not be directly assessed from the supplied repository.

The reproducible generator is [reasoning/code/generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py). It uses a fixed standard-library Monte Carlo seed (`SEED=20261103`, 30,000 paths), reads the DRC series once, generates one joint path set for each reported metric, and writes all five deliverables. Because this was a rerun after correcting the spillover conditional-local-risk calculation, the final files use the required `_v3` suffix; the unsuffixed and earlier suffixed files are superseded attempts.

## Shared count model

For each metric, the four complete Sunday-ending report weeks immediately before the anchor week are:

| metric | weekly increments | latest anchor-week increment | prior-four-week median | blended base | fitted weekly slope |
|---|---:|---:|---:|---:|---:|
| cases | 487, 463, 486, 508 | 503 | 486.5 | 492.275 | +8.6 |
| deaths | 224, 233, 221, 285 | 262 | 228.5 | 240.225 | +17.1 |

The base is `0.65 × prior median + 0.35 × latest increment`. The slope is a straight-line slope over the four prior weeks, damped to 15% of its proportional weekly effect. Cases therefore have a near-flat report-rate baseline; deaths have a lower smoothed baseline than the latest 262 because the 2026-10-30 missing death value followed by 77 deaths on 2026-10-31 is treated as a likely reporting-gap/backfill artifact. Each future path has a shared activity multiplier, metric-specific correlated lognormal shocks, and an integer count draw using a continuity-corrected Poisson approximation. The +1 period is eight days; +2 through +4 are seven days.

The path construction is the reconciliation contract: for every simulated path, `cumulative_k = anchor + sum(new_1...new_k)`. CSV quantiles are taken from those path arrays, not added across separately quantiled rows. Thus +1 cumulative quantiles equal the anchor plus the corresponding +1 new quantiles exactly; cumulative intervals widen with horizon because they accumulate both count variation and serial uncertainty. The median reported new counts are cases 557, 488, 490, 491 and deaths 271, 240, 242, 245 for +1 through +4. The corresponding median cumulative counts are cases 11,024, 11,516, 12,010, 12,506 and deaths 5,374, 5,618, 5,863, 6,113.

No pharmaceutical or other intervention step effect is separately identified in the supplied numerical series. The model therefore does not impose a discontinuous intervention effect; possible response effects are represented only by the damped recent trend and uncertainty. This is consistent with the public context that surveillance, community engagement, and cross-border preparedness can change both transmission and ascertainment, while the repository does not provide a quantitative intervention-effect series.

## Numbers

Output: [forecasts/all/numbers/2026-11-03_full_v3.csv](/work/forecasts/all/numbers/2026-11-03_full_v3.csv).

There are 16 rows: cases/deaths × new/cumulative × four horizons. Counts are reported confirmed counts, not latent true counts. The lower recent central rate than the previous forecast reflects the observed 2026-10-25→31 increases of 407 cases and 216 deaths, compared with the earlier prior forecast's +2 medians of 579 and 249. Those observed values are not fully right-truncated at the event-date level, so they reduce—but do not eliminate—forecast uncertainty.

## Turning points

Output: [forecasts/all/turning_points/2026-11-03_full_v3.csv](/work/forecasts/all/turning_points/2026-11-03_full_v3.csv).

These are classifications of each path's *new* reported count, never cumulative counts. The current report-rate growth proxies are latest-week/prior-four-week-median ratios of 1.03 for cases and 1.15 for deaths. The case series is essentially flat with a modest positive fitted slope; the death series has a higher recent endpoint but a clear missing-date/backfill warning. The classifier uses 8% of the current weekly increment as “substantial” and half of that as the near-zero plateau band. For each path and horizon, the 8-day +1 new count is normalized to a seven-day equivalent before comparing it with the current weekly increment. With a positive current slope, a materially lower endpoint is `peak_decline`, a near-zero endpoint is `plateau`, a modest same-direction endpoint is `continued_trend`, and a larger same-direction endpoint is `reacceleration`; the negative-slope branch is the mirrored rule.

The resulting median probabilities are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---:|---:|---:|---:|---:|---:|
| cases | +1 | .07 | .17 | .48 | .27 | .93 |
| cases | +2 | .07 | .18 | .47 | .28 | .93 |
| cases | +3 | .11 | .18 | .47 | .24 | .89 |
| cases | +4 | .16 | .18 | .46 | .20 | .84 |
| deaths | +1 | .10 | .12 | .60 | .18 | .90 |
| deaths | +2 | .21 | .12 | .58 | .09 | .79 |
| deaths | +3 | .27 | .13 | .56 | .04 | .73 |
| deaths | +4 | .31 | .13 | .54 | .02 | .69 |

Every row is a direct path-weight sum from the same number paths used by the Numbers CSV. In every metric/horizon, `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` after two-decimal output rounding.

## Spillover

Output: [forecasts/all/spread/2026-11-03_full_v3.csv](/work/forecasts/all/spread/2026-11-03_full_v3.csv).

The model uses a cumulative hazard by neighbour and horizon. Seven-day imported-event priors are ordered by the WHO risk/readiness context and the repository's Uganda precedent: Uganda .091, South Sudan .046, Rwanda .039, Burundi .035, Tanzania .031, Central African Republic .024, Republic of the Congo .020, Angola .016, and Zambia .012. Each hazard is multiplied by a shared source-activity factor derived from the simulated DRC case report paths and a common mobility/source shock. Local transmission is conditional on importation, with neighbour-specific secondary-transmission shares from .17 to .34; hence local probability is pathwise a subset of imported probability. The country-specific clocks are independent conditional on the common DRC activity/mobility state, a positive-dependence assumption that avoids the unrealistically low ANY_NEIGHBOUR probability produced by unconditional independence.

The DRC case trajectory enters every neighbour through the same simulated case paths: a higher path-level report rate raises the cumulative hazard, while the damped median trajectory keeps risk below a runaway-growth scenario. Uganda is highest because the repository records 20 confirmed Ugandan cases, including 15 imported and 5 local cases by the end of its supplied series, and because the public sources identify the Uganda–DRC corridor as active. South Sudan, Rwanda, and Burundi follow because WHO places them in the immediate-neighbour risk group. I could not assess border-crossing volumes, border-specific preparedness performance, or district-level DRC hotspot allocation, so those are represented by uncertainty rather than point corrections.

`ANY_NEIGHBOUR` is calculated pathwise as the probability of at least one neighbour event. After rounding, every horizon satisfies `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, Σ_i p_i)`, and all neighbour and ANY probabilities are cumulative/non-decreasing across horizons.

## Present-state underreporting

Output: [forecasts/all/underreporting/2026-11-03_full_v3.csv](/work/forecasts/all/underreporting/2026-11-03_full_v3.csv).

The observed cumulative death/case ratio is `5103/10467 = 0.4873`. I draw a cases reporting rate with median .45 and a true CFR distribution centered at the published Bundibugyo pooled value .328. Death reporting is then coupled to the observed ratio:

`death_reporting_rate = (reported_deaths/reported_cases) × case_reporting_rate / true_CFR`.

This gives median reporting rates of .450 for cases and .668 for deaths. The implied true cumulative CFR at the medians is approximately `.4873 × .450/.668 = .328`, preserving the stated high-level CFR calibration while allowing cases and deaths to have different ascertainment. The cases reporting-rate central 90% interval is .274–.738; the deaths interval is .373–1.000, with the upper cap reflecting that reporting cannot exceed one. The three quantities in the CSV are exact monotone transforms of those simulated reporting-rate draws: `underreporting_rate=1-reporting_rate` and `underreporting_factor=1/reporting_rate`, with quantile sides swapped for the decreasing transforms.

The high observed crude CFR is not interpreted as a definitive biological CFR because recent deaths may be ahead of the fully reported case denominator and because cases and deaths have different delays. Community deaths, untested suspected cases, care-seeking barriers, and contact-follow-up gaps were not measurable from the supplied files. Reports still pending are excluded from this nowcast and handled only in the Late reporting deliverable.

## Recent-week late reporting

Output: [forecasts/all/future_underreporting/2026-11-03_full_v3.csv](/work/forecasts/all/future_underreporting/2026-11-03_full_v3.csv).

For the cohort ending 2026-11-01, simulated median `unreported_this_week` is .579 for cases and .521 for deaths. Conditional arrival shares over weeks +1 through +4 and after +4 are, respectively, cases [.48, .26, .14, .07, .05] and deaths [.42, .28, .15, .08, .07], with Dirichlet uncertainty. Therefore each path satisfies exactly:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k = unreported_this_week − Σ(j≤k) late_report_+j`. Quantiles are taken after those path identities are imposed, so median rows need not add exactly. Median incremental late fractions are cases .277, .148, .078, .038 and deaths .217, .144, .076, .039; median still-unreported fractions at +4 are .026 and .034.

The cohort-level share ever reported by +k, using the underreporting medians and the matching late-reporting medians, is approximately `reporting_rate × (1 − still_unreported_+k)`: for cases it is .315 at +1 and .438 at +4; for deaths it is .467 at +1 and .645 at +4. These are plausible because the current cohort is recent and right-truncated, while the present-state rates include reports that may arrive later or never arrive. Onset/date-of-death line lists and an empirical delay triangle were unavailable, so the delay shape is a calibrated scenario, not an observed estimate.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** both use the same 30,000 simulated new-count paths. Regimes are summed over path labels, not inferred from the median.
2. **Numbers ↔ underreporting:** Numbers are reported confirmed counts. The central model assumes no discrete ascertainment change over the four-week window; ascertainment uncertainty appears in underreporting and late-reporting scenarios, not as a multiplier on the reported count paths. The cases/deaths report-rate coupling preserves the different ascertainment implied by the observed ratio and the CFR calibration.
3. **Late reporting ↔ underreporting:** never-reported shares are in 3.4; delayed-but-eventually-reported shares are in 3.5. The reported-by-+k check above is the required partition arithmetic.
4. **Late reporting ↔ Numbers:** Numbers forecast report-date increments, so any recoverable late reports arriving during a horizon are already part of those increments. The recent report-rate baselines are deliberately smoothed from compiled cumulative totals; no separate backfill count is added, avoiding double counting. The latest death jump is treated as a gap/backfill warning, which is why the death forecast central rate falls from the raw 262-week endpoint to a base of 240.225.
5. **Spillover ↔ the rest:** Spillover uses the same anchor, the same DRC case-path activity state, and the same damped trajectory. Higher case paths raise all border hazards; the neighbour prior and conditional local shares encode only population-level proximity/mobility/preparedness judgments.

## Self-check and output paths

The final rerun has exact data-row counts of 16, 40, 80, 6, and 18 for Numbers, Turning points, Spillover, Underreporting, and Late reporting. Headers match the requested schemas. Interval ordering, nonnegative/integer count formatting, cumulative identities, cumulative monotonicity, turning-point probability identities, spillover monotonicity/local bounds/ANY bounds, and late-reporting monotonicity were checked with a standard-library validation pass. Shared dates are identical wherever present: forecast date 2026-11-03, anchor date 2026-10-31, horizon dates 2026-11-08/15/22/29, and late-reporting week ends 2026-11-01/08/15/22/29.

Final files:

- [Numbers](/work/forecasts/all/numbers/2026-11-03_full_v3.csv)
- [Turning points](/work/forecasts/all/turning_points/2026-11-03_full_v3.csv)
- [Spillover](/work/forecasts/all/spread/2026-11-03_full_v3.csv)
- [Underreporting](/work/forecasts/all/underreporting/2026-11-03_full_v3.csv)
- [Late reporting](/work/forecasts/all/future_underreporting/2026-11-03_full_v3.csv)

The five are mutually coherent: the reported-count paths drive the turning probabilities and border activity, the underreporting distribution is separated from delayed reporting, and the late-reporting stream is interpreted as part of observed report-date counts rather than an additional incidence series.
