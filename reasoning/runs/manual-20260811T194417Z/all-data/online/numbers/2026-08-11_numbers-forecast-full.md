# Reported confirmed counts: four-week forecast, 11 August 2026

## Scope and issue time

This is a population-level forecast of **reported, cumulative confirmed cases and
deaths**, and weekly newly reported confirmed counts, for the two countries in
the task definition: DRC and Uganda. It is not an estimate of all infections,
transmission, or a forecast of curve shape or spillover. The issue time is
2026-08-11T20:16:00Z and `forecast_date` is 2026-08-11. Sunday is the weekly
reporting week-ending: +1 through +4 are 16, 23 and 30 August and 6 September.

## Data and sources

All count anchors and historical arithmetic come from the frozen repository,
not the web:

- `data/processed/DRC_numerical_data_daily.csv`, checked metadata in
  `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata records
  the underlying INRB/INSP processed series and its raw URLs, including
  [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
  and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv),
  both as of 2026-08-09.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with
  `data/processed/uganda/numerical_data_uganda_metadata.json` documenting a
  Uganda dashboard snapshot as of 2026-07-28.
- `data/{context,spread,npi,pharma}-summaries/`, `data/web_research/`, and
  `data/processed/README_bdbv2026_mobility_data.md`. The qualitative summaries
  (latest material through 2026-08-09) describe continuing DRC reporting
  consolidation, incomplete surveillance, access constraints, and response
  disruptions; these widen, rather than raise mechanically, the upper tails.
  The mobility review says the cross-border passenger data are static,
  incomplete covariates, so they were not treated as a time-aligned incidence
  series.
- For general forecast framing only, not outbreak counts, Stoner et al.,
  *Addressing delayed case reporting in infectious disease forecast modeling*
  (2022), notes that provisional counts and reporting delay can impair forecast
  coverage: <https://pmc.ncbi.nlm.nih.gov/articles/PMC9200328/> (accessed
  2026-08-11). WHO similarly cautions that an ongoing-outbreak CFR is
  conditional on reporting and outcome lags: <https://www.who.int/news-room/commentaries/detail/estimating-mortality-from-covid-19>
  (accessed 2026-08-11). These sources supplied no numerical outbreak inputs.

The country status summary records that DRC remained active on 2026-08-07.
It also records that Uganda reported its earlier event over on 2026-07-28. Per
the task definition, Uganda is retained as an affected cross-border country;
its forecast is therefore a reported-count re-detection/reintroduction tail,
not a central projection of continuing domestic growth.

## Anchors and recent read

| Country | Anchor date | Confirmed cases | Confirmed deaths | Data read |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | Weekly Sunday case changes through 9 August were +339, +460, +839, +540 and +579; corresponding deaths were +198, +248, +470, +270 and +304. The +839 case and +470 death week, gaps, and the 7 August retrospective lower cumulative value support treating the series as revised/batch-reported rather than fitting a smooth exponential curve. |
| Uganda | 2026-07-28 | 20 | 2 | The confirmed series was unchanged from 21 June through its 28 July snapshot; the snapshot records 2 cumulative deaths and no active contacts. Data are too thin for a fitted growth rate. |

The DRC anchor CFR is `2,011 / 4,381 = 45.9%`. Over the five complete recent
Sunday-to-Sunday changes it is `1,490 / 2,757 = 54.0%`. I used a central
weekly reported death-to-case range around 0.51--0.52, allowing timing and
revision uncertainty; the median cumulative CFR is 47.9% by +4. Uganda's
observed anchor CFR is `2 / 20 = 10%`; its small-count upper tail allows a
broader but still data-informed cumulative CFR (26.7% at matching +4 90th
percentile) rather than assuming deaths scale deterministically.

## Forecast construction

For DRC, medians take the recent approximately 540--580 reported weekly case
level and modestly increase it to 640, 665, 690 and 720 to retain the
data-supported expansion signal without extrapolating the one reporting spike.
The 50% and 90% bands widen at each horizon for revisions, backlog release,
surveillance incompleteness and heterogeneous local conditions. Death medians
are 330, 340, 355 and 365, with wider lag/revision-sensitive tails.

For Uganda, weekly case medians remain zero. The non-zero 75th and 95th
percentiles deliberately preserve a small cross-border reported-case tail
(+1/+2 in week 1, expanding to +4/+12 in week 4) despite a zero median. Death
tails are constrained relative to the matching case tail and to the very small
observed Uganda series.

For every quantile, cumulative count at horizon *h* is exactly the anchor plus
the running sum of that quantile's weekly-new count. Thus the output intervals
are intervals on cumulative increments, remain ordered, and widen cumulatively.
No correction for under-ascertainment was applied: these are reported-count
forecasts only.

## Output and checks

`tmp/numbers_forecast_2026-08-11.py` generated
`forecasts/numbers/2026-08-11_full.csv`. Its assertions check: 32 rows (16 per
country); required header; permitted countries, metrics and horizons; integer,
non-negative and ordered quantiles; cumulative values at least their anchors;
exact anchor-plus-running-sum arithmetic; and non-decreasing weekly and
cumulative 90% interval widths. The previous 2026-08-03 forecast was consulted only for
calibration: its DRC +1 median of 630 from the 1 August anchor implies 4,378
on 9 August, close to the frozen 9 August count of 4,381; it was not copied.
