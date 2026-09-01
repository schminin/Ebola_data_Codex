# Current underreporting nowcast — 1 September 2026

## Scope, frozen-data anchors, and definitions

This is a present-state nowcast of the **permanent ascertainment gap**: the share of cases or deaths existing by the anchor date that will never enter the reported confirmed total. It is neither a forecast of future transmission/counts nor an adjustment for ordinary late reporting and subsequent backfill. `forecast_date` is 2026-09-01 and the frozen issue time is 2026-09-01T00:41:05Z.

The prior `reasoning/2026-08-25_underreporting-full.md` and `prior_forecasts/underreporting/2026-08-25_full.csv` were used only as previous-calibration context; no prior output was copied.

- **DRC — included.** `data/processed/DRC_numerical_data_daily.csv` has an internally paired cumulative observation on **2026-08-28** of **5,945 confirmed cases** and **2,862 confirmed deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the upstream official case and death series endpoints as the same date and values. This is the DRC `anchor_date`.
- **Uganda — included.** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest available dashboard snapshot, **2026-07-28**, as **20 confirmed cases** and **2 deaths**. It records 15 imported and five local cases, so Uganda is not a single recovered medevac-only inclusion. This is the Uganda `anchor_date`.
- **Excluded.** No repository numerical series establishes ongoing reported transmission in another country. France's one imported medical-evacuation case in WHO context is outside the requested country scope; WHO describes it as a returning clinician, rather than local transmission ([WHO DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612)).

The DRC rows dated after 2026-08-28 are not used: 29–30 August contain implausible partial/fallback values that conflict with the source-specific metadata and the cumulative series. They are extraction artifacts for this frozen dataset, not evidence that the national cumulative total declined.

For every country and metric, `r = reported / true` is the reporting rate, `u = 1 - r` is the underreporting rate, and `f = 1 / r` is the underreporting factor.

## Evidence and method

Current outbreak totals and all numerical surveillance signals below come from the repository only. External material is used only for high-level epidemiological context and a historical severity comparator, never for current totals.

### Applied benchmark and transform

The deliberately broad, species-matched historical **reported CFR comparator** is 34–40%, with midpoint 37%: the 2007–08 Uganda investigation reported 39 deaths among 116 confirmed/probable cases (34%), while WHO's 2026 historical synthesis reports an approximately 40% CFR among laboratory-confirmed cases. These are ascertainment- and setting-dependent reported quantities, so they are a directional cross-check, not a true-CFR assumption ([Wamala et al., *Emerging Infectious Diseases*, 2010](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article); [WHO WER 101(33), 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). The general direction is also epidemiologically appropriate: preferential ascertainment of severe illness can elevate an apparent CFR when less severe cases are missed ([Ghani et al., *BMJ*, 2015](https://www.bmj.com/content/350/bmj.h1115)).

For each country-metric I elicited one distribution, rather than independently eliciting the three CSV quantities:

`logit(r) ~ Normal(logit(m), sigma^2)`.

I evaluated `r` at Normal quantiles -1.644854, -0.674490, 0, +0.674490 and +1.644854 (5th, 25th, 50th, 75th and 95th percentiles). `u` and `f` are calculated from the same unrounded draws and therefore reverse their bounds relative to `r`. The chosen `m` sets the central synthesis; `sigma` reflects evidence gaps, including unavailable direct capture–recapture or matched-list estimates.

## Country and metric synthesis

### DRC — anchor 2026-08-28 (5,945 cases; 2,862 deaths)

**CFR / relative case capture.** The observed confirmed CFR is `2,862 / 5,945 = 0.481413` (48.1%). Relative to the applied 37% comparator midpoint, `r_cases / r_deaths = 0.370000 / 0.481413 = 0.768571` directionally indicates lower case capture than death capture. The selected medians, `r_cases = 0.520` and `r_deaths = 0.680`, have ratio `0.520 / 0.680 = 0.764706`; their corrected-CFR cross-check is `0.481413 × 0.520 / 0.680 = 0.368139` (36.8%). This use of CFR does not identify the absolute reporting rates and is not allowed to outweigh the other signals.

**Community-death, access and surveillance signals.** WHO reported widespread community transmission, with nearly half of daily new confirmed cases detected as deaths, and attributed late detection to geographic spread, insufficient surveillance personnel, lack of community trust and bed capacity, and insecurity. It also reported ongoing inability to meet demand for prompt safe and dignified burials ([WHO WER 101(30), 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-30)). These jointly pull case capture downward and give death capture a material low-rate tail: deaths are more likely to produce alerts, but community deaths and burial constraints leave some deaths permanently unregistered. The source gives no directly usable community-death or unsafe-burial percentage, so none is mechanically added.

