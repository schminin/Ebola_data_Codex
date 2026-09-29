# DRC reported-numbers forecast — 2026-09-29

## Scope, cutoff, and artifact

This is a population-level forecast of **reported confirmed** DRC cases and deaths only. It is not an estimate of infections, under-ascertainment, curve-shape change, or spillover. The issue date is **2026-09-29** and the frozen-data cutoff is **2026-09-29T08:48:40Z**. The artifact is `forecasts/numbers/2026-09-29_full.csv`; the deterministic generator and its built-in validation are `reasoning/code/forecast_2026-09-29_numbers_full.py`.

The next four Sundays strictly after the issue date are 2026-10-04, 2026-10-11, 2026-10-18, and 2026-10-25. The first is an eight-day bridge from the anchor; the remaining intervals are seven days.

## Evidence register

| Input read | What was used | Limits and role |
|---|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | The national cumulative confirmed series. The latest complete DRC row is **2026-09-26: 8,067 cases and 3,901 deaths**. | This is the sole source of current-outbreak numbers and the sole numerical fitting input. The linked upstream provenance recorded in `DRC_numerical_data_daily_metadata.json` is [INSP SitRep 135, 2026-09-26](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) (PDF: [26 September 2026](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf)). These links were not fetched; values come from the frozen CSV. |
| `data/{context,spread,npi,pharma}-summaries/` (including 2026-09-26/28 updates) and `data/web_research/{effectiveness,acceptance,other_findings,flexible}_summary.json` | High-level evidence is mixed: local response activity continues, but the summaries describe uneven reach and response interruption in some locations. The locally retained evidence also reports official improvement claims alongside WHO's mixed provincial assessment ([AP, 2026-09-23](https://apnews.com/article/congo-ebola-world-health-organization-29cfe29c1d1885e398d87cadd38368fadd)) and a later ministry improvement claim ([Radio Okapi, 2026-09-27](https://www.radiookapi.net/2026/09/27/actualite/sante/la-situation-debola-evolue-favorablement-en-rdc-selon-le-ministere-de-la)). | These inputs set uncertainty, not a count or a causal effectiveness value. The summaries record no defensible near-term effect size to apply to reported totals, so no intervention multiplier is imposed. The URLs/dates above are source records retained in the repository; no additional web count was substituted. |
| `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/` | Reviewed as required. | The mobility snapshot is static/partial and does not identify a national weekly reported-count rate at this cutoff; it was not numerically used. |
| Prior forecast: `reasoning/2026-09-22_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-09-22_full.csv` | Its DRC anchor was 2026-09-19 (7,672 cases; 3,699 deaths). | The first prior target was 2026-09-27, but the frozen current series ends on 2026-09-26, so no target-date observation exists for a scored comparison. At one day before that target, the series had added 395 cases and 202 deaths; this is not treated as a completed-horizon calibration result. It does support updating the central rate downward from the prior forecast's +1 medians of 500 and 235. |

No live web search was used. All current-outbreak figures above therefore trace to the required frozen repository series, and every external URL mentioned is dated and comes from a repository-held source record.

## Anchor and recent reported dynamics

`anchor_date` is **2026-09-26** for both metrics, because it is the latest complete row on or before the cutoff. Thus the anchors are 8,067 confirmed cases and 3,901 confirmed deaths. The missing death field on 2026-09-16 is not imputed; selecting the complete 2026-09-26 row avoids it.

Non-overlapping reported changes calculated directly from the national series are:

| End date | Cases in interval | Deaths in interval | Interval length |
|---|---:|---:|---:|
| 2026-08-30 | 6,100 − 5,584 = 516 | 2,950 − 2,680 = 270 | 7 days |
| 2026-09-06 | 6,686 − 6,100 = 586 | 3,226 − 2,950 = 276 | 7 days |
| 2026-09-13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 | 7 days |
| 2026-09-20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 | 7 days |
| 2026-09-26 | 8,067 − 7,733 = 334 | 3,901 − 3,732 = 169 | 6 days |

The latest six-day annualised rate is 334 / 6 × 7 = **389.7** cases/week and 169 / 6 × 7 = **197.2** deaths/week. The most recent four full/near-full periods show a meaningful reported slowdown. It supports modest central deceleration, but not a claim of established control: qualitative evidence is geographically mixed and reported-count changes can include delay and ascertainment variation. There is no latest-period evidence here of a numerical backlog dump; uncertainty nevertheless widens for reporting and trajectory uncertainty.

