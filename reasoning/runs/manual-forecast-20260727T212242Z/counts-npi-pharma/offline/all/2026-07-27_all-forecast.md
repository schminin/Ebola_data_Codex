# Consolidated offline forecast — 27 July 2026

## Scope and shared frame

This is an offline, repository-only forecast of **reported confirmed** Bundibugyo virus disease (BDBV) cases and deaths.  The run date supplied in the task context is 2026-07-27 (issue time 2026-07-27T21:22:44Z).  Active/ongoing-transmission countries are DRC and Uganda: Uganda has a contained but not formally closed local chain, rather than merely a recovered medevac case.

The common operational anchor date is **2026-07-25**.  DRC's national INSP-derived series reports 3,200 cumulative confirmed cases and 1,405 cumulative confirmed deaths on that date.  Uganda's dashboard time series ends on 2026-07-21 but its cumulative count had been unchanged at 20 confirmed cases and 2 deaths since 21 June; I carry that unchanged official count to the common 25 July anchor rather than inventing an intervening update.  Thus the count anchor is DRC 3,200/1,405 and Uganda 20/2 (cases/deaths).  The forecast week-end is Sunday: +1 through +4 are 2, 9, 16, and 23 August, respectively, or 8, 15, 22, and 29 days after the shared anchor.  The current late-reporting cohort ends Sunday 26 July.

The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.  `source_countries` is consistently `DRC;Uganda`.

## Sources actually read

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the primary national INSP-derived numerical series and its provenance.  The metadata identifies 25 July as the latest case/death value and gives 3,200 cases and 1,405 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the official dashboard snapshot, latest as of 21 July, including 20 cases, 2 deaths, 15 imported cases, 5 local cases, 821 completed contacts from 831 listed, 2,482 persons tested, and 2,105 inbound / 1,714 outbound travellers.
* `data/npi-summaries/npi_summary.json`: response operations.  It records expanded DRC points of entry/control and cross-border surveillance through 25 July; 16 diagnostic laboratories/testing units by 19 July; 22 Ebola treatment/care facilities and about 841 beds by 19 July; and active case finding, retrospective/community-death review, contact follow-up, and mortality surveillance.
* `data/pharma-summaries/pharma_summary.json`: treatment capacity rather than a demonstrated BDBV prophylactic or therapeutic efficacy effect.  It describes DRC capacity expansion (about 841 beds by 19 July) and Uganda's Mulago treatment capacity.  No in-window pharmaceutical efficacy-driven decline is assumed.

There were no mounted `data/context-summaries`, `data/spread-summaries`, or `data/web_research` directories and no matching prior `reasoning/2026-07-27_all-forecast.md` at read time.  I therefore do not attribute any number to those unavailable inputs.

## Arithmetic and epidemic read

DRC's latest reported seven-day increment is `3,200 - 2,344 = 856` cases and `1,405 - 930 = 475` deaths (18 to 25 July).  The preceding comparable case increment is `2,344 - 1,926 = 418` (11 to 18 July), so the reported weekly case increment ratio is `856 / 418 = 2.05`.  The cumulative observed CFR is `1,405 / 3,200 = 0.439` (43.9%), and the most recent reported increment ratio is `475 / 856 = 0.555`; the latter is treated as a lag/backlog-sensitive death-to-case signal, not a contemporaneous infection-fatality estimate.  The DRC central death forecasts use a lagged 42–44% reported-CFR path: `380 / 900 = 42.2%`, `455 / 1,050 = 43.3%`, `525 / 1,200 = 43.8%`, and `600 / 1,350 = 44.4%`.

Uganda has been at 20 reported cases from 21 June through its 21 July dashboard endpoint, so its observed latest four-week reported increment is zero.  Its observed cumulative CFR is `2 / 20 = 10%`; 15/20 cases are imported and 5/20 local.  Contact completion is `821 / 831 = 98.8%`.  The central path is consequently zero reported deaths and 0, 0, 1, and 1 reported cases over the four weeks, while non-zero upper intervals retain the possibility of a late-detected or renewed chain.

## Numbers

`forecasts/all/numbers/2026-07-27.csv` contains 16 rows per country.  DRC's central weekly reported-confirmed case path is 900, 1,050, 1,200, and 1,350, producing cumulative medians 4,100, 5,150, 6,350, and 7,700.  Each cumulative quantile is exactly its anchor plus the running sum of the corresponding weekly-new quantile; for example, the DRC +4 90% upper case cumulative is `3,200 + 1,400 + 1,750 + 2,200 + 2,750 = 11,300`.  The broad DRC near-term bands reflect both the 2.05 weekly step-up and late/backlog uncertainty; they do not assert that all reported daily jumps are transmission.

Uganda cumulative medians are 20, 20, 21, and 22 cases and 2 deaths throughout.  Its upper bounds are intentionally non-zero despite a zero central death path, so the forecast does not mistake a reporting silence for proof of closure.  All quantities are non-negative integers, and all number intervals are ordered on the cumulative increment rather than allowed to fall below their anchors.

## Turning points

