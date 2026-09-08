# 2026-09-08 reported-numbers forecast (Full, online)

## Scope and artifact

This is a four-week, population-level probabilistic forecast of **reported confirmed** cases and deaths. It covers the active/ongoing affected countries specified for this run: Democratic Republic of the Congo (DRC) and Uganda. It forecasts reported counts only; it does not forecast transmission mechanisms, curve-shape change, spillover probability, or under-ascertainment.

The artifact is `forecasts/numbers/2026-09-08_full.csv`, with 16 rows per country. The forecast date is 2026-09-08. Weekly reporting week-ends are Sundays, verified from the calendar: 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04. `+0` is each country's numerical anchor date.

## Evidence register and anchors

| Country | Frozen numerical source read | Anchor | Why it is the anchor |
|---|---|---:|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-09-05: 6,604 cases; 3,175 deaths | The metadata identifies 5 September as the latest source observation for both confirmed-count fields. |
| Uganda | `data/processed/uganda/numerical_data_uganda_cases.csv`; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28: 20 cases; 2 deaths | The frozen dashboard snapshot is explicitly as-of 28 July and has no later numerical observation. Its final snapshot records zero active contacts and zero current admissions. |

For DRC provenance, the frozen metadata gives the two national INSP processed-series URLs, both current to 2026-09-05: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). It also records the [INSP SitRep 114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/), dated 2026-09-05. All numerical outbreak figures in the forecast come from the frozen repository files, not from those live URLs.

The Uganda processed metadata preserves the source snapshot date (2026-07-28) and local snapshot paths but not a usable originating dashboard URL. I therefore did not substitute a web count. The qualitative evidence reviewed was the repository's `data/{context,spread,npi,pharma}-summaries/`, `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`, and the mobility README. Only high-level population-surveillance context was retained. In particular, the local summaries include reported current DRC access, contact-follow-up and community-acceptance constraints (for example, [AP, 2026-09-03](https://apnews.com/article/69420bb2a0b2f7b3613f220b324088b6) and [Actualite.cd, 2026-09-07](https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte)); these widen the DRC upper tail but do not replace the numerical trend. The mobility README documents a static, non-time-aligned total of 30,500 mean weekly Uganda-facing PoE passengers across seven PoEs; it is used only to avoid a literal zero upper tail for stale Uganda reporting, not as incidence forcing or a spillover forecast.

The 2026-09-01 prior reasoning and prior forecast were inspected only for calibration. This artifact uses the newer 5 September DRC anchor and was not copied from the prior solution.

## Trend, CFR, and forecast arithmetic

### DRC

The recent weekly confirmed-count changes are +563 cases/+302 deaths (2026-08-16 to 2026-08-23), +527/+269 (2026-08-22 to 2026-08-29), and +563/+264 (2026-08-29 to 2026-09-05). These support sustained high reported incidence with modest variation, not a data-supported turning point. The case weekly-new medians are therefore 575, 600, 625, and 650: a gradual continuation around the recent 527–563 weekly run rate, with asymmetric and widening reporting uncertainty rather than a forced decline.

The anchor crude reported CFR is 3,175 / 6,604 = **48.08%**. The newest weekly reported increment CFR is 264 / 563 = **46.89%**. Death medians (275, 285, 295, 305) are set after the case path using a 47.8% continuation CFR, slightly below the anchor ratio and compatible with delayed outcome reporting. At `+4`, the median arithmetic is cases = 6,604 + 575 + 600 + 625 + 650 = **9,054** and deaths = 3,175 + 275 + 285 + 295 + 305 = **4,335**, an implied reported CFR of **47.88%**. At `+4`, paired cumulative 90% endpoints are 3,550 / 7,454 = **47.63%** and 6,050 / 12,629 = **47.91%**; the interval therefore preserves the data-supported reported-CFR scale.

For every DRC quantile, cumulative count equals its anchor plus the running sum of that quantile's weekly-new values. For example, `+2` median cases are 6,604 + 575 + 600 = 7,779, and `+4` 90% upper cases are 6,604 + 1,050 + 1,325 + 1,650 + 2,000 = 12,629. Reporting variation, incomplete follow-up, and contested access motivate right-skewed upper intervals; they are not treated as a quantified estimate of unreported infection.

### Uganda

The final frozen country snapshot is 20 reported confirmed cases and 2 deaths on 2026-07-28, with no later in-repository country count. That 42-day-old anchor is too stale to support a defensible non-zero central weekly reporting rate. The median new count is consequently zero for both metrics, while the 50% and 90% upper paths widen over time so a near-zero median does not force a zero upside. The `+4` 90% cumulative upper values are 75 cases and 18 deaths; their 24.0% reported CFR is deliberately broad but remains compatible with the sparse-count, 10% anchor-CFR setting and delayed reporting uncertainty.

This is a forecast of what could be newly reported from the stale anchor, not a claim that no infections have occurred and not a cross-border-spillover estimate. The limited source recency is the principal uncertainty, so the Uganda range is intentionally much less data-identified than the DRC range.

## Validation

Validation script: `tmp/validate_numbers_forecast_2026-09-08.awk`.

The script verifies the exact header, 32 rows and 16 per country, integer non-negative ordered quantiles, Sunday horizons and anchor-day spacing, widening interval widths, and the cumulative identity at every quantile. It also confirms that cumulative values never fall below their respective anchors. The checked output has one country-metric-type-horizon row per required combination.
