# Current underreporting nowcast — 1 September 2026 (v2)

## Scope, frozen-data anchors, and definitions

This is a present-state nowcast of the **permanent ascertainment gap**: the share of cases or deaths existing by the anchor that will never enter the reported confirmed total. It is not a forecast of future transmission or counts, and it excludes ordinary reporting delay that will subsequently be backfilled. `forecast_date` is 2026-09-01 and the frozen issue time is 2026-09-01T16:01:42Z.

The pre-mounted `reasoning/2026-09-01_underreporting-full.md` and `prior_forecasts/underreporting/2026-09-01_full.csv` were treated as prior calibration only. This v2 uses the current processed series and does not copy the prior output. The original reasoning file is read-only, so this versioned note preserves it.

- **DRC — included.** `data/processed/DRC_numerical_data_daily.csv` records **6,100 confirmed cases** and **2,950 confirmed deaths** on **2026-08-30**. `data/processed/DRC_numerical_data_daily_metadata.json` identifies both as the latest official series endpoints on that same date. This is the DRC `anchor_date`.
- **Uganda — included.** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot, **2026-07-28**, as **20 confirmed cases** and **2 deaths**. It records 15 imported and five local cases, so it is not a single imported/recovered medical-evacuation-only event. This is the Uganda `anchor_date`.
- **Excluded.** No repository numerical series establishes ongoing reported transmission in another country. France's one imported medical-evacuation case is outside the requested scope; WHO describes the contemporaneous cross-border event as one imported French case and Uganda as 15 imported plus five secondary cases ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)).

For all country-metric pairs, `r = reported / true` is the reporting rate, `u = 1 - r` is the underreporting rate, and `f = 1 / r` is the underreporting factor.

## Evidence and method

Current totals and every numerical surveillance signal below are from the repository. External material supplies high-level public-health context and a historical severity comparator only, never a current total.

### Applied benchmark, rationale, and transform