`forecasts/all/turning_points/2026-07-27.csv` uses endpoint regimes.  For DRC cases, continued trend plus reacceleration is 0.80 at +1 and 0.64 at +4, consistent with the increasing central incidence path; peak/decline remains 0.08 to 0.16 because laboratory expansion, isolation, and border/IPC operations can eventually bend the trajectory but have not yet done so in the reported series.  DRC death `any_substantial_change` is 0.35, 0.48, 0.54, 0.56 versus cases' 0.45, 0.55, 0.58, 0.60, respecting the required death-no-more-responsive-than-case constraint.

Uganda's low/zero endpoint remains the modal state (continued trend 0.70 to 0.60 for cases), but reacceleration rises from 0.06 to 0.15 as the silent period extends without a formal closure.  Death change probabilities are below the associated case probabilities.  In every country/metric/horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and that value plus `continued_trend` is 1.00.

## Spread

`forecasts/all/spread/2026-07-27.csv` gives cumulative, two-decimal risks.  The leading four-week imported-case risks are Kenya 0.25, Rwanda 0.22, Tanzania 0.20, and South Sudan/Burundi 0.16; these are a transparent structural ranking from the two active source countries, the DRC-to-Uganda realized importation precedent (15 Uganda imports), recorded traveller movement, and DRC's documented cross-border control.  The repository does not contain country-pair flow counts, so the within-neighbour ranking is explicitly a structural prior, not a claim of measured route volumes.  Local-transmission probabilities are lower than imported-case probabilities in every cell.

The aggregate is calculated as requested from the rounded country inputs before display.  For imported case at +1, for example, `1 - (0.99×0.98×0.96×0.94×0.96×0.95×0.97×0.99×0.93) = 0.287`, displayed as 0.29.  The aggregate imported risk is 0.29, 0.49, 0.64, 0.76 and aggregate local-transmission risk is 0.12, 0.22, 0.32, 0.44.  They are non-decreasing, bounded by the maximum country risk and the sum of country risks, and remain interior.

## Present underreporting

`forecasts/all/underreporting/2026-07-27.csv` represents permanent/long-lived reporting completeness, distinct from the cohort delay below.  DRC case reporting-rate quantiles are 0.380, 0.500, 0.600, 0.700, 0.830 (5th, 25th, median, 75th, 95th); the resulting rate quantiles are transformed exactly: median underreporting is `1 - 0.600 = 0.400` and factor is `1 / 0.600 = 1.67`.  The high observed DRC CFR, 340 suspected cases, 773 in isolation, 12,010 under investigation, and the need for retrospective/community-death review support a wide case-ascertainment distribution even while laboratory and care capacity have grown.  Death reporting is set more complete than case reporting because fatal events are more visible.

Uganda is more complete, consistent with its 98.8% contact completion and testing/surveillance snapshot: case median reporting rate 0.800 (underreporting 0.200, factor 1.25), and death median reporting rate 0.860.  Thus Uganda has less underreporting than DRC for both metrics.  Every underreporting and factor interval is the monotone transform of the same ordered reporting-rate distribution.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-07-27.csv` models the 26 July cohort.  DRC case median current-cohort missingness is 0.650, allocated as 0.080, 0.050, 0.040, and 0.030 reported late over +1 to +4, leaving `0.650 - 0.080 - 0.050 - 0.040 - 0.030 = 0.450` still unreported at +4.  This residual is deliberately comparable to, and slightly above, the 0.400 permanent-underreporting median; it prevents backfill from being counted twice as permanent undercount.  The equivalent DRC death identity is `0.580 - 0.090 - 0.050 - 0.030 - 0.020 = 0.390`.

Uganda case cohort missingness is 0.450 initially and `0.450 - 0.070 - 0.040 - 0.030 - 0.020 = 0.290` at +4; deaths are `0.340 - 0.050 - 0.030 - 0.020 - 0.010 = 0.230`.  The same identities hold at every supplied quantile, and all residual sequences decline.  The larger DRC current-cohort delay is also why its near-term reported-number intervals are materially wider.

## Cross-deliverable reconciliation and checks

The forecasts tell one shared story: the latest DRC reporting surge supports growing central numbers and substantial continued-trend/reacceleration mass, but high backfill/ascertainment uncertainty keeps peak/plateau probability and intervals material.  DRC death forecasts follow the observed 43.9% cumulative reported CFR and lie within the case bands; Uganda's lower ascertainment uncertainty and sustained zero-incidence central path are paired with non-zero tails and non-closure spillover risk.  Rising DRC activity and the earlier DRC-to-Uganda importation lift the Kenya/Rwanda/Tanzania/South Sudan/Burundi import risks, while documented screening and treatment/diagnostic expansion prevent assigning certainty.  No pharmaceutical efficacy decline was used.

Manual output checks: the numbers file has 16 rows per country; turning-points has 40 per country and all regime identities; spread has 8 rows for each of nine neighbours plus 8 aggregate rows; underreporting has 6 per country; and late-reporting has 18 per country.  Headers match the requested schemas.  All files carrying the shared frame use forecast date 2026-07-27, anchor date 2026-07-25, identical days-from-anchor and horizon dates; every interval is ascending in the required percentile order.
