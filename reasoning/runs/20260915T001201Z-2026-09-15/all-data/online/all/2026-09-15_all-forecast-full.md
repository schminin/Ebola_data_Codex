# 2026 Bundibugyo outbreak: complete forecast set

Issue time: **2026-09-15T00:49:06Z**  
Forecast date: **2026-09-15**  
Frozen source commit: **5f29e89228320ed3229b0a017fb1fe86389ee8e5**  
Task: **all**; mode: **online**; data setting: **all-data**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts and related uncertainty. It does not estimate or describe operational biological or clinical procedures. The five files were generated in one pass by [tmp/generate_forecasts.py](/work/tmp/generate_forecasts.py), which reads the repository numerical inputs, writes the artifacts, and runs structural assertions.

## Deliverables

- [Numbers CSV](/work/forecasts/all/numbers/2026-09-15_full.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-09-15_full.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-09-15_full.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-09-15_full.csv)
- [Recent-week late-reporting CSV](/work/forecasts/all/future_underreporting/2026-09-15_full.csv)

## Shared frame

Affected countries are **DRC** and **Uganda**. Uganda remains in scope because the task defines a contained-but-not-closed chain as affected; its available official numerical snapshot is stale relative to the issue date, so its forecast has a zero median but nonzero upper tails.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days from anchor to +1/+2/+3/+4 |
|---|---:|---:|---:|---:|
| DRC | 2026-09-12 | 7,200 | 3,475 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 54 / 61 / 68 / 75 |

The reporting week ends on Sunday. The next four Sunday horizons on or after 2026-09-15 are **2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11**. The recent-week cohort is **current_week_ending = 2026-09-13**. The DRC source has observations through 2026-09-12, so this cohort is right-truncated by at least one day. Uganda has no observation for this cohort; its late-reporting rows are a stale-snapshot structural estimate, not fabricated current observations.

The neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. The spillover file uses `source_countries = DRC;Uganda` and the DRC anchor date because it represents the common source-country risk frame; country-specific files retain each country's own anchor.

## Evidence and source provenance

### Repository outbreak data

- DRC reported confirmed cases and deaths come only from [data/processed/DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv). Its latest row is 2026-09-12, 7,200 cases and 3,475 deaths. The provenance and fallback details are in [the DRC metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json), which identifies INSP situation report 121: [INSP report page](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) and [INSP PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf), report/data date 2026-09-12.
- Uganda reported confirmed cases come from [data/processed/uganda/numerical_data_uganda_cases.csv](/work/data/processed/uganda/numerical_data_uganda_cases.csv), and deaths from [data/processed/uganda/numerical_data_uganda_numerical_values.csv](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv). Both latest snapshots are dated 2026-07-28; the metadata is [here](/work/data/processed/uganda/numerical_data_uganda_metadata.json). The CSVs, rather than any outside count, define the Uganda anchor.
- Qualitative surveillance, health-system, access, mobility, and response evidence was read from the repository's [context summaries](/work/data/context-summaries), [spread summaries](/work/data/spread-summaries), [NPI summaries](/work/data/npi-summaries), and [pharmaceutical summaries](/work/data/pharma-summaries). The latest context records include incomplete contact follow-up, low point-of-entry/control reporting completeness, non-functional or disrupted surveillance sites, constrained access and transport, community refusals, and incomplete death ascertainment. These widen uncertainty; they are not converted into operational instructions.
- Mobility evidence was read from [the BDBV mobility README](/work/data/processed/README_bdbv2026_mobility_data.md), the [cross-border README](/work/data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md), and the processed seven-PoE vector. The vector records a static mean of 30,500 passengers per week entering Uganda across seven mapped PoEs, with the largest mapped volumes at Busunga/Kamango, Mpondwe/Mutwanga, and Goli/Mahagi. It is used as a relative border-exposure signal, not as a time-varying forcing series.
- The read-only prior [2026-09-08 reasoning](/work/reasoning/2026-09-08_all-forecast-full.md) and prior CSVs were used for comparison and calibration only. They were not copied. The current DRC anchor and current-week increments were refreshed from the frozen source.

### Bounded high-level web context

