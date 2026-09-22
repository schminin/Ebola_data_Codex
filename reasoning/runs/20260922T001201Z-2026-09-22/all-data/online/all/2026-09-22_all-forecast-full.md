# 2026 Bundibugyo outbreak: complete forecast set

Issue time: **2026-09-22T00:29:23Z**  
Forecast date: **2026-09-22**  
Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**  
Task: **all**; mode: **online**; data setting: **all-data**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts and related uncertainty. It does not provide operational biological or clinical instructions. The five files were generated in one pass by [reasoning/code/generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), which reads the repository numerical inputs, writes the artifacts, and runs structural/coherence assertions.

## Deliverables

- [Numbers CSV](/work/forecasts/all/numbers/2026-09-22_full_v3.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-09-22_full_v3.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-09-22_full_v3.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-09-22_full_v3.csv)
- [Recent-week late-reporting CSV](/work/forecasts/all/future_underreporting/2026-09-22_full_v3.csv)

The `_v3` suffix records the successful rerun after two earlier validation attempts. The five validated files above are the current deliverables.

## Shared frame

Affected countries are **DRC** and **Uganda**. Uganda remains in scope as a contained-but-not-closed chain for this forecast frame, although its repository snapshot is stale and WHO subsequently reported interruption of local transmission. Recovered or medically evacuated-only cases are excluded from the affected set.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days to +1/+2/+3/+4 |
|---|---:|---:|---:|---:|
| DRC | 2026-09-19 | 7,672 | 3,699 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 61 / 68 / 75 / 82 |

The next four Sunday reporting week-endings are **2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18**. The late-reporting cohort is **current_week_ending = 2026-09-20**. The DRC numerical file runs through Saturday 2026-09-19, so the current Sunday cohort is right-truncated by at least one day. The Uganda numerical snapshot ends 2026-07-28; its recent-week late-reporting rows are explicitly structural estimates, not fabricated observations.

The spillover neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. The spillover file uses `source_countries = DRC;Uganda` and the DRC anchor date as the common source-country risk frame.

## Evidence and provenance

### Repository outbreak data

- DRC reported confirmed cases and deaths come only from [data/processed/DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv). Its 2026-09-19 row is 7,672 cases and 3,699 deaths. The source metadata identifies the INSP report page [SitRep N°128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf), both dated 2026-09-19.
- Uganda cases come from [data/processed/uganda/numerical_data_uganda_cases.csv](/work/data/processed/uganda/numerical_data_uganda_cases.csv) and deaths from [data/processed/uganda/numerical_data_uganda_numerical_values.csv](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv). Both define the 2026-07-28 anchor of 20 confirmed cases and 2 deaths; the snapshot metadata is [here](/work/data/processed/uganda/numerical_data_uganda_metadata.json).
- Qualitative surveillance, access, community, response, spread, and pharmaceutical-evidence context was read from [context summaries](/work/data/context-summaries/context_summary.json), [spread summaries](/work/data/spread-summaries/spread_summary.json), [NPI summaries](/work/data/npi-summaries/npi_summary.json), [pharma summaries](/work/data/pharma-summaries/pharma_summary.json), and [web-research summaries](/work/data/web_research/). Recent repository findings include incomplete point-of-entry reporting, low community-alert visibility, incomplete death ascertainment, weak contact-list completeness, access and transport constraints, community refusals, and continued uncertainty in affected areas. These signals widen uncertainty; they are not converted into operational guidance.
- The processed border-movement extract and its limitations are documented in [the mobility README](/work/data/processed/README_bdbv2026_mobility_data.md) and [the cross-border README](/work/data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md). The seven mapped points of entry total **30,500 mean weekly passengers entering Uganda** in a static, partial-coverage snapshot, with the largest mapped flows at Kamango/Busunga (9,158), Mutwanga/Mpondwe (7,326), Mahagi/Goli (4,150), and Aru/Vurra (3,964). These are used only as relative border-exposure signals, not as a time-varying forcing series.
- The read-only [2026-09-15 prior reasoning](/work/reasoning/2026-09-15_all-forecast-full.md) and prior CSVs were used for comparison and calibration only. They were not copied; the DRC anchor, calendar, recent increments, and all current outputs were regenerated.

