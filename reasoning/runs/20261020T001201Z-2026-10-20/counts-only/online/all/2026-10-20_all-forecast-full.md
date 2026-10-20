# DRC Bundibugyo Ebola forecast set — 2026-10-20

This is a non-actionable, population-level forecast artifact. The frozen issue time is **2026-10-20T00:35:36Z** and `forecast_date` is **2026-10-20**. Current-outbreak counts come only from repository files; web sources are used only for high-level epidemiological, surveillance, reporting-delay, and spillover context.

## Outputs and reproducibility

- [reported numbers](../forecasts/all/numbers/2026-10-20_full_v2.csv)
- [turning points](../forecasts/all/turning_points/2026-10-20_full_v2.csv)
- [cross-border spillover](../forecasts/all/spread/2026-10-20_full_v2.csv)
- [present-state underreporting](../forecasts/all/underreporting/2026-10-20_full_v2.csv)
- [recent-week late reporting](../forecasts/all/future_underreporting/2026-10-20_full_v2.csv)

The generator is [reasoning/code/generate_forecasts.py](code/generate_forecasts.py). It reads each repository input once, uses `SEED=20261020` and 30,000 simulated paths, and derives all five deliverables from the same paths. The `_v2` suffix records a rerun after a code-quality correction to the beta sampler; the final five paths above are the rerun outputs.

## Evidence and source boundaries

The DRC count source is [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), with metadata in [data/processed/DRC_numerical_data_daily_metadata.json](../data/processed/DRC_numerical_data_daily_metadata.json). The Uganda importation precedent is [data/processed/uganda/numerical_data_uganda_numerical_values.csv](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) and the Uganda daily case series is [data/processed/uganda/numerical_data_uganda_cases.csv](../data/processed/uganda/numerical_data_uganda_cases.csv). No web source replaces or adjusts a DRC count.

Public, non-operational context used:

- WHO Disease Outbreak News, **8 October 2026**, reports continued DRC transmission concentrated in the east, expansion to an additional North Kivu health zone, and ongoing surveillance/contact-follow-up pressure: <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619>.
- WHO's DRC outbreak situation page, accessed **20 October 2026**, provides high-level response and preparedness context: <https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026>.
- WHO Collaboratory's risk-of-spread page, refreshed **19 August 2026** with an analysis cutoff of **12 August 2026**, supports hazard-based importation framing and identifies Uganda, South Sudan, Rwanda, Tanzania, and Zambia among higher-risk nearby settings: <https://who-collaboratory.github.io/ebola-resources/risk-of-spread/>.
- Beesley, Osthus, and Del Valle, **2022**, motivates treating reporting delay as a separate estimation layer from disease forecasting: <https://pmc.ncbi.nlm.nih.gov/articles/PMC9200328/>.
- WHO Disease Outbreak News, **28 August 2026**, gives high-level context for a high crude reported CFR and the need to interpret notification counts cautiously: <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616>.

Only the safe public-health findings above were used. No operational biological or clinical protocol material was searched, transformed, or stored.

## Shared frame

The latest eligible repository row on or before the cutoff is **anchor_date = 2026-10-18**, with `anchor` **9,552 confirmed cases** and **4,602 confirmed deaths**. The 7–8 October rows have blank confirmed-count fields, but they do not affect the anchor or the Sunday-to-Sunday increments used below. The current week ending is **2026-10-18**, the latest Sunday on or before the forecast date.

The four horizons are:

| horizon | horizon_date | days_from_anchor |
|---|---|---:|
| +1 | 2026-10-25 | 7 |
| +2 | 2026-11-01 | 14 |
| +3 | 2026-11-08 | 21 |
| +4 | 2026-11-15 | 28 |

The spillover neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. `ANY_NEIGHBOUR` is a derived union row. Kenya is excluded because it is not a DRC land-border neighbour under the requested definition, even though the WHO risk context discusses regional exportation more broadly.

