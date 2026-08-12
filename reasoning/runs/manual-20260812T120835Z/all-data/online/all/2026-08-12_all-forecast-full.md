# 2026-08-12 full forecast set: Bundibugyo Ebola

Run: 2026-08-12, shared issue time 2026-08-12T15:46:48Z, frozen source commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`, task `all`, online/all-data mode. This is a non-actionable, population-level forecast artifact. No operational biological or clinical material was used.

## Outputs

- [numbers CSV](/work/forecasts/all/numbers/2026-08-12_full.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/2026-08-12_full.csv)
- [spillover CSV](/work/forecasts/all/spread/2026-08-12_full.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/2026-08-12_full.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-08-12_full.csv)

Generator/self-check path: `/work/tmp/generate_all.py`.

## Shared frame and sources

The forecast date is `2026-08-12`. Affected countries are DRC and Uganda, retaining Uganda as a contained-but-not-closed chain for this run. Horizons are Sunday week-endings: 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06. DRC has `anchor_date=2026-08-10`, `4449` reported confirmed cases and `2061` reported confirmed deaths; Uganda has `anchor_date=2026-07-28`, `20` cases and `2` deaths. Days from anchor are DRC 6, 13, 20, 27 and Uganda 19, 26, 33, 40.

Outbreak counts come from the repository files `data/processed/DRC_numerical_data_daily.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv` / `numerical_data_uganda_numerical_values.csv`. The DRC metadata traces the cumulative series to INSP's processed GitHub files, including the cases URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv and deaths URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv, with the local series latest date 2026-08-10. The Uganda metadata records the dashboard snapshot as of 2026-07-28 and its local series ends on that date; no dashboard URL was retained in the frozen metadata, so no outside Uganda count was substituted.

The DRC series has a non-monotone correction on 2026-08-07 (3,636 cases and 1,551 deaths) between higher values on 2026-08-06 and 2026-08-08. I use the latest 2026-08-10 values as the reliable anchor and retain broad forecast bands for truncation, harmonisation and backlog noise. The recent DRC Sunday-to-Sunday changes were cases/deaths: 7/12 to 7/19 +460/+248; 7/19 to 7/26 +839/+470; 7/26 to 8/2 +540/+270; 8/2 to 8/9 +579/+304. The 8/10 anchor adds 68 cases and 50 deaths after the last Sunday close.

The spillover neighbor set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. Mobility inputs are the repository's static Uganda-border passenger table (7 selected PoEs, 30,500 mean weekly passengers) and Flowminder/short-trip tables. Their public provenance includes the Imperial College border report dated 2026-05-18 (https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/), Flowminder's 2026-05-28 mobility report (https://www.flowminder.org/media/byvltlb4/population-movements-ebola-28-may-2026-flowminder_v1-2.pdf), IOM's 2026-08-07 situation report for 27 July–2 August (https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-12-27-july-2-august-2026), and REACH's 2026-07-20 regional mobility overview (https://repository.impact-initiatives.org/document/impact/2c9caf35/REACH_COD_Map_RegionalOverviewMobility_20260720_A4_3pages.pdf). These are risk covariates, not counts of infections.

## Numbers

The DRC central reported-case path is weekly new 620, 650, 680, 700, giving cumulative 5,069, 5,719, 6,399, 7,099 because 4,449 + (620+650+680+700) = 7,099. The death path is weekly new 325, 340, 360, 380, giving cumulative 2,386, 2,726, 3,086, 3,466. The +4 increment CFR is 1,405/2,650 = 0.530 and the +4 cumulative reported CFR is 3,466/7,099 = 0.488, close to the anchor 2,061/4,449 = 0.463 and within the broad reported-CFR uncertainty. The high case path rises to 10,599 cumulative and the low path to 5,229; all cumulative values are anchor plus non-negative weekly increments.

The central DRC path preserves active transmission with only modest acceleration after the recent 540-to-579 weekly rebound. Uganda's central path remains 0 new cases and 0 new deaths at all horizons, with non-zero upper bounds to represent a low-probability imported or residual report. No pharmaceutical-driven decline is assumed.

The case-fatality calibration is deliberately a reported-stream CFR rather than a clinical severity estimate. The repository's screened BDBV review gives a historical 25%–51% range (Boatemaa et al., BMC Infectious Diseases, 2026-07-09, https://doi.org/10.1186/s12879-026-13977-1), while the repository's outbreak-specific CFR measurement paper warns that health-zone CFRs reflect surveillance heterogeneity and reporting-delay assumptions (2026-07-30, https://doi.org/10.64898/2026.07.28.26359162). The current DRC cumulative ratio is therefore used as a reporting signal with wide bands, not interpreted as biological severity.

## Turning points

The DRC case probabilities put 47%, 44%, 42%, 40% on continued trend over +1 to +4 and 53%, 56%, 58%, 60% on any substantial change. The change mass is mostly plateau/reacceleration, with peak-decline probabilities 0.14, 0.15, 0.16, 0.18. This reflects the recent slowdown from the 839-case week followed by a small rebound, plus late reporting and the latest correction. Death any-change probabilities are lower (0.48, 0.51, 0.53, 0.55) than case probabilities at every horizon because deaths lag case reporting; the regime probabilities in the CSV sum to one for every country/metric/horizon. Uganda is weighted toward continued zero activity and plateau/peak-decline, with only 0.04 reacceleration at each case horizon.

For calibration, the repository includes a 2026-07-30 rolling-origin forecast evaluation (https://doi.org/10.64898/2026.07.28.26359159) finding that surveillance-maturity recalibration and wide empirical intervals outperform a saturating-growth benchmark, particularly at 7–14 days. I use that as a method-level reason to widen intervals and avoid treating a single corrected daily value as a structural turn.

## Spillover

Importation probabilities are cumulative. At +4, the highest individual risks are South Sudan 0.210, Kenya 0.145, Rwanda 0.100, Tanzania 0.085 and Burundi 0.070; this ranking reflects the realized DRC-to-Uganda precedent, the Mahagi–Aru–Ariwara corridor toward Uganda/West Nile/South Sudan described in the repository's spread summary, and the border-passenger/mobility covariates. Local-transmission probabilities are lower than imported-case probabilities in every cell, representing the additional requirement for onward spread. The +4 aggregate probabilities are computed as `1 - product(1-p_i)`: imported_case = 0.529, local_transmission = 0.157. Thus the aggregate is above the maximum individual probability and below the sum of individual probabilities; all cumulative paths are non-decreasing.

Preparedness is treated as a structural prior rather than a time-varying intervention effect. The repository summaries describe both substantial border screening and preparedness activity (IOM report above) and incomplete contact listing, intermittent surveillance, community resistance, weak points-of-control reporting and operational gaps in the DRC. The combination supports rare but non-zero spillover risk rather than zeroing out neighbors with no reported case.

## Present-state underreporting

The DRC case reporting-rate distribution is median 0.360 (50% interval 0.270–0.480; 90% interval 0.150–0.650), equivalent to median underreporting rate 0.640 and factor 2.78. The DRC death reporting rate is median 0.520 (0.400–0.640; 0.250–0.780), underreporting rate 0.480 and factor 1.92. Uganda is more complete: case reporting rate median 0.860 and death reporting rate median 0.900, with narrower bands. This ordering reflects the Uganda dashboard's long zero tail and higher contact/screening completeness relative to DRC, while allowing residual uncertainty because the Uganda snapshot is stale.

The triangulation uses: delayed outbreak detection and a six-week pre-notification cluster in the repository context summary; divergent contact denominators and many cases outside monitored lists in the screened research summaries; community-death and care-seeking barriers; intermittent provincial alert/laboratory reporting; and a repository-screened report that WHO's stated true burden could be two to four times official figures (STAT News 2026-07-22, https://www.statnews.com/2026/07/22/congo-ebola-outbreak-1000-deaths/; Al Jazeera 2026-07-25, https://www.aljazeera.com/news/2026/7/25/ebola-deaths-in-drc-surge-past-1300-as-virus-spreading-like-a-wildfire). The quantities in the CSV are exact transforms of one reporting-rate distribution, so they are not independently double-counted.

## Recent-week late reporting

For DRC, the current cohort is the week ending 2026-08-09. The median fraction unreported now is 0.820 for cases and 0.700 for deaths. Median recoverable backfill over +1..+4 is cases 0.040+0.030+0.025+0.020 = 0.115, leaving 0.705 still unreported at +4; deaths 0.080+0.050+0.040+0.030 = 0.200, leaving 0.500. These residuals are of the same order as, and slightly above, the present-state permanent underreporting medians (0.640 cases and 0.480 deaths); the residual is not added to the case forecasts as a second hidden epidemic.

For Uganda, the latest available cohort is assigned week ending 2026-08-02 because the frozen dashboard series stops at 2026-07-28. Median unreported fractions are 0.240 cases and 0.220 deaths; recoverable backfill totals are 0.090 for both, leaving 0.150 and 0.130 still unreported at +4, close to the present-state underreporting medians 0.140 and 0.100. Still-unreported fractions are non-increasing in every interval, and median identities are exact by construction. The repository's screened reporting-delay evidence describes waits of more than four days for some results and hundreds of samples awaiting analysis (STAT News 2026-07-22, https://www.statnews.com/2026/07/22/congo-ebola-outbreak-1000-deaths/), while intermittent reporting and the 2026-08-07 DRC correction motivate wide bounds.

## Cross-deliverable coherence

1. Numbers and turning points: DRC weekly medians increase from 620 to 700, so continued-trend/reacceleration retain most of the regime mass and peak-decline stays modest; Uganda's zero median aligns with plateau/continued-trend and low reacceleration.
2. Numbers and underreporting: DRC's low reporting-rate distributions are reflected in broad 90% number bands; deaths lag cases and the central +4 reported CFR remains 0.488 rather than being forced to the historical lower bound.
3. Late reporting and underreporting: DRC +4 residuals 0.705/0.500 and Uganda 0.150/0.130 are same-order or above the permanent-underreporting medians, while backfill increments are kept separate from permanent undercount.
4. Late reporting and numbers: the large DRC current-cohort unreported fraction is reflected in wide +1 case/death bands and in the cautious interpretation of the corrected 2026-08-07 dip.
5. Spillover and the hotspot read: the affected set, anchors and DRC growth read are shared with spillover; South Sudan and Kenya receive the highest probabilities because of border proximity, movement connectivity and the realized Uganda export, while local-transmission probabilities remain lower.

## Self-check results

The generated files contain 16 number rows per country, 40 turning-point rows per country, 8 spillover rows per neighbor plus 8 aggregate rows, 6 underreporting rows per country and 18 late-reporting rows per country. The companion validator at `/work/tmp/validate_all.py` passes the requested headers, shared forecast date/horizon dates, non-negative integer number outputs, interval ordering, cumulative-anchor arithmetic, turning-regime sums, death-change probability no greater than case-change probability, spillover monotonicity/local-transmission bounds/aggregate-product bounds, exact underreporting transforms, and late-reporting median identities. The five artifacts were generated in one pass from the common frame and are mutually coherent.