### Bounded public-health forecasting context

- WHO's [IHR Emergency Committee report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28, reports model-based case and mortality growth estimates and says triangulated epidemic size was roughly 3–4 times the surveillance size as of its 2026-08-12 assessment. This supports broad DRC reporting-rate and turning-point uncertainty; it is not used as a current count.
- ECDC's [modelling-evidence assessment](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread), dated 2026-06-17, emphasizes multiple compatible trajectories and high uncertainty, and provides a high-level relative-risk ordering that places Rwanda, Tanzania, and Kenya among the higher regional importation-risk locations. It informs spillover ordering only, not copied probabilities.
- WHO's [Weekly Epidemiological Record issue 33](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33), covering 2026-08-10 through 2026-08-16, describes the historical 2007 Uganda and 2012 DRC BDBV outbreaks as geographically concentrated. This is a bounded historical analogue; the current forecast gives more weight to the present outbreak's greater mobility and surveillance constraints.
- WHO's [Disease Outbreak News report](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), published 2026-07-17, records the realized DRC-to-Uganda linkage, continuing DRC transmission, and cross-border risk. WHO's [Uganda end-of-outbreak notice](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown), published 2026-08-28, records 20 confirmed cases, 18 recoveries, and 2 deaths in Uganda and supports the contained-chain central path while the task keeps Uganda in scope.
- CDC's [nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), dated 2026-01-30, explains that recent apparent declines can be caused by right truncation and that reporting-delay distributions require event/report-date histories. The repository has aggregate report-date series rather than a current line list with both dates, so the late-reporting file uses wide structural distributions and makes no claim of a fitted line-list nowcast. The repository also records an [open-source DRC nowcast backtest](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1), posted 2026-09-08, as supporting context only.
- No pharmaceutical-driven decline is imposed: the repository pharmaceutical/effectiveness summaries contain no in-window BDBV efficacy evidence. This is a forecast assumption, not a claim about any operational product or protocol.

## 1. Reported numbers

The numbers file forecasts **reported confirmed** cases and deaths, separately by country and metric, with weekly-new and cumulative quantities. DRC Sunday-ending report-date increments from the repository are:

| Week ending | New cases | New deaths |
|---|---:|---:|
| 2026-08-23 | 563 | 302 |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |

The current cohort has 414 cases and 189 deaths reported from 2026-09-13 through 2026-09-19, with 2026-09-20 absent from the frozen file. The current seven-day change ending at the latest observation is 472 cases and 224 deaths from 2026-09-12 to 2026-09-19, but it overlaps the Sunday cohort and is not treated as a complete current week. The observed cumulative DRC CFR is `3,699 / 7,672 = 0.482`; the most recent complete Sunday increment ratio is `284 / 572 = 0.497`. These descriptive ratios support a central death path near one-half of cases while leaving wide ascertainment uncertainty.

The DRC median weekly-new path is **590, 610, 630, 650 cases** and **295, 305, 315, 325 deaths**. Therefore the median cumulative paths are:

- cases: `7,672 + 590 + 610 + 630 + 650` = **8,262, 8,872, 9,502, 10,152**;
- deaths: `3,699 + 295 + 305 + 315 + 325` = **3,994, 4,299, 4,614, 4,939**.

The cumulative intervals are generated by adding weekly-new increment bands to the anchor, so cumulative values cannot fall below the anchor. They widen with horizon and absorb the current right truncation, reporting-quality limitations, and the broad reporting-rate distributions below. Uganda's median weekly-new path is zero for cases and deaths because the repository snapshot is stale and its reported chain is contained; nonzero upper tails remain at every horizon.

## 2. Turning points

