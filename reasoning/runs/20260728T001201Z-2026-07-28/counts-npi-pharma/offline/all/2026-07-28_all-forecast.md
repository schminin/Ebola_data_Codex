# Consolidated offline forecast — 28 July 2026

## Scope and shared frame

This is a repository-only, offline forecast of **reported confirmed** Bundibugyo virus disease (BDBV) cases and deaths. The supplied run context fixes the forecast date at 2026-07-28 (issue time 2026-07-28T00:25:52Z). Active or ongoing-transmission countries are DRC and Uganda. Uganda is retained because its official dashboard records five local cases (in addition to 15 imported cases), even though the reported series has been flat; it is not treated as a medevac-only country.

I use a common operational count anchor of **2026-07-25**, so that all files carrying the shared frame have exactly the same dates and days-from-anchor. DRC's national series reports 3,200 confirmed cases and 1,405 confirmed deaths on that date. Uganda's official dashboard ends on 21 July at 20 cases and two deaths, but the daily case series has been unchanged at 20 since 21 June and the numerical snapshot is still 20/2 on 21 July. I therefore carry that unchanged official count to the common 25 July operational anchor; this does not assert a new Ugandan report after 21 July. Sunday is the reporting week-end: the four forecast horizons are 2, 9, 16, and 23 August, at 8, 15, 22, and 29 days after the anchor. The current late-reporting cohort ends Sunday 26 July.

The affected-country field is consistently `DRC;Uganda`. The fixed neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` — the national INSP-derived DRC cumulative series and provenance. The metadata identifies 25 July as the latest case/death date and confirms 3,200 cases and 1,405 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` — the official Uganda dashboard snapshot, with 20 cases, two deaths, 15 imported cases, five local cases, 821 contacts completed from 831 listed, 2,482 tested people, and 2,105 inbound / 1,714 outbound travellers.
* `data/npi-summaries/npi_summary.json` — DRC active case finding, retrospective and community-death review, contact/mortality/community and cross-border surveillance; points of entry/control covering Ituri, North Kivu and Tshopo by 25 July; 16 diagnostic units by 19 July; 22 treatment/care facilities and about 841 beds by 19 July. It also documents Uganda's completed contact follow-up, border/airport screening, surveillance of non-trauma deaths, and temporary transport/movement controls.
* `data/pharma-summaries/pharma_summary.json` — treatment capacity, including DRC facilities and Uganda's Mulago treatment unit, and clinical studies. It contains no demonstrated in-window BDBV vaccine or therapeutic effectiveness that would justify a pharmaceutical-driven decline.
* `reasoning/2026-07-27_all-forecast.md` — read as a prior only. Its source inventory and prior choices were not copied; the calculations below use the currently mounted numerical series.

No `data/context-summaries`, `data/spread-summaries`, or `data/web_research` directory is present in this offline mount. Country-pair movement ranking for spillover is consequently flagged below as a structural prior rather than a measured flow estimate.

## Arithmetic and outbreak read

For DRC, the latest available seven-day increment is `3,200 − 2,344 = 856` cases and `1,405 − 930 = 475` deaths (18–25 July). The preceding comparable increment is `2,344 − 1,926 = 418` cases and `930 − 702 = 228` deaths (11–18 July). Thus the reported week-on-week increment ratios are `856 / 418 = 2.05` for cases and `475 / 228 = 2.08` for deaths. These are a strong reported acceleration signal, but 369 of the 856 cases and 236 of the 475 deaths arrived on 22 July, so the signal is not treated as a clean transmission-rate estimate. The observed cumulative reported CFR is `1,405 / 3,200 = 0.439` (43.9%), while the latest weekly ratio is `475 / 856 = 0.555`; the latter is explicitly treated as a lag/backlog-sensitive reporting ratio.

For Uganda, the series remains at 20 reported cases from 21 June through the 21 July dashboard endpoint: the most recent four-week reported increment is zero. Its reported cumulative CFR is `2 / 20 = 0.100`, and contact completion is `821 / 831 = 0.988`. The flat count and high follow-up support a zero/near-zero central forecast, while five local cases, the stale endpoint, and continuing exposure from DRC require non-zero upper tails.

## Numbers

`forecasts/all/numbers/2026-07-28.csv` has 16 rows per country. DRC central weekly reported-confirmed cases are 900, 1,050, 1,200, and 1,350, giving cumulative medians of 4,100, 5,150, 6,350, and 7,700. This smooths the 2.05 reported step-up rather than extrapolating it exponentially. Each cumulative quantile is exactly the anchor plus the running sum of that weekly-new quantile; at +4, for example, the 90% upper case cumulative is `3,200 + 1,400 + 1,750 + 2,200 + 2,750 = 11,300`.

DRC central weekly deaths are 380, 455, 525, and 600, lagged behind the case read and using reported-CFR ratios of `380/900 = 42.2%`, `455/1,050 = 43.3%`, `525/1,200 = 43.8%`, and `600/1,350 = 44.4%`, close to the observed 43.9% cumulative ratio. The +4 90% death and case increments are 3,245 and 8,100, respectively (40.1%), while the corresponding 5% increments are 1,045 and 2,350 (44.5%), keeping death uncertainty in a plausible in-band reported-CFR range. DRC's near-term ranges are wide because both the one-day reporting concentration and the still-missing current-week cohort make a raw daily surge ambiguous.

Uganda's medians are 0, 0, 1, and 1 weekly cases; reported deaths remain zero centrally. Upper intervals are deliberately non-zero (for example, +4 case new 90% upper = 10 and death new 90% upper = 4), so a quiet reported series is not treated as proof of closure. Cumulative forecasts never fall below their anchors.

## Turning points

