# Current underreporting nowcast — 25 August 2026

## Scope, frozen-data anchors, and definitions

This is a present-state nowcast of the **permanent ascertainment gap**: the fraction of cases or deaths that will never enter the reported confirmed totals. It is not a forecast of later counts, an adjustment for ordinary reporting delay/backfill, or a projection of transmission. `forecast_date` is 2026-08-25; the frozen issue time is 2026-08-25T00:24:36Z.

The prior 2026-08-18 Full reasoning file and prior forecast CSV were read only as prior calibration context and were not copied. Current-outbreak totals below come only from this repository.

- **DRC — included.** `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` have the newest internally matched, validated pair on **2026-08-20**: **5,375 confirmed cases** and **2,557 confirmed deaths**. The metadata identifies the official source-series latest date and value for both fields as 2026-08-20 and these same values. This is the DRC `anchor_date`.
- **Uganda — included.** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot, **2026-07-28**, as **20 cumulative confirmed cases** and **2 deaths**. The snapshot attributes 15 cases as imported and five as local, so this is not a single imported/recovered medevac-only inclusion. This is the Uganda `anchor_date`.
- **Excluded.** There is no repository numerical series showing active/ongoing reported transmission in another country. France's single imported medical evacuation case reported in WHO context is not included; a country represented only by such a recovered medevac case is outside the requested affected-country scope.

I did not use the DRC rows after 2026-08-20 as the anchor: 2026-08-21 has a case value but no death value, and the 2026-08-22 fallback reports 2,642 cases and 2,065 deaths, which contradict the paired validated source series and the preceding cumulative values. They are treated as an extraction/fallback artifact and a reason to widen uncertainty, not as a true decline.

For every country and metric, `r = reported / true` is reporting rate, `u = 1 - r` is underreporting rate, and `f = 1 / r` is underreporting factor.

## External high-level context and quantile method

External material is used only for high-level surveillance context and a historical severity benchmark; it supplies no current-outbreak totals. The applied **Bundibugyo CFR benchmark** is deliberately broad: the 2007–08 Uganda outbreak investigation reported 39 deaths among 116 confirmed/probable cases (34%), while an acute-case analysis reported 17 deaths among 43 cases (40%) and explicitly noted ascertainment-related selection. I use 34–40% (midpoint 37%) as an uncertain, species-matched CFR comparator, not as a fixed true CFR. Sources: [Wamala et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article) and [MacNeil et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article).

For DRC, WHO described widespread community transmission, with nearly half of daily newly confirmed cases detected as deaths, and attributed late detection to geographic spread, limited surveillance staffing, inadequate community trust and bed capacity, and insecurity. WHO also reported continuing challenges and insufficient capacity for prompt safe and dignified burials. These are directional ascertainment signals, not numerical current-count corrections: [WHO Weekly Epidemiological Record 101(30), 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-30). WHO's 3 July situation summary independently described security incidents disrupting surveillance and creating risk of undetected transmission; it characterized Uganda as imported/secondary transmission with no documented community transmission and reported high contact completion. [WHO Disease Outbreak News, 3 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612).

For each country-metric I elicit one distribution:

`logit(r) ~ Normal(logit(m), sigma^2)`.

I evaluated it at Normal quantiles -1.644854, -0.674490, 0, +0.674490 and +1.644854 (5th, 25th, 50th, 75th and 95th percentiles). The same unrounded distribution is transformed to `u` and `f`; since both decrease in `r`, their lower (upper) quantile takes the upper (lower) reporting-rate quantile. This produces coherent quantities rather than three separate judgements.

## Evidence synthesis and selected reporting-rate distributions

### DRC — anchor 2026-08-20 (5,375 cases; 2,557 deaths)

**CFR signal (case capture relative to death capture).** The observed confirmed CFR is `2,557 / 5,375 = 0.47572` (47.6%). Relative to the 37% benchmark midpoint, the directional identity `r_cases / r_deaths = 0.37000 / 0.47572 = 0.77776` signals lower case than death capture if the benchmark applies. Selected medians are `r_cases = 0.530` and `r_deaths = 0.680`, ratio `0.530 / 0.680 = 0.77941`; the implied corrected-CFR cross-check is `0.47572 × 0.530 / 0.680 = 0.37057` (37.1%). The check is deliberately not treated as proof because outcomes, case definition, and surveillance may differ from the historical event.

