# DRC Bundibugyo Ebola forecast set — 2026-11-10

## Shared frame and evidence

Issue time: `2026-11-10T06:09:12Z`; `forecast_date=2026-11-10`. The current-outbreak counts were read only from `data/processed/DRC_numerical_data_daily.csv`; Uganda's May–July series was read only from `data/processed/uganda/numerical_data_uganda_cases.csv`. The latest DRC date on or before the cutoff with either confirmed cumulative field present is `anchor_date=2026-11-07`, with `anchor_cases=10920` and `anchor_deaths=5323`. The first four Sundays strictly after the forecast date are `2026-11-15/2026-11-22/2026-11-29/2026-12-06`; `days_from_anchor` are `8, 15, 22, 29`. `current_week_ending=2026-11-08`.

Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.

Public, non-actionable calibration context (accessed 2026-11-10; no web source supplied current DRC counts):

- [WHO rapid risk assessment v4, 20 August 2026](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4) describes ongoing DRC transmission, high neighbouring-country risk, and surveillance/access uncertainty.

- [WHO Disease Outbreak News, 17 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613) records the high-level cross-border context and says no sustained transmission had occurred outside DRC at that reporting date.

- [CDC Emerging Infectious Diseases early-action review, October 2026](https://wwwnc.cdc.gov/eid/article/32/10/26-1411_article) reports Uganda's 20 confirmed cases (15 imported, 5 local) and identifies cross-border data-sharing and notification delays as public-health bottlenecks.

- [WHO Member State information session, 9 June 2026](https://apps.who.int/gb/MSPI/pdf_files/2026/06/Item1_09-06.pdf) places South Sudan, Rwanda, and Burundi in the immediate-neighbour high-risk/readiness group and the other listed land-border countries in a broader readiness group.

- [Izudi & Bajunirwe, 2024 pooled CFR meta-analysis](https://pubmed.ncbi.nlm.nih.gov/37992431/) gives a high-level Bundibugyo CFR estimate of 32.8% (95% CI 25.8–40.2); [CDC nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html) supports separating event-date right truncation from reporting delay. No operational biological or clinical detail was used.

The repository does not provide onset/death line lists, an empirical reporting triangle, border-specific movement volumes, community-death share, suspected-case testing gaps, care-seeking denominators, or contact-follow-up completeness at the anchor. Those signals are therefore represented as uncertainty and are explicitly not treated as observed.

The reproducible runtime contract is [reasoning/code/generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), using standard-library Monte Carlo with `N_PATHS=40000` and `SEED=20261110`. It writes the five CSVs and performs the self-checks described below.

## Shared reported-count model

For each metric, six Saturday-to-Saturday cumulative snapshots were used to form six 7-day report-date increments. The first is the latest increment and the next four are the prior baseline; the sixth is retained for context. The base weekly report increment is `0.65 × median(prior four) + 0.35 × latest`. A least-squares slope over the prior four is multiplied by `trend_damping=0.35` and capped at ±6% per week. Each path uses serially correlated lognormal activity and a metric shock, then an overdispersed integer count draw with variance `mu + dispersion × mu²`; `dispersion=0.075` for cases and `0.090` for deaths. The +1 interval is the required `{(horizon_dates[0]-anchor_date).days}`-day bridge and +2–+4 are seven days. No discrete pharmaceutical or other intervention step is identified in the repository, so the model does not impose one; possible response effects are represented by the damped trend and path uncertainty.


| metric | latest 7-day increment | prior four increments (oldest→newest) | prior median | base | fitted slope | damped trend |
|---|---:|---|---:|---:|---:|---:|
| cases | 453 | 434, 477, 509, 503 | 490.0 | 477.05 | 23.90 | 0.018 |
| deaths | 220 | 222, 225, 280, 262 | 243.5 | 235.28 | 17.50 | 0.026 |
The anchor ratio is `reported deaths/reported cases = 5323/10920 = 0.4875`. The DRC change from the previous prior-forecast anchor (2026-10-31) to this anchor is +453 cases and +220 deaths; that is not a web-derived figure. The mounted prior 2026-11-03 forecast had +1 medians 557 cases and 271 deaths; the newly observed partial interval 2026-10-31→11-07 was +453 cases and +220 deaths, so this run lowers the near-term base while retaining wide uncertainty.

## Numbers

Output: [numbers](/work/forecasts/all/numbers/2026-11-10_full.csv). There are 16 rows. Every simulated path sets `cumulative_k = anchor + Σ(new_1…new_k)`, so quantiles are taken after accumulation rather than added across separately quantiled rows. This makes the +1 cumulative quantiles exactly anchor plus the +1 new quantiles and makes cumulative intervals widen with horizon as serial and count uncertainty accumulate.

Median new cases: 542, 482, 489, 498 for +1…+4; median cumulative: <, g, e, n, e, r, a, t, o, r,  , o, b, j, e, c, t,  , r, e, n, d, e, r, _, r, e, a, s, o, n, i, n, g, ., <, l, o, c, a, l, s, >, ., <, g, e, n, e, x, p, r, >,  , a, t,  , 0, x, 7, 8, d, 9, 9, f, 3, 3, 2, 2, 0, 0, >.
Median new deaths: 267, 238, 246, 253 for +1…+4; median cumulative: <, g, e, n, e, r, a, t, o, r,  , o, b, j, e, c, t,  , r, e, n, d, e, r, _, r, e, a, s, o, n, i, n, g, ., <, l, o, c, a, l, s, >, ., <, g, e, n, e, x, p, r, >,  , a, t,  , 0, x, 7, 8, d, 9, 9, f, 3, 3, 2, 2, 0, 0, >.

## Turning points

Output: [turning points](/work/forecasts/all/turning_points/2026-11-10_full.csv). These classify the new reported count paths, never cumulative counts. The current growth proxy is latest/prior-four-week median: cases `453/490.0=0.924` per week (doubling time is negative because the ratio is below one), and deaths `220/243.5=0.903` per week. The classifier uses `substantial_threshold=max(8% of latest, 10)` and a plateau band equal to half that threshold; +1 is normalized to seven days. A positive current endpoint assigns a materially lower endpoint to `peak_decline`, a near-current endpoint to `plateau`, a materially above damped trend target to `reacceleration`, and the remainder to `continued_trend`; the negative-current branch treats an upward rebound as reacceleration and a materially lower endpoint as peak decline.


| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---:|---:|---:|---:|---:|---:|
| cases | +1 | 0.10 | 0.09 | 0.35 | 0.46 | 0.90 |
| cases | +2 | 0.09 | 0.10 | 0.33 | 0.48 | 0.91 |
| cases | +3 | 0.09 | 0.09 | 0.32 | 0.50 | 0.91 |
| cases | +4 | 0.09 | 0.09 | 0.30 | 0.52 | 0.91 |
| deaths | +1 | 0.09 | 0.09 | 0.35 | 0.48 | 0.92 |
| deaths | +2 | 0.09 | 0.08 | 0.33 | 0.50 | 0.91 |
| deaths | +3 | 0.08 | 0.08 | 0.30 | 0.54 | 0.92 |
| deaths | +4 | 0.08 | 0.07 | 0.28 | 0.57 | 0.92 |
These are direct path-weight sums from the same paths as Numbers, not classifications of the median.

## Spillover

Output: [spillover](/work/forecasts/all/spread/2026-11-10_full.csv). The supplied Uganda file ends at 20 cumulative cases and contains 20 positive daily increments; this is used only as an importation precedent. The baseline seven-day imported-event probabilities are named in the code (`Uganda .090, South Sudan .046, Rwanda .040, Burundi .035, Tanzania .031, Central African Republic .024, Republic of the Congo .020, Angola .016, Zambia .012`). The hazard window is forecast-date to each horizon (5 days to +1, then seven-day increments), multiplied by the same case-intensity paths as Numbers and a bounded shared mobility shock. Local transmission is a fixed neighbour-specific conditional share of imported hazard, so it is pathwise a subset. Country clocks are conditionally independent given the common DRC activity/mobility state; `ANY_NEIGHBOUR` is calculated pathwise as `1−Π(1−p_i)`, giving positive marginal dependence and satisfying the requested bounds.

Uganda is highest because the repository and high-level public record show a prior cross-border episode; South Sudan, Rwanda, and Burundi are next based on the WHO immediate-neighbour risk grouping; the remaining land neighbours receive lower priors but retain nonzero risk. DRC case paths enter every neighbour through the common activity multiplier. Border-specific flows, hotspot allocation by border, and preparedness performance could not be assessed.

## Present-state underreporting

Output: [underreporting](/work/forecasts/all/underreporting/2026-11-10_full.csv). Cases use a Beta(8,9) reporting-rate distribution. Death reporting is coupled to cases rather than independently chosen: `death_reporting_rate = (reported_deaths/reported_cases) × case_reporting_rate / true_CFR`, with true CFR drawn from a clipped lognormal centered at 0.328. Thus `observed ratio × case reporting / death reporting = true CFR` on every path, while death and case ascertainment can differ. The quantities are exact transforms: `underreporting_rate=1−reporting_rate` and `underreporting_factor=1/reporting_rate`; reports still pending are excluded here and assigned to late reporting.

cases reporting-rate median/central-90%: 0.470 / 0.278–0.667; underreporting-rate median: 0.530; factor median: 2.13.
deaths reporting-rate median/central-90%: 0.687 / 0.364–0.999; underreporting-rate median: 0.313; factor median: 1.45.

Observed-vs-expected CFR is informative but recent death/case timing can distort the crude ratio; community deaths, untested suspected cases, care-seeking/access barriers, and contact follow-up gaps were not measurable.

## Recent-week late reporting

Output: [late reporting](/work/forecasts/all/future_underreporting/2026-11-10_full.csv). The cohort is the seven days ending `2026-11-08` and is defined on the reportable/eventually-confirmed subset; never-reported events remain in present-state underreporting. Median conditional arrival shares for cases are `[0.45, 0.27, 0.14, 0.08, 0.06]` across +1,+2,+3,+4,after +4, and for deaths `[0.4, 0.28, 0.16, 0.09, 0.07]`. Each path draws the currently unreported fraction `u` and a Dirichlet arrival allocation, then sets `late_k=u×share_k` and `still_k=u×Σ(share_j, j>k)`. Therefore the identities hold pathwise; quantile rows need not add exactly.

cases: median unreported this week `0.557`, median still unreported after +4 `0.023`.
deaths: median unreported this week `0.528`, median still unreported after +4 `0.026`.

Using the required check `reporting_rate × (1 − still_unreported_+k)`, the median reported-by-horizon share is obtained by multiplying the corresponding underreporting median by each late-reporting median complement. This is intentionally less than the ever-reported rate at early horizons and approaches it as the recoverable delay resolves. The repository lacks an onset/death line list and empirical delay triangle, so delay shape and right truncation are calibrated scenarios rather than observed estimates.

## Cross-deliverable reconciliation

1. Numbers ↔ turning points: one path ensemble supplies both; regimes are summed over paths.
2. Numbers ↔ underreporting: Numbers are reported confirmed counts. Ascertainment is held stable over the four-week report-count forecast; case/death ascertainment differences are kept in the coupled present-state reporting distribution, not applied as a multiplier to reported counts.
3. Late reporting ↔ underreporting: never-reported shares are only in 3.4; delayed-but-eventually-reported shares are only in 3.5.
4. Late reporting ↔ Numbers: late reports arriving in horizon weeks are part of report-date increments; no extra backfill is added to Numbers. The base is smoothed from compiled cumulative snapshots, so the recent dip is not interpreted as a clean incidence collapse.
5. Spillover ↔ the rest: spillover uses the same anchor and case-intensity paths, so higher reported case paths increase all border hazards; the neighbour-specific priors encode proximity, movement-corridor precedent, and readiness context.

## Self-check

The generator checks exact row counts (16/40/80/6/18), exact headers, interval ordering, nonnegative integer counts, cumulative identities/monotonicity, turning-point probability identities, spillover monotonicity/local and ANY bounds, transform coherence, and late-reporting scenario identities plus non-increasing still-unreported paths.

Final files:

- [Numbers](/work/forecasts/all/numbers/2026-11-10_full.csv)
- [Turning points](/work/forecasts/all/turning_points/2026-11-10_full.csv)
- [Spillover](/work/forecasts/all/spread/2026-11-10_full.csv)
- [Underreporting](/work/forecasts/all/underreporting/2026-11-10_full.csv)
- [Late reporting](/work/forecasts/all/future_underreporting/2026-11-10_full.csv)

The five outputs are mutually coherent: reported-count paths drive turning probabilities and spillover activity; ascertainment is separated from recoverable delay; and all shared dates are identical across the deliverables that carry them.