## Joint predictive distribution and arithmetic

The code creates 200,000 reproducible joint paths (`SEED = 20260929`). For metric \(m\), path \(i\), and forecast interval \(k\), it generates:

\[
N_{m,i,k}=\operatorname{round}\left[B_{m,k}E_{m,i}\exp(S_i+M_{m,i}+W_{m,i,k})\right].
\]

The named parameters are exactly those in the script:

| Parameter | Cases | Deaths | Basis for judgment |
|---|---:|---:|---|
| `BASE_INCREMENTS` (bridge, then 7-day weeks) | 450, 355, 315, 280 | 230, 200, 180, 160 | The bridge centres on the latest rate: 334 / 6 × 8 = 445.3 (rounded to 450) and 169 / 6 × 8 = 225.3 (rounded conservatively to 230); following weekly centres preserve a moderate observed deceleration rather than force zero growth. |
| `SHARED_LOG_SD` | 0.18 | 0.18 | A common national reporting/trajectory shock, inducing positive dependence across both metrics and all horizons. |
| `METRIC_COMMON_LOG_SD` | 0.17 | 0.15 | Persistent metric-specific reporting variation; it does not assume a fixed future case-fatality ratio. |
| `WEEK_LOG_SD` | 0.15, 0.17, 0.19, 0.21 | 0.14, 0.16, 0.18, 0.20 | Horizon-growing weekly variation for an increasingly uncertain reported path. |
| `ESCALATION_PROBABILITY` / `ESCALATION_MULTIPLIER` | 0.08 / 1.70 | 0.08 / 1.60 | An explicit small, shared adverse scenario for unresolved surveillance/access and mixed geographic evidence. It supplies a right tail; it is not a biological or intervention-effect claim. |

Here \(S_i\), \(M_{m,i}\), and \(W_{m,i,k}\) are zero-mean Normal log shocks with the listed standard deviations. \(E_{m,i}\) is 1 except on the shared 8% escalation paths, when it takes the listed multiplier. The shared shocks and shared escalation indicator make paths across horizons and metrics dependent. All increments are non-negative integers. Cumulative paths are generated *before* quantiles as

\[
C_{m,i,k}=A_m+\sum_{j=1}^{k}N_{m,i,j},
\]

where \(A_m\) is the metric anchor. The CSV reports 5th, 10th, ..., 95th empirical percentiles (linearly interpolated then rounded); hence `loX`/`hiX` are the specified central intervals. Quantiles of cumulative totals are deliberately not computed by adding marginal new-count quantiles. At +1, the exact identity does hold at every exported quantile because the cumulative path is the integer anchor plus the same first increment.

## Output check and interpretation

The resulting medians are:

| Metric | +1 new / cumulative | +2 new / cumulative | +3 new / cumulative | +4 new / cumulative |
|---|---:|---:|---:|---:|
| Cases | 462 / 8,529 | 366 / 8,899 | 325 / 9,228 | 289 / 9,522 |
| Deaths | 236 / 4,137 | 206 / 4,345 | 185 / 4,533 | 165 / 4,700 |

The central values differ slightly from the base increments because the 8% right-tail mixture is part of the one forecast distribution. Case cumulative 90% ranges widen from 8,350–8,887 at +1 to 8,996–10,563 at +4; the comparable death ranges widen from 4,049–4,302 to 4,423–5,213. This reflects accumulated shared and weekly uncertainty, including the longer first bridge, rather than a prediction that the upper tail will occur.

Run `python reasoning/code/forecast_2026-09-29_numbers_full.py` from the repository root to regenerate the forecast (a rerun automatically creates `_v2`, `_v3`, etc.). Its `validate()` function checks the exact 27-column header/16-row structure before writing, non-negative ordered quantiles, all cumulative values at or above their anchors, cumulative quantile monotonicity over horizons, and the required +1 anchor-plus-new identity. The generated CSV was also inspected: its dates are Sundays; `days_from_anchor` is 8, 15, 22, and 29; and it has exactly four DRC case/death new/cumulative horizons.
