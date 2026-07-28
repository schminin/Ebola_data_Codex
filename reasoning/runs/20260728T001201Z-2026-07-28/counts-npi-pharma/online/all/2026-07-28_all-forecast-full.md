# Reconciled full forecast — 2026-07-28

**Issue time:** 2026-07-28T00:25:52Z  
**Frozen source commit:** `0fe099e30011f6ac1285ae08b2fdf51756523198`  
**Basis:** reported **confirmed** cases and deaths. Forecast values are future reports, not estimates of total infections.

## Scope and shared frame

The affected countries are **DRC** and **Uganda**. Uganda remains in scope because its five locally acquired cases are a contained but not closed transmission chain; the 15 imported cases are not counted as a second local chain. Sunday is the reporting-week ending used by the frozen series and prior forecast. The current incomplete reporting cohort is Sunday **2026-07-26**. Forecast week endings are **2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23**. The DRC anchor is 25 July, so the four day offsets are 8, 15, 22 and 29; Uganda's last reliable dashboard anchor is 21 July, so its offsets are 12, 19, 26 and 33. These country-specific anchors are carried identically in that country's rows in every applicable CSV. The spread file uses the later DRC source-system anchor (25 July), as it has two sources but only one `anchor_date` column.

| Country | anchor date | confirmed cases | confirmed deaths | anchor interpretation |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | continuing high report volume; the 369-case step on 22 July is partly compatible with backlog/reclassification |
| Uganda | 2026-07-21 | 20 | 2 | 15 imported and 5 local; zero active contacts and no newly reported cases after 21 June in the frozen daily series |

The neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. `source_countries` is consistently `DRC;Uganda`.

## Evidence and method sources

Outbreak figures are only from the repository. I used `data/processed/DRC_numerical_data_daily.csv` (latest row 25 July) and `data/processed/uganda/numerical_data_uganda_cases.csv` plus `numerical_data_uganda_numerical_values.csv` (latest dashboard state 21 July). Their metadata identify the DRC 25-Jul INSP report and the Uganda dashboard date. I also read `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`; `data/context-summaries/`, `data/spread-summaries/`, and `data/web_research/` are absent from this frozen workspace. The prior `reasoning/2026-07-27_all-forecast-full.md` was used only as a prior check, not copied.

The NPI evidence records DRC community-death review, contact work and cross-border surveillance, 16 diagnostic units by 19 July, but suspended field deployment to Nizi and Bambu because of insecurity. It records Uganda's completed follow-up of all listed contacts, border screening including unofficial crossings, travel/transport restrictions and enhanced non-trauma-death surveillance. The pharmaceutical summary documents ongoing BDBV therapeutic, prophylaxis and vaccine trials, rather than established in-window effectiveness; no pharmaceutical decline effect is applied.

