# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-08-12** (UTC).  This artifact forecasts reported confirmed counts only.  It is not an operational, clinical, laboratory, or individual-level forecast.

## Data and source dates

- Frozen source issue time: `2026-08-12T15:46:48Z`; source commit: `59a55cc42b97df638d8a414001e7f8b1fd45199b`; task: `numbers`, online, counts-only.
- DRC numerical input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), latest row **2026-08-10**.  Its provenance metadata is [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).  The underlying daily confirmed-case series is published at <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv>; the confirmed-death series is at <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv> (metadata checked **2026-07-17**, series latest **2026-08-10**).  The INSP report associated with the anomalous 2026-08-07 row is <https://insp.cd/sitrep-n085-mvebdb-07-08-2026/> (report date **2026-08-07**).
- Uganda numerical inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), described by [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json).  The frozen dashboard snapshot is dated **2026-07-28**; no external URL is retained in the supplied Uganda metadata, so no web-derived outbreak figure was substituted.
- Prior solution used for comparison only: `prior_forecasts/numbers/2026-08-11_full.csv`; no matching prior reasoning memo was present.

## Anchors and calendar

Affected countries are DRC and Uganda, as specified for this run.  Anchors use the latest reliable cumulative confirmed values in the supplied country files:

| country | anchor date | confirmed cases | confirmed deaths |
|---|---:|---:|---:|
| DRC | 2026-08-10 | 4,449 | 2,061 |
| Uganda | 2026-07-28 | 20 | 2 |

Weekly reporting week-ending is treated as Sunday, verified by the date sequence and calendar alignment in the supplied series.  The forecast Sundays are **2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06**.  `+0` is the anchor and is not emitted; cumulative forecast values equal anchor plus the running sum of forecast weekly-new counts.

## Forecast read and arithmetic

### DRC

The valid Sunday-to-Sunday confirmed-case increments were 1,048−808 = **240** (2026-06-14 to 2026-06-21), 2,423−1,963 = **460** (2026-07-12 to 2026-07-19), 3,802−3,262 = **540** (2026-07-26 to 2026-08-02), and 4,381−3,802 = **579** (2026-08-02 to 2026-08-09).  The most recent non-anomalous daily increments were generally 54–99 cases/day (about 540–690/week if sustained).  The 2026-08-07 row falls from 4,120 to 3,636 cases and from 1,850 to 1,551 deaths, then rebounds on 2026-08-08; it is treated as a reporting correction/backlog artifact rather than biological decrease.  The central path therefore uses weekly new cases **600, 620, 640, 660**, a shallow continuation of the recent plateau/slight increase.

The cumulative confirmed CFR at the anchor is **2,061/4,449 = 46.3%**.  Recent complete weekly death-to-case increments were 270/540 = **50.0%** (2026-07-26 to 2026-08-02) and 304/579 = **52.5%** (2026-08-02 to 2026-08-09).  Deaths are forecast with a central data-estimated CFR near **48%** and a broad **40–55%** reporting-CFR band, with the death path set to weekly new deaths **290, 300, 310, 320**.  For example, 600×0.48≈288, rounded to 290; the cumulative case median at `+4` is 4,449+(600+620+640+660) = **6,969**, and the cumulative death median is 2,061+(290+300+310+320) = **3,281**.

The DRC 50% and 90% bands widen by horizon and are intentionally broad because of the reporting correction, missing death value on 2026-08-06, sparse dates, and recent large reporting increments.  The upper tails preserve non-zero upside despite a plateauing central path.

### Uganda

The supplied Uganda case series reports cumulative confirmed cases of **20** on 2026-06-21 and then zero new confirmed cases on every listed date through 2026-07-28.  The numerical snapshot reports **2 cumulative deaths**, zero active contacts under follow-up, zero current admissions, and 18 recoveries on 2026-07-28.  The central reported-count path is consequently zero new cases and zero new deaths each week; the non-zero upper tails represent sparse-count/reporting uncertainty rather than an asserted resurgence.  The observed cumulative CFR is 2/20 = **10%**; the Uganda death upper tails are calibrated to a deliberately broad **0–25%** low-count reporting-CFR band, not a clinical assumption.

## Method and assumptions

For each country and metric, weekly-new quantiles were specified from the recent count trajectory and then accumulated for the cumulative rows.  This is a transparent small-sample scenario/quantile forecast, not a fitted mechanistic model: DRC uses a plateau/slight-growth central path with overdispersed reporting bands; Uganda uses a zero-inflated low-count path with increasing upper-tail room by horizon.  Cases and deaths are kept as separate country-metric series; deaths reflect the DRC data-estimated CFR and reporting lag qualitatively, while the very sparse Uganda series does not support a stable lag estimate.

No spillover probability, under-ascertainment estimate, curve-shape change, or operational recommendation is included.  No web-derived outbreak counts were used.

Generator: [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py).