**Repository count-flow / harmonization signals.** The last available investigation queue is 2026-08-04: `13,393 / 3,973 = 3.371` people under investigation per confirmed case, a large unresolved signal supporting a low case-capture tail but not an addition to true cases because alerts can be noncases or duplicated. The latest isolation stock is `896 / 5,945 = 0.151` (15.1%) on the anchor. From the prior paired official endpoint of 2026-08-20 to the anchor, confirmed totals rose by 570 cases and 305 deaths (`305 / 570 = 53.5%`); this is consistent with substantial late/severe detection and count-flow instability, but no portion is declared permanent uncounted. The malformed fallback rows widen uncertainty rather than alter totals.

**Combination.** Cases: `m = 0.520, sigma = 0.960`; deaths: `m = 0.680, sigma = 1.000`. The lower case median and comparable broad uncertainty represent the CFR imbalance, investigation queue, late detection and access barriers. The higher death median reflects greater visibility of fatal events, while the documented community-death/burial constraints prevent a narrow or near-perfect death-capture distribution.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.182572, 0.361821, 0.520000, 0.674268, 0.840117.
- Deaths `r` percentiles: 0.290887, 0.519810, 0.680000, 0.806630, 0.916722.

For context only, the median implied true totals are `5,945 / 0.520 = 11,433` cases and `2,862 / 0.680 = 4,209` deaths. The 90% reporting limits imply 7,077–32,563 true cases and 3,122–9,840 true deaths. These are permanent-undercount interpretations as of the anchor, not future counts.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** The reported CFR is `2 / 20 = 0.100` (10.0%), below the 34–40% historical comparator. With only two deaths and five local cases, using the comparator algebraically would require a reporting rate above one; it is therefore not used to increase capture or to infer a deficit. It chiefly demonstrates that this small denominator cannot estimate completeness.

**Measured surveillance signals.** At the 28 July repository snapshot, alerts verified were `594 / 604 = 98.3%`; contacts completing 21-day follow-up were `821 / 831 = 98.8%`; active contacts under follow-up were zero; and 3,525 persons had been tested. Together with five reported local secondary cases and WHO's contemporaneous description of imported plus secondary transmission but no documented community transmission, these support high but imperfect capture ([WHO DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612)).

**Residual gaps and age of evidence.** The repository gives no community-death/unsafe-burial fraction, testing-delay or backlog measure, care-seeking/abscondment measure, or independent matched-list estimate. The snapshot is 35 days before the forecast date, and the outcome denominators are tiny. Those gaps broaden the lower reporting-rate tails (especially cases); they do not justify treating late reporting as permanent loss or setting `r = 1.0`.

**Combination.** Cases: `m = 0.870, sigma = 1.050`; deaths: `m = 0.910, sigma = 1.050`. Deaths receive slightly higher central capture because fatal events are more likely to be alerted, while the stale snapshot and absence of direct death ascertainment prevent a narrow interval. The sigma is wider than the prior calibration because no country data newer than 28 July are available.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.543356, 0.767232, 0.870000, 0.931450, 0.974120.
- Deaths `r` percentiles: 0.642571, 0.832775, 0.910000, 0.953551, 0.982719.

For context only, median implied true totals are `20 / 0.870 = 23.0` cases and `2 / 0.910 = 2.20` deaths. The 90% reporting limits imply 20.5–36.8 true cases and 2.03–3.11 true deaths. These are current permanent-undercount interpretations as of the anchor, not future counts.

## Output and self-check

Output: `forecasts/underreporting/2026-09-01_full.csv`.

- Exact requested header; 12 data rows, six per country; no horizon or days-from-anchor columns.
- All unrounded `r` quantiles are strictly in `(0,1]`, all `u` quantiles are in `[0,1)`, and all `f` quantiles are at least 1.
- Cross-quantity coherence is generated from the unrounded distributions: `u = 1-r`, `f = 1/r`, with bounds reversed for the decreasing transforms. For example, DRC case `r` 90% bounds 0.182572 and 0.840117 yield factor bounds `1/0.840117 = 1.190310` and `1/0.182572 = 5.477285`.
- Each row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. Rates are printed to three decimal places and factors to two, so the three quantities agree within rounding.
- Country and metric differences are evidence-linked: DRC's elevated apparent CFR, high unresolved-alert signal, late-death detection, access and burial constraints support lower and more uncertain capture; Uganda's high alert verification and contact completion support higher capture, while tiny/stale denominators and no direct completeness study keep a meaningful lower tail.
