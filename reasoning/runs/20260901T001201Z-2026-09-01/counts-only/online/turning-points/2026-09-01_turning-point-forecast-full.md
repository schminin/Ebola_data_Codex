# Turning-point forecast — 2026-09-01

## Scope and output

This counts-only, population-level forecast estimates the probability that the **reported curve shape** at each future Sunday differs substantially from the anchor trajectory. It forecasts a regime classification—not reported count levels, under-ascertainment, spillover, or operational response. At every endpoint the mutually exclusive regimes are `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the latter three. A temporary movement that returns to the anchor regime is classified by its net state at that endpoint (usually plateau), so the probabilities are not constrained to increase through time.

The output is [`forecasts/turning_points/2026-09-01_full.csv`](/work/forecasts/turning_points/2026-09-01_full.csv), generated and checked by [`tmp/turning_points_generate_2026-09-01.py`](/work/tmp/turning_points_generate_2026-09-01.py). Forecast date is 2026-09-01; frozen-data issue time is `2026-09-01T00:41:05Z`; frozen source commit is `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`; mode is online and the data setting is counts-only.

## Countries

Included: DRC and Uganda, the specified countries with active/ongoing transmission. Uganda remains in scope because its repository snapshot records 20 confirmed cases including five local cases; it is not a single imported/recovered case, although the recorded chain is quiescent. No additional country has a repository time series in this data setting. Countries represented only by a single imported/recovered case are excluded.

The read-only prior same-setting file [`reasoning/2026-08-25_turning-point-forecast-full.md`](/work/reasoning/2026-08-25_turning-point-forecast-full.md) and prior output [`prior_forecasts/turning_points/2026-08-25_full.csv`](/work/prior_forecasts/turning_points/2026-08-25_full.csv) were reviewed only as prior calibration; no probability was copied.

## Sources and method

All current-outbreak figures, anchors, and arithmetic below are derived solely from the frozen repository, read 2026-09-01:

* DRC daily cumulative confirmed cases and deaths: [`data/processed/DRC_numerical_data_daily.csv`](/work/data/processed/DRC_numerical_data_daily.csv), with primary-series end dates and provenance in [`data/processed/DRC_numerical_data_daily_metadata.json`](/work/data/processed/DRC_numerical_data_daily_metadata.json). The metadata identifies the primary case and death series as ending 2026-08-28 at 5,945 and 2,862, respectively, and records their upstream public URLs: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>.
* Uganda cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](/work/data/processed/uganda/numerical_data_uganda_cases.csv). Uganda deaths and the final surveillance snapshot: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv). Associated metadata records a dashboard date of 2026-07-28: [`data/processed/uganda/numerical_data_uganda_metadata.json`](/work/data/processed/uganda/numerical_data_uganda_metadata.json).
* Method context only, accessed 2026-09-01: Gostic et al., [Practical considerations for measuring the effective reproductive number, Rt](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008409), 2020. It supports treating observed-count delays, right truncation, and generation-interval uncertainty as material to near-real-time interpretation. Accordingly, `exp(14r)` below is an explicitly rough 14-day generation-time proxy, not a fitted Rt estimate.
* Reporting-caveat context only, accessed 2026-09-01: WHO, [Alert and Response](https://www.who.int/emergencies/alert-and-response). Its 2026 Bundibugyo outbreak page states that government situation-report counts may be retrospectively revised. No web count was used in this forecast.

I calculated rolling log growth from trustworthy cumulative endpoints as `r = ln(C_t/C_0)/n`, with doubling/halving time `ln(2)/r` where finite. Weekly increment comparisons are normalized by the number of reporting days when unequal. Regime probabilities were then elicited from: direction and recent deceleration of these reported increments; endpoint timing; the case-to-death delay of roughly 1–3 weeks required by the task; and reporting-quality uncertainty. They are deliberately interior probabilities, not a numerical case/death forecast.

## Anchor and horizons

The available coherent weekly observations include Sunday endpoints (DRC through 2026-08-09 and Uganda through 2026-07-26); later DRC Sunday rows are internally invalid and are not used to infer a new weekly trend. Sunday is therefore retained as the reporting-week ending. The next four Sundays on or after 2026-09-01 are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

| Country | Metric | Reliable anchor (value; date) | Leads to +1 / +2 / +3 / +4 (days) |
|---|---|---:|---:|
| DRC | Cases | 5,945; 2026-08-28 | 9 / 16 / 23 / 30 |
| DRC | Deaths | 2,862; 2026-08-28 | 9 / 16 / 23 / 30 |
| Uganda | Cases | 20; 2026-07-28 | 40 / 47 / 54 / 61 |
| Uganda | Deaths | 2; 2026-07-28 | 40 / 47 / 54 / 61 |

## Evidence and regime assessment

### DRC cases

The last internally coherent case values are 4,945 (2026-08-15), 5,514 (08-22), and 5,945 (08-28). This gives increments of 569 over seven days and 431 over six: 81.3 then 71.8 per day, with a normalized increment ratio of `71.8 / 81.3 = 0.88`. Across 13 days, `r = ln(5945/4945)/13 = 0.0142/day`, a 48.9-day doubling time and indicative proxy `exp(14r) = 1.22`. The final six-day segment gives `r = ln(5945/5514)/6 = 0.0125/day`, 55.3 days and 1.19. The reported case curve is still growing but modestly decelerating, not yet plateaued.

Upward force: sustained positive report growth and a non-zero reacceleration tail. Downward force: the latest per-day increment is lower, so a plateau then peak/decline becomes more plausible at longer endpoints. Case `any_substantial_change` is 0.50, 0.55, 0.58, and 0.56 for +1 through +4; continued growth remains the largest *single* endpoint regime (0.50, 0.45, 0.42, 0.44), while plateau is the largest change component throughout.

### DRC deaths

The paired coherent death endpoints are 2,325 (2026-08-15), 2,642 (08-22), and 2,862 (08-28): increases of 317 over seven days and 220 over six, or 45.3 then 36.7 per day (ratio 0.81). Over 13 days, `r = ln(2862/2325)/13 = 0.0160/day`, doubling time 43.4 days, proxy 1.25; the final six-day segment is `r = ln(2862/2642)/6 = 0.0133/day`, 52.0 days, proxy 1.21. Thus deaths are still increasing in reported data but the latest increment is decelerating.

The case trajectory makes a later death plateau/decline plausible, while the expected 1–3-week delay and delayed death consolidation support continued increase and a small reporting-related reacceleration component near term. Death change probability is held below its corresponding case value at every horizon: 0.42, 0.48, 0.53, and 0.52. Continued rise is still the largest individual regime; longer horizons shift relatively more mass toward peak-decline, without claiming that a transmission peak is already observed.

### Uganda cases

The case anchor is 20 on 2026-07-28. Complete Sunday observations are 20 on 07-12, 20 on 07-19, and 20 on 07-26, yielding weekly increments of zero; the last non-zero reported case is dated 2026-06-21. The 14-day comparison from 07-14 to 07-28 is `20/20 = 1.00`, so `r = 0.0000/day`, with no finite doubling/halving time and proxy 1.00. The recorded case curve is quiescent/flat; continued trend here means continued zero reported incidence rather than cumulative growth.

The long zero run dominates. The counterweight is the 35-day data gap by forecast date, which permits right truncation or a newly reported sustained chain; hence nearly all change mass is reacceleration. Case `any_substantial_change` is 0.14, 0.17, 0.18, and 0.17 (+1 to +4); continued quiescence is the largest regime at every endpoint.

### Uganda deaths

The final snapshots report two cumulative deaths on 2026-07-17, 07-20, 07-21, and 07-28. The available 11-day comparison is `2/2 = 1.00`, yielding `r = 0.0000/day`, no finite doubling/halving time, and proxy 1.00. Continued zero new reported deaths is consequently strongly favored. Sparse and stale snapshots leave a small delayed-report/reacceleration component, but the lag constraint keeps death change probability below the corresponding case value: 0.08, 0.11, 0.12, and 0.11.

## Reporting artifacts, leading indicators, and uncertainties

The DRC combined file contains non-monotonic and internally impossible fallback values after the primary series: cases are 1 on 08-12 through 08-14 and again on 08-16; deaths are 4,257 on 08-16, then 4,655 on 08-23, then 43 on 08-27; cases/deaths also fall to 39/44 on 08-30. The metadata records a primary series end of 08-28 at 5,945/2,862. These values are treated as parsing, backfill, or reconciliation artifacts—not a peak, decline, or reacceleration signal. Any apparent late-DRC turn based on them is therefore likely a reporting artifact.

The highest-value leading indicators are a refreshed monotone DRC series, the next valid weekly case increment, and whether death increments decelerate after the case curve. For Uganda, a refreshed dated surveillance series is more informative than the old flat run. Key uncertainties are DRC reconciliation/backfill, right truncation at both anchors, the 35-day Uganda data gap, sparse Uganda death observations, and the endpoint definition: these probabilities describe the regime *at* each future Sunday, not whether a transient change occurred at any earlier point.

## Self-check

The generator asserts the exact requested header and 80 rows (40 per country); all values are two-decimal probabilities in [0,1]; each country × metric × horizon has all five events; `continued_trend + any_substantial_change = 1.00`; and `plateau + peak_decline + reacceleration = any_substantial_change` (within 0.01). It also verifies death `any_substantial_change` is never higher than cases at the same country/horizon and imposes no monotonicity constraint across horizons.
