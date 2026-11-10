DRC reported confirmed count forecast, issued 10 November 2026

The runtime fixes forecast_date to **2026-11-10** and the information cutoff to **2026-11-10T06:09:12Z**. All fitted current-outbreak counts come only from `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. These are notification totals, not infections, onset counts, or eventual outcomes. The frozen CSV has observation dates but no publication timestamps; availability is therefore taken from the frozen-bundle contract. Summary histories corroborate publication of the latest observation on 8 November. No publication on or after 10 November without a qualifying timestamp supplies evidence.

The requested directories were inventoried. The accumulated context, spread, NPI and pharmaceutical summaries have report histories through **8 November**; their September run-output filenames do not identify the latest evidence. Web acceptance summaries have dated publications through **7 November**, effectiveness and other findings through **9 November**, and flexible research through **31 October**. Undated sources were not treated as new dated evidence. Only separable population-health findings were used. No operational biological or clinical material was sought or used.

| Frozen repository evidence (zero-based record indices) | Interpretation for the forecast |
|---|---|
| `data/context-summaries/context_summary.json`, 543, 544, 551 | Violence interrupted follow-up in North Kivu; reporting completeness for a Tshopo vaccination programme deteriorated and records were unreconciled; staffing gaps persisted. These are uncertainty signals, not numerical estimates of changes in national case reporting. |
| `data/spread-summaries/spread_summary.json`, province status fields 1, 8, 15, 44, 46, 67, 76, 83 | Ituri, North Kivu, Haut-Uele, Tshopo and Nord Ubangi remain labelled active; South Kivu ended, Bas-Uele and Sud Ubangi silent. Silent status is not proof of absence. Local improvement does not establish a national effect size. Only DRC entries inform this task. |
| `data/npi-summaries/npi_summary.json`, 306–309, 311–313 | Outreach and follow-up continued into early November alongside interruption after violence. Improvements can already contribute to the observed rates, but the net additional national effect is unidentified. |
| `data/pharma-summaries/pharma_summary.json`, 186, 192–198 | Rumours affected routine immunisation; coverage was partial, medicine availability uneven, and a further vaccination wave was reported in Tshopo. Activity and coverage do not establish an effectiveness estimate against Bundibugyo disease. The summaries do not supply a defensible additional national case or mortality reduction during this horizon. |
| `data/web_research/acceptance_summary.json`, 91, 101–103 | Reports of relaxed prevention and local resistance are qualitative and do not estimate population-wide acceptance. |
| `data/web_research/effectiveness_summary.json`, 59, 60, 65–68 | Capacity pressure, interrupted activities and uneven access coexist with local improvement and proposed response changes. Reports sharing one underlying account are not independent corroboration. No causal intervention coefficient is identified. |
| `data/web_research/other_findings_summary.json`, 67, 73–75, 79–81 | Response-review decisions are not proven implemented; prospective financing awaits approval. Conflicting tally scopes/cutoffs and an unresolved suspected-versus-confirmed patient census cannot replace the national confirmed series. Deaths caused by violence are not Ebola death observations. |
| `data/web_research/flexible_summary.json`, 131 | The 31 October Epistorm forecast predicts eventual confirmed counts by symptom-onset week, including later reports. Its target differs from reported notifications. No external forecast value or correction is transferred. |

Provenance URLs below were read as citations in frozen repository summaries on **10 November 2026**; the live outbreak pages were not fetched and supplied no counts:

- INSP [SitRep 177, data 7 November](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/), published **8 November 2026** according to summary histories. URL and reference values are corroborated by `data/processed/DRC_numerical_data_daily_metadata.json`, `insp_fallback`. Its old top-level `checked_at` is stale and is not the issue time.
- Radio Okapi, **3 November 2026**, [Beni capacity pressure](https://www.radiookapi.net/2026/11/03/actualite/sante/les-centres-de-traitement-debola-satures-des-eleves-parmi-les-malades), via effectiveness 66 and other findings 81. Only aggregate capacity and classification uncertainty are used.
- Actualite.cd, **3 November 2026**, [Bunia response consolidation and continuing community transmission](https://actualite.cd/index.php/2026/11/03/ebola-en-ituri-malgre-la-baisse-des-contaminations-des-deces-communautaires-signales), via effectiveness 68.
- Congo Quotidien, **7 November 2026**, [reported prevention behaviour](https://www.congoquotidien.com/2026/11/07/ituri-ebola-signaler-cas-proteger-soignants/), via acceptance 91; and [Kisangani review](https://www.congoquotidien.com/2026/11/07/riposte-ebola-kisangani-ajustements/), via effectiveness 59–60 and other findings 67.
- Actualite.cd, **8 November 2026**, [violence and response interruption](https://actualite.cd/index.php/2026/11/08/ebola-en-rdc-le-meilleur-remede-cest-la-paix-le-dg-de-loms-alerte-sur-les-consequences), and MediaCongo via CongoJournal, **9 November 2026**, [same underlying WHO account](https://congojournal.com/articles/11543/ebola-loms-sinquiete-des-attaques-armees-contre-les-structures-sanitaires-dans-les-zones-touchees-par-lepidemie), via effectiveness 65. These are not two independent observations of effect.
- BiFinances, **7 November 2026**, [prospective financing pending approval](https://bifinances.com/en/actualites/dr-congo-imf-staff-agreement-771-million-december-2026), via other findings 79. No effect is assigned to unreceived funding.
- Epistorm, **31 October 2026**, [onset-based weekly forecast](https://epistorm.github.io/EBV2026/forecast.html), via flexible 131. The stored round is used solely for its target definition; the mutable live page was not used.

Bounded live web research on **10 November 2026** used only forecasting-method literature: Bracher et al., published **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618). This supports using coverage and weighted interval score (WIS) to evaluate central intervals. It supplies no outbreak counts, numerical epidemiological parameters or justification for the judgment floors. No current-outbreak web count was used.

The mobility description `data/processed/README_bdbv2026_mobility_data.md`, reviewed 1 September, and the actual latest relevant tables were read. Under `data/raw/bdbv2026_mobility_data/data/`, these were `osrm/processed/osrm__travel_time__static.matrix.csv` (519 origin rows); `cross-border-movements/processed/cross_border__poe_passengers__static.csv` (7 rows, averaging dates unknown); `IDP/processed/idp__individuals__weekly.matrix.csv` (12,584 rows, dates 15 February 2016–22 December 2025); `flowminder/processed/flowminder__outflow_202604__static.matrix.csv` (467 origin rows, April 2026); and `flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` (428 destinations, June 2026). These measure different things, have partial/missing/redacted coverage, and do not provide current November national mobility. No national mobility coefficient is identifiable, so its additional log effect is zero. Border passenger data do not introduce other-country counts or a spillover forecast.

Reference-series precedence and reporting artifacts: the mounted prior reasoning describes missing observations on 1 November and a missing 30 October death cell. The current frozen reference now includes both; those historical omissions are not carried forward. The current series still lacks the 8 November endpoint and includes missing reports on 7–8 October and 2 November. Weekly endpoint differences span gaps without treating them as zero. The current reference has no decreasing cumulative confirmed observations. Qualitative tally/classification discrepancies remain unresolved and are not blended into the reference series. Prior evidence of July reconciliation motivates the later calibration window. Surveillance expansion, delayed notifications and retrospective batches can all affect reported increments; their contributions are not separately identifiable. No onset right-truncation or under-ascertainment correction is applied.

Additional pharmaceutical and non-pharmaceutical effects are both set to zero beyond the fitted recent trend, because neither has a measured national effect size and timing for this window. This does not assert that response measures have no benefit. Improvements and disruptions are accommodated by the trend and predictive uncertainty. No turning point or sudden intervention-driven decline is imposed. A current mobility coefficient, causal intervention coefficient, death-reporting delay distribution, and separate backlog-release probability are too weakly identified for defensible estimation here.


CSV: `forecasts/numbers/2026-11-10_full.csv`. Anchor: **2026-11-07: 10,920 confirmed cases and 5,323 confirmed deaths**. Both metric observations share this date.

| Horizon | Interval (start excluded, end included) | Interval days | Days from anchor |
|---|---|---:|---:|
| +1 | 2026-11-07 to 2026-11-15 | 8 | 8 |
| +2 | 2026-11-15 to 2026-11-22 | 7 | 15 |
| +3 | 2026-11-22 to 2026-11-29 | 7 | 22 |
| +4 | 2026-11-29 to 2026-12-06 | 7 | 29 |

The first interval includes days between the anchor and issue date. Those unreported days are forecast, not counted as zero.

| Weekly interval, newest first | Cases | Deaths |
|---|---:|---:|
| 2026-10-31 to 2026-11-07 | 10920 − 10467 = 453 | 5323 − 5103 = 220 |
| 2026-10-24 to 2026-10-31 | 10467 − 9964 = 503 | 5103 − 4841 = 262 |
| 2026-10-17 to 2026-10-24 | 9964 − 9455 = 509 | 4841 − 4561 = 280 |
| 2026-10-10 to 2026-10-17 | 9455 − 8978 = 477 | 4561 − 4336 = 225 |

Cases: newest week versus previous = 453/503−1 = -9.94%; latest fortnight versus previous = (453+503)/(509+477)−1 = -3.04%. L=(0.75×453+0.25×503)/7=66.500000 per day; damped weekly log-growth input g=-0.030037.

Deaths: newest week versus previous = 220/262−1 = -16.03%; latest fortnight versus previous = (220+262)/(280+225)−1 = -4.55%. L=(0.75×220+0.25×262)/7=32.928571 per day; damped weekly log-growth input g=-0.049506.

The cumulative reported death/case ratio is 5323/10920=48.75%; the newest weekly increment ratio is 220/453=48.57%. These ratios are not eventual fatality probabilities. Deaths have their own level and trend, with no fixed case-to-death multiplier or inferred delay.

The mounted prior reasoning `reasoning/2026-11-03_numbers-forecast-full.md` and its CSV were read as a prior. Only the 8 November target has calendar-matured; the current frozen reference still lacks that endpoint. No endpoint accuracy or coverage is asserted.

- cases: 7/8 days observed through 2026-11-07, increase 453; full-interval published median 580, 90% interval 377–891. Reconstructing the prior documented center through the observed day gives 507.27, so observations are 10.70% below that center. This is a partial trajectory check, not scoring a published partial forecast. Level changes 72.071429 → 66.500000; g changes 0.010178 → -0.030037.
- deaths: 7/8 days observed through 2026-11-07, increase 220; full-interval published median 306, 90% interval 193–486. Reconstructing the prior documented center through the observed day gives 267.57, so observations are 17.78% below that center. This is a partial trajectory check, not scoring a published partial forecast. Level changes 38.071429 → 32.928571; g changes 0.007477 → -0.049506.

The slower observations lower both fitted levels and growth. No separate bias adjustment is made from an incomplete endpoint. Prior uncertainty floors and dependence are retained because the small comparison does not justify narrowing them, especially with new response disruptions. Retrospective evaluation now starts on 22 August rather than 8 August so its entire four-week fit window follows the July reconciliation episode; this is a regime choice, not selection by forecast score.

Reproduce with `python reasoning/code/forecast_2026-11-10_numbers_full.py` (Python standard library only; run used 3.12.14). The script creates the CSV, this reasoning and `reasoning/2026-11-10_numbers-diagnostics.json`, choosing the next common free `_vN` suffix on reruns. Evidence prose is `reasoning/code/numbers_2026-11-10_context.md`. Input SHA-256: `94bdc46dcfe0897e233c1a8dbfae3a32f96d6131877ccb6e786d47300af877e6`.

For newest-to-oldest weekly increases W0…W3, the deterministic center is:

```text
L = (0.75 W0 + 0.25 W1) / 7
g_short = log(W0/W1)
g_long = 0.5 log((W0+W1)/(W2+W3))
g = 0.5 (0.5 g_short + 0.5 g_long)
H(d) = sum[u=1..d] (g/7) * 0.8**((u-1)/7)
r(d) = L * exp(H(d) + additional_intervention_log_effect + additional_mobility_log_effect)
B[k] = sum r(d) over interval k
```

L is placed at the anchor without a midpoint extrapolation. This is a statistical model of reported increments, not a mechanistic transmission model. The negative fitted trends reflect slower recent reported growth; no future sign change is imposed.

| Metric | g_short | g_long | g | B1 | B2 | B3 | B4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | -0.104698 | -0.015449 | -0.030037 | 522.550088 | 445.789351 | 437.529403 | 431.032216 |
| deaths | -0.174717 | -0.023307 | -0.049506 | 255.771057 | 214.639626 | 208.122818 | 203.052687 |

All judgment parameters are explicit in the code:

| Parameter | Value | Basis |
|---|---|---|
| history_weeks | 4 | Four complete weeks balance recent dynamics and reporting noise. |
| week_days | 7 | Calendar definition. |
| horizons | 4 | Four Sundays required by the task. |
| latest_level_weight | 0.75 | Retain responsive 75/25 recent-week smoothing from the prior, reassessed against new observations. |
| short_growth_weight | 0.5 | Equal weight on weekly and fortnight growth contrasts. |
| growth_shrinkage | 0.5 | Halve noisy growth extrapolation; slower reports need not imply a sustained decline. |
| weekly_growth_damping | 0.8 | Damp the magnitude of projected growth without forcing a sign reversal. |
| log_sd_base | {'cases': 0.25, 'deaths': 0.27} | Retain conservative prior reporting-risk floors, slightly higher for deaths; continued disruption discourages narrowing. |
| log_sd_per_extra_week | 0.08 | Prior elapsed-lead uncertainty allowance; includes the extra bridge day. |
| residual_rmse_inflation | 1.15 | Small-sample buffer above retrospective log RMSE. |
| minimum_calibration_outcomes | 4 | Require four completed earlier outcomes before empirical scale estimation. |
| persistent_variance_fraction | 0.65 | Shared reporting/access conditions create correlated uncertainty across horizons; judgment rather than fitted dependence. |
| cross_metric_shock_correlation | 0.6 | Shared national conditions with separate case and death processes; not a fatality conversion. |
| additional_intervention_log_effect | 0.0 | No identified additional national effect of pharmaceutical or other interventions beyond the observed trend. |
| additional_mobility_log_effect | 0.0 | Stale, partial mobility data cannot identify a November national effect. |
| backtest_first_origin | 2026-08-22 | Saturday origins whose four-week fitting windows begin after the July reconciliation episode; stricter than the prior August 8 start. |
| paths | 200000 | Monte Carlo precision for integer marginal quantiles. |
| backtest_paths | 20000 | Simulation size for small retrospective validation samples. |
| seed | 20261110 | Date-derived reproducible random stream, not tuned. |
| backtest_seed_offset | 1000 | Separate historical simulation streams. |
| rounding | floor(x+0.5) | Discretise nonnegative simulated interval increments. |
| quantile_method | empirical inverse CDF | Integer order statistics preserve exact anchor translation. |
| enforce_deaths_within_cases | True | Pathwise cumulative confirmed deaths cannot exceed cumulative confirmed cases. |

The distribution is calibration-informed rather than proven to have exact nominal coverage. Saturday retrospective origins use exactly the current 8/7/7/7-day interval structure. Only observed start/end dates and positive increments are eligible; no missing endpoint is interpolated. Historical fits use only observations dated at or before the origin; their scale estimates use only earlier-origin residuals whose outcomes are completed by that origin. Nevertheless, all observations are from the current frozen vintage: historical publication delay and later revisions cannot be reconstructed. Origins and horizons overlap, limiting effective sample size.

For each metric and horizon, residual = log(observed interval increase / B[k]). Scale = max(elapsed-lead floor, 1.15×log RMSE when at least four completed earlier residuals exist, previous-horizon scale). Floor = metric base + 0.08×max(0,(days_from_anchor−7)/7). Final scales use eligible outcomes completed by the anchor. Floors preserve allowance for reporting disruptions that smooth historical residuals may miss.

| Metric | Horizon | N | Log RMSE | Floor | Final log SD |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 10 | 0.1380 | 0.2614 | 0.2614 |
| cases | +2 | 9 | 0.1911 | 0.3414 | 0.3414 |
| cases | +3 | 8 | 0.1997 | 0.4214 | 0.4214 |
| cases | +4 | 7 | 0.2341 | 0.5014 | 0.5014 |
| deaths | +1 | 10 | 0.1559 | 0.2814 | 0.2814 |
| deaths | +2 | 9 | 0.2016 | 0.3614 | 0.3614 |
| deaths | +3 | 8 | 0.2117 | 0.4414 | 0.4414 |
| deaths | +4 | 7 | 0.2789 | 0.5214 | 0.5214 |

Retrospective coverage and WIS; all nine interval coverages and each scored outcome are in diagnostics:

| Metric | Type | Horizon | N | 50% coverage | 90% coverage | Mean WIS |
|---|---|---:|---:|---:|---:|---:|
| cases | new | +1 | 10 | 80.0% | 100.0% | 52.766 |
| cases | new | +2 | 9 | 88.9% | 100.0% | 60.384 |
| cases | new | +3 | 8 | 75.0% | 100.0% | 68.978 |
| cases | new | +4 | 7 | 85.7% | 100.0% | 83.468 |
| cases | cumulative | +1 | 10 | 80.0% | 100.0% | 52.766 |
| cases | cumulative | +2 | 9 | 77.8% | 100.0% | 103.980 |
| cases | cumulative | +3 | 8 | 75.0% | 100.0% | 165.062 |
| cases | cumulative | +4 | 7 | 71.4% | 100.0% | 243.522 |
| deaths | new | +1 | 10 | 80.0% | 100.0% | 29.952 |
| deaths | new | +2 | 9 | 88.9% | 100.0% | 32.213 |
| deaths | new | +3 | 8 | 75.0% | 100.0% | 36.772 |
| deaths | new | +4 | 7 | 71.4% | 100.0% | 46.387 |
| deaths | cumulative | +1 | 10 | 80.0% | 100.0% | 29.952 |
| deaths | cumulative | +2 | 9 | 88.9% | 100.0% | 56.787 |
| deaths | cumulative | +3 | 8 | 87.5% | 100.0% | 87.982 |
| deaths | cumulative | +4 | 7 | 85.7% | 100.0% | 132.959 |

WIS = [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 for nine central intervals; interval score = upper−lower + (2/alpha)×max(lower−observed,0) + (2/alpha)×max(observed−upper,0), alpha=1−central width. Empirical overcoverage is disclosed, not interpreted as exact calibration. Reported 10–90% intervals are nominal central probabilities of this predictive distribution; few overlapping final-vintage outcomes cannot establish nine coverage rates reliably.

Each path draws mutually independent standard normals U, V_m, A_k, D_mk and constructs:

```text
Z_m = sqrt(0.60)*U + sqrt(0.40)*V_m
E_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk
shock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)
new_mk = floor(B_mk * exp(shock_mk) + 0.5)
cumulative_mk = anchor_m + sum[j<=k] new_mj
```

Within-metric cross-horizon log-shock correlation is 0.65; cross-metric same-interval correlation is 0.60 and cross-metric different-interval correlation is 0.39, before the count cap. Death increments are capped only if cumulative deaths would exceed cumulative cases; this activated 0 times in 200,000 paths. The discretised lognormal is the observation distribution; a separate Poisson draw is not added because scale calibration already concerns observed-count variability.

Marginal quantile q is sorted_values[ceil(q×N)−1] for q=.05,.10,…,.95. loX uses q=(50−X/2)/100 and hiX uses q=(50+X/2)/100. Rounding occurs on each interval path before accumulation, never by adding marginal quantiles. Persistent shocks carry uncertainty across horizons; elapsed-lead scale increases and cumulative uncertainty accumulates. The eight-day bridge has both a longer exposure and a higher scale than a seven-day first interval. Cumulative quantiles are non-decreasing; weekly interval widths need not be, because interval length and declining centers also matter.

| Metric | Type | Horizon/date | Median | Central 90% |
|---|---|---|---:|---:|
| cases | new | +1 / 2026-11-15 | 522 | 340–804 |
| cases | new | +2 / 2026-11-22 | 446 | 254–780 |
| cases | new | +3 / 2026-11-29 | 438 | 218–877 |
| cases | new | +4 / 2026-12-06 | 431 | 189–984 |
| cases | cumulative | +1 / 2026-11-15 | 11442 | 11260–11724 |
| cases | cumulative | +2 / 2026-11-22 | 11896 | 11546–12447 |
| cases | cumulative | +3 / 2026-11-29 | 12344 | 11801–13247 |
| cases | cumulative | +4 / 2026-12-06 | 12791 | 12029–14139 |
| deaths | new | +1 / 2026-11-15 | 255 | 161–407 |
| deaths | new | +2 / 2026-11-22 | 215 | 118–388 |
| deaths | new | +3 / 2026-11-29 | 208 | 101–431 |
| deaths | new | +4 / 2026-12-06 | 203 | 86–477 |
| deaths | cumulative | +1 / 2026-11-15 | 5578 | 5484–5730 |
| deaths | cumulative | +2 / 2026-11-22 | 5797 | 5618–6087 |
| deaths | cumulative | +3 / 2026-11-29 | 6011 | 5737–6480 |
| deaths | cumulative | +4 / 2026-12-06 | 6223 | 5842–6911 |

All required checks passed: exact header, 16 unique metric×type×horizon rows, nonnegative integer and ordered quantiles, correct Sundays and elapsed days, eight-day bridge then seven-day intervals, cumulative quantiles at least the anchor and non-decreasing, and exact +1 anchor translation at every quantile. Each simulated path uses the same increments for cumulative totals. All counts are reproducible from the code and reference-series hash. The model conditions on fixed anchors and nonnegative increments and does not represent future downward revisions. Forecasts concern reported confirmed counts only; no curve-shape-change, spillover or under-ascertainment forecast is produced.
