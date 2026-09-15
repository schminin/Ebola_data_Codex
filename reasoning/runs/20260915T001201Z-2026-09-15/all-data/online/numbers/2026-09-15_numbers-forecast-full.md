# 2026-09-15 reported-numbers forecast (Full, online)

## Scope and artifact

This is a four-week, population-level probabilistic forecast of **reported confirmed** cases and deaths. It covers the two countries stipulated as affected for this run: Democratic Republic of the Congo (DRC) and Uganda. It forecasts reported counts only; it is not a forecast of a change in transmission shape, cross-border spillover, or under-ascertainment.

The output is `forecasts/numbers/2026-09-15_full.csv`. The issue date is 2026-09-15. The next four reporting week-endings are Sundays: 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. `+0` is each country's own numerical anchor date.

## Evidence register and anchors

| Country | Frozen numerical source read | Anchor | Anchor rationale |
|---|---|---:|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-09-12: 7,200 cases; 3,475 deaths | This is the newest complete reported-confirmed national observation in the frozen series. |
| Uganda | `data/processed/uganda/numerical_data_uganda_cases.csv`; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28: 20 cases; 2 deaths | This is the final timestamp in the frozen dashboard extract; no newer country count is present in the repository. |

For DRC provenance, the frozen metadata records the national INSP processed-series URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), plus [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/), dated 2026-09-12. All count values used here come from the frozen repository, not from these live URLs. The Uganda metadata preserves the 2026-07-28 snapshot date and local source paths but no durable originating dashboard URL; no web count was substituted.

I also read the newest available qualitative material in `data/{context,spread,npi,pharma}-summaries/`, the acceptance/effectiveness/other/flexible summaries in `data/web_research/`, and `data/processed/README_bdbv2026_mobility_data.md`. The 12 September DRC summaries record incomplete surveillance/follow-up and access/acceptance constraints in several areas, which supports a right-skewed DRC reporting range. They also record continuing response measures, but without a numerical signal sufficient to impose a turning point. The mobility README's 30,500 mean weekly Uganda-facing PoE passengers is static and lacks an averaging window, so it was **not** converted to incidence, a reporting rate, or a spillover estimate.

The 2026-09-08 reasoning note and its prior forecast under `prior_forecasts/` were inspected for calibration only. They were not copied. No external epidemiological parameter or web-derived current count was used.

## Trend, CFR, and forecast arithmetic

### DRC

The four latest non-overlapping seven-day reported changes are +569 cases/+317 deaths (2026-08-15 to 2026-08-22), +527/+269 (to 2026-08-29), +563/+264 (to 2026-09-05), and +596/+300 (to 2026-09-12). Their means are 563.8 cases and 287.5 deaths per week. The last observed week is above that mean and the data do not support a turning point, so the case medians are 600, 615, 630, and 645 weekly reports. The widening, right-skewed ranges allow ordinary reporting variation and the contextual surveillance/access uncertainty without interpreting the upper tail as an estimate of unreported infection.

The anchor crude reported CFR is 3,475 / 7,200 = **48.26%**; the last weekly reported-increment CFR is 300 / 596 = **50.34%**. Death medians of 300, 308, 316, and 324 use an approximately 50%-of-contemporaneous-case continuation scale, while retaining the cumulative reported-CFR scale. At `+4`, median cases are 7,200 + 600 + 615 + 630 + 645 = **9,690** and median deaths are 3,475 + 300 + 308 + 316 + 324 = **4,723**, for an implied reported CFR of **48.74%**. At `+4`, the paired cumulative 90% endpoints are 3,995 / 8,200 = **48.72%** and 6,335 / 12,900 = **49.11%**. Thus the separate marginal case/death bands retain a data-supported cumulative-CFR scale.

Each cumulative quantile is the anchor plus the running sum of the same weekly-new quantile. For example, DRC `+2` median cases are 7,200 + 600 + 615 = **8,415**, while the `+4` 90% upper case total is 7,200 + 1,000 + 1,250 + 1,550 + 1,900 = **12,900**.

### Uganda

The final frozen numerical observation is 20 reported confirmed cases and 2 deaths on 2026-07-28. It is 49 days old on the forecast date and has no follow-on country count, so it cannot identify a defensible non-zero central weekly reporting rate. Per the task scope Uganda is retained as an affected, contained-but-not-closed country; its median new reports are zero, but its 50% and 90% upper paths widen so that a zero median does not encode certainty of zero future reporting.

The sparse anchor's reported CFR is 2 / 20 = **10%**. To keep the tail coherent with this extremely small denominator, the `+4` upper paths are 47 cases/10 deaths (50%) and 95 cases/19 deaths (90%), corresponding to 21.3% and 20.0% cumulative reported CFR. Those values are deliberately broad but remain within the uncertainty compatible with two reported deaths in twenty cases; they represent reporting uncertainty from the stale freeze, not an assertion about true incidence or a cross-border event.

## Reproducibility and validation

Generation script: `tmp/generate_numbers_forecast_2026-09-15.py`.

Validation script: `tmp/validate_numbers_forecast_2026-09-15.py`.

The validation run confirms the exact header, 32 rows (16 per country), non-negative integer ordered quantiles, Sunday horizons and correct anchor-day spacing, widening weekly-new and cumulative 50%/90% widths, cumulative values no smaller than their anchors, and the cumulative identity for all five quantiles at every horizon.
