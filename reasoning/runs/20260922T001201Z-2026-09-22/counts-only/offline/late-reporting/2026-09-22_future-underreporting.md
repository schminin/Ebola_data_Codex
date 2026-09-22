# Recoverable reporting-delay nowcast — 22 September 2026

## Scope and frame

This is a population-level, offline, counts-only nowcast of **recoverable reporting delay** for the occurrence-week cohort ending 20 September 2026. It is not an incidence/count forecast and does not estimate permanent undercount. The run context fixes `forecast_date = 2026-09-22`, shared issue time `2026-09-22T00:29:23Z`, frozen commit `5d8c5f60beb980063a5fc21c652e4582461adfe0`, and task `late-reporting`.

I read `reasoning/2026-09-15_future-underreporting.md` as a prior calibration and `prior_forecasts/future_underreporting/2026-09-15.csv` only as a previous solution for comparison. No current output figure was copied from either. DRC and Uganda are retained: the supplied Uganda numerical snapshot records 5 local and 15 imported confirmed cases, so it is not a single imported/recovered medevac-only observation. There are no other country data files showing active transmission.

`current_week_ending` is Sunday 20 September. The four later report weeks end 27 September, 4 October, 11 October, and 18 October. The DRC series extends through 19 September (`anchor_date = 2026-09-19`), leaving the target-week Sunday unreported. The Uganda dashboard snapshot is still dated 28 July (`anchor_date = 2026-07-28`), so it supplies no direct observation for this cohort.

## Repository evidence and hand arithmetic

### DRC

Sources: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The series has 7,672 cumulative confirmed cases and 3,699 deaths on 19 September. The metadata independently marks both latest confirmed indicators as dated 19 September and records that fallback changed the combined output; therefore the endpoint is a national-source series with unavoidable endpoint/provenance uncertainty.

For the six available calendar days in the target week (14--19 September), reported cumulative changes are cases `7,672 - 7,258 = 414` and deaths `3,699 - 3,510 = 189`, using 13 September as the baseline. The matching six dates one week earlier (7--12 September) yielded cases `7,200 - 6,686 = 514` and deaths `3,475 - 3,226 = 249`. Thus target-to-prior six-day publication ratios are `414 / 514 = 0.805` for cases and `189 / 249 = 0.759` for deaths. The preceding complete weeks were cases `7,258 - 6,686 = 572` (7--13 September) and `6,686 - 6,100 = 586` (31 August--6 September), and deaths `3,510 - 3,226 = 284` and `3,226 - 2,950 = 276`, respectively. The regular week-to-week publication pattern, together with the unobserved Sunday, supports a largely fast 1--2 week catch-up rather than a current massive dump. The death field is absent on 16 September, so its 189 increase spans a reporting-date gap and warrants more uncertainty than cases.

The same DRC series documents an older revision/backlog signal: on 22 July the cumulative increase is cases `2,905 - 2,536 = 369` and deaths `1,269 - 1,033 = 236`; the following day's increases are 68 and 40. Those jumps are `369 / 68 = 5.43` and `236 / 40 = 5.90` adjacent-day additions. This supports retaining a 3--4 week tail, especially for deaths. There are no historical matched as-of snapshots by onset/occurrence date in the repository, so the cohort delay PMF cannot be mechanically estimated; it is a constrained judgement based only on this truncation, continuity, missing field, and observed revision evidence.

### Uganda

Sources: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. These files end on 28 July with 20 confirmed cases, 2 deaths, 5 local cases, 15 imported cases, and 3,525 persons tested. The numerical values snapshot has 2,482 persons tested on 17 July, so the published testing total changed by `3,525 - 2,482 = 1,043` while confirmed cases remained 20. The case series has no new confirmed case from 22 June through 28 July (the final non-zero record is one on 21 June).

The target-week end is `20 September - 28 July = 54` calendar days after Uganda's anchor, and the issue date is 56 days after it. Consequently there is no target-week report, revision, death increment, or occurrence-to-report linkage in repository evidence. Conditional on a true target-week event, the estimate has a very high currently-missing share, very broad intervals, and a multi-week recoverable allocation. It does not assert that an event occurred or forecast its number.

## Delay PMF and mapping

Each `+k` value is the incremental fraction of the true 14--20 September cohort expected to arrive in that later report week. `still_unreported_fraction` is cumulative absence by the end of that horizon.

| Country / metric | Missing in week report | +1 | +2 | +3 | +4 | Residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.240 | 0.110 | 0.055 | 0.025 | 0.012 | 0.038 |
| DRC deaths | 0.300 | 0.130 | 0.075 | 0.037 | 0.020 | 0.038 |
| Uganda cases | 0.975 | 0.170 | 0.210 | 0.185 | 0.145 | 0.265 |
| Uganda deaths | 0.985 | 0.150 | 0.210 | 0.200 | 0.150 | 0.275 |

For DRC, the missing Sunday, publication slowdown, and absence of a 16 September death value increase the immediate missing share from the previous calibration; more than half of missing cases and deaths are allocated to +1, while the July dump preserves a small later tail. Death attribution has the slower allocation. Uganda's stale 56-day issue-date gap permits little inference about same-week capture, so it has broad, delayed allocations; its death allocation is slightly more delayed.

Median conservation, shown by hand: DRC cases `0.110 + 0.055 + 0.025 + 0.012 + 0.038 = 0.240`, with still-missing `(0.130, 0.075, 0.050, 0.038)`. DRC deaths `0.130 + 0.075 + 0.037 + 0.020 + 0.038 = 0.300`, with `(0.170, 0.095, 0.058, 0.038)`. Uganda cases `0.170 + 0.210 + 0.185 + 0.145 + 0.265 = 0.975`, with `(0.805, 0.595, 0.410, 0.265)`. Uganda deaths `0.150 + 0.210 + 0.200 + 0.150 + 0.275 = 0.985`, with `(0.835, 0.625, 0.425, 0.275)`.

For DRC scale only, treating the target-week cumulative changes as on-time cohort reports gives illustrative totals `414 / (1 - 0.240) = 545` cases and `189 / (1 - 0.300) = 270` deaths. Their implied late reports are approximately cases `545 x (0.110, 0.055, 0.025, 0.012) = (60, 30, 14, 7)` and deaths `270 x (0.130, 0.075, 0.037, 0.020) = (35, 20, 10, 5)`. This is only a fractional-scale conversion, not a count forecast; it omits the unavailable 20 September report and should not be interpreted as a true occurrence count. Uganda has no target-week reported count: per 100 true events, the incremental late reports are cases `(17, 21, 18.5, 14.5)` and deaths `(15, 21, 20, 15)`.

## Uncertainty and checks

DRC uncertainty is driven by the missing final day, the missing 16 September death field, fallback-changed endpoint provenance, and no report-date/occurrence-date linkage; the historic dump means regular recent increments cannot rule out later recovery. Uganda uncertainty is dominated by its 56-day stale endpoint and cannot distinguish no target-week event from no publication. Intervals are deliberately wide and avoid 0.000/1.000 endpoints.

`forecasts/future_underreporting/2026-09-22.csv` has the required 13-column header and 36 rows (18 per country). Every fraction is within `[0,1]`; each row has `lo90 <= lo50 <= median <= hi50 <= hi90`; median still-missing sequences are non-increasing; and the hand sums above verify median conservation to 0.001. The `+4` residual is still absent after four report weeks: it bridges later recovery and possible permanent undercount but is not itself a permanent-undercount estimate.
