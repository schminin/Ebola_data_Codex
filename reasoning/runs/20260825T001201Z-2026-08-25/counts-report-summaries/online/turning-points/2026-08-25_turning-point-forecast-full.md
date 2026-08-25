# Turning-point forecast: Bundibugyo Ebola outbreak

Forecast date: 2026-08-25  
Issue time: 2026-08-25T00:24:36Z  
Task: turning-points; execution mode: online; data setting: counts-report-summaries  
Frozen source commit: `ba6be5703853bc3ad61de0b043758df6e326a461`

## Scope and interpretation

The CSV estimates the probability that the *shape* of the reported curve changes at each weekly endpoint, not the future count level. Events are mutually exclusive at each endpoint: `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`; `any_substantial_change` is the sum of the latter three. Each horizon is an endpoint comparison with the anchor, so probabilities are not cumulative and are not required to be monotone.

The task specifies DRC and Uganda as the current cross-border forecast set, so both are retained. The newest in-repository spread summary and WHO's 1 August Disease Outbreak News state that Uganda's outbreak was formally declared over on 28 July 2026, after no new locally transmitted case; Uganda is therefore treated here as a silent, contained post-closure chain, with `reacceleration` meaning renewed reported transmission/reintroduction. This is a scope exception to a strict “currently active only” filter and is called out so that the Uganda probabilities are not read as evidence of ongoing transmission. No other country is included: France's single imported case was recovered with no secondary transmission in the source summaries and is excluded as a single imported/recovered episode; South Kivu is not a country and is not separately forecast. DRC is active and ongoing; contained-but-not-closed DRC transmission remains in scope.

## Data sources and source dates

Outbreak numbers come only from the repository:

* [DRC daily numerical series](../data/processed/DRC_numerical_data_daily.csv), inspected 2026-08-25. Its metadata points to the INRB-UMIE processed national case and death series ([cases raw series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [deaths raw series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv)) and to the INSP report for the 2026-08-22 fallback ([INSP SitRep 100](https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/), report date 2026-08-22).
* [Uganda case series](../data/processed/uganda/numerical_data_uganda_cases.csv), [Uganda numerical snapshot](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [Uganda metadata](../data/processed/uganda/numerical_data_uganda_metadata.json), inspected 2026-08-25. The complete dashboard snapshot is dated 2026-07-28.
* Qualitative summaries read: [context](../data/context-summaries/context_summary.json), [spread](../data/spread-summaries/spread_summary.json), [NPI](../data/npi-summaries/npi_summary.json), and [pharma](../data/pharma-summaries/pharma_summary.json), with the newest report histories through 2026-08-22/23. The spread summary records DRC cases through 2026-08-22 and Uganda's formal closure on 2026-07-28. The WHO source reviewed for this closure and high-level cross-border context is [Disease Outbreak News DON614, 1 August 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614); the 16 July countdown notice is [WHO Africa, 16 July 2026](https://www.afro.who.int/countries/uganda/news/uganda-begins-countdown-end-ebola-outbreak).
* The prior solution [2026-08-12_full.csv](../prior_forecasts/turning_points/2026-08-12_full.csv) was used only as a calibration/comparison reference; its probabilities were not copied.

No operational biological or clinical material was used. No persistent calculation script was needed; arithmetic checks were run with an inline read-only Python command against the repository CSVs.

## Reporting cadence and horizons

The newest INSP report in the summaries is for the reporting day ending 2026-08-22, with the source history showing daily reporting through Saturday. Following the task's Sunday week-ending convention, the next four point-in-time horizons are:

| Horizon | Horizon date | From forecast date |
|---|---:|---:|
| +1 | 2026-08-30 | 5 days |
| +2 | 2026-09-06 | 12 days |
| +3 | 2026-09-13 | 19 days |
| +4 | 2026-09-20 | 26 days |

`days_from_anchor` is computed separately by metric because the latest reliable case and death observations do not land on the same date.

## Anchors and quantitative read

### Democratic Republic of the Congo

* Cases: anchor 5,458 cumulative confirmed reported cases on 2026-08-21. The 2026-08-22 row in the processed file is a fallback with 2,642 cases and 2,065 deaths, lower than the preceding cumulative series and missing the other fields; it is treated as a reporting/extraction artifact, not a biological reversal. The latest qualitative summary still records new DRC confirmations through 2026-08-22, so transmission is active.
* Deaths: anchor 2,557 cumulative confirmed reported deaths on 2026-08-20. The 2026-08-21 death field is blank and the 2026-08-22 fallback death value is inconsistent with the preceding cumulative series; 2026-08-20 is the latest reliable death anchor.
* Cases arithmetic: 4,945 on 2026-08-15 to 5,458 on 2026-08-21 gives a ratio of `5,458/4,945 = 1.104` over 6 days, `r = ln(1.104)/6 = 0.01645/day`, and a doubling-time equivalent of about 42 days. The weekly-equivalent ratio is about `1.104^(7/6) = 1.122`. An earlier complete segment, 4,209 on 2026-08-08 to 4,566 on 2026-08-11, had `r = 0.02714/day` and a 14-day exponential growth proxy `exp(14r) = 1.46`; the recent proxy is `exp(14 × 0.01645) = 1.26`. This supports positive growth with some deceleration, not a confirmed plateau. Treating `exp(14r)` as an Rt-like descriptive proxy, rather than a fitted transmission model, is deliberate.
* Death arithmetic: 2,325 on 2026-08-15 to 2,557 on 2026-08-20 gives a ratio of `2,557/2,325 = 1.100` over 5 days, `r = 0.01902/day`, a doubling-time equivalent of about 36 days, and a weekly-equivalent ratio of about `1.100^(7/5) = 1.144`. The earlier 1,916 on 2026-08-08 to 2,128 on 2026-08-11 segment had `r = 0.03498/day`; the recent death-growth proxy is lower than that earlier burst. Deaths lag cases and are more exposed to backfill, so the death probabilities are held at or below the corresponding case change probabilities.
* Dynamic state: cases are still accelerating in level but the short-window growth rate has eased; deaths are still increasing, with a lower recent growth rate than the early-August burst. The central read is `continued_trend` with a rising chance of a plateau or peak/decline by later horizons, while reacceleration remains plausible because geographic spread and surveillance constraints persist.

### Uganda

* Cases: anchor 20 cumulative confirmed reported cases on 2026-07-28. The case series shows no new reported case after the last case dated 2026-06-21; 20/20 over 2026-06-21 to 2026-07-28 gives ratio 1.000 and `r = 0/day`. A doubling or halving time is not estimable from a zero-incidence interval; an Rt-like growth proxy is likewise not identified and is not interpreted as evidence of transmission.
* Deaths: anchor 2 cumulative confirmed reported deaths on 2026-07-28. The Uganda numerical snapshot is unchanged at 2 deaths across 2026-07-17, 2026-07-20, 2026-07-21 and 2026-07-28; the reported-death curve is flat and the growth rate is not estimable beyond zero observed change.
* Dynamic state: silent/contained and formally closed, not actively growing. `continued_trend` means continued zero reported incidence. Because the task asks for the cross-border Uganda setting, the non-zero `reacceleration` allocation represents a renewed reported chain after importation from the active DRC outbreak; plateau and peak-decline remain small because the endpoint has no active upward curve to flatten or decline.

## Confounders and balance of forces

For DRC, the strongest upward forces are continued confirmations in the latest qualitative summary, concentration in a large Ituri focus with spread across additional provinces, incomplete contact listing/follow-up, access and response-capacity constraints, population mobility, and community or reporting gaps. The strongest downward/turning forces are the lower recent growth rate relative to the 2026-08-08 to 2026-08-11 burst, the possibility that response scale-up and completed investigations reduce onward reporting, and the finite pool of active chains in some locations.

The data contain several features that can mimic a turn: the 2026-08-07 decrease in the DRC cumulative case row, case values of `1` on 2026-08-12 to 2026-08-14, missing death values on several dates, the inconsistent 2026-08-22 fallback, and qualitative references to reconciliation/backlog effects and incomplete reporting. These are why the forecast does not assign a high-confidence peak or plateau based on the latest rows alone. The apparent 2026-08-22 numerical fall is specifically flagged as a reporting/extraction artifact and is excluded from growth arithmetic.

For Uganda, the upward force is cross-border reintroduction risk while DRC transmission continues; the downward force is the long zero-incidence interval, completed follow-up in the snapshot, formal closure, and no new reported case in the repository series after 2026-06-21. The forecast therefore places most probability on continued quiescence and limits death change probabilities below case change probabilities.

## Probability assignment and leading indicators

Probabilities are judgmental, population-level regime probabilities calibrated to the observed growth read and confounder burden. At every country × metric × horizon, `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`. No monotonicity was imposed across endpoints. DRC case change probabilities are 0.27, 0.34, 0.41 and 0.49 at +1 through +4; DRC death change probabilities are 0.23, 0.30, 0.37 and 0.44. Uganda case change probabilities are 0.12, 0.15, 0.18 and 0.21; Uganda death change probabilities are 0.08, 0.10, 0.12 and 0.14.

Leading indicators to update the next forecast are: repeated weekly case increments after removing reconciliation/backlog anomalies; whether the reported growth rate falls toward zero or remains positive; sustained new confirmations in the main DRC focus versus new affected locations; completeness and timeliness of contact and alert reporting; the direction and timing of death backfill relative to cases; and any confirmed new Ugandan case, which would immediately change the post-closure reacceleration assessment. Key uncertainties are right truncation near the 2026-08-22 data cut, missing DRC death observations, inconsistent fallback rows, reporting delays, incomplete surveillance, and the mismatch between Uganda's formal closure and the task's explicit inclusion of Uganda in the forecast set.