**Measured count-flow and harmonization signals.** The latest investigation queue is on 2026-08-04: 13,393 people under investigation and 3,973 confirmed cases, or `13,393 / 3,973 = 3.37`. It is not added to true cases because it can include ruled-out or duplicate alerts, but it supports a substantial low reporting-rate tail for cases. At the anchor, 737 people were in isolation, or `737 / 5,375 = 13.7%` of confirmed cases. The contradictory 21–22 August values and earlier 7 August reconciliation discontinuity are count-harmonization uncertainty, widening both distributions rather than evidence of additional infections.

**Community deaths, access and unmeasured channels.** WHO's high-level evidence supports missed nonfatal cases (late detection, wide geography, staffing/capacity/trust/insecurity constraints) and missed deaths (community-death and burial constraints). The repository supplies no numerical community-death or unsafe-burial share, contact-follow-up completion, testing/lab backlog, care-seeking/abscondment indicator, or matched-list estimate. No numerical add-on is made for these unavailable measures. Fatal events are more likely to generate alerts, so death median capture exceeds case capture, but the unmeasured community-death channel warrants a broad death lower tail.

Selected distributions: **cases** `m = 0.530, sigma = 0.950`; **deaths** `m = 0.680, sigma = 1.000`.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.191164, 0.372707, 0.530000, 0.681551, 0.843269.
- Deaths `r` percentiles: 0.290887, 0.519810, 0.680000, 0.806630, 0.916722.

For context only, median implied true totals are `5,375 / 0.530 = 10,142` cases and `2,557 / 0.680 = 3,760` deaths. The 90% reporting limits correspond to 6,374–28,117 true cases and 2,789–8,790 true deaths. These are current permanent-undercount interpretations, not a forecast of future cases or deaths.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** The reported confirmed CFR is `2 / 20 = 0.100` (10.0%), below the 34–40% benchmark. With only two recorded deaths, five local cases, and imported/secondary transmission, inversion would imply a reporting rate above one and is not valid. The benchmark therefore does not force a lower reporting median; it prevents treating the small observed CFR as a precise completeness estimate.

**Measured surveillance signals.** At the repository's 28 July dashboard snapshot, 594 of 604 alerts were verified (`594 / 604 = 98.3%`), 821 of 831 listed contacts had completed 21-day follow-up (`821 / 831 = 98.8%`), no contacts were active under follow-up, and 3,525 persons had been tested. Along with five reported local cases, these high-level count-flow measures support high but not perfect case ascertainment and modestly higher death capture. The 28-day age of the snapshot at forecast date and small event totals widen the low-capture tails; they are not mechanically converted into permanent underreporting.

**Access, deaths and remaining gaps.** The repository contains no community-death/unsafe-burial share, testing-delay/backlog, care-seeking/access/abscondment measure, or independent matched-list assessment. WHO's description of no documented community transmission is qualitatively consistent with high capture but does not establish complete capture. These omissions and the five-local-case denominator prevent `r = 1.0`.

Selected distributions: **cases** `m = 0.880, sigma = 0.950`; **deaths** `m = 0.920, sigma = 0.980`.

- Cases `r` percentiles: 0.605830, 0.794402, 0.880000, 0.932968, 0.972214.
- Deaths `r` percentiles: 0.696437, 0.855863, 0.920000, 0.957031, 0.982948.

For context only, median implied true totals are `20 / 0.880 = 22.7` cases and `2 / 0.920 = 2.17` deaths; the respective 90% intervals are 20.6–33.0 and 2.03–2.87. These are present-state permanent-undercount interpretations, not future-count forecasts.

## Output and self-check

Output: `forecasts/underreporting/2026-08-25_full.csv`.

- The file has the exact requested header, 12 data rows (six per country), and no horizon columns.
- All unrounded reporting-rate quantiles lie strictly in `(0,1]`; all underreporting-rate quantiles are in `[0,1)`; and every underreporting factor is at least 1.
- Cross-quantity coherence is enforced from the unrounded quantiles: `u = 1-r`, `f = 1/r`, with reversed bounds for decreasing transforms. For example, DRC cases uses reporting 90% bounds 0.191164 and 0.843269, which yield factor limits `1 / 0.843269 = 1.185861` and `1 / 0.191164 = 5.231120`.
- Every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. Rates are printed to three decimals and factors to two; identities hold within that rounding.
- Country and metric differences are evidence-linked: DRC's elevated apparent CFR, large investigation queue, current isolation stock, reconciliation artifacts and documented access/community-death barriers support lower and less certain case capture, with a broad death tail. Uganda's high alert verification and contact closure support higher capture, while very small totals, no independent completeness measure, and the stale snapshot preclude perfect capture.
