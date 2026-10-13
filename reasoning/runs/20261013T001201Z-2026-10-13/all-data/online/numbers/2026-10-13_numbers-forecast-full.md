# DRC reported confirmed counts: 13 October 2026

The forecast is `forecasts/numbers/2026-10-13_full.csv`. It contains 16 rows for cases/deaths × new/cumulative × four Sunday horizons, with the median and central 10%, 20%, …, 90% predictive intervals. The frozen information cutoff is **2026-10-13T00:38:29Z** and the forecast date is **2026-10-13**.

This is a forecast of **reported confirmed counts** only. It does not estimate infections, ascertainment, spillover, or a future date of curve-shape change.

## Frame and anchor

The required DRC reference series, `data/processed/DRC_numerical_data_daily.csv`, reports both targets through **2026-10-10**. The anchors are therefore:

- confirmed cases: **8,978**;
- confirmed deaths: **4,336**.

The first four Sundays strictly after issuance are **18 October, 25 October, 1 November, and 8 November 2026**. They are 8, 15, 22, and 29 days after the anchor. Thus `new` at +1 covers **11–18 October inclusive**, an eight-day bridge. The later `new` rows cover 19–25 October, 26 October–1 November, and 2–8 November, each seven days. Missing cumulative observations on 7–8 October are not treated as zero; the 10 October cumulative totals are used as the anchor.

The source CSV SHA-256 is `90e42680c7b4f3f281cb7f3184b8a072154e28e555b47d994bc78a93782b9875`. The metadata's GitHub-series entries stop at 9 October, but its documented INSP fallback adds 10 October, and the combined reference CSV contains that row. This is an internal provenance difference, not a disagreement with the required series: all forecast calculations use the combined CSV exactly as instructed.

## Evidence reviewed

Directories were listed before selecting the newest material. Only population-level surveillance and response context was retained; operational biological and clinical material was excluded.

| Repository evidence | Latest relevant content | Use in forecast |
|---|---|---|
| `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json` | Confirmed national cases and deaths through 10 October. | Sole source of current-outbreak anchors, rate fitting, and retrospective outcomes. |
| `data/context-summaries/context_summary.json` | INSP reports through 11 October describe incomplete reporting, access/security constraints, response-capacity limitations, and heterogeneous community cooperation. | Supports a reporting-uncertainty floor; no event is translated into an unmeasured national multiplier. |
| `data/spread-summaries/spread_summary.json` | Reports through 11 October retain active geographic heterogeneity; Dakwa was newly affected in the report published 9 October. | Does not support imposing a national turning point solely from the recent aggregate decline. |
| `data/npi-summaries/npi_summary.json` | Reports through 11 October describe ongoing engagement, follow-up, and response activities with uneven reach. | Existing response effects may already be present in reported rates; no additional step effect is assumed. |
| `data/pharma-summaries/pharma_summary.json` | Reports through 11 October show continuing but heterogeneous vaccination activity among response personnel. | The summaries do not identify a defensible national near-term effect size for either reported target; additional modeled effect is zero. |
| `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json` | Sources published through 12 October and accessed by 13 October. | Recent reports combine official downtrend claims with continuing surveillance, access, financing, and trust concerns. They inform uncertainty, not current counts. |
| `data/processed/README_bdbv2026_mobility_data.md` and all five families under `data/raw/bdbv2026_mobility_data/` | Static road impedance; partial historical relocation, short-trip, IDP, and border summaries, mostly ending months before issuance. | Too stale, partial, or non-national to identify an October national count-rate coefficient. Additional mobility effect is zero. |
| `reasoning/2026-10-06_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-10-06_full.csv` | Previous issue for the same task. | Used as a prior and checked against the updated repository series, as described below. |

Selected dated public context already captured in the repository summaries is cited here for traceability. These sources were not used for current counts:

- ABC News/AP, **7 October 2026**, [Ebola creates new hot spots in Congo as responders describe mistrust and resource constraints](https://www-cdn.abcnews.com/International/wireStory/ebola-creates-new-hot-spots-congo-responders-describe-137062715), accessed 13 October in the repository summaries. Its high-level account supports persistent surveillance and access uncertainty.
- RTNC, **9 October 2026**, [national update and reported downtrend](https://rtnc.cd/rdc-ebola-62-nouveaux-cas-confirmes-et-30-deces-enregistres-en-24-heures/), accessed 13 October. It reports improvement in some locations, but does not establish a causal intervention effect.
- Congo TV News, **9 October 2026**, [mixed provincial trends and surveillance caveats](https://congotvnews.com/news/dr-congo-ebola-cross-border-risk), accessed 13 October. The repository summary records both falling reports and warnings that gaps could obscure transmission.
- Radio Okapi, **8 October 2026**, [Beni service-continuity statement](https://www.radiookapi.net/2026/10/08/actualite/sante/aucun-centre-de-traitement-debola-na-ferme-ses-portes-beni), accessed 13 October. This supports continuity of response activity but supplies no measured count effect.
- Actualite.cd, **9 October 2026**, [reported incidents affecting response teams in Biakato](https://actualite.cd/index.php/2026/10/09/ituri-12-jeunes-arretes-biakato-apres-des-incidents-visant-la-riposte-contre-ebola), accessed 13 October. This is qualitative evidence of access uncertainty, not a national coefficient.
- DRC Prime Minister's Office, **8 October 2026**, [G20-plus financing commitments](https://www.primature.gouv.cd/2026/10/08/reunion-du-g20-sur-ebola-29-milliards-usd-mobilises-judith-suminwa-appelle-a-transformer-les-engagements-en-actions-concretes/), accessed 13 October. Commitments and reported disbursements do not establish a realized effect within four weeks.

Bounded live web research was limited to forecast methodology:

- Bracher, Ray, Gneiting and Reich, published **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), accessed 13 October 2026. It supports probabilistic central intervals and weighted interval score diagnostics.
- Worden et al., published **5 August 2019**, [Projections of epidemic transmission during an ongoing DRC Ebola outbreak](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0007512), accessed 13 October 2026. Only its high-level forecasting finding is used: short-horizon reported case forecasts can be based on recent multiweek counts and ratios and should be validated by horizon. No biological, clinical, or operational content was used.

No live web source supplied, corrected, or checked a 2026 case or death count.

## Mounted prior comparison

The 6 October forecast was anchored on 2 October at 8,442 cases and 4,080 deaths. Its first target was 11 October, with median bridge increases of 562 cases and 281 deaths and central 90% intervals of 372–848 and 181–439.

The target date has passed, but the updated repository series stops on **10 October**, one day before that target. Therefore an exact horizon score is unavailable and no interpolated value is substituted. Through 10 October, the observed eight-day changes were:

```text
cases:  8,978 - 8,442 = 536
deaths: 4,336 - 4,080 = 256
```

Both partial-horizon values lie inside the prior first-horizon 50% and 90% intervals and are near its medians, but this is not a completed-horizon validation. It gives no reason for a directional correction. The new fit updates the level with the latest complete weekly changes and retains the prior forecast's conservative horizon-growing uncertainty floors. It does not copy the prior simulated values.

## Recent rate arithmetic

Exact seven-day differences aligned backward from the 10 October anchor are:

| Interval endpoints | Cases | Deaths |
|---|---:|---:|
| 3–10 October | 8,978 − 8,544 = **434** | 4,336 − 4,114 = **222** |
| 26 September–3 October | 8,544 − 8,067 = **477** | 4,114 − 3,901 = **213** |
| 19–26 September | 8,067 − 7,672 = **395** | 3,901 − 3,699 = **202** |
| 12–19 September | 7,672 − 7,200 = **472** | 3,699 − 3,475 = **224** |

Cases fell 9.0% in the newest week relative to the preceding week, but the newest fortnight (911) is 5.1% above the prior fortnight (867). Deaths rose 4.2% week over week and the newest fortnight (435) is 2.1% above the prior fortnight (426). This mixed, nearly level pattern does not support a sharp turning point.

The cumulative reported death/case ratio at the anchor is 4,336/8,978 = **48.3%**, and the newest aligned weekly increment ratio is 222/434 = **51.2%**. These are descriptive reported-count ratios, not an eventual case-fatality estimate. Deaths are modeled separately because reported deaths can relate to earlier cases and because reporting patterns differ; no same-week fixed ratio or unobserved delay distribution is imposed.

## Forecast model and judgment parameters

The generator is `reasoning/code/forecast_2026-10-13_numbers_full.py`; exact fitted values, every retrospective residual, all 19 output quantiles for every target, and validation results are in `reasoning/2026-10-13_numbers-diagnostics.json`. Run the generator from the repository root with Python's standard library. Existing forecast artifacts are never overwritten; the next free `_vN` suffix is selected.

For each metric, let `W0,W1,W2,W3` be the four weekly changes above, newest first. The fitted daily level and weekly growth are:

```text
L = (0.75*W0 + 0.25*W1) / 7
g_short = log(W0/W1)
g_long  = 0.5*log((W0+W1)/(W2+W3))
g = 0.50 * (0.50*g_short + 0.50*g_long)
```

The newest week gets 75% level weight to remain responsive, while the preceding week gets 25% to reduce sensitivity to a single reporting week. Short and fortnight growth receive equal weight, then growth is shrunk 50% toward zero because four weekly values cannot establish a durable exponential trend.

Numerically:

| Metric | `L` per day | `g_short` | `g_long` | fitted weekly `g` |
|---|---:|---:|---:|---:|
| cases | (0.75×434 + 0.25×477)/7 = **63.5357** | −0.094472 | 0.024752 | **−0.017430** |
| deaths | (0.75×222 + 0.25×213)/7 = **31.3929** | 0.041385 | 0.010453 | **0.012960** |

For future day `d` after the anchor, projected growth is damped by 0.8 per week:

```text
h(d) = sum(u=1..d) [(g/7) * 0.8**((u-1)/7)]
daily_center(d) = L * exp(h(d))
B[k] = sum of daily_center(d) over interval k
```

This damping gradually flattens either sign of extrapolated growth; it does not force a reversal. Summing the daily centers over interval lengths `[8,7,7,7]` gives the unrounded marginal medians:

| Metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases | 503.022 | 433.721 | 429.040 | 425.332 |
| deaths | 253.098 | 223.893 | 225.706 | 227.167 |

All numerical judgment parameters are explicit:

| Parameter | Value | Rationale |
|---|---:|---|
| Monte Carlo paths / seed | 200,000 / 20261013 | Stable reproducible integer quantiles. |
| history | four 7-day changes | Balances recent response with smoothing of daily reporting noise. |
| latest-week level weight | 0.75 | Emphasizes the newest complete week without using it alone. |
| short-growth weight | 0.50 | Equal blend of one-week and fortnight trend signals. |
| growth shrinkage | 0.50 | Limits extrapolation from a short, mixed recent history. |
| growth damping | 0.80 per week | Lets fitted growth flatten with lead time without imposing a turning point. |
| case log-SD floor | 0.25 + 0.08×horizon index | Retains material reporting and trajectory uncertainty. |
| death log-SD floor | 0.27 + 0.08×horizon index | Slightly wider because death reporting/outcome timing adds uncertainty. |
| residual inflation | 1.15× log-RMSE | Allows for limited retrospective sample size. |
| persistent variance fraction | 0.65 | Represents national conditions persisting across horizons. |
| cross-metric normal correlation | 0.60 | Represents shared national surveillance/access shocks while preserving separate targets. |
| added intervention effect | 0.0 log units | Existing effects may be in recent counts; evidence does not identify an additional near-term national coefficient. |
| added mobility effect | 0.0 log units | Available mobility evidence does not identify an October national coefficient. |

## Uncertainty and horizon dependence

Weekly Saturday anchors starting 8 August were used for a small rolling-origin check with the same `[8,7,7,7]` interval structure. Each origin was fitted from its preceding four exact weekly changes; missing future endpoints were excluded rather than filled. Log error is `log(observed/B[k])`. The final marginal log-SD is the maximum of the horizon floor, 1.15 times log-RMSE, and the preceding horizon's SD:

| Metric | Horizon | Matured intervals | Log-RMSE | Floor | Final log-SD |
|---|---|---:|---:|---:|---:|
| cases | +1 | 8 | 0.1592 | 0.25 | **0.25** |
| cases | +2 | 7 | 0.2086 | 0.33 | **0.33** |
| cases | +3 | 6 | 0.1874 | 0.41 | **0.41** |
| cases | +4 | 5 | 0.1737 | 0.49 | **0.49** |
| deaths | +1 | 8 | 0.1693 | 0.27 | **0.27** |
| deaths | +2 | 7 | 0.2252 | 0.35 | **0.35** |
| deaths | +3 | 6 | 0.2240 | 0.43 | **0.43** |
| deaths | +4 | 5 | 0.2430 | 0.51 | **0.51** |

The judgment floors dominate at every horizon. This is intentional: eight or fewer overlapping outcomes from today's final-vintage series cannot establish reliable tail calibration. In-sample 90% coverage was 100% in all eight metric/horizon cells, while inner-interval coverage was variable; exact coverage and mean WIS are saved in the diagnostics. These are calibration-informed nominal intervals, not certified frequentist coverage.

For path `i`, metric `m`, and interval `k`, the simulation uses standard-normal persistent and interval shocks:

```text
Z_mi  = sqrt(0.60)*U_i  + sqrt(0.40)*V_mi
E_mik = sqrt(0.60)*A_ik + sqrt(0.40)*D_mik
shock_mik = s_mk * [sqrt(0.65)*Z_mi + sqrt(0.35)*E_mik]
new_mik = floor(B_mk * exp(shock_mik) + 0.5)
cumulative_mik = anchor_m + sum(j<=k) new_mij
```

`U` and `A` are shared across cases and deaths; `V` and `D` are metric-specific. Consequently, each metric's cross-horizon log-shock correlation is 0.65, same-interval cross-metric correlation is 0.60, and different-interval cross-metric correlation is 0.39. These are dependence judgments about shared reporting and national conditions, not biological parameters. They make cumulative uncertainty accumulate coherently instead of treating every week as unrelated.

Confirmed cumulative deaths are capped pathwise at cumulative confirmed cases if necessary. The cap activated on **0 of 800,000 simulated metric-interval opportunities**, so it did not affect any output. Quantiles are empirical inverse-CDF order statistics `sorted[ceil(n*p)-1]` at 5%, 10%, …, 95%. Later cumulative quantiles are taken directly from cumulative paths; marginal quantiles are never added. Only at +1 does every cumulative quantile equal the anchor plus the matching new-count quantile.

Relative uncertainty grows with lead time because `s_mk` increases at every horizon. The +1 new-count row spans eight days, so its absolute width reflects one more day than later new-count rows. At later horizons, increasing trajectory uncertainty outweighs the shorter seven-day interval. Positive path dependence causes cumulative interval widths to expand further across horizons.

## Generated forecast summary

| Metric | Type | Sunday | Median | Central 90% interval |
|---|---|---|---:|---:|
| cases | new | 2026-10-18 | 503 | 333–761 |
| cases | new | 2026-10-25 | 434 | 252–747 |
| cases | new | 2026-11-01 | 429 | 218–845 |
| cases | new | 2026-11-08 | 426 | 190–955 |
| cases | cumulative | 2026-10-18 | 9,481 | 9,311–9,739 |
| cases | cumulative | 2026-10-25 | 9,922 | 9,594–10,432 |
| cases | cumulative | 2026-11-01 | 10,361 | 9,847–11,209 |
| cases | cumulative | 2026-11-08 | 10,801 | 10,073–12,075 |
| deaths | new | 2026-10-18 | 253 | 162–394 |
| deaths | new | 2026-10-25 | 224 | 126–400 |
| deaths | new | 2026-11-01 | 226 | 111–460 |
| deaths | new | 2026-11-08 | 227 | 98–526 |
| deaths | cumulative | 2026-10-18 | 4,589 | 4,498–4,730 |
| deaths | cumulative | 2026-10-25 | 4,818 | 4,640–5,100 |
| deaths | cumulative | 2026-11-01 | 5,049 | 4,770–5,523 |
| deaths | cumulative | 2026-11-08 | 5,286 | 4,889–6,000 |

The exact 19 quantiles behind every row are the arrays generated by the cited script and copied into both the CSV and diagnostics JSON. Later cumulative medians need not equal the anchor plus the sum of marginal new medians because all are marginal quantiles of a joint path distribution.

## Self-check and limitations

The generator asserts the exact 27-column header, 16 unique rows, the four Sunday dates, anchor leads 8/15/22/29, nonnegative ordered integer quantiles, cumulative quantiles at least the relevant anchor, cumulative quantiles non-decreasing by horizon, and exact +1 cumulative/anchor/new equality at all 19 quantiles. It also checks pathwise cumulative identities and the death-within-case constraint. All checks passed and are recorded in `reasoning/2026-10-13_numbers-diagnostics.json`.

The data are sufficient for a transparent short-horizon forecast of reported counts, but too thin for a defensible national causal intervention coefficient, mobility coefficient, reporting-delay distribution, or precise tail calibration. None is asserted. Reporting disruption, backlog release, or a change in ascertainment could move reported counts without the same change in underlying incidence; this forecast represents that risk through dispersion rather than forecasting unreported infections.