## 1. Reported numbers

The latest three complete Sunday-to-Sunday report-date increments from the DRC file are:

| ending Sunday | cases | deaths |
|---|---:|---:|
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |

Thus the latest case flow is nearly flat-to-up relative to the previous week (`486/463 = 1.05`), while deaths declined (`221/233 = 0.95`). These are notification-flow proxies, not formal Rt estimates, because the repository is a cumulative notification series rather than an onset/date-of-death line list.

The generator computes a named baseline weekly flow for each metric:

`base_week = 0.60 × current_week + 0.30 × prior_week + 0.10 × two_weeks_back`.

This gives **479.2 cases** and **224.9 deaths** per week. Each path applies the current log-ratio with `TREND_DECAY = 0.80`, a shared flow uncertainty `SD = 0.12`, metric-specific uncertainty `SD = 0.10`, and horizon noise `SD = 0.06 × sqrt(h)`. A named aggregate response/access scenario is applied: 25% response strengthening at log effect −0.16, 65% no discrete effect, and 10% access disruption at log effect +0.15. This represents possible high-level changes in surveillance/control or access; no separate current-outbreak pharmaceutical effect is quantified because the selected public sources provide no usable population-level effect estimate. Pharmaceutical or other effects are therefore not asserted absent; they are folded into the broad response/access uncertainty.

The same paths add the recoverable late-report arrivals described in Section 5. For each path and metric, the current observed weekly report increment is divided by `1 − unreported_this_week` to estimate the cohort size, and the allocated late fraction is added to the future reported-count intensity. Counts are then Poisson-like integer draws using the script's named large-mean normal approximation. On every path, cumulative count equals the anchor plus the cumulative sum of new counts.

The median reported new counts are **620, 579, 548, 527 cases** and **259, 249, 238, 230 deaths** at +1 through +4. Median cumulative counts are **10,172, 10,754, 11,308, 11,840 cases** and **4,861, 5,111, 5,351, 5,585 deaths**. For example, the 90% central ranges (`lo90`–`hi90`) are 448–876 cases and 185–362 deaths at +1, widening to 369–746 cases and 159–327 deaths at +4. New-count medians can decline while cumulative medians rise; cumulative interval widths grow because rate, response/access, Poisson, and shared backlog uncertainty accumulate.

## 2. Turning points

Turning points are classified on each simulated path's **new reported** count, never on cumulative counts. At each endpoint, the path's weekly-equivalent flow is divided by the current week's flow. The named endpoint thresholds are:

- `reacceleration`: ratio > 1.30;
- `plateau`: ratio from 0.95 through 1.05;
- `peak_decline`: ratio < 0.95;
- `continued_trend`: the remaining interval, 1.05 < ratio ≤ 1.30.

This endpoint rule treats a path that rises and then ends near-flat as plateau and a path that ends below current flow as peak decline. Because the current case direction is slightly upward and the current death direction is slightly downward, the labels are interpreted relative to each metric's own series; they are not labels imported from the other metric.

The emitted regime probabilities are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .37 | .10 | .07 | .46 | .63 |
| cases | +2 | .40 | .14 | .13 | .33 | .60 |
| cases | +3 | .39 | .16 | .20 | .25 | .61 |
| cases | +4 | .36 | .17 | .27 | .20 | .64 |
| deaths | +1 | .40 | .15 | .15 | .30 | .60 |
| deaths | +2 | .39 | .17 | .20 | .24 | .61 |
| deaths | +3 | .36 | .18 | .27 | .18 | .64 |
| deaths | +4 | .33 | .18 | .34 | .15 | .67 |

