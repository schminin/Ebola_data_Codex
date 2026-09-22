# 2026-09-22 consolidated full forecast — Bundibugyo Ebola outbreak

This is a non-actionable, population-level forecast set for reported confirmed cases and deaths, endpoint regime changes, cross-border seeding, present-state ascertainment, and recoverable reporting delay. It uses only the frozen repository outbreak data and high-level epidemiological forecasting context. No operational biological or clinical details were used.

## Run, source discipline, and reproducibility

- Forecast date: **2026-09-22**; shared issue time: **2026-09-22T00:29:23Z**; frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**; task `all`; online; `counts-report-summaries`.
- The five files were generated in one pass by [reasoning/code/generate_all_forecast.py](code/generate_all_forecast.py), with validation assertions for row counts, interval order, cumulative arithmetic, regime sums, spillover bounds, transformed reporting rates, and late-reporting identities.
- DRC outbreak observations came from [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv) and its [metadata](../data/processed/DRC_numerical_data_daily_metadata.json). The latest complete row is INSP reporting date 2026-09-19, linked in the metadata to the [INSP situation-report page](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf), published 2026-09-20.
- Uganda observations came from [data/processed/uganda/numerical_data_uganda_cases.csv](../data/processed/uganda/numerical_data_uganda_cases.csv), [data/processed/uganda/numerical_data_uganda_numerical_values.csv](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json). The frozen dashboard snapshot ends 2026-07-28; no current Uganda number was reconstructed from the web.
- Qualitative evidence was read from the repository’s [context](../data/context-summaries/context_summary.json), [spread](../data/spread-summaries/spread_summary.json), [NPI](../data/npi-summaries/npi_summary.json), and [pharma](../data/pharma-summaries/pharma_summary.json) summaries. The prior [2026-09-15 full reasoning](2026-09-15_all-forecast-full.md) and `prior_forecasts/` were used only for calibration and comparison, not copied.
- External sources supplied method context only, accessed 2026-09-22: [Soci et al. 2019 on reporting delays and Ebola incidence](https://www.sciencedirect.com/science/article/pii/S175543651830166X), [Gomes et al. 2014 on international spread and mobility-informed seeding](https://pubmed.ncbi.nlm.nih.gov/25642360/), and [human movement and transmission dynamics early in Ebola outbreaks](https://pubmed.ncbi.nlm.nih.gov/38196653/). No external outbreak count was used.

## Shared frame

Affected countries are **DRC and Uganda**, as specified by the task. The neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. Reporting weeks end on Sunday.

Country-specific anchors are:

| Country | Anchor date | Confirmed cases | Confirmed deaths |
|---|---:|---:|---:|
| DRC | 2026-09-19 | 7,672 | 3,699 |
| Uganda | 2026-07-28 | 20 | 2 |

The current late-reporting cohort ends **2026-09-20**. Forecast horizons are **2026-09-27, 2026-10-04, 2026-10-11, 2026-10-18**, with `days_from_anchor` of **8, 15, 22, 29** for DRC and **61, 68, 75, 82** for Uganda. The spillover aggregate has no country column, so its single `anchor_date` is the latest active-source anchor, DRC 2026-09-19; country-specific files retain each country’s own anchor date. This is the only intentional aggregation convention.

## 1. Reported numbers

Output: [forecasts/all/numbers/2026-09-22_full_v2.csv](../forecasts/all/numbers/2026-09-22_full_v2.csv).

The last two complete DRC reporting weeks ended 2026-09-06 and 2026-09-13 and added 586 and 572 confirmed cases, respectively; the current week ended 2026-09-20 has 472 cases and 224 deaths observed through Saturday 2026-09-19. That apparent dip is treated cautiously because the cohort is right-truncated and one DRC death cumulative row is blank on 2026-09-16. The DRC central weekly-new path is **540, 530, 520, 510 cases** and **260, 255, 250, 245 deaths**. Cumulative medians are therefore cases **8,212, 8,742, 9,262, 9,772** and deaths **3,959, 4,214, 4,464, 4,709**; for example, 7,672 + 540 + 530 = 8,742 at +2.

The anchor confirmed death/case ratio is `3,699 / 7,672 = 0.482`; the DRC central cumulative paths remain approximately 0.482 at each horizon. Intervals widen with horizon and are constructed as anchor plus running sums of weekly-new quantiles, so cumulative medians and all bounds are non-decreasing and never below the anchor. Uganda’s central weekly-new path is **0 cases and 0 deaths** at all four horizons because the repository snapshot is stale and reports 20 cases, 2 deaths, 18 recoveries, and zero active contacts under follow-up on 2026-07-28; upper bands retain non-zero possibilities rather than treating the zero median as certainty.

## 2. Turning points

Output: [forecasts/all/turning_points/2026-09-22_full_v2.csv](../forecasts/all/turning_points/2026-09-22_full_v2.csv).

Regimes are mutually exclusive and classified by the net endpoint change at +k: `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`. A rise followed by a fall would be assigned by the endpoint, not by the maximum touched. The DRC case any-change probabilities are **0.56, 0.60, 0.64, 0.67** across +1 to +4; the corresponding death probabilities are **0.48, 0.52, 0.56, 0.60**. DRC continued-trend probabilities are **0.44, 0.40, 0.36, 0.33** for cases and **0.52, 0.48, 0.44, 0.40** for deaths, leaving meaningful plateau/decline mass while preserving an active central path.

For Uganda, case any-change probabilities are **0.52, 0.55, 0.58, 0.61** and death any-change probabilities are **0.43, 0.46, 0.49, 0.52**. These are deliberately interior because the stale observation window makes a structural change difficult to distinguish from missing updates. At every horizon and in both countries, death any-change is no greater than case any-change, and each four-regime probability sum is exactly 1.00.

## 3. Cross-border spillover

Output: [forecasts/all/spread/2026-09-22_full_v2.csv](../forecasts/all/spread/2026-09-22_full_v2.csv).

These are cumulative probabilities of at least one confirmed imported case or at least one onward local transmission event by each horizon. The ranking combines the repository’s realized DRC-to-Uganda precedent, active DRC transmission near eastern and northern border corridors, the newly active Dungu area bordering South Sudan, and structural uncertainty about movement and preparedness. Destination-specific control/preparedness is represented as a structural prior, not as a claim of a current operational status. At +4, imported-case probabilities are: Republic of the Congo **0.035**, Central African Republic **0.075**, South Sudan **0.130**, Rwanda **0.105**, Burundi **0.085**, Tanzania **0.095**, Zambia **0.025**, Angola **0.020**, and Kenya **0.120**. The product-complement `ANY_NEIGHBOUR` imported-case probabilities are **0.134, 0.255, 0.397, 0.516** at +1 to +4; the local-transmission aggregate is **0.038, 0.091, 0.163, 0.249**.

For every neighbour and horizon, local transmission is no greater than importation and both are non-decreasing. The aggregate is computed as `1 - product(1 - p_i)`, so it lies between the largest neighbour probability and the sum of neighbour probabilities at every horizon. The spillover source field is `DRC;Uganda` throughout.

## 4. Present-state underreporting

Output: [forecasts/all/underreporting/2026-09-22_full_v2.csv](../forecasts/all/underreporting/2026-09-22_full_v2.csv).

One reporting-rate distribution is transformed into the complement and reciprocal for each country and metric. Signals considered were the observed-vs-expected CFR pattern, the context summaries’ reports of delayed detection and weak or incomplete alert reporting, the DRC surveillance and access constraints, the stale Uganda feed, and the distinction between recoverable delay and permanent ascertainment loss.

Median reporting rates are DRC **0.480 cases / 0.580 deaths** and Uganda **0.740 cases / 0.800 deaths**. Thus median underreporting rates are DRC **0.520 / 0.420** and Uganda **0.260 / 0.200**, with reciprocal factors DRC **2.08 / 1.72** and Uganda **1.35 / 1.25** for cases/deaths. The intervals are wide, all rates remain below 1.000, and Uganda’s point-estimate underreporting is no greater than DRC’s. The broad DRC bands reflect the repository’s detection, alert, access, and reconciliation signals; the Uganda bands remain broad because the last numerical snapshot is 56 days before the forecast date.

## 5. Recent-week late reporting

Output: [forecasts/all/future_underreporting/2026-09-22_full_v2.csv](../forecasts/all/future_underreporting/2026-09-22_full_v2.csv).

The cohort is the week ending **2026-09-20**. Median fractions currently unreported are DRC **0.650 cases / 0.700 deaths** and Uganda **0.600 cases / 0.550 deaths**. Median DRC incremental backfill over +1 to +4 is **0.070, 0.040, 0.020, 0.010** for cases and **0.090, 0.070, 0.050, 0.030** for deaths. Uganda’s corresponding increments are **0.080, 0.060, 0.040, 0.020** for cases and **0.100, 0.070, 0.050, 0.030** for deaths.

The +4 residuals are DRC **0.510 cases / 0.460 deaths** and Uganda **0.400 cases / 0.300 deaths**. They are same-order or larger than the permanent underreporting medians in the corresponding metrics, while remaining distinct from them. For every displayed quantile, the identity `unreported_this_week = sum(late_report_fraction_+1..+4) + still_unreported_fraction_+4` holds exactly after the three-decimal formatting, and still-unreported fractions decline at every step. Large current unreported fractions widen the near-term count intervals and prevent the latest partial-week decline from being interpreted as a definitive turning point.

## Cross-deliverable reconciliation

1. **Numbers and turning points:** DRC weekly medians remain high but gently decline, so continued trend stays substantial while plateau and peak-decline probabilities rise with horizon; the central path does not impose a sharp turn. Uganda’s flat median is paired with interior regime probabilities because the repository has no recent observations.
2. **Numbers and underreporting:** DRC’s wider ascertainment uncertainty is reflected in wide count bands. The death path follows the data-estimated cumulative CFR band rather than introducing a pharmaceutical-driven decline; no in-window BDBV vaccine or therapeutic efficacy was assumed.
3. **Late reporting and underreporting:** the +4 residuals remain comparable to or above the permanent underreporting medians, so recoverable backfill is not counted again as permanent undercount.
4. **Late reporting and numbers:** right truncation of the current DRC week and the stale Uganda feed are handled through larger near-term intervals and non-zero upper bounds, rather than by treating the latest observed dip or zero as a complete signal.
5. **Spillover and the rest:** the same DRC/Uganda affected set and DRC hotspot/border read are used in the spillover file. South Sudan, Rwanda, Kenya, Tanzania, and Burundi receive higher structural probabilities than more distant neighbours; Dungu’s South Sudan border location and the realized DRC-to-Uganda precedent raise the eastern/northern risk profile.

## Self-check and handoff

- Numbers: **32 rows**, 16 per country; cumulative values equal anchor plus running sums of weekly-new medians, with non-negative integer bands and CFR-coherent central deaths.
- Turning points: **80 rows**, 40 per country; four-regime sums equal 1.00, any-change is the complement of continued trend, and death change probabilities do not exceed case change probabilities.
- Spillover: **80 rows**, eight per neighbour plus eight aggregate; probabilities are cumulative, local transmission is no greater than importation, and all aggregate product-complement bounds pass.
- Underreporting: **12 rows**, six per country; complement and reciprocal transforms are coherent and Uganda’s point estimate is no worse than DRC’s.
- Late reporting: **36 rows**, 18 per country; interval ordering, exact quantile identities, and non-increasing residuals pass.
- The five output paths are [numbers](../forecasts/all/numbers/2026-09-22_full_v2.csv), [turning_points](../forecasts/all/turning_points/2026-09-22_full_v2.csv), [spread](../forecasts/all/spread/2026-09-22_full_v2.csv), [underreporting](../forecasts/all/underreporting/2026-09-22_full_v2.csv), and [future_underreporting](../forecasts/all/future_underreporting/2026-09-22_full_v2.csv). They share the 2026-09-22 forecast date, the documented country anchors, forecast Sundays, and current-week ending, and are mutually coherent.
