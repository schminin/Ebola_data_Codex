# Current underreporting nowcast — 15 September 2026

## Scope, anchors, and sources

This is a present-state nowcast of the **permanent ascertainment gap** at each country’s `anchor_date`: events that had occurred by then but will never enter the reported confirmed count. It is neither a forecast of future transmission/counts nor an estimate of ordinary reporting delay, testing backlog, or later count reconciliation. `forecast_date` is 2026-09-15; frozen issue time is 2026-09-15T00:49:06Z.

All current-outbreak totals and numerical signals are from the repository, not the web:

- **DRC — included.** `data/processed/DRC_numerical_data_daily.csv` ends 2026-09-12 at **7,200 confirmed cases** and **3,475 confirmed deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` identifies this official INSP fallback (SitRep 121, 12 September) and the same values. This is the DRC anchor.
- **Uganda — included as specified for this task.** The latest Uganda dashboard snapshot in `data/processed/uganda/numerical_data_uganda_cases.csv`, `..._numerical_values.csv`, and `..._metadata.json` is 2026-07-28: **20 confirmed cases** and **2 deaths**. It records 15 imported and five local cases, so it is not the excluded single-imported/recovered medevac-only pattern. This is the Uganda anchor.
- **Excluded countries.** France’s one imported case and Germany’s medical-evacuation cases do not meet the task’s affected-country scope and have no qualifying current national series. The WHO synthesis distinguishes them from the 15 imported plus five local Ugandan cases ([WHO DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)).

The mounted 8 September reasoning and CSV were used only as prior calibration checks. This run uses the newer DRC anchor and independently re-applies the method; no prior output was copied.

## Benchmark and transformation method

The applied, species-matched **reported-confirmed CFR comparator** is 34–40%, midpoint 37%: WHO reports about 40% among laboratory-confirmed cases in the 2007–08 Uganda event and about 34% among laboratory-confirmed cases in the 2012 DRC event ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). This is a directional relative-capture comparator, not an assumed true CFR or an absolute ascertainment study. CFR alone can be distorted by outcome and reporting delay and preferential severe-case detection, so it is not treated as a direct estimator of coverage ([Ghani et al., *BMJ*, 2015](https://www.bmj.com/content/350/bmj.h1115)).

For each country and metric, I elicited a reporting-rate distribution, `r = reported / true`, then transformed identical unrounded draws: `u = 1-r` and `f = 1/r`. Specifically,

`logit(r) ~ Normal(logit(m), sigma^2)`,

with percentile z values −1.644854, −0.674490, 0, +0.674490, +1.644854 for the 5th, 25th, 50th, 75th, and 95th percentiles. `m` synthesizes the direction of the evidence; `sigma` represents the unresolved absolute coverage because the frozen inputs contain no matched-list/capture–recapture or community-death ascertainment study. Thus all three CSV quantities are coherent monotone transforms, with `u` and `f` bounds reversed relative to `r`.

## Country × metric assessment

### DRC — anchor 2026-09-12 (7,200 cases; 3,475 deaths)

**CFR/relative-capture signal.** Observed confirmed CFR is `3,475 / 7,200 = 0.482639` (48.3%). Relative to the applied 37% midpoint, `r_cases / r_deaths ≈ 0.370000 / 0.482639 = 0.766906`. This elevated apparent CFR is consistent with case capture below death capture, but does not identify either level. The selected medians are `r_cases=0.510` and `r_deaths=0.670`; their ratio is `0.510/0.670=0.761194`, and their corrected-CFR cross-check is `0.482639 × 0.510/0.670 = 0.367306` (36.7%), close to the comparator midpoint.

**Repository surveillance signals.** Latest isolation stock is `923 / 7,200 = 0.128194` (12.8%), a material live detection/confirmation burden. The last available investigation queue is dated 2026-08-05, not the anchor: `14,673 / 4,053 = 3.620` people under investigation per confirmed case. It supports a broad low-case-capture tail but is not added to true cases because alerts may be noncases or duplicates. In the last seven days, reported totals rose by `7,200−6,604=596` cases and `3,475−3,175=300` deaths, `300/596=0.503356`; persistent severity does not resolve permanent coverage.

**Access, follow-up, confirmation, and deaths.** The current repository contains no DRC contact-list/follow-up fraction, community-death/unsafe-burial share, testing denominator, or usable current confirmation-backlog fraction, so no numeric correction is invented. WHO reports initial detection delay, community deaths, unsafe-burial concern, insecurity restricting surveillance-team movement, and constraints on sample transport ([WHO DON602](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)). More recent WHO reporting says part of observed growth reflects strengthened surveillance, testing, diagnostic capacity, and reconciliation of previously unreported data ([WHO DON617](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617)); those backlog/reconciliation components are explicitly excluded from the permanent-uncount numerator and widen uncertainty rather than increase the factor. Fatal events are generally more visible to surveillance, motivating higher central death than case capture, while the unmeasured community-death/burial/access signals retain a low-capture death tail.

**Combination.** Cases: `m=0.510`, `sigma=0.980`; deaths: `m=0.670`, `sigma=1.020`. Case `r` (5th, 25th, 50th, 75th, 95th) is `0.171938, 0.349555, 0.510000, 0.668411, 0.839156`; death `r` is `0.274967, 0.505051, 0.670000, 0.801575, 0.915749`. For context only, implied median true totals are `7,200/0.510=14,118` cases and `3,475/0.670=5,187` deaths. These are not future counts.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** Observed confirmed CFR is `2/20=0.100` (10.0%). With just two deaths and five local cases, applying the 34–40% comparator algebraically would imply reporting above one; it therefore supplies no usable completeness correction and is not used to infer perfect capture.

**Repository surveillance signals.** At the anchor, verified alerts were `594/604=0.983444` (98.3%), completed contact follow-up was `821/831=0.987967` (98.8%), active contacts under follow-up were zero, and 3,525 persons had been tested. These point to higher capture than DRC. The 15 imported plus five local cases justify inclusion under the requested scope. WHO’s contemporary summary similarly describes imported and secondary linked cases and no documented community transmission at that time ([WHO DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)); it is contextual only, not a substitute for the frozen input totals.

**Residual gaps.** The dashboard snapshot is `2026-09-15−2026-07-28=49` days old. It contains no community-death/unsafe-burial share, missed-contact fraction after close-out, confirmation-backlog fraction, care-seeking/abscondment measure, or independent ascertainment study. The small denominators make CFR non-informative. These omissions create a low-rate tail—larger for cases—without counting potential later dashboard updates as permanent missed cases.

**Combination.** Cases: `m=0.850`, `sigma=1.100`; deaths: `m=0.900`, `sigma=1.100`. Case `r` percentiles are `0.481324, 0.729613, 0.850000, 0.922481, 0.971912`; death `r` percentiles are `0.595774, 0.810811, 0.900000, 0.949749, 0.982129`. For context only, median implied true totals are `20/0.850=23.5` cases and `2/0.900=2.22` deaths.

## Output and self-check

Output: `forecasts/underreporting/2026-09-15_full.csv`.

- Header exactly matches the requested schema; 12 rows are present, six per country; there are no horizon columns.
- Before display rounding, every `r` is in `(0,1]`, every `u` in `[0,1)`, and every `f≥1`; neither country assumes perfect capture.
- Cross-quantity coherence comes from the same draws. Example: DRC-case reporting 90% bounds `0.171938, 0.839156` yield factor bounds `1/0.839156=1.191673`, `1/0.171938=5.816036`, and underreporting bounds `1−0.839156=0.160844`, `1−0.171938=0.828062`. Printed values retain this within requested rounding.
- For every row, `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`. The lower DRC case capture is justified by CFR imbalance, queue, access and confirmation signals; death capture is higher but uncertain. Uganda’s stronger alert/contact indicators justify higher central capture; small, stale data justify its remaining uncertainty.
