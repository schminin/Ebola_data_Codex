# 2026 Bundibugyo outbreak — complete population-level forecast set

Forecast issue date: **2026-09-22**. Frozen source issue time: **2026-09-22T00:29:23Z**. Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**. This is a counts-only, population-level forecast of *reported confirmed* surveillance counts and reporting uncertainty. It does not use operational biological, diagnostic, clinical, or response-protocol material.

## Shared frame and inputs

- Affected countries: **DRC; Uganda**. Uganda is included because the in-repository country series represents a contained but not formally closed transmission chain; no medevac-only country is included. `source_countries` is therefore `DRC;Uganda` throughout the spread file.
- Verified reporting week-ending: **Sunday**. The four forecast week-ends are **2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18**. `+0` is each country's source anchor date.
- DRC anchor: **2026-09-19**, **7,672 confirmed cases** and **3,699 confirmed deaths**. Its `days_from_anchor` values are **8, 15, 22, 29**.
- Uganda anchor: **2026-07-28**, **20 confirmed cases** and **2 confirmed deaths**. Its `days_from_anchor` values are **61, 68, 75, 82**. This endpoint is 56 days before issue time; it is explicitly treated as reporting/observation uncertainty, not replaced with web figures.
- Late-reporting cohort week-ending: **2026-09-20** for DRC and **2026-07-26** for Uganda.
- Neighbour set: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**.

