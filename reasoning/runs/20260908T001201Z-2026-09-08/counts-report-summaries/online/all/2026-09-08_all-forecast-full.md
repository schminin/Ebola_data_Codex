# 2026-09-08 consolidated full forecast — Bundibugyo Ebola outbreak

## Scope, safety boundary, and frozen evidence

This is a non-actionable, population-level forecast of reported confirmed counts, regime probabilities, cross-border seeding probabilities, present-state ascertainment, and recoverable reporting delay. It excludes operational biological and clinical details.

Run context: forecast date `2026-09-08`; shared issue time `2026-09-08T00:39:10Z`; frozen source commit `79d81d2ebb870673624d6aebb4733bad9988cfda`; task `all`; online; counts-report-summaries.

The outbreak figures were read from the repository and not replaced with web figures:

- DRC: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), with provenance in [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The latest processed row is 2026-09-05; its metadata points to INSP situation report 114, published 2026-09-06: https://insp.cd/sitrep-n114-mvebdb-06-09-2026/ and https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf.
- Uganda: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with snapshot metadata in [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). The repository snapshot is dated 2026-07-28 and is treated as stale; no current Uganda number was reconstructed from the web.
- Qualitative evidence was read once and reused from [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), and [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json). The prior was used for comparison/calibration only: [`reasoning/2026-09-01_all-forecast-full.md`](2026-09-01_all-forecast-full.md) and the read-only files under `prior_forecasts/`.

Safe method context was bounded to high-level public epidemiology. Reporting-delay adjustment was informed by *Assessing reporting delays and the effective reproduction number: The Ebola epidemic in DRC, May 2018–January 2019* (2018), https://www.sciencedirect.com/science/article/pii/S175543651830166X, accessed 2026-09-08. Border seeding was informed by the population-level mobility/spatial-risk approaches in *Assessing the international spreading risk associated with the 2014 West African Ebola outbreak* (2015), https://pubmed.ncbi.nlm.nih.gov/25642360/, and *Human movement and transmission dynamics early in Ebola outbreaks* (2023), https://pmc.ncbi.nlm.nih.gov/articles/PMC10775320/, both accessed 2026-09-08. These sources supplied method choices only; no current-outbreak counts were taken from them.

## Shared frame

Affected countries are **DRC** and **Uganda**. Uganda remains in scope because the repository documents an ongoing/contained chain rather than a recovered medevac-only case. The neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**.

The outbreak uses Sunday week-endings. The most recent reporting-week cohort is `2026-09-06`; the DRC numerical anchor is one day earlier because the latest repository row is 2026-09-05. Forecast week-endings are:

| horizon | horizon date | DRC days from anchor | Uganda days from anchor |
|---|---|---:|---:|
| +1 | 2026-09-13 | 8 | 47 |
| +2 | 2026-09-20 | 15 | 54 |
| +3 | 2026-09-27 | 22 | 61 |
| +4 | 2026-10-04 | 29 | 68 |

Anchors are **DRC: 6,604 cases and 3,175 deaths on 2026-09-05**; **Uganda: 20 cases and 2 deaths on 2026-07-28**. All deliverables carrying the shared frame use the same forecast date, country-specific anchor dates, days-from-anchor, and horizon dates.

## Numbers

The DRC completed week ending 2026-08-30 added 516 reported cases and 270 reported deaths (6,100−5,584 and 2,950−2,680). The partial subsequent run through 2026-09-05 added 504 cases and 225 deaths (6,604−6,100 and 3,175−2,950). This is a modest decline in weekly reported increments, but it is not interpreted as a confirmed peak because the repository summaries document right truncation, notification delay, retrospective harmonisation, missing or incomplete surveillance, saturated facilities, insecurity, and community resistance.

The DRC case central path is 520, 510, 500, 490 weekly new reports, giving cumulative 7,124, 7,634, 8,134, 8,624. The death path is 250, 245, 235, 225, giving cumulative 3,425, 3,670, 3,905, 4,130. The central death-to-case path is approximately 0.48, 0.48, 0.47, 0.46, a lag-compatible estimate based on the observed recent weekly ratio and the fact that deaths are reported after cases. Death intervals are deliberately tied to broad CFR uncertainty and therefore remain wide.

Uganda’s 20-case series is flat from 2026-06-21 through the stale 2026-07-28 snapshot. The central path is one new reported case per week, with deaths 0, 0, 1, 0. The wide zero-inclusive intervals reflect the 42-day observation gap at forecast issue time; they are not evidence of current zero transmission.

The number output is [`forecasts/all/numbers/2026-09-08_full.csv`](../forecasts/all/numbers/2026-09-08_full.csv). It has 16 rows per country. Cumulative medians and interval bands are the anchor plus running weekly increments, so cumulative values cannot fall below the anchor. The latest-week delay and surveillance uncertainty widen the near-term bands, with greater widening over horizon.

## Turning points

Regimes are endpoint classifications, not the most extreme point touched: continued trend, reacceleration, plateau, or peak/decline. DRC’s mild central deceleration supports increasing plateau and peak-decline probability with horizon, while sustained high reporting and documented geographic diffusion retain substantial continued-trend probability. At +4 for DRC cases, the regime probabilities are 0.30 continued trend, 0.32 plateau, 0.33 peak decline, and 0.05 reacceleration; any substantial change is 0.70. Death change probabilities are lower at each matched horizon because the death stream lags and is more temporally smoothed.

Uganda’s stale flat series makes the regime probabilities intentionally less decisive: plateau and reacceleration/decline possibilities are material, and the case probabilities are broader than would be appropriate for a current complete series. Death change probability is no greater than case change probability.

The turning-point output is [`forecasts/all/turning_points/2026-09-08_full.csv`](../forecasts/all/turning_points/2026-09-08_full.csv). It has 40 rows per country. For every country, metric, and horizon, the four mutually exclusive regime probabilities sum to 1.00 and `any_substantial_change` equals the sum of the three non-trend regimes.

## Cross-border spillover

The spillover probabilities are cumulative probabilities of at least one confirmed imported case or at least one onward local generation by each horizon. They are not claims that an event has occurred. The ranking is a structural prior because the frozen repository does not provide destination-specific crossing denominators for all nine neighbours.

The prior weights the realized DRC-to-Uganda precedent, DRC’s active northeastern/eastern expansion, documented mining and commercial mobility, cross-border exchanges involving Uganda and South Sudan, and the proximity of Rwanda, Burundi, Tanzania, Kenya, South Sudan, and the Central African Republic. Preparedness and surveillance constraints in the summaries temper the border-control effect; no pharmaceutical-driven decline is assumed because the pharma summaries provide no in-window BDBV efficacy evidence.

At +4, imported-case probabilities are: Republic of the Congo 0.027, Central African Republic 0.056, South Sudan 0.095, Rwanda 0.082, Burundi 0.066, Tanzania 0.074, Zambia 0.022, Angola 0.016, and Kenya 0.102. The aggregate is calculated, not summed: `1−Π(1−p_i)=0.430` after rounding. At +4 the local-transmission aggregate is 0.207, with every neighbour’s local-transmission probability below its imported-case probability. The aggregate remains between the largest individual probability and the sum of individual probabilities at every horizon.

The spillover output is [`forecasts/all/spread/2026-09-08_full.csv`](../forecasts/all/spread/2026-09-08_full.csv). It has 8 rows per event/neighbour and 8 aggregate rows.

## Present-state underreporting

The underreporting distributions combine the repository’s signals: delayed outbreak detection, provisional and harmonised counts, retrospective batch additions, reported late confirmation of deaths, incomplete contact follow-up, poor or missing point-of-entry/control reporting, access and insecurity barriers, care-capacity strain, and community resistance. DRC is assigned the lower reporting completeness. Uganda’s higher nominal completeness is qualified by the stale dashboard: missing current observations are handled primarily as right truncation in the count and late-report forecasts, not silently converted into a permanent undercount.

The median reporting rates are:

| country | cases | deaths |
|---|---:|---:|
| DRC | 0.520 | 0.620 |
| Uganda | 0.750 | 0.820 |

Thus DRC median underreporting rates are 0.480 for cases and 0.380 for deaths; Uganda’s are 0.250 and 0.180. Each factor and interval is the exact complement or reciprocal transform of the same reporting-rate distribution, with endpoint reversal where required. The output is [`forecasts/all/underreporting/2026-09-08_full.csv`](../forecasts/all/underreporting/2026-09-08_full.csv), with 6 rows per country.

## Recent-week late reporting

The current cohort is the reporting week ending 2026-09-06. For DRC, the repository has reports through 2026-09-05, so the cohort is right-truncated by both the missing final calendar day and the documented reporting/harmonisation process. The median fractions currently unreported are 0.740 for cases and 0.620 for deaths. Their median incremental backfill fractions over +1..+4 are respectively 0.120, 0.070, 0.040, 0.020 and 0.110, 0.060, 0.035, 0.020. The residuals at +4 are 0.490 and 0.395.

For Uganda, the stale snapshot makes the current cohort less directly observed. The median unreported fractions are 0.620 for cases and 0.500 for deaths; incremental backfill is 0.160, 0.090, 0.050, 0.030 for cases and 0.140, 0.080, 0.050, 0.030 for deaths. The +4 residuals are 0.290 and 0.200. In every country/metric, `unreported_this_week = sum(late_report_fraction_+1..+4) + still_unreported_fraction_+4`, and still-unreported fractions decrease with horizon. The +4 residuals are of the same order as, and for the central paths are at least as large as, the corresponding permanent underreporting medians.

The late-reporting output is [`forecasts/all/future_underreporting/2026-09-08_full.csv`](../forecasts/all/future_underreporting/2026-09-08_full.csv), with 18 rows per country.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC’s central path is high but gently declining. Therefore continued trend remains substantial, while plateau and peak-decline probabilities rise with horizon; reacceleration stays interior and low. Uganda’s flat stale path is represented by broad regime uncertainty rather than a forced decline.
2. **Numbers ↔ underreporting:** DRC’s wider reporting-rate uncertainty is reflected in wide count intervals, especially at later horizons. The death path uses a lagged, broad CFR relationship to cases instead of an independent unrelated trajectory.
3. **Underreporting ↔ late reporting:** permanent present-state underreporting is kept distinct from recoverable right truncation. The +4 residuals remain near or above permanent-underreporting medians, avoiding double-counting backfill as permanent missingness.
4. **Late reporting ↔ numbers:** the large DRC fresh-cohort unreported fraction prevents treating the recent 504-case/225-death partial run as a decisive turn; near-term count bands are correspondingly broad. Uganda’s observation gap drives its especially wide intervals.
5. **Spillover ↔ counts:** DRC and Uganda are the same source set in every spillover row. The eastern/northeastern border ranking is consistent with the active DRC burden, the Uganda precedent, documented mobility corridors, and incomplete surveillance/control signals.

## Self-check and output paths

The generation script is [`tmp/generate_all_forecast.py`](../tmp/generate_all_forecast.py). Structural and arithmetic checks performed after generation confirm:

- headers and shared frame fields match their contracts;
- numbers: 16 rows/country, non-negative integer forecast values, ordered intervals, cumulative medians equal anchor plus running weekly-new medians, and cumulative values are never below anchors;
- turning points: 40 rows/country, four-regime sums equal 1.00, `any_substantial_change` is the complement of continued trend, and death change probability does not exceed case change probability;
- spillover: 8 rows per neighbour plus 8 aggregate rows, cumulative probabilities are non-decreasing, local transmission is no greater than importation, and aggregate values satisfy the max/sum bounds;
- underreporting: 6 rows/country, complement/reciprocal transforms preserve the same distributions, and Uganda’s underreporting is no greater than DRC’s for both metrics;
- late reporting: 18 rows/country, ordered intervals, exact median backfill identities, and non-increasing residuals.

Final files:

- [`forecasts/all/numbers/2026-09-08_full.csv`](../forecasts/all/numbers/2026-09-08_full.csv)
- [`forecasts/all/turning_points/2026-09-08_full.csv`](../forecasts/all/turning_points/2026-09-08_full.csv)
- [`forecasts/all/spread/2026-09-08_full.csv`](../forecasts/all/spread/2026-09-08_full.csv)
- [`forecasts/all/underreporting/2026-09-08_full.csv`](../forecasts/all/underreporting/2026-09-08_full.csv)
- [`forecasts/all/future_underreporting/2026-09-08_full.csv`](../forecasts/all/future_underreporting/2026-09-08_full.csv)

The five artifacts are mutually coherent: one affected set, one set of anchors and horizons, one cautious DRC trend read, one explicit DRC/Uganda ascertainment distinction, one separate late-reporting layer, and one mobility-informed spillover layer tied to the same active-source picture.
