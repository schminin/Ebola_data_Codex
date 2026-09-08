# Current underreporting nowcast — 8 September 2026

## Scope, definitions, and frozen-data anchors

This is a present-state nowcast of the **permanent ascertainment gap**: cases or deaths that existed by the anchor but will never enter the reported confirmed total.  It is not a forecast of future transmission, outcomes, regimes, spillover, or counts.  In particular, it does not turn ordinary data-reporting delay or later sample-backlog reconciliation into permanent underreporting. `forecast_date` is 2026-09-08; the supplied frozen issue time is 2026-09-08T00:39:10Z.

For every country-metric pair, `r = reported / true` is the reporting rate, `u = 1 - r` is the underreporting rate, and `f = 1 / r` is the underreporting factor.  The CSV contains rate/factor estimates, not corrected counts.

- **DRC — included.** `data/processed/DRC_numerical_data_daily.csv` has its latest observation on **2026-09-05**: **6,604 confirmed cases** and **3,175 confirmed deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` independently identifies that date and those values as the endpoints of the official INSP-derived confirmed-case and confirmed-death series. This is the DRC `anchor_date`.
- **Uganda — included.** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot as **2026-07-28**, with **20 confirmed cases** and **2 deaths**. It includes 15 imported and five local cases, therefore is not a single imported/recovered medevac-only event. This is the Uganda `anchor_date`.
- **Excluded countries.** France's sole imported case and the Germany medical evacuations are not countries with ongoing reported transmission and have no qualifying current repository series. WHO's outbreak synthesis likewise distinguishes the 15 imported plus five secondary Ugandan cases from the one French imported case ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)).

The mounted 2026-09-01 reasoning/forecast were read as prior calibration only. They were not copied; this run re-anchors to the newer DRC series endpoint and re-elicits the distributions below from the current frozen inputs.

## Evidence, benchmark, and calculation rule

All current-outbreak totals and numerical surveillance signals below come from the repository. External sources are used only for a high-level historical comparator, documentation of surveillance limitations, and method cautions—not for current count inputs.

### Applied benchmark

The species-matched historical **reported-confirmed CFR comparator** is 34–40%, with midpoint 37%: WHO reports about 40% among laboratory-confirmed cases in the 2007–08 Uganda event and about 34% among laboratory-confirmed cases in the 2012 DRC event ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). This is a reported, setting-specific comparator, not an assumed true CFR. It is used only as a directional relative-capture check. A cumulative observed CFR can be biased by outcome timing, reporting delay, and preferential detection of severe cases; these reasons make it unsuitable as a stand-alone completeness estimator ([Ghani et al., *BMJ*, 2015](https://www.bmj.com/content/350/bmj.h1115)).

For each country and metric, I elicited one reporting-rate distribution and transformed the same unrounded draws:

`logit(r) ~ Normal(logit(m), sigma^2)`.

The 5th, 25th, 50th, 75th, and 95th percentiles use Normal quantiles −1.644854, −0.674490, 0, +0.674490, and +1.644854. `u=1-r` and `f=1/r` are calculated from those draws, so their bounds reverse relative to the reporting-rate bounds. The median `m` integrates the directional signals below; `sigma` represents the unresolved absolute coverage after explicitly declining to use a non-existent current matched-list, capture–recapture, serosurvey, community-death, or definitive backlog estimate as if it were available.

## Country-by-metric synthesis

### DRC — anchor 2026-09-05 (6,604 cases; 3,175 deaths)

**Observed CFR and relative capture.** The reported confirmed CFR is `3,175 / 6,604 = 0.480769` (48.1%). Against the 37% comparator midpoint, the directional relative-capture check is `r_cases / r_deaths ≈ 0.370000 / 0.480769 = 0.769231`: a high apparent CFR is consistent with case capture below death capture if the comparator is informative. The elicited medians are `r_cases = 0.510` and `r_deaths = 0.670`; their ratio is `0.510 / 0.670 = 0.761194`, and their corrected-CFR cross-check is `0.480769 × 0.510 / 0.670 = 0.365959` (36.6%), close to the applied 37% comparator. This is a calibration check only, not causal identification of either absolute rate.

**Repository surveillance signals.** The last row with an investigation queue is 2026-08-05: `14,673 / 4,053 = 3.620` people under investigation per confirmed case; it supports a substantial low-case-capture tail but is not added to the total because alerts may be noncases or duplicates. The latest isolation stock is `851 / 6,604 = 0.128861` (12.9%), showing a material live detection/confirmation burden. During 25 August–5 September, reported totals increased by `6,604 − 5,713 = 891` cases and `3,175 − 2,744 = 431` deaths; `431 / 891 = 0.483726`. This continuing high reported severity does not resolve permanent ascertainment.

**Contact, confirmation, access, and death-capture signals.** The current repository contains no DRC contact-list/follow-up fraction, community-death or unsafe-burial share, testing denominator, or usable current confirmation-backlog fraction. I do not invent numerical corrections for those missing fields. Directionally, WHO documents severe constraints in laboratory confirmation and case detection, incomplete allocation/linkage of some confirmed cases, many unlinked cases, and barriers to community acceptance and safe burial ([WHO WER 101(25)](https://www.who.int/publications/journals/weekly-epidemiological-record/WER101-25)); WHO also notes that newly reported confirmed cases and deaths can be a sample backlog ([WHO DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)). The first set lowers plausible permanent case/death capture, especially cases; the latter is excluded from the permanent-uncount numerator and broadens uncertainty rather than raising the factor. Insecurity and displacement are additionally documented as impeding response activities ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). Fatal events are generally more visible to surveillance than milder cases, hence the higher death median, but the community/burial/access signal leaves a substantial low-death-capture tail.

**Combination.** Cases: `m = 0.510`, `sigma = 0.980`; deaths: `m = 0.670`, `sigma = 1.020`. The case median reflects the CFR imbalance, large unresolved queue, late/severe detection, and access/insecurity signals. The death median is higher because fatal events are more likely to generate an alert, while unmeasured community-death and burial barriers prevent high certainty.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.171938, 0.349555, 0.510000, 0.668411, 0.839156.
- Deaths `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.274967, 0.505051, 0.670000, 0.801575, 0.915749.

