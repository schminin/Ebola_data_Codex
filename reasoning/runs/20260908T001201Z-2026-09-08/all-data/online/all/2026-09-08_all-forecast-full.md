# 2026 Bundibugyo outbreak: complete forecast set

Issue time: **2026-09-08T00:39:10Z**  
Forecast date: **2026-09-08**  
Frozen source commit: **79d81d2ebb870673624d6aebb4733bad9988cfda**  
Task: **all**; mode: **online**; data setting: **all-data**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts and related uncertainty. It does not estimate or describe operational biological or clinical procedures.

## Deliverables

- [Numbers CSV](../forecasts/all/numbers/2026-09-08_full.csv)
- [Turning-points CSV](../forecasts/all/turning_points/2026-09-08_full.csv)
- [Spillover CSV](../forecasts/all/spread/2026-09-08_full.csv)
- [Underreporting CSV](../forecasts/all/underreporting/2026-09-08_full.csv)
- [Future-underreporting CSV](../forecasts/all/future_underreporting/2026-09-08_full.csv)

The generation/validation script is [tmp/generate_forecasts.py](../tmp/generate_forecasts.py). It reads the frozen numerical inputs, writes the five CSVs, and performs internal structural assertions. A separate independent validation pass was run against the written files.

## Shared frame

Affected countries are **DRC** and **Uganda**. Uganda is retained because the prompt defines a contained-but-not-closed chain as affected; its frozen dashboard is stale relative to the issue date, so its uncertainty is explicitly wider than a current zero would imply.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days to +1/+2/+3/+4 |
|---|---:|---:|---:|---:|
| DRC | 2026-09-05 | 6,604 | 3,175 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 47 / 54 / 61 / 68 |

The four weekly reporting horizons are Sunday week-endings: **2026-09-13, 2026-09-20, 2026-09-27, 2026-10-04**. The recent-week cohort uses **current_week_ending = 2026-09-06**; the DRC numerical file ends on 2026-09-05, so that cohort is right-truncated by at least one day. Uganda's source ends on 2026-07-28 and has no observed 2026-09-06 cohort; its recent-week estimates therefore use a low-incidence, high-completeness structural prior rather than fabricated current observations.

The spillover file has no country column for its source set, so it uses the DRC source anchor, **2026-09-05**, and the same four horizon dates/days. This is the common source-country frame for DRC-origin spillover; country-specific anchors are repeated identically wherever a country appears in the other files.

Neighbour set: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**.

## Evidence and sources

### In-repository outbreak data

