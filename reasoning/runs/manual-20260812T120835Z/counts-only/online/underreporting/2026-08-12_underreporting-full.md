# Current underreporting nowcast — 12 August 2026

## Scope, data cut, and definitions

This is a present-state nowcast of the **permanent ascertainment gap**: cases or deaths that will never be represented in the reported confirmed totals. It is not a forecast of future counts and does not convert ordinary reporting delay/backfill into permanent underreporting. `forecast_date` is 2026-08-12; the frozen issue time is 2026-08-12T15:46:48Z.

I read the newest repository numerical series and metadata, and the prior 2026-08-11 full reasoning note only as a prior calibration check; its numerical estimates were not copied. Current-outbreak counts below come only from the repository.

- **DRC — included:** `data/processed/DRC_numerical_data_daily.csv` has matching latest confirmed cumulative values on **2026-08-10**: **4,449 cases** and **2,061 deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the national confirmed case/death series and the same latest values/date. This is the DRC anchor.
- **Uganda — included:** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot, **2026-07-28**, as **20 cumulative confirmed cases** and **2 deaths**. The snapshot distinguishes **5 local cases** from 15 imported cases, so Uganda is not a medevac-only inclusion. This is the Uganda anchor.
- **Excluded:** no other country has a repository series showing active/ongoing reported transmission. A country with solely an imported, recovered medevac case would be excluded.

For every country and metric, `r = reported / true` is the reporting rate, `u = 1 - r` is the underreporting rate, and `f = 1 / r` is the underreporting factor.

## External benchmark and quantile method

The only web-derived numerical evidence is a high-level, species-matched severity benchmark, not a current-outbreak count. In the 2007–08 Uganda Bundibugyo outbreak, the field investigation reported 39 deaths among 116 confirmed/probable cases (34%), while the acute-case subset in a separate analysis had 17 deaths among 43 cases (40%). I apply their midpoint, **37%**, as an intentionally uncertain CFR benchmark, not as a claim that the current true CFR must equal 37%. The second analysis explicitly notes that observed proportions may depend on which cases surveillance detected. Sources: [Wamala et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article) and [MacNeil et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article).

For transparency, one distribution is elicited for each reporting rate:

`logit(r) ~ Normal(logit(m), sigma^2)`.

The reported 5th, 25th, 50th, 75th, and 95th percentiles use Normal z values -1.644854, -0.674490, 0, +0.674490, and +1.644854. I transform the same distribution to produce `u` and `f`: because both are decreasing in `r`, their lower (upper) quantile is obtained from the upper (lower) quantile of `r`. This makes each three-row country/metric set arithmetically coherent rather than eliciting quantities separately.

## Evidence synthesis and selected reporting-rate distributions

### DRC — anchor 2026-08-10

**CFR signal (case capture relative to death capture).** The observed confirmed CFR is `2,061 / 4,449 = 0.46325` (46.3%). Relative to the 37% benchmark, the identity `r_cases / r_deaths = 0.370 / 0.46325 = 0.79870` indicates lower case than death capture if the benchmark is directionally relevant. I set the death reporting median at 0.750, then calculate the unconstrained CFR-informed case median as `0.750 × 0.79870 = 0.59903`, rounded in the elicitation to **0.600**. The corrected-CFR check at those medians is `(2,061 / 0.750) / (4,449 / 0.600) = 0.46325 × 0.600 / 0.750 = 0.37060`, close to the deliberately broad 37% benchmark.

**Measured count-flow signals.** The latest DRC row with both queues (2026-08-05) contains 4,053 confirmed cases, 694 in isolation, and 14,673 under investigation. The unresolved-investigation ratio is `14,673 / 4,053 = 3.62`; it is not added to the total because entries may be ruled out, duplicate, or resolved, but it supports incomplete case capture and a wide case tail. On 2026-08-10 there are still `716 / 4,449 = 16.1%` as many people in isolation as reported confirmed cases. There is material count-harmonization uncertainty: the 2026-08-07 fallback row (3,636 cases; 1,551 deaths) falls below previous cumulative values, after which the series resumes 4,209/1,916 on 2026-08-08 and 4,449/2,061 on 2026-08-10. This is treated as reconciliation uncertainty, not negative transmission.

