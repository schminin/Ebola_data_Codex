# 2026-07-27 reported-count forecast — Full / counts-only

## Scope and output

- Issue date: **2026-07-27** (frozen-source issue time: 2026-07-27T21:22:44Z).
- Affected countries retained: **DRC** and **Uganda**. Uganda is retained because its locally acquired chain is contained but not formally closed in the supplied inputs; recovered medevac-only cases would not have qualified.
- Forecast target: reported **confirmed** cumulative cases and confirmed deaths, plus the increment between reporting horizons. This is not an infection, onset, spillover, under-ascertainment, or curve-shape forecast.
- CSV: `forecasts/numbers/2026-07-27_full.csv`.
- Reproducible build and checks: `tmp/build_numbers_forecast.py` (Python standard library only).

The Sunday week-ending convention was checked from the run calendar: 2026-08-02, 09, 16 and 23 are Sundays. `+1` is eight calendar days from the DRC Saturday anchor and 12 days from the Uganda Tuesday anchor; subsequent horizon dates are seven days apart. In the CSV, each `new` row is the reported increment from the preceding horizon (from the anchor for `+1`), so each percentile-level cumulative value is exactly the country/metric anchor plus the running sum of same-percentile `new` rows.

## Evidence read

The mounted numerical sources were read in full:

| Country | In-repository source | Latest reliable anchor | Anchor |
|---|---|---:|---:|
| DRC | `data/processed/DRC_numerical_data_daily.csv` | 2026-07-25 | 3,200 confirmed cases; 1,405 confirmed deaths |
| Uganda | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, cross-checked with `data/processed/uganda/numerical_data_uganda_cases.csv` | 2026-07-21 | 20 confirmed cases; 2 deaths |

DRC provenance is retained in `data/processed/DRC_numerical_data_daily_metadata.json`: its two component raw-series URLs are [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv); the metadata records the final source date as 2026-07-25. Uganda’s mounted metadata (`data/processed/uganda/numerical_data_uganda_metadata.json`) identifies the dashboard snapshot as of 2026-07-21, but does not retain a source URL; no web figure was substituted for that source.

There is no mounted `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, or `data/web_research/` directory, and no prior `reasoning/2026-07-27_numbers-forecast-full.md` was available before this run. Their absence is treated as wider uncertainty, not as evidence of improved control.

Two external methodological/context references were consulted on 2026-07-27, but **no current-outbreak count from either was used**. WHO’s [29 May 2026 Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON605) explicitly warns that newly reported confirmed cases/deaths can be backlog samples rather than newly acquired infections; this supports broad observation uncertainty around the 22 July DRC jump. The same source gives a 30–50% historical BDBV CFR range. The [2019 DRC real-time EVD projections paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6695208/) illustrates stochastic, overdispersed Ebola projections; it informed the use of a correlated stochastic reporting-scale forecast rather than an over-precise deterministic extrapolation.

## Recent-count read and arithmetic

### DRC

- Cumulative reported CFR at the anchor: `1,405 / 3,200 = 43.9%`.
- Latest seven-day difference: 18 July `2,344 cases, 930 deaths` to 25 July `3,200, 1,405` = **+856 cases, +475 deaths**, a reported death/case increment ratio of `475 / 856 = 55.5%`.
- The 13–25 July difference is `3,200 − 2,011 = 1,189` cases and `1,405 − 754 = 651` deaths, or `54.8%` on reported increments.
- The 22 July daily report adds 369 cases and 236 deaths. That is a conspicuous reporting artifact versus adjacent daily changes, not evidence by itself of a one-day transmission surge. It is why the central path is not fitted to that one jump and why the upper intervals are broad.

The case central increments are therefore **[950, 1,200, 1,500, 1,850]** (cumulative median: 4,150; 5,350; 6,850; 8,700): increasing, but less reliant on the single 22 July dump than a naive daily exponential fit. I did not impose a turning point because the supplied recent cumulative series does not support one.

Deaths use an explicitly lagged reported-cohort calculation. The median cohort CFR is 50%, between the 43.9% anchor CFR and the 55.5% latest-seven-day reported ratio. Applying it to the one-interval-lag case path `[856, 950, 1,200, 1,500]` yields death medians **[428, 475, 600, 750]**. The 5th/25th/50th/75th/95th cohort-CFR values are **40%, 45%, 50%, 53%, 56%**: they span the observed cumulative/recent reported ratios and keep the end-of-horizon implied cumulative CFR in the 40–45% range, with the gap below the cohort CFR caused by the explicit reporting lag.

### Uganda

The case series is flat at 20 from 21 June through 21 July (30 days); the 21 July numerical snapshot has zero active contacts under follow-up and zero current admissions, with 18 recoveries. This supports a zero median in every new-report interval, but not a zero upper interval: the short series and ongoing regional outbreak leave material recurrence/detection uncertainty. The observed anchor CFR is `2 / 20 = 10%`, too thin to treat as a precise rate.

The Uganda forecast is a deliberately small three-scenario reported-count mixture: 74% no further reports, 20% limited reports `[1,1,2,3]`, and 6% resurgence `[3,5,7,10]`. Its exact 5th/25th/50th/75th/95th reported-case paths are the CSV’s intervals. Deaths are zero in the no-report and limited scenarios and lag the resurgence `[0,1,2,3]`; by week four the 95th-percentile incremental CFR is `6 / 25 = 24%`, a conservative upper tail for a 2-death/20-case base rather than a median claim.

## Probabilistic construction

For DRC, the script uses a common latent severity draw `Z ~ Normal(0,1)` across all four horizons. At horizon *h*, reported case increment is

`round(m_h × exp(s_h × Z))`, where `m = [950,1200,1500,1850]` and `s = [0.46,0.56,0.66,0.76]`.

The increasing `s` values represent compounded uncertainty in reporting backlog, ascertainment, and unobserved short-term growth—not a biological reproduction-number estimate. Death increments use the same draw and the percentile-dependent, data-calibrated cohort CFR above. The common draw makes horizon increments correlated; consequently the output can correctly sum percentile-level increments into cumulative quantities. For example, DRC case `+1` has median `950`, 50% interval `697–1,296`, and 90% interval `446–2,025`.

For Uganda, a fixed 100,000-draw uniform scenario grid corresponds exactly to the stated 74/20/6 mixture. This preserves a zero median while leaving non-zero 90% upper bounds. All draws and output values are non-negative integers.

## Validation performed

`tmp/build_numbers_forecast.py` asserts all of the following before writing the CSV:

- exact header and 32 total rows (16 per country);
- four Sunday horizons and correct `days_from_anchor`;
- non-negative, ascending quantiles in every row;
- non-decreasing 90% widths across both new and cumulative horizons;
- every cumulative percentile equals anchor plus the running sum of matching-percentile new values and is at least its anchor.

The validated output contains 16 rows each for DRC and Uganda. No files outside `forecasts/`, `reasoning/`, and `tmp/` were written.
