# 2026-09-22 reported-numbers forecast (Full, online)

## Scope and artifact

This is a four-week population-level probabilistic forecast of **reported, confirmed** case and death counts. It covers the two affected countries specified for this run: Democratic Republic of the Congo (DRC) and Uganda. It forecasts reported counts only; it does not forecast a change in transmission shape, spillover, or under-ascertainment.

The output is `forecasts/numbers/2026-09-22_full.csv`. The issue date is 2026-09-22. The next four reporting week-endings are Sundays: 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. `+0` is the country-specific numerical anchor date.

## Evidence register and anchors

| Country | Frozen numerical source read | Anchor | Rationale |
|---|---|---:|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-09-19: 7,672 cases; 3,699 deaths | Latest complete national reported-confirmed observation in the frozen series. |
| Uganda | `data/processed/uganda/numerical_data_uganda_cases.csv`; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28: 20 cases; 2 deaths | Final timestamp in the frozen national dashboard extract; the repository contains no later Uganda country count. |

For DRC provenance, the frozen metadata records the INSP processed-series URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and the source page for [INSP SitRep 128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/), dated 2026-09-19. The count values above are from the frozen repository files, not fetched from those live links. The Uganda metadata preserves the 2026-07-28 dashboard snapshot and local source paths but no durable upstream dashboard URL; no web count was substituted.

I read the newest available qualitative material in `data/{context,spread,npi,pharma}-summaries/`, the acceptance/effectiveness/other/flexible summaries under `data/web_research/`, `data/processed/README_bdbv2026_mobility_data.md`, and the 2026-09-15 reasoning/forecast as a calibration prior only. The summaries continue to identify incomplete follow-up, access constraints, late presentation and reporting delay risks, while also documenting continued response activity. Consequently the DRC interval is right-skewed and broad, but neither the qualitative sources nor the short reporting run justify a claim that the outbreak has turned epidemiologically. The mobility README reports 30,500 mean weekly Uganda-facing PoE passengers but no averaging window; it was not converted into cases, a reporting rate, or a spillover estimate.

## Trend, CFR, and forecast arithmetic

### DRC

The last five non-overlapping seven-day changes in the frozen series are +569 cases/+317 deaths (2026-08-15 to 2026-08-22), +527/+269 (to 2026-08-29), +563/+264 (to 2026-09-05), +596/+300 (to 2026-09-12), and +472/+224 (to 2026-09-19). The five-week means are 545.4 reported cases and 274.8 reported deaths per week. The latest four case increments have declined from 596 to 472, so the central reported-case path allows modest deceleration (500, 485, 470, 455) rather than asserting an epidemic turning point. Its widening upper tail permits reporting variability, delays and the contextual access/follow-up uncertainty.

The anchor crude reported CFR is 3,699 / 7,672 = **48.21%**. The last weekly reported-increment CFR is 224 / 472 = **47.46%**. Death medians of 235, 232, 228 and 223 decline more slowly than cases, representing a conservative lagged reported-death path. At `+4`, median cases are 7,672 + 500 + 485 + 470 + 455 = **9,582** and median deaths are 3,699 + 235 + 232 + 228 + 223 = **4,617**, an implied reported CFR of **48.18%**. The paired cumulative 90% endpoints at `+4` are 4,074 / 8,462 = **48.14%** and 5,814 / 12,142 = **47.88%**; the separate marginal bands thus retain the observed reported-CFR scale.

Each cumulative quantile equals the anchor plus the running sum of the same weekly-new quantile. For example, DRC `+2` median cases are 7,672 + 500 + 485 = **8,657**.

### Uganda

The final frozen observation is 20 reported confirmed cases and 2 deaths on 2026-07-28; it is 56 days old on the forecast date and has no follow-on national count in the repository. The country remains in scope as an affected, contained-but-not-closed chain, but the frozen data cannot identify a defensible non-zero central weekly reporting rate. Median new reports are therefore zero. The 50% and 90% upper paths widen (to 68 and 132 cumulative reported cases at `+4`) so that a zero median is not treated as certainty of zero reporting.

The sparse anchor's reported CFR is 2 / 20 = **10%**. At `+4`, the paired cumulative upper paths are 13 deaths/68 cases (50%) and 24/132 (90%), or 19.1% and 18.2%; these deliberately broad tails retain a plausible reported-CFR range given the very small, stale denominator. They quantify uncertainty in future reported counts from the frozen snapshot, not true incidence or cross-border events.

## Reproducibility and validation

Validation script: `reasoning/code/validate_2026-09-22_numbers_forecast_full.awk`.

Run `awk -f reasoning/code/validate_2026-09-22_numbers_forecast_full.awk forecasts/numbers/2026-09-22_full.csv`. It checks the exact header and row count, four horizons for every country/metric/type combination, non-negative ordered quantiles, non-decreasing 50% and 90% widths across horizons, cumulative values no smaller than their anchors, and the exact cumulative identity for all five quantiles. A separate calendar check confirmed that 2026-09-27 is Sunday.