For context only, median implied true totals are `6,604 / 0.510 = 12,949` cases and `3,175 / 0.670 = 4,739` deaths. The 90% reporting limits correspond to 7,870–38,409 true cases and 3,467–11,547 true deaths, respectively. They are not forecasts of later totals.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** The reported CFR is `2 / 20 = 0.100` (10.0%). With two deaths and five local cases, applying the 34–40% comparator algebraically would require reporting above one; it cannot estimate a completeness deficit and is deliberately not used to infer perfect capture.

**Repository surveillance signals.** On the anchor, verified alerts were `594 / 604 = 0.983444` (98.3%); completed contact follow-up was `821 / 831 = 0.987967` (98.8%); active contacts under follow-up were zero; and 3,525 persons had been tested. These support high case and death capture, particularly compared with DRC. The 15 imported plus five local cases show that Uganda is not the excluded medevac-only pattern. WHO also describes these as imported or secondary linked cases, with no documented community transmission in its contemporaneous summary ([WHO DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)); that is contextual support for the differentiated high-capture assessment, not a substitute for the frozen repository totals.

**Residual gaps.** The snapshot is `2026-09-08 − 2026-07-28 = 42` days old. There is no repository community-death/unsafe-burial share, missed-contact fraction after close-out, confirmation-backlog fraction, care-seeking/abscondment measure, or independent ascertainment study. The small denominators (20 cases, two deaths) mean the reported CFR cannot constrain coverage. These omissions create a low-rate tail—larger for cases—without treating possible late dashboard updates as permanent missed cases or setting either rate to 1.0.

**Combination.** Cases: `m = 0.850`, `sigma = 1.100`; deaths: `m = 0.900`, `sigma = 1.100`. The medians encode the two 98%-range surveillance-completion measures, with a downward allowance for unobserved community/care-seeking capture and the stale snapshot. Deaths receive a slightly higher central capture for event visibility, but their wide uncertainty acknowledges only two reported deaths.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.481324, 0.729613, 0.850000, 0.922481, 0.971912.
- Deaths `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.595774, 0.810811, 0.900000, 0.949749, 0.982129.

For context only, median implied true totals are `20 / 0.850 = 23.5` cases and `2 / 0.900 = 2.22` deaths. The 90% reporting limits correspond to 20.6–41.6 true cases and 2.04–3.36 true deaths. These reflect permanent ascertainment at the anchor, not a future-incidence forecast.

## Output and self-check

Output: `forecasts/underreporting/2026-09-08_full.csv`.

- The header exactly matches the requested schema; there are 12 rows, six per country, with no horizon columns.
- All unrounded reporting quantiles are in `(0,1]`; all unrounded underreporting quantiles are in `[0,1)`; all factors are at least one. No rate assumes perfect capture.
- Cross-quantity coherence is direct from the same unrounded draws. For example, DRC-case reporting 90% limits are 0.171938 and 0.839156, yielding factor 90% limits `1 / 0.839156 = 1.191673` and `1 / 0.171938 = 5.816036`, and underreporting 90% limits `1 − 0.839156 = 0.160844` and `1 − 0.171938 = 0.828062`.
- Each row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`. Rates are printed to three decimals and factors to two; the three quantities retain transform coherence within that requested rounding.
- The lower DRC case capture versus death capture follows the observed-CFR imbalance, queue, confirmation, insecurity, and access signals. Uganda's higher central capture follows its measured alert/contact completion, while its stale, small snapshot produces uncertainty rather than a claim of complete ascertainment.
