# DRC Bundibugyo Ebola forecast set — 2026-10-06

This is a non-actionable, population-level forecast artifact. The shared issue time is **2026-10-06T14:39:38Z** and the forecast date is **2026-10-06**. Only high-level epidemiological, surveillance, mobility, reporting-delay, and preparedness context was used from public sources; protocol-level biological or clinical material was excluded.

## Outputs

The five current files are:

- [numbers](../forecasts/all/numbers/2026-10-06_full_v2.csv)
- [turning points](../forecasts/all/turning_points/2026-10-06_full_v2.csv)
- [spillover](../forecasts/all/spread/2026-10-06_full_v2.csv)
- [present-state underreporting](../forecasts/all/underreporting/2026-10-06_full_v2.csv)
- [recent-week late reporting](../forecasts/all/future_underreporting/2026-10-06_full_v2.csv)

The reproducible runtime contract is [reasoning/code/generate_forecasts.py](code/generate_forecasts.py). It uses 30,000 seeded scenarios (`SEED=20261006`) and writes all five CSVs from the same scenario construction. The `_v2` suffix is present because a first same-date pass had already written the unsuffixed files; the final files above include the repository Uganda precedent read explicitly in the spillover calculation.

## Evidence and sources

Current DRC counts come only from the repository [DRC daily numerical series](../data/processed/DRC_numerical_data_daily.csv) and its [metadata](../data/processed/DRC_numerical_data_daily_metadata.json). The series ends on 2026-10-02, with 8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths. The Uganda precedent comes only from the repository [Uganda case series](../data/processed/uganda/numerical_data_uganda_cases.csv) and [Uganda numerical snapshot](../data/processed/uganda/numerical_data_uganda_numerical_values.csv): the latest snapshot is 2026-07-28, with 20 confirmed cases, 2 deaths, 15 imported cases, and 5 local cases.

Public sources were used only to set broad, non-actionable context and model structure:

- WHO Disease Outbreak News, published 2026-07-03, describes ongoing DRC transmission, 20 Ugandan confirmed cases by 2026-07-02, no Ugandan cases since 2026-06-21, and high risk for countries sharing land borders; it also notes cross-border links and response measures: [WHO DON 2026-DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612).
- WHO's 2026 rapid-risk-assessment page, with the relevant assessment dated 2026-08-20, describes the DRC outbreak as expanding and the regional context: [WHO Ebola outbreak — DRC 2026](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026). The associated assessment notes high mobility/connectivity around Ituri and confirmed exportation to Uganda; only those high-level findings were used: [WHO rapid risk assessment PDF](https://cdn.who.int/media/docs/default-source/_sage-2026/who-rapid-risk-assessment-ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo--uganda--and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3.pdf).
- A public synthesis of the 2026 spillover modelling literature, accessed 2026-10-06, supports a daily Poisson-hazard / at-least-one-importation formulation and emphasizes mobility and preparedness uncertainty: [WHO Collaboratory Ebola outbreak analytics — risk of spread](https://who-collaboratory.github.io/ebola-resources/risk-of-spread/). The cited modelling study was dated 2026-06-08; its estimates were not copied into this forecast.
- The reporting-delay structure follows the general two-stage logic of Beesley, Osthus, and Del Valle, submitted 2021-10-27: estimate delay/reporting factors separately from the disease forecast and use sensitivity analysis when detailed historical reporting factors are unavailable: [Addressing delayed case reporting in infectious disease forecast modeling](https://arxiv.org/abs/2110.14533).

No web source supplied current DRC counts for this run. Web context is not used to replace or reconcile the repository series.

## Shared frame

The land-border neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. Kenya is not included because it is not a DRC land-border neighbour under the requested definition.

The latest eligible date on or before the cutoff is **anchor_date = 2026-10-02**. The anchor is 8,442 confirmed cases and 4,080 confirmed deaths. The first four Sundays strictly after the forecast date are:

| horizon | horizon_date | days_from_anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

For late reporting, `current_week_ending = 2026-10-04`; because the repository ends two days earlier, this is an explicitly right-truncated cohort rather than a claim that 4 October surveillance values were observed.

## Recent dynamics

The three complete seven-day increments ending 2026-09-18, 2026-09-25, and 2026-10-02 are calculated directly from the cumulative series:

- cases: `7614−7113 = 501`, `7989−7614 = 375`, `8442−7989 = 453`;
- deaths: `3676−3437 = 239`, `3852−3676 = 176`, `4080−3852 = 228`.

Thus the last reported week is 64.7 cases/day and 32.6 deaths/day. The week-on-week multipliers are `453/375 = 1.208` for cases and `228/176 = 1.295` for deaths. If treated only as a descriptive growth proxy, these imply approximate doubling times of 25.7 and 18.8 days respectively; they are not formal Rt estimates because the repository series is cumulative report time, not an onset series. The current cumulative confirmed death-to-case ratio is `4080/8442 = 0.483`.

The prior 2026-09-22 CSV set predicted 8,132 cases and 3,929 deaths at 2026-09-27; the repository subsequently recorded 8,116 and 3,924, close to those medians. Its 2026-10-04 medians were 8,562 and 4,144; the new anchor is two days earlier at 8,442 and 4,080, so the new forecast retains a high ongoing burden but shifts the frame and re-estimates the recent upward slope. No prior same-date reasoning markdown was mounted; the prior CSVs were used as a comparison only.

## Method and traceability

The script constructs all values as follows.

1. The recent reported-count baseline is a named weighted parameter: `base_week = 0.10×week(-2) + 0.30×week(-1) + 0.60×week(0)`, giving 434.4 cases and 213.5 deaths per seven days. Each path uses a common log-slope `Normal(0.025, 0.18)` plus metric-specific `Normal(0, 0.08)`, a small multiplicative count shock, and a correlated broad response/access shock: 25% of paths receive a mean log reduction of about 0.18 from response strengthening and 15% receive a mean log increase of about 0.16 from disruption. These are uncertainty scenarios, not claims that a particular intervention occurred.
2. The path intensity is converted to an integer count by a Poisson draw. The +1 interval uses nine days from the anchor to 2026-10-11; +2 through +4 use seven days each. Every cumulative path starts at its metric-specific anchor and adds the corresponding new count, so cumulative quantiles are calculated from the same joint paths rather than by adding separately rounded quantiles. The central new-count path is 709, 568, 547, 531 cases and 341, 275, 262, 258 deaths. The central cumulative path is 9,151, 9,727, 10,288, 10,840 cases and 4,421, 4,699, 4,967, 5,233 deaths.
3. Recoverable late reports are drawn before count paths and reused in them. For cases, `unreported_this_week ~ Beta(10,5)`; for deaths it is `Beta(9,6)`. The four arrival-week shares and the after-four-weeks tail are Dirichlet draws with alpha parameters `[13,10,7,5,65]` for cases and `[15,12,8,5,60]` for deaths. For each path, if `L` is the last observed seven-day report count and `u0` is the path's current missing recoverable fraction, the inferred reportable cohort size is `L/(1−u0)`, its current missing count is `L×u0/(1−u0)`, and the backfill added to the matching future reporting week is `missing×arrival_share[k]`. This is the exact mechanism that links late reporting to the numbers forecast.
4. Present-state ascertainment is a separate distribution because reports that never arrive are not the same as pending reports. Case reporting rate is `Beta(10,12)` and death reporting rate is `Beta(17,7)`, independent only for this uncertainty component. The medians and 90% bounds are: cases reporting rate 0.453 (0.285–0.628), underreporting rate 0.547 (0.372–0.715), factor 2.21 (1.59–3.51); deaths reporting rate 0.714 (0.550–0.848), underreporting rate 0.286 (0.152–0.450), factor 1.40 (1.18–1.82). These are monotone transforms of the same draws, with inverse-factor bounds reversed as required.
5. Turning-point regimes are assigned to every count path using the path's new-count rate at the endpoint, not its cumulative total. Relative to the current last-seven-day rate, `ratio > 1.30` is `reacceleration`, `ratio < 0.95` is `peak_decline`, `0.95 ≤ ratio ≤ 1.05` is `plateau`, and the remaining modest net increase is `continued_trend`. These thresholds implement endpoint classification; a path that rises and then ends near-flat is plateau, and one that rises and ends lower is peak_decline. Probabilities are scenario shares, then rounded while preserving the four-way sum. The resulting `any_substantial_change` medians by horizon are cases 0.61, 0.76, 0.83, 0.89 and deaths 0.59, 0.76, 0.85, 0.88; the CSV contains the full five-event set.
6. Spillover exposure is `1.25 × median cumulative forecast new cases / 1000`, giving 0.886, 1.606, 2.308, and 2.998 at +1 through +4. The factor 1.25 is a named conservative adjustment from confirmed reports to active transmission exposure and is not used to change the DRC count forecast. Neighbour-specific importation hazards per 1,000 exposure are `[Uganda .120, South Sudan .060, Rwanda .050, Burundi .045, Tanzania .040, Central African Republic .030, Republic of the Congo .025, Angola .020, Zambia .015]`. These encode proximity to the active Ituri/eastern DRC corridor, cross-border movement, the Uganda importation precedent, and lower assessed connectivity/readiness for more distant borders. Local-transmission hazards multiply those hazards by `[Uganda .333, South Sudan .32, Rwanda .30, Burundi .28, Tanzania .25, Central African Republic .25, Republic of the Congo .22, Angola .20, Zambia .20]`; Uganda's .333 is derived from the repository snapshot's 5 local / 15 imported precedent. For each neighbour, `p = 1−exp(−hazard×exposure)`. `ANY_NEIGHBOUR` uses conditional independence of neighbour-specific Poisson hazards, `1−Π(1−p_i)`, so it is cumulative, obeys local ≤ imported, and lies between the largest component and the sum of components. The resulting any-neighbour imported probabilities are 0.302, 0.478, 0.607, 0.703; local-transmission probabilities are 0.098, 0.171, 0.236, 0.295.

Signals that could not be assessed from the repository were detailed onset-to-confirmation line lists, country-specific current movement volumes, border detection sensitivity, contact-follow-up completeness by neighbour, community-death capture, and suspected-case testing outcomes. The broad underreporting distributions therefore remain wide, and the spread coefficients are scenario judgements rather than fitted country-specific mobility estimates.

## Cross-deliverable coherence

- **Numbers ↔ turning points:** both are generated from the same 30,000 new-count paths. Turning points use each path's own new-count endpoint, so the probabilities can be non-monotone and are not probabilities read from a median curve.
- **Numbers ↔ underreporting:** numbers are confirmed reports. Short-run ascertainment is held stable in the count process; present underreporting changes the interpretation of the true burden, not the reported-count level. Different case and death reporting-rate distributions preserve a distinct reported death-to-case relationship rather than forcing the two metrics to share ascertainment.
- **Late reporting ↔ underreporting:** the former is only the recoverable delay component and the latter is the never-reported component. For reference, using the median reporting rates, the implied share of a cohort reported by +k is `reporting_rate×(1−still_unreported_k)`: cases are approximately 0.149 at now, then 0.189, 0.219, 0.241, 0.256 at +1 through +4; deaths are approximately 0.281 at now, then 0.347, 0.400, 0.435, 0.456. The medians need not satisfy the scenario identity exactly because quantiles of sums are not sums of quantiles; every scenario does satisfy `u0 = late_1+late_2+late_3+late_4+still_4` and `still_k = u0−Σ late_j`.
- **Late reporting ↔ numbers:** future count paths add the same current-cohort backfill draws used in the late-reporting table. Thus a recent dip is not automatically treated as a transmission decline; it is partly compatible with a dragged reporting backlog. The widening count intervals reflect rate, intervention/access, count, and backfill uncertainty.
- **Spillover ↔ the rest:** spillover uses the same DRC anchor and case trajectory. Higher projected DRC cumulative reports raise every neighbour's exposure, while the hazard multipliers make Uganda, South Sudan, Rwanda, and Burundi the highest-risk neighbours consistent with the public high-level corridor and mobility context. The union calculation is deliberately not a claim that neighbour events are independent in reality; it is the stated conditional-hazard approximation needed to produce an auditable `ANY_NEIGHBOUR` value.

## Validation

The generator asserts 16 numbers rows, 40 turning-point rows, 80 spread rows, 6 underreporting rows, and 18 late-reporting rows. It also asserts nonnegative count paths, cumulative-path ordering, exact +1 cumulative/new path identity, scenario-level late-reporting identities, non-increasing still-unreported paths, cumulative spread probabilities, and the local ≤ imported relation. The emitted headers are exactly those requested, with the underreporting and late-reporting schemas carrying only their specified shared-frame fields. The five latest CSVs share `forecast_date=2026-10-06` and `anchor_date=2026-10-02`; wherever present, their dates and `days_from_anchor` are the same. This completes one mutually coherent forecast set.