**Unmeasured channels and direction.** The counts-only input contains no community-death share or unsafe-burial measure, no contact-follow-up gap, no delay/backlog measure, no care-seeking/distrust/abscondment/access indicator, and no independent matched case/death lists. These omissions leave room for missed nonfatal cases and some missed deaths, but supply no defensible numeric add-on. Death reporting is therefore set above case reporting at the median, while the absence of direct death-capture measurement is represented in a broad lower tail.

Selected distributions: **cases:** `m = 0.600, sigma = 0.700`; **deaths:** `m = 0.750, sigma = 0.750`.

- Cases reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.321708, 0.483337, 0.600000, 0.706326, 0.825903.
- Deaths reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.466294, 0.643995, 0.750000, 0.832644, 0.911513.

For context only, median implied true totals are `4,449 / 0.600 = 7,415` cases and `2,061 / 0.750 = 2,748` deaths. The 90% reporting limits imply 5,386–13,830 true cases and 2,261–4,420 true deaths. These are interpretations of current permanent undercount, not predicted future totals.

### Uganda — anchor 2026-07-28

**CFR signal.** The reported confirmed CFR is `2 / 20 = 0.100` (10.0%), below the 34%–40% benchmark range. With only two recorded deaths, potentially different case composition, and unresolved outcome comparability, direct inversion would imply a reporting rate above one and is invalid. The signal therefore prevents a CFR-driven reduction of the case median; it does not generate a numerical correction.

**Measured surveillance signals.** The 2026-07-28 snapshot has `594 / 604 = 98.3%` verified alerts, `821 / 831 = 98.8%` contacts completing follow-up, zero active contacts, 2,482 persons tested, and 18 recoveries plus 2 deaths. These high-level count-flow measures support high, but not perfect, case ascertainment. A recorded death is less likely than a nonfatal case to be absent from all alert/contact pathways, supporting a modestly higher death median.

**Unmeasured channels and direction.** The small, stale snapshot has no community-death/unsafe-burial share, turnaround/backlog measurement, care-seeking/access/abscondment indicator, or independent matched-list estimate. The 15-day gap from the anchor to the forecast date is handled as uncertainty around what will prove permanently uncaptured, rather than mechanically counted as permanent underreporting. The small local total (5) makes direct completeness inference unstable, so both distributions retain substantial low-reporting tails.

Selected distributions: **cases:** `m = 0.880, sigma = 0.850`; **deaths:** `m = 0.940, sigma = 0.950`.

- Cases reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.644352, 0.805199, 0.880000, 0.928624, 0.967408.
- Deaths reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.766549, 0.891946, 0.940000, 0.967463, 0.986799.

For context only, median implied true totals are `20 / 0.880 = 22.7` cases and `2 / 0.940 = 2.13` deaths. The 90% reporting limits imply 20.7–31.0 true cases and 2.03–2.61 true deaths. These are present-state undercount interpretations, not a count forecast.

## Output and self-check

Output: `forecasts/underreporting/2026-08-12_full.csv`.

- Exact required header; 12 data rows, six per country; no horizon or days-from-anchor fields.
- All reporting-rate values are strictly in `(0, 1]`; all underreporting rates are in `[0, 1)`; all underreporting factors are at least one.
- For every country/metric, `u = 1-r` and `f = 1/r` derive from the same unrounded quantiles, with bounds reversed for decreasing transforms before output rounding. Example: DRC cases use reporting 90% bounds 0.321708 and 0.825903, which produce factor bounds `1 / 0.825903 = 1.210796` and `1 / 0.321708 = 3.108406`.
- Each output row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; rates are printed to three decimals and factors to two. Cross-quantity identities hold within rounding.
- Differences are evidence-linked: DRC’s high apparent CFR, large investigation queue, and reconciliation discontinuity support lower case capture and wide uncertainty; Uganda’s alert/contact closure supports higher capture; deaths retain higher median capture in both countries but include uncertainty for unmeasured community death capture.
