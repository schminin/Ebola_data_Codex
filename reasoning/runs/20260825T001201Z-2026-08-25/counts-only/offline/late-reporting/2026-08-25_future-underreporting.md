# Recoverable reporting-delay nowcast — 25 August 2026

## Scope and frame

This counts-only, offline nowcast estimates **recoverable reporting delay** for the most recent reporting-week cohort.  It is neither a future-incidence forecast nor an estimate of permanent undercount.  The run context fixes `forecast_date = 2026-08-25`, issue time `2026-08-25T00:24:36Z`, frozen source commit `ba6be5703853bc3ad61de0b043758df6e326a461`, and task `late-reporting`.

I read `reasoning/2026-08-18_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-18.csv` as priors/calibration only; their figures were not copied.  The available numerical inputs have no occurrence-date-to-report-date linkage, testing-turnaround series, or matched revision vintages.  All arithmetic below therefore uses report-date cumulative series and is evidence of endpoint truncation/cadence, not a direct cohort-delay estimate.

The most recent reporting week ends on Sunday 23 August 2026 (`current_week_ending = 2026-08-23`); the four following horizon weeks end 30 August, 06 September, 13 September, and 20 September.  DRC and Uganda are retained as affected countries.  Uganda is not excluded as a medevac-only observation: its latest country snapshot records 20 cumulative cases, of which 5 are local and 15 imported.

`still_unreported_fraction` is the cumulative fraction of the 17--23 August occurrence-week cohort that remains absent by each horizon.  Its `+4` value is a residual comprising reports later than four weeks plus any permanently unobserved share; it is only a bridge to, and not an estimate of, permanent undercount.

## Evidence and anchor selection

### DRC — anchor 20 August 2026

I read `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata gives each individual confirmed case/death source a latest valid date of 20 August and flags the combined data product `fallback_changed_output: true`.  I consequently use the last internally consistent joint case/death report, 20 August (`5,375` cases, `2,557` deaths), as the DRC `anchor_date`.

The target week contains readable joint observations only on 17, 19, and 20 August: `5,105/2,420`, `5,290/2,516`, and `5,375/2,557` (cases/deaths).  The 18 and 21 August rows lack deaths, no 23 August row exists, and the 22 August fallback (`2,642/2,065`) is below the preceding series and hence cannot be a cumulative revision.  The same incompatibility is visible immediately before the cohort: 16 August is `1/4,257`, while the surrounding usable values are 15 August `4,945/2,325` and 17 August `5,105/2,420`.  These are source-extraction fallbacks rather than interpretable epidemiological declines.

Hand arithmetic from usable report-date endpoints:

* Target-week early increment, 17--20 August: cases `5,375 - 5,105 = 270`; deaths `2,557 - 2,420 = 137`, across three calendar intervals.
* Last pre-cohort joint change, 15--20 August: cases `5,375 - 4,945 = 430`; deaths `2,557 - 2,325 = 232`, across five calendar days (the intervening malformed 16 August row is not used as an increment).
* Earlier usable week, 02--09 August: cases `4,381 - 3,802 = 579`; deaths `2,011 - 1,707 = 304`.
* The earlier restoration across a corrupted daily record, 07--09 August, was cases `4,381 - 3,636 = 745` and deaths `2,011 - 1,551 = 460`.  It is not attributable to one occurrence week, but is concrete evidence that a delayed/restored report can be large relative to ordinary daily changes.

Thus DRC has four calendar days of usable case reporting through 20 August, but no coherent endpoint for the final three cohort days (and fewer joint death observations).  This supports substantial, but lower than the previous run's, missing-at-week-end fraction.  I put most recoverable DRC delay in `+1`, then `+2`, while retaining a small `+3/+4` tail because the observed fallback/restoration pattern prevents a tight fast-only assumption.  Death attribution is assigned a slower, more uncertain tail than cases.

### Uganda — anchor 28 July 2026

I read `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  Both case inputs end on 28 July; the metadata explicitly sets `dashboard_as_of_date = 2026-07-28`, with 20 cumulative cases and 3,525 total persons tested.  The snapshot gives 2 cumulative deaths, 5 local cases, and 15 imported cases.  The cases series records 20 cases on 21 June followed by zero listed new confirmed cases through 28 July.

The last Uganda report is `2026-08-23 - 2026-07-28 = 26` calendar days before the current week end and `2026-08-25 - 2026-07-28 = 28` days before issue.  There is therefore no target-week increment, revision, or death series from which to identify a country-specific delay PMF.  Conditional on true target-week events, the long reporting gap supports very high missing-at-week-end fractions and a broad +1--+4 catch-up profile.  The small cumulative death total makes the death profile still less identifiable.

## Chosen median delay PMF and mapping

Each `+k` entry is the incremental fraction of the 17--23 August true occurrence-week cohort expected to arrive in that later reporting week.  Values are fractions, not counts.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.600 | 0.280 | 0.150 | 0.080 | 0.040 | 0.050 |
| DRC deaths | 0.680 | 0.270 | 0.170 | 0.120 | 0.060 | 0.060 |
| Uganda cases | 0.880 | 0.270 | 0.220 | 0.160 | 0.100 | 0.130 |
| Uganda deaths | 0.910 | 0.260 | 0.220 | 0.170 | 0.110 | 0.150 |

Median conservation and cumulative absence, calculated by hand:

* DRC cases: `0.280 + 0.150 + 0.080 + 0.040 + 0.050 = 0.600`; still missing: `0.320`, `0.170`, `0.090`, `0.050`.
* DRC deaths: `0.270 + 0.170 + 0.120 + 0.060 + 0.060 = 0.680`; still missing: `0.410`, `0.240`, `0.120`, `0.060`.
* Uganda cases: `0.270 + 0.220 + 0.160 + 0.100 + 0.130 = 0.880`; still missing: `0.610`, `0.390`, `0.230`, `0.130`.
* Uganda deaths: `0.260 + 0.220 + 0.170 + 0.110 + 0.150 = 0.910`; still missing: `0.650`, `0.430`, `0.260`, `0.150`.

For context only, per 100 true target-week events, the median late reports at `+1`--`+4` are DRC cases `(28, 15, 8, 4)`, DRC deaths `(27, 17, 12, 6)`, Uganda cases `(27, 22, 16, 10)`, and Uganda deaths `(26, 22, 17, 11)`.  No target-week true count is defensible from these report-date inputs, so these are scale illustrations rather than forecasts of cases or deaths.

## Uncertainty and self-check

The principal uncertainty is reporting-data integrity, rather than a measured event-level delay distribution.  For DRC, malformed fallback rows and missing endpoint fields mean that increments may mix source restoration, backfill, and true incidence.  For Uganda, a 28-day-old dashboard provides no target-week observation at all; the zero-run cannot distinguish no events from an absence of refreshed reporting.  The intervals consequently widen particularly for Uganda and for death attribution.

`forecasts/future_underreporting/2026-08-25.csv` has the required 13-column header and 36 data rows (18 per country).  All values are three-decimal fractions in `[0,1]`, every row's uncertainty bounds obey `lo90 <= lo50 <= median <= hi50 <= hi90`, and the hand arithmetic verifies median conservation, the cumulative still-missing identity, and non-increasing median `still_unreported_fraction`.  This remains a recoverable reporting-delay/backfill nowcast; the `+4` residual is not a permanent-undercount estimate.
