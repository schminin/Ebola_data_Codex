DRC reported confirmed count forecast — 17 November 2026

The runtime contract and `run-context.json` fix forecast_date to **2026-11-17**, with information cutoff **2026-11-17T00:37:04Z**; `bundle-metadata.json` confirms frozen availability. All current-outbreak case and death observations come exclusively from `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. These are reported confirmed counts, not infections or eventual outcomes. The source has observation dates rather than publication timestamps, so availability is taken from the frozen-bundle contract; dated summary histories corroborate publication of the latest observation on 15 November. No post-cutoff evidence is used.

The requested directories were inventoried. The accumulated context, spread, NPI and pharmaceutical summary histories extend through **15 November**; September run-output filenames are not the latest evidence dates. Web acceptance histories extend through **12 November**, effectiveness through **16 November**, other findings through **14 November**, and flexible research through **11 November**. Only separable population-health summaries were used; ambiguous biological or clinical material was excluded. Live searches were restricted to forecast-evaluation literature. No live current-outbreak figures entered the model.

Evidence used (indices are zero-based):

| Repository file | Records / safe finding | Forecast implication |
|---|---|---|
| `data/context-summaries/context_summary.json` | 602, 606, 612, 616–622: insecurity, strikes/payment delays, and inadequate communications and mobility resources in November | Reporting and response continuity are uncertain; retain conservative uncertainty floors. No quantified national transmission coefficient is inferred. |
| `data/spread-summaries/spread_summary.json` | Province status fields 1, 8, 44, 46, 83 remain active for Ituri, North Kivu, Haut-Uélé, Tshopo and Nord Ubangi; 15 South Kivu ended, 67 Bas-Uélé silent, 76 Sud Ubangi ended | Geographic heterogeneity does not identify a national turning point. Silent does not mean zero. The prior called Sud Ubangi silent; this frozen record instead says ended. Only DRC records inform this forecast. |
| `data/npi-summaries/npi_summary.json` | 344–345, 348–350: community surveillance and public outreach continued through 14 November | Response activity can already influence fitted reports. Activity counts alone do not identify an additional effect size during the forecast. |
| `data/pharma-summaries/pharma_summary.json` | 198, 200, 205: vaccination activity continued, with incomplete coverage reporting and unspecified product/timing; 210 provides only high-level evidence that a study remains ongoing | Neither campaign activity nor study status supplies a measured national effectiveness estimate. No extra pharmaceutical reduction is applied, and no biological or clinical implementation detail is used. |
| `data/web_research/acceptance_summary.json` | 80: distant, unverified financial-accountability opinions; 110–111: August stated intentions with uncertain representativeness | No defensible current national acceptance coefficient. No causal effect assigned to social-media opinions. |
| `data/web_research/effectiveness_summary.json` | 71–73: assistance not reaching frontline recipients, checkpoint wage strikes, and partial service restoration with the strike continuing | Both adverse disruption and some recovery are plausible; neither has a measured national effect. Shared underlying accounts are not independent evidence. |
| `data/web_research/other_findings_summary.json` | 53, 84: incomplete financial accounting, and announced direct worker payments without established implementation | Do not equate missing accounts with proven diversion or promised payments with resolved interruption. |
| `data/web_research/flexible_summary.json` | 140: WHO/Imperial/INRB model-based projection and transmission estimates; 142: financing shortfall | The external model is directionally more pessimistic than recent notification increments; preserve broad upper tails. Its target definition and reporting-delay adjustments cannot be reconciled from the safe stored summary, so no projection value, ascertainment multiplier or reproduction-number estimate is transferred. Funding need is not an effect-size estimate. |

The external forecast's faster-growth signal conflicts with the approximately level recent national reported increments. Both can arise with differing time references and targets. It is not treated as an observed-count disagreement or blended into the confirmed series. No source provides a well-identified imminent national intervention-driven turning point. Additional pharmaceutical and NPI effects are separately zero *beyond the fitted trend*: this is an identification choice, not a claim that response activities have no benefit. Additional mobility effects are also zero because the mobility inputs are stale and partial. No under-ascertainment correction is made.

Provenance URLs read from the frozen repository summaries on **17 November 2026** (these outbreak pages were not fetched live and supplied no numerical observations):

- INSP [SitRep 184, observation date 14 November](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/), publication **15 November 2026** per the summary histories. Source URL also in `data/processed/DRC_numerical_data_daily_metadata.json`, `insp_fallback`.
- Radio Okapi, **13 November 2026**, [Komanda–Yedi wage strike](https://www.radiookapi.net/2026/11/13/actualite/sante/ebola-en-ituri-les-prestataires-de-controle-et-prevention-en-greve-sur), via effectiveness 72.
- RTVH, **14 November 2026**, [partial restoration of service](https://rtvh.net/butembo-ebola-les-prestataires-de-la-riposte-allegent-leur-greve-pour-quatre-jours/), via effectiveness 73 and other findings 84.
- BBC via KBC, **13 November 2026**, [frontline funding concerns](https://www.kbc.co.ke/msf-millions-of-ebola-dollars-missing-while-virus-spreads-in-drc/), via effectiveness 71 and other findings 53; MSF Canada public post, **16 November 2026**, [response gaps](https://www.reddit.com/r/doctorswithoutborders/comments/1xxy33t/democratic_republic_of_congo_persistent_gaps/), via effectiveness 71. These repeat related concerns and are not independent effect estimates.
- U-Report, **23 August 2026**, [stated acceptance poll](https://drc.ureport.in/opinion/15720/), via acceptance 110–111. No assumed representativeness or extrapolation to November.
- Public Reddit discussion, **12 November 2026**, [distant accountability opinions](https://www.reddit.com/r/PrepperIntel/comments/1xun0s1/ebola_in_dr_congo_millions_of_dollars_going/), via acceptance 80. Used only to reject its interpretation as measured local acceptance.
- WHO Member State briefing, **11 November 2026**, [population-level model summary](https://apps.who.int/gb/mspi/pdf_files/2026/11/Item1_11-11.pdf), via flexible 140; only the separable high-level stored summary was considered, without opening the mixed briefing.
- IOM, **10 November 2026**, [regional financing shortfall](https://iom.int/news/71-ebola-cases-detected-drc-routes-funding-gap-risks-outbreak-remaining-out-control-iom-warns), via flexible 142. No regional number is used to forecast DRC counts.

Bounded live web research on **17 November 2026** located Bracher et al., published **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618). It supports assessing central predictive intervals with coverage and weighted interval score (WIS). It supplies no current-outbreak counts or numerical epidemiological inputs, and does not justify the judgment uncertainty floors.

Mobility review: `data/processed/README_bdbv2026_mobility_data.md` (reviewed 1 September) and the actual tables beneath `data/raw/bdbv2026_mobility_data/data/` were inspected: `osrm/processed/osrm__travel_time__static.matrix.csv` (519 origin rows, 2,070 missing cells); `cross-border-movements/processed/cross_border__poe_passengers__static.csv` (seven rows, unknown averaging dates); `IDP/processed/idp__individuals__weekly.matrix.csv` (12,584 rows, dates 15 February 2016–22 December 2025); `flowminder/processed/flowminder__outflow_202604__static.matrix.csv` (467 origin rows, April 2026, 57,339 missing cells); and `flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` (428 destinations, June 2026). Road impedance, passenger estimates, relocations and subscriber presence are distinct measures. None identifies current November national mobility. Missing/redacted entries are not zeros; no national coefficient or spillover outcome is inferred.

Reference precedence: the numerical metadata documents known source conflicts, including 30 October deaths (reference 5,058 versus alternate parser 5,372) and 6 November cases (reference 10,878 versus parser 10,879). The reference values are retained. The prior's missing 8 November endpoint is now present (10,990 cases, 5,354 deaths); the new anchor is 14 November, and the 15 November endpoint remains absent. Recent gaps include 7–8 October confirmed cells and the absent 2 November row. Exact seven-day endpoint differences span missing daily reports without treating them as zeros. There are no downward cumulative revisions in the fitted recent window. Earlier reconciliation and reporting artifacts motivate excluding July from the entire calibration fit window. Weekly aggregation reduces but cannot separate delayed reports, backlog release, surveillance changes and underlying incidence. Reporting-date counts do not receive an onset right-truncation adjustment. The model conditions on fixed anchors and nonnegative increments; future downward revisions are outside its distribution.

Method and reproducibility

Run `python reasoning/code/forecast_2026-11-17_numbers_full.py` from the repository (Python standard library only). The script writes a CSV, this reasoning, and diagnostics, selecting the next shared free `_vN` suffix on reruns. Its prose input is `reasoning/code/numbers_2026-11-17_context.md`; all computed tables are appended automatically. Every CSV value, including all 19 quantiles per row, is generated by code. Dates, labels and interval definitions follow the runtime contract. Diagnostics contain fitted arithmetic, input hash, all parameters, every retrospective residual, all nine interval coverage rates and scored outcomes.

For each metric independently, with W0…W3 the four newest weekly reported increases:

```text
L = (0.75 W0 + 0.25 W1)/7
g_short = log(W0/W1)
g_long = 0.5 log((W0+W1)/(W2+W3))
g = 0.5 (0.5 g_short + 0.5 g_long)
H(d) = sum[u=1..d] (g/7) 0.8**((u−1)/7)
r(d) = L exp(H(d) + pharmaceutical_effect + npi_effect + mobility_effect)
B[k] = sum r(d) over interval k
```

The daily level is placed at the anchor without midpoint extrapolation. A negative or positive fitted growth rate decays toward zero without an imposed sign reversal. This statistical model is of reported counts; no transmission, biological, or clinical implementation model is used. Deaths are modeled independently in their mean, rather than as a fixed fatality fraction or a delay-transformed case series.

For each path, draw independent standard normal U, V_m, A_k, D_mk:

```text
Z_m = sqrt(0.60) U + sqrt(0.40) V_m
E_mk = sqrt(0.60) A_k + sqrt(0.40) D_mk
shock_mk = s_mk [sqrt(0.65) Z_m + sqrt(0.35) E_mk]
new_mk = floor(B_mk exp(shock_mk) + 0.5)
cumulative_mk = anchor_m + sum[j<=k] new_mj
```

If necessary, a death increment is capped so cumulative confirmed deaths never exceed cumulative confirmed cases on a path. Before this cap, within-metric cross-horizon log-shock correlation is 0.65; cross-metric same-interval correlation is 0.60 and cross-metric different-interval correlation is 0.39. This is statistical dependence from shared reporting/access conditions, not a fatality conversion. A separate Poisson draw is not added because the discretised lognormal models observed-count variability directly. Quantile p is sorted_values[ceil(pN)−1], p=.05,.10,…,.95; loX and hiX use p=(50−X/2)/100 and (50+X/2)/100. Rounding occurs on interval paths before accumulation, ensuring exact +1 anchor translation. Marginal quantiles after +1 need not add.

All judgment parameters (names match code):

| Parameter | Value | Basis |
|---|---|---|
| `history_weeks` | 4 | Recent dynamics with some reporting-noise smoothing; unchanged from prior. |
| `week_days`, `horizons` | 7, 4 | Calendar definition and requested four Sundays. |
| `latest_level_weight` | 0.75 | Responsive 75/25 recent-week smoothing, retained after partial prior check. |
| `short_growth_weight` | 0.5 | Equal weekly and fortnight growth weight. |
| `growth_shrinkage` | 0.5 | Halve noisy extrapolated growth. |
| `weekly_growth_damping` | 0.8 | Gradually damp growth magnitude without forcing a turning point. |
| `log_sd_base` | cases 0.25; deaths 0.27 | Conservative prior reporting-risk floors, slightly larger for deaths. New strikes and access disruption do not support narrowing. |
| `log_sd_per_extra_week` | 0.08 | Increasing elapsed-lead uncertainty, including the extra bridge day. |
| `residual_rmse_inflation` | 1.15 | Small-sample buffer on retrospective log residual RMSE. |
| `minimum_calibration_outcomes` | 4 | Minimum completed outcomes before using empirical RMSE. |
| `persistent_variance_fraction` | 0.65 | Shared reporting and access conditions across horizons; judgment, not estimated correlation. |
| `cross_metric_shock_correlation` | 0.60 | Shared conditions affect both metrics, with separate remaining noise. |
| `additional_pharmaceutical_log_effect` | 0 | No identified national incremental effectiveness and timing beyond fitted reports. |
| `additional_npi_log_effect` | 0 | Outreach and interruptions have no defensible net national causal coefficient. |
| `additional_mobility_log_effect` | 0 | Stale and partial mobility data. |
| `external_projection_weight` | 0 | External target/adjustments cannot be aligned; it informs caution but is not blended. |
| `backtest_first_origin` | 2026-08-22 | Saturday origin with four-week fitting window after the July reconciliation episode; same regime choice as prior. |
| `paths`, `backtest_paths` | 200,000; 20,000 | Monte Carlo resolution for final and retrospective quantiles. |
| `seed`, `backtest_seed_offset` | 20261117; 1000 | Date-derived fixed random streams, not tuned. |
| `rounding`, `quantile_method` | floor(x+0.5); empirical inverse CDF | Nonnegative integer outputs and exact translation at +1. |
| `enforce_deaths_within_cases` | true | Confirmed deaths are a subset of confirmed cases cumulatively. |

The prior partial comparison uses its published L values (66.5 cases/day, 32.928571 deaths/day), published g values (−0.030037, −0.049506), and damping 0.8, reconstructed through seven observed days. Those are comparison constants from `reasoning/2026-11-10_numbers-forecast-full.md`, not current-model parameters. The prior script itself is not mounted. The rounded published g values make the reconstructed partial centers approximate; they are not published partial forecast quantiles. `prior_forecasts/numbers/2026-11-10_full.csv` supplies the prior full-interval quantiles. Its sole calendar-matured horizon is 15 November; absent that endpoint, endpoint error and coverage cannot yet be assessed.

Calibration and limitations

Saturday historical origins use the same 8/7/7/7-day interval structure. Fits use only four weeks ending at each origin; neither missing fitting endpoints nor missing scoring endpoints are interpolated. For each metric/horizon residual = log(observed increase/B[k]). At each origin, scale is max(elapsed-lead floor, 1.15×RMSE of eligible earlier residuals if at least four exist, previous-horizon scale). Only residuals whose endpoints have occurred by that origin are eligible. Final scales use outcomes completed by the anchor. The floor is metric_base + 0.08×max(0,(days_from_anchor−7)/7). Thus the eight-day bridge has longer exposure and a slightly larger scale than seven days. Across horizons, relative interval uncertainty expands, while cumulative uncertainty also incorporates earlier uncertain increments. Absolute weekly widths need not increase if centers decrease or interval length changes.

Retrospective evaluation uses the current frozen vintage, not historical publication vintages; revisions and information delays cannot be reconstructed. Overlapping origins and horizons reduce effective sample size. Nominal central 10–90% intervals come from a coherent, calibration-informed distribution; exact nominal frequentist coverage is not established. The prior and this run show conservative overcoverage, disclosed below rather than hidden. Retaining floors despite smooth recent residuals is a judgment about disruption risk, not an empirical calibration claim. These data are too thin to estimate separate backlog-release probabilities, publication-delay distributions, causal intervention effects, a death-reporting lag or a current national mobility coefficient.

WIS = [0.5×absolute median error + sum(alpha/2×interval score)]/9.5 over the nine central intervals, with alpha=1−width/100 and interval score = upper−lower + (2/alpha)max(lower−observed,0) + (2/alpha)max(observed−upper,0). This evaluates sharpness and misses together. All nine coverage rates are saved alongside WIS. The artifact forecasts reported confirmed counts only: it produces no curve-shape-change, spillover, or under-ascertainment forecast.

CSV: `forecasts/numbers/2026-11-17_full.csv`. Diagnostics: `reasoning/2026-11-17_numbers-diagnostics.json`. Reference CSV SHA-256: `e75e405d812394fad800461afb412dd9c778187f965cd1e4f01495dab1a081ac`. Python: 3.12.14.

Anchor: **2026-11-14: 11,376 confirmed cases and 5,568 confirmed deaths**. Both metric observations share this date.

| Horizon | Target Sunday | Interval days | Days from anchor |
|---|---|---:|---:|
| +1 | 2026-11-22 | 8 | 8 |
| +2 | 2026-11-29 | 7 | 15 |
| +3 | 2026-12-06 | 7 | 22 |
| +4 | 2026-12-13 | 7 | 29 |

Weekly changes, newest first, use exact reported endpoints:

| End date | Cases | Deaths |
|---|---:|---:|
| 2026-11-14 | 11376 − 10920 = 456 | 5568 − 5323 = 245 |
| 2026-11-07 | 10920 − 10467 = 453 | 5323 − 5103 = 220 |
| 2026-10-31 | 10467 − 9964 = 503 | 5103 − 4841 = 262 |
| 2026-10-24 | 9964 − 9455 = 509 | 4841 − 4561 = 280 |

Cases: weekly change 456/453−1 = 0.66%; fortnight change (456+453)/(503+509)−1 = -10.18%. L=(0.75×456+0.25×453)/7=65.035714 per day; g_short=0.006601; g_long=-0.053669; g=-0.011767. Interval centers B1…B4: 516.640772, 447.596808, 444.329968, 441.733742.

Deaths: weekly change 245/220−1 = 11.36%; fortnight change (245+220)/(262+280)−1 = -14.21%. L=(0.75×245+0.25×220)/7=34.107143 per day; g_short=0.107631; g_long=-0.076614; g=0.007754. Interval centers B1…B4: 274.125868, 241.432969, 242.600956, 243.539428.

Reported cumulative death/case ratio = 5568/11376 = 48.95%; latest increment ratio = 245/456 = 53.73%. Neither is an eventual fatality probability; deaths have their own fitted level and trend.

Mounted prior comparison (partial trajectories, not endpoint scores):

- cases: 7/8 days observed through 2026-11-14, increase 456, reconstructed prior center 458.07 (-0.45% relative difference). Full-interval published median 522, central 90% 340–804. The 2026-11-15 endpoint is absent.
- deaths: 7/8 days observed through 2026-11-14, increase 245, reconstructed prior center 224.47 (+9.15% relative difference). Full-interval published median 255, central 90% 161–407. The 2026-11-15 endpoint is absent.

Relative to the prior, the fitted case level falls slightly (66.5 to 65.0357) and the death level rises (32.9286 to 34.1071). Case growth is closer to flat and death growth becomes mildly positive. This refresh follows reported increments, with no separate bias adjustment from the incomplete comparison. All uncertainty floors and dependence assumptions are retained.

| Metric | Horizon | Calibration N | Log RMSE | Floor | Final SD |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 11 | 0.1352 | 0.2614 | 0.2614 |
| cases | +2 | 10 | 0.1857 | 0.3414 | 0.3414 |
| cases | +3 | 9 | 0.1900 | 0.4214 | 0.4214 |
| cases | +4 | 8 | 0.2206 | 0.5014 | 0.5014 |
| deaths | +1 | 11 | 0.1602 | 0.2814 | 0.2814 |
| deaths | +2 | 10 | 0.2083 | 0.3614 | 0.3614 |
| deaths | +3 | 9 | 0.1996 | 0.4414 | 0.4414 |
| deaths | +4 | 8 | 0.2608 | 0.5214 | 0.5214 |

Retrospective coverage and mean WIS (all nine coverages and every outcome are in diagnostics):

| Metric | Type | Horizon | N | 50% coverage | 90% coverage | WIS |
|---|---|---:|---:|---:|---:|---:|
| cases | new | +1 | 11 | 81.8% | 100.0% | 52.262 |
| cases | new | +2 | 10 | 80.0% | 100.0% | 60.091 |
| cases | new | +3 | 9 | 77.8% | 100.0% | 67.395 |
| cases | new | +4 | 8 | 87.5% | 100.0% | 79.683 |
| cases | cumulative | +1 | 11 | 81.8% | 100.0% | 52.262 |
| cases | cumulative | +2 | 10 | 80.0% | 100.0% | 102.355 |
| cases | cumulative | +3 | 9 | 77.8% | 100.0% | 160.127 |
| cases | cumulative | +4 | 8 | 75.0% | 100.0% | 234.520 |
| deaths | new | +1 | 11 | 63.6% | 100.0% | 30.756 |
| deaths | new | +2 | 10 | 80.0% | 100.0% | 33.827 |
| deaths | new | +3 | 9 | 77.8% | 100.0% | 35.485 |
| deaths | new | +4 | 8 | 75.0% | 100.0% | 44.284 |
| deaths | cumulative | +1 | 11 | 63.6% | 100.0% | 30.756 |
| deaths | cumulative | +2 | 10 | 90.0% | 100.0% | 58.632 |
| deaths | cumulative | +3 | 9 | 88.9% | 100.0% | 86.062 |
| deaths | cumulative | +4 | 8 | 75.0% | 100.0% | 128.003 |

| Metric | Type | Target Sunday | Median | Central 90% |
|---|---|---|---:|---:|
| cases | new | 2026-11-22 | 517 | 335–794 |
| cases | new | 2026-11-29 | 448 | 255–785 |
| cases | new | 2026-12-06 | 444 | 221–887 |
| cases | new | 2026-12-13 | 442 | 193–1012 |
| cases | cumulative | 2026-11-22 | 11893 | 11711–12170 |
| cases | cumulative | 2026-11-29 | 12348 | 11998–12899 |
| cases | cumulative | 2026-12-06 | 12802 | 12256–13714 |
| cases | cumulative | 2026-12-13 | 13260 | 12488–14634 |
| deaths | new | 2026-11-22 | 274 | 173–435 |
| deaths | new | 2026-11-29 | 242 | 133–436 |
| deaths | new | 2026-12-06 | 242 | 117–500 |
| deaths | new | 2026-12-13 | 244 | 103–575 |
| deaths | cumulative | 2026-11-22 | 5842 | 5741–6003 |
| deaths | cumulative | 2026-11-29 | 6088 | 5892–6407 |
| deaths | cumulative | 2026-12-06 | 6337 | 6029–6864 |
| deaths | cumulative | 2026-12-13 | 6591 | 6155–7384 |

All self-checks passed: exact header and 16 unique rows, integer nonnegative ordered quantiles, strictly future Sundays, eight-day bridge then seven-day intervals, cumulative quantiles at least anchor and non-decreasing, exact +1 anchor translation, and pathwise accumulation. Death caps activated 0 times in 200,000 paths. Every quantile is computed by the script; cumulative marginal quantiles after +1 are never obtained by adding marginal interval quantiles.