`forecasts/all/turning_points/2026-07-28.csv` uses mutually exclusive endpoint regimes. For DRC cases, continued trend plus reacceleration is 0.74 at +1 and 0.62 at +4, matching the rising numerical median; peak/decline stays limited at 0.08 to 0.16 because response capacity is expanding but the reported series has not yet turned. The rising probability of plateau/decline with horizon represents the growing opportunity for documented testing, isolation, IPC, contact, and border measures to change the endpoint, not a claim that a temporary dip is a peak.

DRC death `any_substantial_change` is 0.35, 0.48, 0.54, and 0.56 versus 0.45, 0.55, 0.58, and 0.60 for cases; this respects the required death-at-most-case change condition. Uganda's continued low/flat regime is modal (0.70 to 0.60 for cases), with reacceleration only 0.11 to 0.16. Uganda death change probabilities are smaller than the associated case probabilities. In every cell, `any_substantial_change = plateau + peak_decline + reacceleration` and it plus `continued_trend` equals 1.00.

## Spillover

`forecasts/all/spread/2026-07-28.csv` contains cumulative probabilities over the prescribed nine-country neighbour set and `ANY_NEIGHBOUR`. The country ordering is a structural prior based on two active sources, DRC's rising reported burden, the realised 15 DRC-associated imports into Uganda, and the recorded Ugandan traveller volumes; the repository has no country-pair flow data. This puts Kenya, Rwanda and Tanzania among the larger four-week imported-case risks (0.25, 0.22, and 0.20), while DRC and Ugandan screening, travel restrictions, and cross-border surveillance keep all risks interior and local-transmission risk below importation risk.

`ANY_NEIGHBOUR` is calculated from the country probabilities before display. For imported case at +4, `1 − (0.94 × 0.91 × 0.84 × 0.78 × 0.84 × 0.80 × 0.87 × 0.95 × 0.75) = 0.767`, displayed as 0.77. Aggregate imported-case probability is 0.29, 0.49, 0.63, 0.77; aggregate local-transmission probability is 0.15, 0.26, 0.38, 0.53. They are non-decreasing and lie between the largest country probability and the country-probability sum.

## Present underreporting

`forecasts/all/underreporting/2026-07-28.csv` is a nowcast of long-lived reporting completeness, separate from recoverable reporting delay. DRC case reporting-rate quantiles are 0.380, 0.500, 0.600, 0.700, and 0.830 (5th, 25th, 50th, 75th, 95th). The other quantities are exact monotone transforms of the same distribution: at the median, underreporting is `1 − 0.600 = 0.400` and the factor is `1 / 0.600 = 1.67`; at the outer limits those are 0.170/0.620 and 1.20/2.63. The high DRC reported CFR, 340 suspected cases, 773 in isolation, 12,010 under investigation, retrospective/community-death review, and geographically broad response support a wide but not deterministic ascertainment interval. Death reporting is set more complete than case reporting because deaths are more visible.

Uganda case reporting has median 0.800 (underreporting 0.200; factor 1.25), and death reporting has median 0.860 (underreporting 0.140; factor 1.16). This gives Uganda lower underreporting and lower factor than DRC for both metrics, while its reporting rate is correspondingly higher, consistent with the 98.8% completed-contact statistic and current surveillance snapshot. No reporting rate is fixed at one.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-07-28.csv` treats the 26 July week-ending cohort as right-truncated: the DRC anchor has data through 25 July, and the source has no vintage-level revision series that would identify an empirical delay distribution. The delay allocation is therefore an evidence-informed structural prior, widened for DRC's irregular daily increments and current incomplete week, and shorter for Uganda's small, intensively followed cohort.

For DRC cases, median current-cohort missingness is 0.650 and the next-four-week incremental late reports are 0.080, 0.050, 0.040, and 0.030. Thus the median residual is `0.650 − 0.080 − 0.050 − 0.040 − 0.030 = 0.450`, slightly above the 0.400 present underreporting rate. For DRC deaths, the equivalent identity is `0.580 − 0.090 − 0.050 − 0.030 − 0.020 = 0.390`, again above the 0.350 present underreporting rate. The identities also hold at each reported percentile, and residuals decline at every horizon.

Uganda's corresponding case identity is `0.450 − 0.070 − 0.040 − 0.030 − 0.020 = 0.290`, versus a 0.200 long-lived underreporting median; for deaths it is `0.340 − 0.050 − 0.030 − 0.020 − 0.010 = 0.230`, versus 0.140. This preserves the distinction between recoverable cohort delay and persistent undercount without double-counting the same reports in the numerical forecast.

## Reconciliation and checks

The five deliverables describe one picture: DRC's latest reported rise drives a growing central numerical path and high combined continued-trend/reacceleration probability, but concentrated reporting and severe current-week right truncation keep both change probabilities and intervals broad. The DRC death path is tied to the observed 43.9% reported cumulative CFR rather than to the anomalously high latest weekly death ratio. Uganda's flat central path, higher reporting completeness, and strong follow-up coexist with non-zero upper numerical and turning-point tails because it has a local chain and a stale dashboard endpoint. DRC's rising activity and the earlier DRC-to-Uganda importations elevate importation probability to the named neighbours, while documented controls prevent certainty. No vaccine or therapeutic efficacy effect was used.

Manual output checks: numbers has 16 rows per country, turning points 40 per country, spread 8 rows for each of nine neighbours plus 8 aggregate rows, underreporting 6 per country, and future underreporting 18 per country. Headers match the requested schemas; all shared-frame dates are 2026-07-28/2026-07-25 with 8/15/22/29-day horizons and 2/9/16/23 August endpoints; all percentile bands are ordered; numbers use non-negative integers; and all stated regime, transform, aggregate, and reporting-delay identities hold.