External material was used only for methods, accessed 28 July 2026: [WHO's BDBV rapid risk assessment](https://cdn.who.int/media/docs/default-source/_sage-2026/who-rapid-risk-assessment-ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo--uganda--and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection_v3.pdf?sfvrsn=2d58fa8a_1) documents the realized DRC-to-Uganda importation and grounds the corridor/preparedness spillover framework; [WHO DON607](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607) explains the continuing corridor risk and cross-border surveillance emphasis; and [Bastos et al., *Modelling reporting delays for disease surveillance data*](https://arxiv.org/abs/1709.09150) supports treating right-truncated reports separately from permanent incompleteness. No external case, death, CFR, generation-time, or efficacy value is inserted in the forecasts.

The reproducible generator is `tmp/build_all_forecast.py`; `tmp/validate_all_forecast.py` checks all stated arithmetic and schema constraints.

## Numbers

DRC reports increased from 2,011 cases/754 deaths on 13 July to 2,423/967 on 19 July (+412/+213), then to 3,200/1,405 by 25 July (+777/+438 over six days). The forecast central weekly case reports are **980, 1,040, 1,080, 1,100**. This retains an increasing report path but widens the first-week interval for the 22-Jul step and right truncation. Cumulative case medians are exactly `3,200 + running weekly reports`: **4,180, 5,220, 6,300, 7,400**.

The observed anchor CFR is `1,405 / 3,200 = 43.9%`. Death reports use an empirical 45–49% reporting-CFR band and are lagged one reporting cohort after the first week: **440, 480, 510, 530** weekly median deaths; cumulative medians are `1,405 + running deaths` = **1,845, 2,325, 2,835, 3,365**. The forecast increment CFR is `1,960 / 4,200 = 46.7%`, within the recent reported relationship. All uncertainty bands are constructed on weekly increments and then added to the fixed country anchor.

Uganda's reported median is zero new cases and deaths throughout, with cumulative medians fixed at 20/2. Positive 90% upper tails remain: cumulative cases reach 23, 28, 36, and 48, and cumulative deaths reach 4, 7, 11, and 17, avoiding the false certainty of an all-zero future.

## Turning points

The DRC endpoint is still rising in the number forecast. Case `continued_trend` is therefore 0.55, 0.48, 0.44 and 0.42 at +1 through +4, while reacceleration is 0.25, 0.28, 0.28 and 0.26. Plateau/peak-decline grow with horizon (the response scale-up is real) but do not replace the central rising path. The required death `any_substantial_change` probabilities (0.41, 0.47, 0.51, 0.54) are each no greater than their case counterparts (0.45, 0.52, 0.56, 0.58).

Uganda's zero-report state gives high continuation probabilities (cases 0.88 to 0.80; deaths 0.92 to 0.86), while the small reacceleration tail remains consistent with its non-zero numerical upper bound. Events are endpoint regimes, not probabilities of ever touching a peak; each row has four mutually exclusive regimes and `any_substantial_change` is their non-continuation sum.

## Spillover

For the fourth week, importation medians are largest for South Sudan (0.140), Rwanda (0.100) and Tanzania (0.090), then Burundi and Kenya (0.070 each); the remaining values are 0.015–0.035. This combines the growing DRC report path, realized DRC-to-Uganda movement, border/corridor proximity, and documented preparedness as structural priors—not as an unobserved count series. Every local-transmission probability is below its importation probability. Each aggregate is calculated as `1 - product(1 - p_i)` before rounding, yielding four-week `ANY_NEIGHBOUR` 0.419 for importation and 0.222 for local transmission; it obeys both maximum and sum bounds.

## Present underreporting and report delay

The permanent ascertainment distributions are deliberately broad. DRC cases have reporting rate 0.620 (90% interval 0.350–0.830) and deaths 0.720 (0.450–0.900); the corresponding central underreporting fractions are 0.380 and 0.280. DRC's large 12,010-person-under-investigation count, security interruption and continuing suspected load motivate incompleteness, while expanded diagnostics limit the severity. Uganda's completed contact follow-up, zero active contacts and screening support higher reporting-rate medians of 0.820 (cases) and 0.870 (deaths), hence lower underreporting than DRC. The reported anchor CFR reconciles the ascertainment gap: implied central true CFR is `(1,405/3,200) * (0.620/0.720) = 37.8%`.

For the 26-Jul reporting-week cohort, the DRC case median has 0.640 unreported now, decomposed as late fractions 0.120, 0.060, 0.030, 0.020 and a +4 residual of 0.410: `0.640 = 0.120 + 0.060 + 0.030 + 0.020 + 0.410`. DRC deaths similarly satisfy `0.500 = 0.100 + 0.040 + 0.025 + 0.015 + 0.320`. Uganda has `0.290 = 0.065 + 0.018 + 0.010 + 0.007 + 0.190` for cases and `0.220 = 0.050 + 0.015 + 0.005 + 0.003 + 0.147` for deaths. The +4 residuals are the same order as, and usually a little above, permanent underreporting; this prevents recoverable late reports from being counted as an additional permanent deficit. The identities also hold at each exported percentile.

## Reconciliation and validation

The rising DRC number path matches dominant continued/reacceleration regimes and the elevated corridor spillover priors. Its wide ascertainment and immediate delay distributions widen near-term numerical intervals; the higher death reporting rate explains why the empirical reported CFR is high rather than assuming death ascertainment is worse. The zero-median Uganda path agrees with high continuation probabilities but retains importation/reacceleration tails. All files use the same issue date, Sunday horizon dates, affected set, country-specific anchors, and the named neighbour set.

Validation passed for headers, 16 number rows per country, 40 turning rows per country, 8 rows per neighbour and 8 aggregate spread rows, 6 underreporting rows per country, and 18 delay rows per country. It checks interval ordering, non-negative cumulative increments, cumulative arithmetic, regime sums, death-change ordering, spillover monotonicity/aggregate bounds, reporting-rate transforms, and all delay residual identities.

## Output files

* `forecasts/all/numbers/2026-07-28_full.csv`
* `forecasts/all/turning_points/2026-07-28_full.csv`
* `forecasts/all/spread/2026-07-28_full.csv`
* `forecasts/all/underreporting/2026-07-28_full.csv`
* `forecasts/all/future_underreporting/2026-07-28_full.csv`