All current-outbreak counts and anchors above trace solely to the frozen repository files `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read once for this pass. The DRC metadata identifies the national source series and its final sitrep date; Uganda's metadata identifies 2026-07-28 as its dashboard snapshot date. The prior `reasoning/2026-09-15_all-forecast-full.md` and read-only `prior_forecasts/all/` artifacts were consulted only to compare calibration; no prior forecast values were copied.

The last four DRC week-to-week reported-confirmed increments ending 2026-08-29, 2026-09-05, 2026-09-12, and 2026-09-19 are **527, 563, 596, 472 cases** and **269, 264, 300, 224 deaths**. The latest seven-day increment CFR is `224/472 = 0.475`; the 14-day and 28-day increment CFRs are `524/1,068 = 0.491` and `1,057/2,158 = 0.490`; the anchor cumulative CFR is `3,699/7,672 = 0.482`. The notification-rate proxy fell from 596 to 472 (`472/596 = 0.792`); interpreted mechanically it is a seven-day log decline of `ln(0.792)/7 = -0.033` per day (about a 21-day halving time), but is **not** treated as an incidence or reproduction-number estimate because late reporting and backlog can create the same pattern.

## Bounded public-health context and methods

External material was used only for high-level epidemiological context and method framing, never for a current-outbreak count. The CDC's September 2026 situation summary describes rapid geographic spread, recurrent population movement/cross-border travel, and contextual access constraints; it supports widening ascertainment and spillover uncertainty, while all numeric anchors remain the repository values ([CDC situation summary, updated 2026-09-11](https://www.cdc.gov/ebola/situation-summary/index.html)). CDC's May 2026 public-health report similarly notes that available data can understate outbreak scope in a setting with displacement and cross-border movement ([CDC MMWR, 2026](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e3.htm)).

For the spillover structure, Nakiire et al. show that regional land-based movement pathways are dynamic and affected by border conditions; this motivates relative corridor weights rather than a claim of measured traveller-level probability ([CDC MMWR, 2020](https://www.cdc.gov/mmwr/volumes/69/wr/mm6901a3.htm)). The forecast uses a standard surveillance-nowcast distinction: a late-reporting cohort is a recoverable delay distribution, whereas the present-state reporting rate is the remaining, permanent count shortfall. No external efficacy estimate is used and no pharmaceutical-driven decline is assumed.

Generation and validation are reproducible with [generate_2026-09-22_all_forecast.py](/work/reasoning/code/generate_2026-09-22_all_forecast.py) and [validate_2026-09-22_all_forecast.py](/work/reasoning/code/validate_2026-09-22_all_forecast.py).

## 1. Reported confirmed numbers

Output: [numbers/2026-09-22_full.csv](/work/forecasts/all/numbers/2026-09-22_full.csv).

DRC's central reported weekly case path is **460, 430, 400, 370** and its death path is **230, 215, 200, 185**. Thus the +4 cumulative medians are **9,332 cases** and **4,529 deaths**: `7,672 + (460+430+400+370)` and `3,699 + (230+215+200+185)`. Each central weekly death increment is 0.50 of the paired case increment, close to the 0.475–0.491 recent increment-CFR range; the modest rounding/lag allowance is retained in the bands. The 90% DRC weekly-case bands widen from **180–780** at +1 to **80–900** at +4, and death bands from **90–430** to **40–490**, reflecting right truncation, backlog, and regime uncertainty on increments before adding the anchor.

Uganda's median reported weekly cases and deaths remain zero, but their 90% weekly upper bounds are nonzero (cases **2, 3, 4, 5**; deaths **1, 1, 2, 2**). This deliberately separates a stale flat feed from a claim that risk is zero; its +4 cumulative 90% upper bounds are **34 cases** and **8 deaths**.

## 2. Turning points

Output: [turning_points/2026-09-22_full.csv](/work/forecasts/all/turning_points/2026-09-22_full.csv).

The DRC weekly-notification slowdown raises `any_substantial_change` for cases to **0.57, 0.60, 0.58, 0.55** at +1 through +4. At +2, the exclusive components are plateau 0.21, peak/decline 0.23, and reacceleration 0.16; continued trend is 0.40. The non-monotone endpoint probabilities reflect the fact that the event is assessed at each horizon, rather than as a cumulative event. DRC death change probabilities are **0.52, 0.56, 0.55, 0.52**, never above their case counterparts, consistent with a lagged/noisier mortality signal.

Uganda's zero line makes continued trend dominant (cases 0.58 to 0.49; deaths 0.68 to 0.59), but the long source gap leaves interior reacceleration probabilities. Every row uses `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1.00`.

## 3. Cross-border spillover

Output: [spread/2026-09-22_full.csv](/work/forecasts/all/spread/2026-09-22_full.csv).

These are cumulative four-week structural-risk forecasts, not estimates of individual risk. South Sudan has the highest +4 imported-case probability (**0.125**), followed by Rwanda (**0.110**), Tanzania (**0.100**), Burundi (**0.090**), and Kenya (**0.080**); the remaining countries range from 0.037 to 0.055. Weights combine DRC's still-high reported notifications, the realized DRC-to-Uganda precedent represented in the frozen frame, regional movement corridors, and an explicitly structural preparedness/control prior. Local-transmission probability is set to 40% of its paired importation probability, so it remains lower in every row.

`ANY_NEIGHBOUR` is calculated at each horizon as `1 − product(1 − p_i)`, not summed. Its imported-case probabilities are **0.169, 0.294, 0.405, 0.499** and local-transmission probabilities are **0.073, 0.129, 0.183, 0.242**; each obeys `max(p_i) <= ANY_NEIGHBOUR <= sum(p_i)` after display rounding.

## 4. Present-state underreporting

Output: [underreporting/2026-09-22_full.csv](/work/forecasts/all/underreporting/2026-09-22_full.csv).

For DRC cases, the reporting-rate median is **0.500** (90% 0.170–0.830), mapping exactly to permanent underreporting **0.500** (0.170–0.830) and a factor **2.00** (1.20–5.88). DRC deaths are assigned a higher reporting-rate median of **0.650** (underreporting 0.350; factor 1.54) so the high observed CFR is not interpreted as complete case ascertainment. The broad distributions synthesize the high observed CFR, access and delay context, and no direct observation of all infections; they are not case-finding estimates.

Uganda's median reporting rates are higher (cases 0.800, deaths 0.880; underreporting 0.200 and 0.120), while its stale snapshot keeps the tails wide. For both metrics Uganda's median underreporting is no greater than DRC's, as required.

## 5. Recent-week late reporting

Output: [future_underreporting/2026-09-22_full.csv](/work/forecasts/all/future_underreporting/2026-09-22_full.csv).

For the DRC 2026-09-20 cohort, median initial unreported fractions are **0.650** for cases and **0.580** for deaths. The case backfill fractions **0.060, 0.045, 0.025, 0.020** leave a +4 residual of **0.500**; death backfill **0.060, 0.045, 0.025, 0.020** leaves **0.430**. This makes the near-term count intervals wide and makes a recent notification dip ambiguous, while avoiding an assumption that every delayed report is permanently missing.

For Uganda's 2026-07-26 cohort, case initial underreporting is 0.390, backfill totals 0.180, and the +4 residual is **0.210**; the corresponding death values are 0.300, 0.145, and **0.155**. In every quantile column the generator enforces `still_unreported_k = unreported_this_week − sum(late_report_1..k)` exactly. The +4 residuals are the same order as, and generally exceed, the present-state permanent-underreporting medians, so delay and permanent count shortfall are not multiplied together.

## Cross-deliverable reconciliation and checks

1. **Numbers ↔ turning points:** The decelerating 460→370 DRC central case path is paired with substantial plateau/peak-decline mass and lower continued-trend mass, not with a dominant reacceleration event. Death change probability never exceeds case change probability.
2. **Numbers ↔ underreporting:** DRC has markedly wider number intervals than Uganda and broader ascertainment uncertainty. Its central death-to-case path remains near the data-estimated increment CFR, while higher death ascertainment prevents the observed CFR from falsely implying complete case ascertainment.
3. **Late reporting ↔ underreporting:** DRC +4 residuals (0.500 cases, 0.430 deaths) and Uganda residuals (0.210, 0.155) are same-order as their permanent-underreporting distributions. Backfill is a recoverable cohort contribution, not a second multiplier on the underreporting factor.
4. **Late reporting ↔ numbers:** DRC's 0.650/0.580 initial incomplete cohort directly motivates broad +1 notification intervals and the cautious interpretation of the latest weekly decline.
5. **Spillover ↔ the rest:** All relevant outputs share the DRC 2026-09-19 anchor, Sunday horizons, and `DRC;Uganda` source set. Continuing high reported DRC notifications keep regional importation probabilities increasing, while the recent slowdown prevents them from being higher; onward transmission remains below importation.

The validator passed headers, row counts (32 numbers, 80 turning-point, 80 spread, 12 underreporting, 36 late-reporting data rows), ordered intervals, integer nonnegative count outputs, anchor-plus-running-increment cumulatives, regime identities, death-vs-case constraints, cumulative spillover and aggregate bounds, inverse underreporting transforms, Uganda-vs-DRC ordering, exact late-report residual arithmetic, and shared country/horizon frame fields.