The four mutually exclusive regimes are classified by endpoint net change at +k: `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`. `any_substantial_change` is the sum of the last three. For DRC, case `any_substantial_change` is **0.43, 0.46, 0.48, 0.45** over +1 to +4; death values are **0.32, 0.35, 0.37, 0.34**. The DRC case central path rises gradually, so continued trend remains the largest mass and peak-decline remains limited; plateau and reacceleration retain material probability because recent data are right-truncated and the repository records surveillance/access disruptions. Death change probabilities are lower at every horizon because death reports lag case reports and have more ascertainment uncertainty.

For Uganda, case `continued_trend` is **0.84, 0.82, 0.80, 0.81** and death `continued_trend` is **0.88, 0.86, 0.84, 0.85**. Here “continued trend” means continuation of the currently observed zero-reporting/contained regime, not a claim that no importation is possible. The residual probability is distributed among plateau, peak-decline, and reacceleration, with death change mass no greater than case change mass.

## 3. Cross-border spillover

Spillover probabilities are cumulative through each Sunday horizon. They weigh the realized DRC-to-Uganda precedent, ongoing DRC transmission, the repository's static movement corridors, the seven mapped Uganda-border passenger volumes, and high-level preparedness/access context. Country-specific probabilities for neighbours other than the already affected Uganda are explicitly **structural priors**, because the repository contains no comparable current case series for each neighbour.

At +4, imported-case probabilities are **0.015 Republic of the Congo, 0.025 Central African Republic, 0.115 South Sudan, 0.075 Rwanda, 0.065 Burundi, 0.055 Tanzania, 0.018 Zambia, 0.010 Angola, and 0.050 Kenya**. Local-transmission probabilities are lower: **0.004, 0.006, 0.029, 0.017, 0.015, 0.012, 0.004, 0.003, and 0.010**, respectively. The aggregate complement calculation is `ANY = 1 − product(1 − p_i)`, giving:

| Horizon | Any imported case | Any local transmission |
|---|---:|---:|
| +1 | 0.105 | 0.024 |
| +2 | 0.196 | 0.047 |
| +3 | 0.281 | 0.073 |
| +4 | 0.358 | 0.096 |

For example, at +4 the imported aggregate satisfies `0.115 ≤ 0.358 ≤ 0.418` (maximum neighbour probability and sum of neighbour probabilities), while the local aggregate satisfies `0.029 ≤ 0.096 ≤ 0.100`. All local-transmission probabilities are no greater than their corresponding imported-case probabilities, and both event types are non-decreasing across horizons.

## 4. Present-state underreporting

The primary latent quantity is a reporting-rate distribution, transformed through the same quantiles into underreporting rate and factor. The DRC medians are:

- cases: reporting rate **0.300**, underreporting rate **0.700**, factor **3.33**;
- deaths: reporting rate **0.260**, underreporting rate **0.740**, factor **3.85**.

The case distribution is informed by the WHO triangulation above, weak contact-list completeness, incomplete point-of-entry and community-alert reporting, access constraints, and the repository's community-death and post-mortem ascertainment signals. Death reporting is lower because the repository repeatedly flags community deaths and incomplete death ascertainment. The observed DRC CFR is not treated as a clinical CFR estimate; it is only a surveillance consistency diagnostic for the relative case/death reporting path.

Uganda's medians are:

- cases: reporting rate **0.860**, underreporting rate **0.140**, factor **1.16**;
- deaths: reporting rate **0.800**, underreporting rate **0.200**, factor **1.25**.

These lower Uganda underreporting medians reflect the completed follow-up/contained-chain evidence and the available official snapshot, while the wide intervals acknowledge that the snapshot is old relative to the issue date. Uganda's underreporting rate is below DRC's for both metrics. Quantile transforms are coherent: for example, DRC case reporting-rate quantiles 0.10–0.62 imply factor quantiles 1.61–10.00 after reversal.

## 5. Recent-week late reporting