The deliberately broad, species-matched historical **reported CFR comparator** is 34–40%, midpoint 37%: WHO reports an approximately 40% CFR among laboratory-confirmed cases in the 2007–08 Uganda outbreak and approximately 34% among laboratory-confirmed cases in the 2012 DRC outbreak ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). This is a setting- and ascertainment-dependent reported quantity, not an assumed true CFR. It is used only as a directional relative-capture check; CFR estimates can be distorted by reporting delays and outcome-correlated ascertainment ([Ghani et al., *BMJ*, 2015](https://www.bmj.com/content/350/bmj.h1115)).

For each country-metric, one reporting-rate distribution was elicited rather than independently choosing the three CSV quantities:

`logit(r) ~ Normal(logit(m), sigma^2)`.

I evaluated `r` at Normal quantiles −1.644854, −0.674490, 0, +0.674490, and +1.644854 (5th, 25th, 50th, 75th, and 95th percentiles). `u` and `f` are direct transforms of those unrounded draws, so their bound order reverses relative to `r`. The medians combine the directional signals; `sigma` incorporates the absence of an independent matched-list/capture–recapture study and unresolved reporting coverage.

## Country and metric synthesis

### DRC — anchor 2026-08-30 (6,100 cases; 2,950 deaths)

**CFR / relative case capture.** The observed confirmed CFR is `2,950 / 6,100 = 0.483607` (48.4%). Relative to the 37% comparator midpoint, the directional relative-capture check is `r_cases / r_deaths = 0.370000 / 0.483607 = 0.765424`: apparent confirmed severity is elevated, consistent with poorer case capture than death capture if the comparator is informative. The selected medians, `r_cases = 0.520` and `r_deaths = 0.680`, give `0.520 / 0.680 = 0.764706`; their corrected-CFR cross-check is `0.483607 × 0.520 / 0.680 = 0.369817` (37.0%). This does not identify absolute completeness and does not override the surveillance evidence.

**Community deaths, access, and confirmation.** WHO reported that laboratory confirmation and case detection were constrained by personnel, logistics, and insecurity; many cases were unlinked, and community acceptance and safe-burial capacity remained challenging ([WHO WER 101(25)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-25)). The later WHO synthesis says reported counts underestimate true burden and describes insecurity/displacement as impeding response activities ([WHO WER 101(33)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)). These signals lower case capture, and give death capture a material low-rate tail: fatal events are more likely to generate alerts, but community deaths and burial/access gaps mean some deaths can remain permanently unregistered. No source supplies a defensible current community-death or unsafe-burial percentage, so no numerical fraction is mechanically added.

**Repository queue and count-flow signals.** The last fully populated investigation queue is 2026-08-05: `14,673 / 4,053 = 3.620` people under investigation per confirmed case. This large unresolved signal supports a low case-capture tail but is not added to the true total because alerts can be noncases or duplicates. On the anchor, the isolation stock is `814 / 6,100 = 0.133` (13.3%). Over 20–30 August reported totals rose by 725 cases and 393 deaths (`393 / 725 = 54.2%`); WHO notes that newly reported confirmed cases/deaths may reflect sample backlog, so this supports reporting instability but is not treated as permanent undercount ([WHO DON606](https://www.who.int/southeastasia/outbreaks-and-emergencies/disease-outbreak-news/item/2026-DON606)).

**Combination.** Cases: `m = 0.520, sigma = 0.960`; deaths: `m = 0.680, sigma = 1.000`. The lower case median represents the CFR imbalance, queue, late/severe detection, and access barriers. The higher death median reflects greater visibility of fatal events, while documented community-death/burial constraints prevent either high certainty or near-perfect death capture.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.182572, 0.361821, 0.520000, 0.674268, 0.840117.
- Deaths `r` percentiles: 0.290887, 0.519810, 0.680000, 0.806630, 0.916722.

For context only, median implied true totals are `6,100 / 0.520 = 11,731` cases and `2,950 / 0.680 = 4,338` deaths. The 90% reporting limits imply 7,261–33,411 true cases and 3,218–10,142 true deaths. These interpret permanent undercount as of the anchor, not future counts.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** The reported CFR is `2 / 20 = 0.100` (10.0%), below the 34–40% historical comparator. With only two deaths and five local cases, using the comparator algebraically would require reporting above one, so it is not used to infer either a deficit or perfect capture. It shows instead that the small outcome denominator cannot estimate completeness.

**Measured surveillance signals.** At the 28 July repository snapshot, alerts verified were `594 / 604 = 98.3%`; contacts completing follow-up were `821 / 831 = 98.8%`; active contacts under follow-up were zero; and 3,525 persons had been tested. These support high but imperfect case/death capture. WHO reported that Uganda’s cases were imported or secondary infections linked to them, with no documented community transmission ([WHO WER 101(25)](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-25)); this is why it remains included but is materially different from DRC.

**Residual gaps.** The repository contains no community-death/unsafe-burial proportion, confirmation-backlog measure, care-seeking/abscondment measure, or independent ascertainment study. The dashboard data are 35 days older than the forecast date and all outcome counts are very small. These gaps create a lower reporting-rate tail, particularly for cases, but do not justify treating later routine reporting as permanent loss or setting `r = 1.0`.

**Combination.** Cases: `m = 0.870, sigma = 1.050`; deaths: `m = 0.910, sigma = 1.050`. Deaths receive a slightly higher central capture because fatal events are more likely to produce an alert. The stale snapshot and lack of direct completeness measurement keep both intervals broad despite the strong completion indicators.

- Cases `r` percentiles (5th, 25th, 50th, 75th, 95th): 0.543356, 0.767232, 0.870000, 0.931450, 0.974120.
- Deaths `r` percentiles: 0.642571, 0.832775, 0.910000, 0.953551, 0.982719.

For context only, median implied true totals are `20 / 0.870 = 23.0` cases and `2 / 0.910 = 2.20` deaths. The 90% reporting limits imply 20.5–36.8 true cases and 2.03–3.11 true deaths. These are permanent-undercount interpretations as of the anchor, not future counts.

## Output and self-check

Output: `forecasts/underreporting/2026-09-01_full_v2.csv`.

- Exact requested header; 12 data rows, six per country; no `horizon` or `days_from_anchor` columns.
- All unrounded reporting-rate quantiles are strictly in `(0,1]`; all underreporting-rate quantiles are in `[0,1)`; every factor is at least 1.
- Cross-quantity coherence is calculated from the unrounded distributions: `u = 1-r` and `f = 1/r`, with bounds reversed for decreasing transforms. Example: DRC cases has `r` 90% limits 0.182572 and 0.840117, hence factor limits `1/0.840117 = 1.190310` and `1/0.182572 = 5.477285`.
- Each row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. Rates are printed to three decimal places and factors to two, which preserves transform coherence to rounding. There are six rows per country and case/death distinctions are justified by the data above.
