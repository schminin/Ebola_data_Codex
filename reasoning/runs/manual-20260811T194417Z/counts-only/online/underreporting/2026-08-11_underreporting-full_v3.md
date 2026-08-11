# Current underreporting nowcast — 11 August 2026 (v3)

## Scope and input cut

This is a present-state **permanent ascertainment** nowcast: the fraction of all cases or deaths that will ultimately never be represented in the reported confirmed totals. It is not a forecast of future counts, and it does not treat ordinary late reporting/backfill as permanent underreporting. `forecast_date` is 2026-08-11; frozen issue time is 2026-08-11T20:16:00Z.

I read the newest repository numerical series and metadata, plus the mounted prior reasoning note and forecast only as prior work for calibration/comparison; I did not copy its figures. Current-outbreak counts below are exclusively from repository files.

- **DRC:** `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json`. Both confirmed series have their latest matching values on **2026-08-09**: **4,381 cases** and **2,011 deaths**. This is the DRC anchor.
- **Uganda:** `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and `numerical_data_uganda_metadata.json`. The dashboard snapshot is as of **2026-07-28** and reports **20 cases** and **2 deaths**. This is the Uganda anchor.

Included countries are **DRC and Uganda**, as required by the current affected-country frame. Uganda is not a medevac-only inclusion: its dashboard separates **5 local cases** from 15 imported cases. No other country has a repository series demonstrating active/ongoing reported transmission. A country with only a single imported, recovered medevac case would be excluded.

For each country and metric, `r = reported / true` is the reporting rate, `u = 1-r` the underreporting rate, and `f = 1/r` the underreporting factor.

## Benchmark and distribution calculation

The only external information used is a high-level species-matched severity benchmark, not current-outbreak counts. The 2007–08 Uganda Bundibugyo investigation reported 39 deaths among 116 confirmed/probable cases (34%); its acute-specimen-confirmed subset reported 17 deaths among 43 cases (40%). I use their midpoint, **37%**, as a deliberately uncertain applied benchmark, not as an assumption that current true CFR is exactly 37%: [Wamala et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article) and [MacNeil et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article). The latter cautions that observed proportions can depend on which cases surveillance detects, so CFR is used only as a relative-ascertainment signal.

For transparency, I elicited one logit-normal distribution for each reporting rate:

`logit(r) ~ Normal(logit(m), sigma^2)`.

The reported 5th, 25th, 50th, 75th, and 95th percentiles use Normal z values -1.644854, -0.674490, 0, +0.674490, and +1.644854. I then transform the same draw distribution: the lower (upper) quantile of `u` and `f` is derived from the upper (lower) quantile of `r`. This avoids incoherent separately elicited rows.

## Evidence synthesis and selected distributions

### DRC — anchor 2026-08-09

**CFR signal (cases relative to deaths).** Observed CFR is `2,011 / 4,381 = 0.4590` (45.9%). Under the 37% applied benchmark, the relative reporting relation is `r_cases / r_deaths = 0.370 / 0.4590 = 0.806`. I set the death median at 0.750 and apply that relation: `0.750 × 0.806 = 0.605`. Thus the selected case median is **0.605**. At these medians, the corrected-CFR check is `(2,011 / 0.750) / (4,381 / 0.605) = 0.370`.

**Measured count-flow signals.** The latest row that contains the DRC operational queues is 2026-08-05: 4,053 cases, 1,850 deaths, 694 in isolation, and 14,673 under investigation. The investigation queue is `14,673 / 4,053 = 3.62` times the confirmed-case total. It is not added to cases because entries can subsequently be ruled out, duplicate, or resolved, but it supports lower case reporting and a wide case interval. Count harmonization is also visible: the 2026-08-07 fallback record (3,636 cases, 1,551 deaths) is below the preceding reported cumulative values, before the series returns to 4,209/1,916 on 2026-08-08 and 4,381/2,011 on 2026-08-09. This is uncertainty about record reconciliation, not negative incidence.

**Unobserved channels.** The frozen counts-only DRC input has no community-death share, unsafe-burial measure, contact-follow-up completion/gap, turnaround/backlog measure, care-seeking/distrust/abscondment indicator, insecure-area coverage estimate, or independently matched case/death list. Such unmeasured channels can leave both nonfatal cases and deaths unrecorded; no numeric increment is fabricated from their absence. Their effect is represented by broad tails, with death reporting higher at the median than case reporting but still with a substantial low-reporting tail.

Selected distributions are **cases: `(m=0.605, sigma=0.700)`** and **deaths: `(m=0.750, sigma=0.750)`**. Their reporting-rate percentiles (5th, 25th, 50th, 75th, 95th) are respectively cases **0.326, 0.489, 0.605, 0.711, 0.829** and deaths **0.466, 0.644, 0.750, 0.833, 0.912**.

For context only, the median implied true totals are `4,381/0.605 = 7,241` cases and `2,011/0.750 = 2,681` deaths. The 90% reporting-rate limits imply 5,285–13,426 cases and 2,206–4,313 deaths. These are interpretations of the current undercount, not projected future totals.

### Uganda — anchor 2026-07-28

**CFR signal.** The observed CFR is `2 / 20 = 0.100` (10.0%), below the 34%–40% applied historical range. With only two reported deaths, differing case composition, and incomplete outcome comparability, it cannot validly be inverted to a reporting rate above 1. It therefore prevents a CFR-driven reduction in the case-reporting median rather than supplying a numeric correction.

**Measured surveillance signals.** The 2026-07-28 snapshot has `594 / 604 = 98.3%` verified alerts, `821 / 831 = 98.8%` contacts completing follow-up, zero active contacts, 2,482 persons tested, and 18 recorded recoveries plus 2 deaths. These count-flow measures support high, though not perfect, case ascertainment; deaths have a modestly higher reporting median because a fatal event is less likely to be absent from all alert/contact pathways.

**Unobserved channels.** The same small, stale snapshot does not contain a community-death or unsafe-burial measure, turnaround/backlog data, care-seeking/distrust/abscondment/access indicators, or an independent matched list. The 14-day gap between its anchor and forecast date is late-reporting risk, not permanent underreporting, so it widens tails only. The small local total (5) makes all direct completeness inference unstable.

Selected distributions are **cases: `(m=0.880, sigma=0.850)`** and **deaths: `(m=0.940, sigma=0.950)`**. Reporting-rate percentiles are cases **0.644, 0.805, 0.880, 0.929, 0.967** and deaths **0.767, 0.892, 0.940, 0.967, 0.987**. Median implied true totals are `20/0.880 = 22.7` cases and `2/0.940 = 2.13` deaths; 90% reporting-rate limits imply 20.7–31.0 cases and 2.03–2.61 deaths. Again, these are current-total interpretations, not forecasts.

## Output and self-check

Output: `forecasts/underreporting/2026-08-11_full.csv`.

- The CSV has the exact required header and 12 data rows: six per country (two metrics times three quantities); it has no horizon fields.
- All reporting rates are strictly in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least 1.
- For every country/metric, the rows derive from the same distribution: `u = 1-r` and `f = 1/r`, with interval bounds reversed for these decreasing transforms before rounding. For example, DRC cases use 90% reporting bounds 0.326 and 0.829, producing factor bounds `1/0.829 = 1.21` and `1/0.326 = 3.06`.
- Every output row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; rates are rounded to three decimals and factors to two. Cross-quantity identities hold within the required rounding.
- Country/metric differences are evidence-linked: the DRC CFR/queue/reconciliation pattern supports materially lower case reporting and broad uncertainty; Uganda’s alert/contact closure supports higher reporting; within each country deaths retain higher median reporting while unmeasured community-death capture is reflected in the interval.