This file estimates recoverable right truncation for the cohort ending Sunday 2026-09-20, separate from permanent present-state undercount. Because the frozen source has no event-date/report-date line list, the distributions are intentionally wide and are calibrated as structural delay estimates rather than a fitted nowcast.

The median identities are:

- DRC cases: `0.840 = 0.060 + 0.040 + 0.030 + 0.020 + 0.690`;
- DRC deaths: `0.880 = 0.060 + 0.040 + 0.030 + 0.020 + 0.730`;
- Uganda cases: `0.200 = 0.020 + 0.015 + 0.010 + 0.005 + 0.150`;
- Uganda deaths: `0.250 = 0.020 + 0.015 + 0.010 + 0.005 + 0.200`.

The +4 residuals are same-order-of-magnitude as the permanent underreporting medians and are not added again to the numbers forecast. Residual fractions are non-increasing at every country/metric median. The high DRC values reflect both the missing Sunday observation and the repository's documented reporting, access, community-alert, and death-ascertainment limitations; they should not be read as a precise estimate of an unobserved true incidence denominator.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** The DRC median case path rises from 590 to 650 weekly reports, so continued trend and reacceleration dominate while plateau and peak-decline retain meaningful mass. Death change probabilities are lower because the death path is lagged and less timely. Uganda's zero median is paired with positive tails and high persistence of the contained regime.
2. **Numbers ↔ underreporting.** DRC's reporting-rate medians of 0.30 for cases and 0.26 for deaths produce broad count intervals, especially at +3 and +4. Median death increments are approximately 0.50 of case increments, matching the recent surveillance ratios, while the separate death reporting-rate distribution remains lower and wider.
3. **Late reporting ↔ underreporting.** DRC +4 residuals of 0.690 and 0.730 are aligned with permanent underreporting medians 0.700 and 0.740; Uganda residuals 0.150 and 0.200 align with permanent underreporting medians 0.140 and 0.200. This keeps recoverable backfill distinct from permanent undercount.
4. **Late reporting ↔ numbers.** The source ends on 2026-09-19 while the cohort ends on 2026-09-20; the observed six-day cohort increment is 414 cases and 189 deaths. The broad late-reporting distribution is why that partial-week dip is not interpreted as a confirmed turning point and why near-term intervals are wide.
5. **Spillover ↔ the rest.** Spillover uses the same DRC+Uganda affected set and the DRC 2026-09-19 anchor. The continued high DRC report level and nontrivial reacceleration mass support elevated regional importation priors; the realized Uganda linkage and static border-corridor evidence prevent zero risk. Local transmission remains below importation because it is a downstream event.

## Self-check

- **Numbers:** 32 data rows, 16 per country; cumulative medians equal anchor plus running weekly-new medians; all values are non-negative integers; intervals are ordered; the median death path remains around an in-band case/death increment ratio.
- **Turning points:** 80 rows, 40 per country; four regimes sum to one after two-decimal output; `continued_trend + any_substantial_change = 1`; death change probability is no greater than case change probability at each horizon.
- **Spillover:** 80 rows, 8 per neighbour plus 8 aggregate; probabilities are cumulative/non-decreasing; local transmission ≤ imported case; aggregate complement bounds pass.
- **Underreporting:** 12 rows, 6 per country; reporting rate, underreporting rate, and factor are coherent quantile transforms; Uganda's permanent underreporting rates are lower than DRC's.
- **Late reporting:** 36 rows, 18 per country; median identities pass exactly to three decimals; still-unreported medians are non-increasing; intervals are ordered.
- **Shared frame:** all five files use forecast date 2026-09-22; country-specific anchor dates agree wherever present; the four horizon dates agree across numbers, turning points, and spillover; the late-reporting cohort is 2026-09-20.

The five artifacts are mutually coherent under the explicit surveillance, delay, mobility, historical-analogue, and structural-prior assumptions above. All current outbreak counts used in the forecasts trace to repository files; web sources were used only for bounded, high-level forecasting context and methods.