- DRC reported confirmed cases/deaths: [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), latest row 2026-09-05; its provenance metadata points to INSP situation report 114, data date 2026-09-05, published/posted 2026-09-06: [INSP report page](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) and [INSP PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf).
- DRC provenance and fallback notes: [data/processed/DRC_numerical_data_daily_metadata.json](../data/processed/DRC_numerical_data_daily_metadata.json). No outside current-outbreak count was substituted.
- Uganda reported cases/deaths: [data/processed/uganda/numerical_data_uganda_cases.csv](../data/processed/uganda/numerical_data_uganda_cases.csv) and [data/processed/uganda/numerical_data_uganda_numerical_values.csv](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with dashboard provenance in [data/processed/uganda/numerical_data_uganda_metadata.json](../data/processed/uganda/numerical_data_uganda_metadata.json), dashboard as-of 2026-07-28. The official contemporaneous statement is [Uganda Media Centre, 2026-07-28](https://mediacentre.go.ug/press-room/uganda-declares-end-2026-ebola-disease-outbreak-s9m4), used only as a consistency check; the CSV remains the source of the forecast anchor.
- Context, spread, NPI, and pharmaceutical summaries were read from [data/context-summaries](../data/context-summaries), [data/spread-summaries](../data/spread-summaries), [data/npi-summaries](../data/npi-summaries), and [data/pharma-summaries](../data/pharma-summaries). The latest context records through 2026-09-05 describe delayed detection, incomplete contact/surveillance coverage, access interruptions, and saturated capacity in parts of DRC. Those observations widen uncertainty; they are not converted into operational recommendations.
- Mobility inputs were read from [data/processed/README_bdbv2026_mobility_data.md](../data/processed/README_bdbv2026_mobility_data.md) and the processed cross-border vector. The source documentation reports seven mapped Uganda PoEs and approximately 30,500 mean weekly passengers entering Uganda, while warning that this is a static, sparse snapshot rather than a complete border-crossing inventory.
- The read-only prior used for calibration was [prior_forecasts/all/numbers/2026-08-12_full.csv](../prior_forecasts/all/numbers/2026-08-12_full.csv) and its paired files. It was not copied: the current DRC central path is lower because the frozen data show 504 reported cases in the latest partial week rather than the prior forecast's higher path.

### Bounded method references

The method is intentionally lightweight and transparent: robust recent-week level/trend, explicit right-truncation, quantile bands, a reporting-rate transform, and a multiplicative rare-event aggregation for spillover. This is consistent with the high-level principle that recent surveillance counts are incomplete when event/report delays vary. References used for that general method were [CDC, “Behind the Model: Nowcasting”](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), accessed 2026-09-08, and the published nowcasting-by-Bayesian-smoothing paper [NobBS](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/), published 2020-04-20. No operational biological material was used.

For cross-border context, [WHO Disease Outbreak News DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), published 2026-07-14, records the Uganda cross-border linkage and continuing regional risk at that time. For the movement covariate, the repository cites [Imperial College London MRC GIDA, 2026-05-18](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/) and [Flowminder's DRC reports page](https://www.flowminder.org/resources/publications-reports/drc-reports-publications), retrieved 2026-06-08. Country-specific spillover differences not directly measured in the repository are flagged below as structural priors.

## 1. Reported numbers

The numbers CSV forecasts **reported confirmed** cases and deaths, with weekly new counts and cumulative counts. DRC observed report-date increments in the recent Sunday-ending groups were approximately:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 2026-08-16 | 640 | 367 |
| 2026-08-23 | 563 | 302 |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 (through 09-05) | 504 | 225 |

The recent 7-day change was 563 cases and 264 deaths; the 28-day changes were 2,310 cases and 1,215 deaths. The observed cumulative DRC CFR at the anchor is 3,175 / 6,604 = **0.4808**; the 28-day report-date ratio is 1,215 / 2,310 = **0.5260**. These are descriptive surveillance ratios, not an externally imposed clinical parameter.

The DRC median weekly case path is **490, 480, 470, 460**, adding 1,900 to the 6,604 anchor and giving cumulative medians **7,094, 7,574, 8,044, 8,504**. Deaths use a smoothed lagged case path at approximately the observed 0.48 ratio: **235, 230, 225, 220**, adding 910 to 3,175 and giving cumulative medians **3,410, 3,640, 3,865, 4,085**. Every cumulative median equals anchor plus the running sum of weekly-new medians; lower and upper cumulative bands use the same increment identity.

Uganda's median new path is zero for all four horizons because the source series has remained at 20 cases since 2026-06-21 and the as-of dashboard reports no active contacts. Upper bounds remain nonzero: the case 90% cumulative upper bound reaches 32 and the death 90% cumulative upper bound reaches 6 by +4. This protects against treating a stale, contained-chain snapshot as proof of zero future reporting.

The DRC central path is a cautious plateau/decline, not a sharp collapse. No pharmaceutical-driven decline is included: the path reflects the observed recent easing plus surveillance uncertainty, consistent with the supplied instruction that there is no in-window efficacy to assume.

## 2. Turning points

The four regimes are mutually exclusive and classified by the endpoint net change at +k: continued trend, reacceleration, plateau, or peak-and-sustained decline. For DRC cases, the probability of any substantial change is **0.57, 0.64, 0.68, 0.66** at +1 through +4; the corresponding death probabilities are **0.48, 0.55, 0.59, 0.60**, always no greater than the case probability. The relatively large plateau/peak-decline mass is consistent with the falling recent reported weekly increments, while nontrivial reacceleration mass preserves the possibility that right-truncation, access interruptions, or a renewed focus of detection has hidden a rebound.

For Uganda, continued-trend probabilities are **0.82–0.83** for cases and **0.85–0.88** for deaths across the horizons. Here “continued trend” means the current contained/zero-reporting regime persists; the small plateau, peak-decline, and reacceleration probabilities retain uncertainty around a stale national snapshot. All regime rows sum to one after rounding, and every death any-change probability is below the case probability at the same horizon.

## 3. Spillover

The spillover file reports cumulative probabilities by the end of each horizon. The high-level evidence supports a nonzero regional risk: active DRC transmission, the realized DRC-to-Uganda precedent, mapped passenger flows entering Uganda, and documented concern about movement through eastern DRC corridors. South Sudan is highest in the structural ranking because it is adjacent to the expanding northeastern DRC side and is classified as a high-priority preparedness country in the repository context; Rwanda, Burundi, Tanzania, and Kenya follow because of eastern-border connectivity. Republic of the Congo, Central African Republic, Zambia, and Angola receive lower priors because the supplied evidence gives less direct short-horizon coupling to the current hotspot. These country-specific differences are **structural priors**, not observed neighbour case rates.

Imported-case medians for South Sudan/Rwanda/Burundi/Kenya at +4 are 0.028/0.023/0.022/0.015; local-transmission medians are 0.007/0.005/0.005/0.004. Across all neighbours, the exact independent-complement aggregation `1 - product(1-p_i)` gives:

| Horizon | ANY imported case | ANY local transmission |
|---|---:|---:|
| +1 | 0.028 | 0.009 |
| +2 | 0.055 | 0.016 |
| +3 | 0.087 | 0.028 |
| +4 | 0.123 | 0.034 |

The aggregate values are non-decreasing, are at least the largest neighbour probability, and are below the sum of neighbour probabilities. Local transmission is no greater than imported case for every neighbour and horizon.

## 4. Present-state underreporting

The primary latent quantity is a reporting rate, transformed through the same quantiles to underreporting rate and factor. For DRC, the median case reporting rate is **0.400**, giving underreporting rate **0.600** and factor **2.50**. The median death reporting rate is **0.380**, giving underreporting rate **0.620** and factor **2.63**. The lower death reporting rate reflects the repository's high-level signals of early detection delay, community-death visibility gaps, incomplete surveillance in some areas, access interruptions, and capacity saturation; it also prevents the high observed CFR from being treated as evidence that deaths are perfectly ascertained.

For context, the data-derived observed DRC CFR adjusted only by these two reporting rates is `0.4808 × (0.400 / 0.380) = 0.506`, an internal consistency diagnostic rather than an external “true CFR” claim. Uganda's median reporting rates are **0.900** for cases and **0.850** for deaths, giving underreporting rates **0.100** and **0.150** and factors **1.11** and **1.18**. Thus Uganda's permanent undercount is materially lower than DRC's, while its stale data still receive broad intervals. The transforms are coherent: for example, DRC case reporting-rate 90% interval 0.160–0.720 maps to factor 1.39–6.25 after quantile reversal.

## 5. Recent-week late reporting

For the DRC cases cohort, the median identity is:

`unreported_this_week 0.780 = late +1 0.100 + late +2 0.050 + late +3 0.030 + late +4 0.020 + still unreported +4 0.580`.

For DRC deaths it is `0.820 = 0.100 + 0.050 + 0.030 + 0.020 + 0.620`. The residual at +4 is deliberately the same order as the present-state permanent underreporting rates (0.600 cases and 0.620 deaths), so recoverable reporting delay is not counted again as permanent undercount. The large near-term unreported fractions reflect right truncation and a dragged backlog rather than a claim that all missing observations will later arrive.

For Uganda, the corresponding median identities are `0.130 = 0.020 + 0.010 + 0 + 0 + 0.100` for cases and `0.180 = 0.020 + 0.010 + 0 + 0 + 0.150` for deaths. These are structural stale-dashboard estimates, not observed 2026-09-06 backfill measurements. In every country/metric, still-unreported fractions decrease with horizon, and each written median satisfies the residual identity.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** DRC's median case path eases from 490 to 460 weekly reports, so the turning-point file assigns meaningful plateau/peak-decline mass and a lower continued-trend mass, while retaining reacceleration risk. Death change probabilities are lower because deaths lag cases. Uganda's zero median path matches its high continued-contained-regime probabilities.
2. **Numbers ↔ present underreporting.** DRC's broad 90% case bands (280–760 at +1 widening to 160–980 at +4) and death bands are intentionally wide relative to the central path; the bands carry the reporting-rate and CFR-ascertainment uncertainty. Uganda's absolute bands remain small but retain nonzero upper tails because the anchor is old.
3. **Late reporting ↔ present underreporting.** DRC +4 residuals of 0.580 cases and 0.620 deaths, and Uganda residuals of 0.100 and 0.150, align with their respective permanent underreporting medians. The recent-week unreported fractions are larger because they include both recoverable delay and permanent undercount.
4. **Late reporting ↔ numbers.** The DRC +1 case unreported fraction of 0.780 and death fraction of 0.820 are why the latest partial week is not extrapolated as a sharp decline and why near-term intervals remain broad. Uganda's late-reporting rows do not create a spurious current increase.
5. **Spillover ↔ the rest.** Spillover uses the same DRC+Uganda affected set and DRC hotspot anchor. The DRC easing lowers, but does not eliminate, importation risk; cross-border passenger exposure and the realized DRC-to-Uganda precedent prevent zero probabilities. The aggregate spillover probabilities remain below one because the events are rare over four weeks.

## Self-check results

- Numbers: 32 rows = 16 per country; cumulative values are anchor plus running new-count sums; integer/nonnegative and interval checks pass.
- Turning points: 80 rows = 40 per country; regime sums and `continued_trend + any_substantial_change = 1` pass; death change probability ≤ case change probability passes.
- Spillover: 80 rows = 8 per neighbour plus 8 aggregate; monotonicity, local≤imported, and aggregate bounds pass.
- Underreporting: 12 rows = 6 per country; interval ordering and shared-quantile transforms pass.
- Late reporting: 36 rows = 18 per country; interval ordering, median residual identities, and non-increasing residuals pass.
- Shared-frame dates and headers were checked across all written CSVs. The five artifacts are mutually coherent under the assumptions and caveats documented above.