The repository's screened web-research summaries provide the following non-actionable context; no web source supplied a current outbreak count used as an anchor:

- WHO's IHR Emergency Committee report, published 2026-08-28, describes a 2026-08-12 assessment with case-based doubling time 52 days and Rt 1.24, mortality-based doubling time 21 days and Rt 1.55, and a triangulated true epidemic size roughly three to four times the surveillance size: [WHO meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease).
- A CDC MMWR scenario analysis, published 2026-06-11, reports a median R0 of 2.51 (IQR 2.27–2.82) and shows that projected size depends strongly on detection/isolation scenarios: [CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm). It is used only as background for structural uncertainty, not as a current-count forecast.
- The published WHO-led stochastic SEIRD study in *The Lancet Infectious Diseases*, 2026-06-25, reports earlier 12-week cross-border importation probabilities of 94.2% for Uganda, 69.3% for South Sudan, 8.6% for Rwanda, and 2.0% for Burundi at an earlier case-data cutoff: [Lancet DOI](https://doi.org/10.1016/S1473-3099(26)00320-8). These values are used only to order and calibrate short-horizon structural priors after Uganda is already in the affected set; they are not copied into the four-week output.
- WHO's high-level outbreak reporting records the DRC-to-Uganda linkage and continuing regional risk: [WHO DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), published 2026-07-14. Regional mobility and preparedness context is also documented by [IOM's July–August situation report](https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-12-27-july-2-august-2026), posted 2026-08-07, and [UNHCR's regional preparedness appeal](https://reliefweb.int/report/democratic-republic-congo/unhcr-preparedness-and-response-ebola-bundibugyo-virus-disease-july-2026-november-2026), published 2026-06-09.
- For reporting delay, the general nowcasting principle is supported by [CDC's nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html) and the peer-reviewed [NobBS paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/), published 2020-04-20. A screened 2026-09-08 preprint backtest also found that nowcasting helped when official DRC figures were several days old, especially near trend changes: [medRxiv preprint](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1). No operational biological material was used.

## 1. Reported numbers

The numbers file forecasts **reported confirmed** cases and deaths, with weekly-new and cumulative quantities. From the DRC numerical file, Sunday-ending report-date increments were:

| Week ending | Source coverage | New cases | New deaths |
|---|---|---:|---:|
| 2026-08-16 | complete | 640 | 367 |
| 2026-08-23 | complete | 563 | 302 |
| 2026-08-30 | complete | 516 | 270 |
| 2026-09-06 | complete | 586 | 276 |
| 2026-09-13 | through 2026-09-12 | 514 | 249 |

The last complete seven-day change to the anchor is 596 cases and 300 deaths from 2026-09-05 to 2026-09-12; the observed current partial cohort is lower only because the source ends one day before the Sunday week-end. The observed cumulative DRC CFR is `3,475 / 7,200 = 0.4826`; the recent seven-day increment ratio is `300 / 596 = 0.5034`. These descriptive ratios support a roughly one-half death-to-case reporting path, while late death reporting is kept wider.

DRC median weekly-new paths are **620, 640, 660, 680 cases** and **300, 310, 320, 330 deaths**. The death path is a smoothed, lagged case path: ratios are 0.484, 0.484, 0.485, and 0.485. The cumulative medians are therefore:

- cases: `7,200 + (620, 640, 660, 680)` running sum = **7,820, 8,460, 9,120, 9,800**;
- deaths: `3,475 + (300, 310, 320, 330)` running sum = **3,775, 4,085, 4,405, 4,735**.

The DRC bands widen with horizon and are generated by adding the weekly-new increment bands to the anchor, so cumulative values cannot fall below the anchor. They incorporate the observed right-truncation, the reporting-rate uncertainty below, and the surveillance/access constraints in the repository. No pharmaceutical-driven decline is assumed; the central path is a modest continuation of the current high report level.

Uganda's median weekly-new path is zero for both metrics because its last official snapshot has 20 cases, 2 deaths, 18 recoveries, and zero active contacts under follow-up. Nonzero upper bounds are retained because the snapshot is dated 2026-07-28 and the task keeps the contained chain in scope. Thus Uganda's cumulative medians stay at **20 cases and 2 deaths**, while its upper tails remain positive.

## 2. Turning points

The regimes are mutually exclusive and classified by endpoint net change at +k: continued trend, reacceleration, plateau, or peak-and-sustained decline. `any_substantial_change` is the sum of the latter three. The DRC case probabilities `(continued trend, plateau, peak decline, reacceleration)` are:

| Horizon | Continued | Plateau | Peak-decline | Reacceleration | Any change |
|---|---:|---:|---:|---:|---:|
| +1 | .63 | .14 | .06 | .17 | .37 |
| +2 | .59 | .15 | .08 | .18 | .41 |
| +3 | .56 | .16 | .09 | .19 | .44 |
| +4 | .58 | .16 | .09 | .17 | .42 |

The corresponding DRC death any-change probabilities are **.32, .35, .38, .36**, below the case probabilities at every horizon because death reports lag case reports. The continued-trend mass remains dominant because recent weekly case reports are stable-to-rising, while plateau and peak-decline retain material mass because right truncation and surveillance disruptions can disguise a turn. Reacceleration is nontrivial because the current seven-day case/death changes are not below the preceding complete-week levels.

Uganda case continued-trend probabilities are **.83, .82, .81, .82** and death continued-trend probabilities are **.88, .87, .86, .87**. The residual mass is split among plateau, peak-decline, and reacceleration to represent uncertainty around a stale contained-chain snapshot. All regime rows sum to one after the required two-decimal rounding.

## 3. Cross-border spillover

The spillover probabilities are cumulative through the end of each horizon. The ranking gives the highest importation prior to South Sudan, followed by Rwanda, Burundi, Kenya, and Tanzania, then lower-proximity structural priors for the remaining neighbours. The ranking weighs active DRC transmission, the realized DRC-to-Uganda precedent, documented movement corridors, the processed Uganda-border passenger vector, and the response/preparedness context. Country-specific probabilities beyond the measured Uganda border are explicitly **structural priors**, because the repository does not contain a comparable current time series for every neighbour.

The output uses the independent rare-event complement `ANY = 1 - product(1 - p_i)` for each event and horizon. Aggregate medians are:

| Horizon | Any imported case | Any local transmission |
|---|---:|---:|
| +1 | .066 | .018 |
| +2 | .132 | .033 |
| +3 | .203 | .054 |
| +4 | .280 | .081 |

At +4, imported-case probabilities are .125 for South Sudan, .045 Rwanda, .040 Kenya, .035 Burundi, .032 Tanzania, .015 Central African Republic, .010 Zambia, .009 Republic of the Congo, and .006 Angola. Local-transmission probabilities are lower for every neighbour, ranging from .002 to .028. The aggregate values are non-decreasing, at least the maximum neighbour probability, no greater than the sum of neighbour probabilities, and local transmission is no greater than importation.

## 4. Present-state underreporting

The primary latent quantity is the reporting rate, transformed through the same quantiles into underreporting rate and factor. For DRC, the medians are:

- cases: reporting rate **0.300**, underreporting rate **0.700**, factor **3.33**;
- deaths: reporting rate **0.270**, underreporting rate **0.730**, factor **3.70**.

These are triangulated from the observed-vs-expected CFR signal, the early repository finding that 45 additional community deaths were identified in a retrospective review alongside 57 hospital deaths, later reports of incomplete community-death ascertainment, low contact follow-up and point-of-entry reporting completeness, access interruptions, and the WHO IHR assessment that surveillance size may be three to four times below the true epidemic size. The death reporting rate is lower than the case rate because death ascertainment is more exposed to community capture and delayed confirmation. As an internal diagnostic, the observed cumulative CFR adjusted only by the two reporting-rate medians is `0.4826 × (0.300 / 0.270) = 0.536`; this is not asserted as a clinical CFR.

For Uganda, the medians are:

- cases: reporting rate **0.900**, underreporting rate **0.100**, factor **1.11**;
- deaths: reporting rate **0.820**, underreporting rate **0.180**, factor **1.22**.

Uganda's completed contact follow-up, zero active contacts in the snapshot, and end-of-outbreak declaration support lower permanent undercount than DRC, while the age of the snapshot keeps the intervals wide. Uganda's underreporting rates and factors are lower than DRC's for both metrics. The rate/factor intervals are quantile-consistent; for example, DRC case reporting rate 90% interval 0.120–0.520 maps to factor 1.92–8.33 after quantile reversal.

## 5. Recent-week late reporting

This file estimates recoverable right-truncation for the cohort ending Sunday 2026-09-13, separate from permanent present-state underreporting. For DRC, the median identities are:

- cases: `0.820 = 0.060 + 0.040 + 0.030 + 0.020 + 0.670`;
- deaths: `0.860 = 0.060 + 0.040 + 0.030 + 0.020 + 0.710`.

The large current unreported fractions reflect the partial DRC source week and a dragged reporting backlog. The +4 residuals, 0.670 for cases and 0.710 for deaths, are the same order as the permanent underreporting medians 0.700 and 0.730; this avoids counting the recoverable late reports twice as permanent undercount.

For Uganda, the stale-snapshot structural identities are:

- cases: `0.130 = 0.020 + 0.010 + 0 + 0 + 0.100`;
- deaths: `0.210 = 0.020 + 0.010 + 0 + 0 + 0.180`.

The residuals are non-increasing by horizon for every country and metric. The fractions are intentionally broad, especially for DRC deaths and the stale Uganda cohort.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** DRC's central case path rises from 620 to 680 weekly reports, so continued trend plus reacceleration remains dominant and peak-decline is small. The plateau/decline mass is still material because the current Sunday cohort is truncated and the surveillance summaries document reporting interruptions. The lower death change probabilities reflect lagged deaths. Uganda's zero median is paired with a high probability that its current contained/zero-reporting regime persists.
2. **Numbers ↔ present underreporting.** DRC's reporting-rate medians of 0.30 for cases and 0.27 for deaths produce broad 90% count bands, especially at +3 and +4. The death median path remains in the case/death increment band at an approximately 0.48 CFR-like reporting ratio, while the separate ascertainment distributions keep death uncertainty wider.
3. **Late reporting ↔ underreporting.** DRC +4 residuals (.670 and .710) align with permanent underreporting (.700 and .730); Uganda residuals (.100 and .180) align with permanent underreporting (.100 and .180). Current-week missingness is therefore not added again to the permanent undercount.
4. **Late reporting ↔ numbers.** The DRC cohort is observed through 2026-09-12 but ends 2026-09-13, and its partial increment is 514 cases/249 deaths. The .820/.860 current unreported fractions are why the forecast does not interpret that partial-week dip as a real decline and why near-term bands are wide.
5. **Spillover ↔ the rest.** Spillover uses the same DRC+Uganda affected set and the DRC 2026-09-12 source anchor. The rising DRC path and nontrivial reacceleration probability support elevated short-horizon importation priors, while the realized Uganda linkage and border-corridor evidence prevent zero risk. The local-transmission probabilities remain below importation probabilities because importation is the prerequisite event.

## Self-check

- **Numbers:** 32 data rows = 16 per country; each cumulative median is the anchor plus the running sum of weekly-new medians; all values are non-negative integers and intervals are ordered.
- **Turning points:** 80 data rows = 40 per country; regime sums equal one; `continued_trend + any_substantial_change = 1`; death any-change probability is no greater than the case probability at the same horizon.
- **Spillover:** 80 data rows = 8 per neighbour plus 8 aggregate; probabilities are cumulative/non-decreasing, local transmission ≤ imported case, and the aggregate complement satisfies the max/sum bounds.
- **Underreporting:** 12 data rows = 6 per country; reporting rate, underreporting rate, and factor share coherent quantile transforms; Uganda's underreporting is lower than DRC's.
- **Late reporting:** 36 data rows = 18 per country; interval ordering passes, median residual identities pass, and still-unreported fractions are non-increasing.
- **Shared frame:** forecast date, country-specific anchor dates, days from anchor, and horizon dates match wherever those columns are present. The five artifacts use the same affected set and the same four Sunday horizons; the late-reporting file consistently uses current week-ending 2026-09-13.

The five artifacts are mutually coherent under the explicit surveillance and structural-prior assumptions above. They are population-level forecast outputs, not operational public-health instructions.