For every metric and horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1` before two-decimal display rounding. These probabilities are path weights from the Numbers distribution, so they need not be monotone across horizons.

## 3. Cross-border spillover

For each cases path, the exposure proxy is:

`exposure = 1.25 × cumulative future reported cases / 1,000`.

The 1.25 is a named conservative adjustment from confirmed reports to a broad active-transmission exposure proxy; it does not change the DRC count forecast. The country hazard coefficients per 1,000 exposure are in the generator and are highest for Uganda, South Sudan, Rwanda, and Burundi, reflecting the high-level eastern-corridor and movement context. Uganda's local-transmission multiplier is not invented: it is calculated from the repository's latest Uganda snapshot, `5 local / 15 imported = 0.333`. Other local multipliers are explicit scenario judgements from 0.20 to 0.32.

For neighbour `i`, conditional on the shared exposure, the model uses `1 − exp(−hazard_i × exposure)`. `ANY_NEIGHBOUR` uses the conditional-independent Poisson union `1 − exp(−sum_i hazard_i × exposure)`. This creates dependence through the common DRC trajectory and ensures `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)`. Local transmission uses the smaller local hazard, so it is never above importation.

The `ANY_NEIGHBOUR` probabilities are:

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | .273 | .459 | .590 | .686 |
| local_transmission | .088 | .164 | .229 | .287 |

The same DRC case paths drive all neighbour rows, so spillover rises with the projected DRC trajectory. Country-specific movement volumes, border detection sensitivity, contact-follow-up completeness, and current preparedness for every neighbour could not be assessed from the repository and were represented by broad named hazards rather than fitted claims.

The Uganda repository snapshot is dated **2026-07-28** and records **15 imported** and **5 local** confirmed cases; the accompanying Uganda daily case file covers the May–July 2026 outbreak period. These are the only country-specific outbreak figures used outside the DRC series.

## 4. Present-state underreporting

The anchor reported death-to-case ratio is `4,602/9,552 = 0.482`. The output uses separate reporting-rate distributions: cases `Beta(9,11)` and deaths `Beta(16,7)`. Their median reporting rates are **0.448** and **0.701**, giving median underreporting rates **0.552** and **0.299**, and median underreporting factors **2.23** and **1.43**. The implied median true death-to-case ratio is approximately `0.482 × (0.448/0.701) = 0.308`, so case and death ascertainment are not forced to be equal.

The broad distributions triangulate the high crude reported CFR, recent deaths that may still be pending, surveillance/contact-follow-up pressure, and access/community-capture uncertainty. The repository does not directly measure community-death capture, suspected cases never tested, contact-follow-up gaps, or onset-to-confirmation ascertainment; those signals remain unassessed and widen the distributions. All three emitted quantities are monotone transforms of the same rate draws: `underreporting_rate = 1 − reporting_rate` and `underreporting_factor = 1/reporting_rate`, so the interval tails swap/reverse coherently.

## 5. Recent-week late reporting

The cohort is the seven days ending **2026-10-18**. The repository has only aggregate report-date counts, not symptom-onset or date-of-death line lists, so the current Sunday-to-Sunday report increment is used as a transparent proxy for cohort size. This means right-truncation magnitude and the actual onset/death-to-confirmation delay shape cannot be directly estimated. The model uses cases `unreported_this_week ~ Beta(10,6)` and deaths `Beta(9,7)`, with conditional Dirichlet allocations over reports in weeks +1, +2, +3, +4, and after +4. The allocation parameters are `[14,10,7,5,64]` for cases and `[16,12,8,5,59]` for deaths.

The displayed median fractions are:

| metric | unreported now | late +1 | late +2 | late +3 | late +4 | still unreported +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | .630 | .085 | .060 | .041 | .029 | .400 |
| deaths | .564 | .087 | .061 | .043 | .030 | .360 |

Quantiles of sums do not generally equal sums of quantiles, so these displayed medians do not have to add exactly. The scenario identities do hold exactly:

`unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4`,

and `still_+k = unreported_this_week − sum(late_+1..late_+k)`. Still-unreported fractions are non-increasing path-by-path. Never-reported cases/deaths are excluded from these fractions and belong only to present-state underreporting.

## Cross-deliverable reconciliation

- **Numbers ↔ turning points:** one set of 30,000 new-count paths produces both outputs. Each path is classified at the endpoint; regime probabilities are sums of path weights, not classifications of the median path.
- **Numbers ↔ underreporting:** Numbers forecast confirmed reported counts. Ascertainment is held stable as a short-window assumption except for the explicitly modelled recoverable backlog. Separate case/death reporting rates preserve their different observed death-to-case relationship.
- **Late reporting ↔ underreporting:** the two layers partition missingness into pending reports versus reports that never arrive. Using median reporting rates, the implied share of a true cohort reported by now and by +1 through +4 is approximately **cases: .166, .206, .235, .255, .269** and **deaths: .306, .342, .365, .387, .403**, from `reporting_rate × (1 − still_unreported)`. These are plausible for a right-truncated cohort and are not interpreted as current completeness of the full outbreak.
- **Late reporting ↔ numbers:** the same late fractions are converted to path-specific backfill counts and added to future reported-count intensities. At median late fractions, the current cohort-size proxies are about `486/(1−.630) ≈ 1,314` cases and `221/(1−.564) ≈ 507` deaths; the first-week backfill medians are about `1,314 × .085 ≈ 112` cases and `507 × .087 ≈ 44` deaths. A recent report-flow dip or flat week can therefore coexist with a later reporting catch-up.
- **Spillover ↔ the rest:** spillover uses the same anchor, horizons, and case paths as Numbers and Turning Points. The elevated Uganda coefficient is supported by the repository's 15 imported/5 local precedent; other neighbour coefficients reflect proximity/corridor judgement and unassessed preparedness, not current case counts imported from the web.

## Prior forecast comparison

The mounted prior exact-setting forecast is [reasoning/2026-10-13_all-forecast-full.md](2026-10-13_all-forecast-full.md), with prior CSVs under [prior_forecasts/all](../prior_forecasts/all). Its +1 horizon ended on 2026-10-18 and had cumulative medians **9,589 cases** (90% central range 9,445–9,831) and **4,630 deaths** (4,559–4,735). The repository subsequently reported **9,552 cases** and **4,602 deaths** on 2026-10-18, inside both prior intervals. This run moves the anchor to 2026-10-18, uses the latest weekly flows 486 cases and 221 deaths, and keeps a separate recoverable-backlog layer; the case forecast remains elevated by backlog and uncertainty, while the death forecast is lower than the prior eight-day bridge because the latest death week is below the previous week.

## Self-check and completion

The generator's validation asserts exact headers and row counts **16, 40, 80, 6, and 18**; nonnegative integer path counts; cumulative ≥ anchor and non-decreasing cumulative paths; exact +1 cumulative/new quantile identities; interval ordering; turning-point probability identities; non-decreasing spillover probabilities; local ≤ imported; `ANY_NEIGHBOUR` union bounds; monotone underreporting transforms; and exact scenario-level late-report partitions with non-increasing still-unreported fractions. The shared frame is identical wherever carried: `forecast_date=2026-10-20`, `anchor_date=2026-10-18`, horizons **2026-10-25, 2026-11-01, 2026-11-08, 2026-11-15**, and `days_from_anchor=7,14,21,28`.

In summary, the forecast keeps reported DRC transmission high over the next four Sundays, with cases slightly above the latest weekly flow and deaths gradually easing. The turning-point distribution assigns substantial probability to rebound/plateau/decline outcomes because current reporting is noisy and late backfill is material. Present-state underreporting is larger for cases than deaths under the separate ascertainment distributions, while recent-week missing reports are treated as recoverable delay rather than permanent undercount. Spillover is highest for Uganda and South Sudan, but the union probability across all nine land neighbours reaches **0.686 imported** and **0.287 local** by +4 under the stated dependence model. The five CSVs are mutually coherent because they share one anchor, one horizon frame, common count paths, and an explicit partition between late reporting and never-reported burden.
