# 2026-07-28 underreporting nowcast

## Scope, date, and anchors

This is a **present-state estimate of permanent under-ascertainment**: reported confirmed counts divided by all infections or deaths that ultimately occurred.  It is neither a four-week forecast nor a correction for ordinary reporting lag/backfill. `forecast_date` is 2026-07-28, the run date supplied in the task.

I read the newest numerical series and their metadata in `data/processed/`, the qualitative summaries in `data/{context,spread,npi,pharma}-summaries/`, the acceptance/effectiveness/flexible/other-findings summaries in `data/web_research/`, and the dated prior `reasoning/2026-07-27_underreporting.md`. The prior was used as a prior check only; the present values below were re-evaluated from the repository evidence.

Included countries are DRC and Uganda. `data/spread-summaries/spread_summary.json` records active DRC transmission through 2026-07-25 in five provinces and 48 health zones. It records Uganda's last confirmed case on 2026-06-21 and a 42-day end-of-outbreak countdown after discharge of the last patient on 2026-07-16: silent but not ended. Uganda also had five locally acquired/linked cases, rather than being a medevac-only episode (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `local_cases=5`, `imported_cases=15`). France is excluded because the repository records one imported physician case with no secondary transmission and completed flight-contact follow-up. Germany is excluded because the record is a medically evacuated response worker in isolation. Those exclusions are documented in `data/spread-summaries/spread_summary.json`.

The country anchors differ because the authoritative sources have different last as-of dates, rather than treating an old dashboard value as current:

* **DRC — 2026-07-25:** 3,200 confirmed cases and 1,405 confirmed deaths in the INSP national series, whose metadata identifies these as the latest values and dates (`data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json`).
* **Uganda — 2026-07-21:** 20 confirmed cases and 2 deaths in the Uganda MoH dashboard snapshot (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`). Its metadata says the dashboard is as of 21 July and the daily cases series also ends at 20 on that date (`data/processed/uganda/numerical_data_uganda_metadata.json`; `data/processed/uganda/numerical_data_uganda_cases.csv`).

The DRC national series is preferred over the conflicting same-day press figures flagged, without a sufficiently precise cut-off, in `data/web_research/other_findings_summary.json`; it is the higher-authority, date-specific INSP source.

## Method and transformations

For each country and metric I specified one reporting-rate distribution. Its displayed quintuple is `(q05, q25, q50, q75, q95)` for `R = reported / true`. This is a judgemental evidence synthesis, not a fitted surveillance model: directly quantified signals anchor the level, while the qualitative evidence moves the centre/tails only in its supported direction. I did not convert contact-tracing percentages or the proportion of deaths outside treatment centres directly into reporting rates, because the repository supplies no valid denominator linking either quantity one-to-one to permanently unreported events.

The other rows are exact monotone transforms of the same distribution:

* `underreporting_rate(q) = 1 - R(1-q)`;
* `underreporting_factor(q) = 1 / R(1-q)`.

Thus the low endpoint for reporting is the high endpoint for the other two quantities. Arithmetic is shown below and the CSV rounds rates to three decimals and factors to two.

## DRC

### Cases

**Observed CFR coherence check.** The reported national CFR is `1,405 / 3,200 = 0.4390625 = 43.9%`. `data/web_research/flexible_summary.json` records WHO's *historical reported* BDBV CFR of 50% in DRC (2012), explicitly saying it is not a 2026 estimate. The apparent 43.9% is not elevated relative to that uncertain benchmark, so it does not independently demand a large correction for missed mild cases. It is used only as a coherence check.

**Signals and direction.** The strongest direct scale signal is the reported WHO assessment in `data/web_research/other_findings_summary.json` that true DRC scale could be two to four times official figures: mechanically, `R = 1/4` to `1/2 = 0.250–0.500`. Case capture should be lower where 32.4% of confirmed infections were found through contact follow-up, contact follow-up on 25 July was 75.6% (Ituri), 83.7% (North Kivu), 64.8% (Haut-Uélé), and 90.9% (Tshopo), all below the 95% target (`data/context-summaries/context_summary.json`). The same summary records low alert reporting, delayed results, weak data integration, incomplete laboratory logistics/diagnostic capacity, insecurity/displacement, and provisional/reclassification/harmonisation. Fear of isolation, avoidance of testing/late care, and refusals/fleeing of isolation increase the chance of missed infections (`data/web_research/acceptance_summary.json`; `data/context-summaries/context_summary.json`). The 25 July workforce disruption and strike adds a current downward pressure (`data/web_research/effectiveness_summary.json`).

Offsetting evidence prevents placing the high-reporting tail near zero: DRC had active case finding, mortality/community-death reviews and surveillance, safe-burial work, and by 19 July 16 diagnostic laboratories/testing units (`data/npi-summaries/npi_summary.json`). I retain but do not directly calibrate to the older, pooled ECDC 3.0–10.2-times estimate in `data/web_research/flexible_summary.json`, because it is dated to 13 June and not a current DRC country-specific ascertainment study.

**Combined reporting distribution:** `R = (0.200, 0.270, 0.330, 0.420, 0.600)`. The median `0.330` gives `1 / 0.330 = 3.0303`, which lies within the repository-cited two-to-four scale. The 5th-percentile reporting value allows worse combined access and acceptance gaps; the 95th value allows substantial benefit from detection expansion but remains below perfect ascertainment. Implied median total cases, for context only, are `3,200 / 0.330 = 9,696.97`, about 9,697.

Transforms, done by hand:

* underreporting rate: `(1-.600, 1-.420, 1-.330, 1-.270, 1-.200) = (0.400, 0.580, 0.670, 0.730, 0.800)`;
* factor: `(1/.600, 1/.420, 1/.330, 1/.270, 1/.200) = (1.67, 2.38, 3.03, 3.70, 5.00)` after rounding.

### Deaths

The observed CFR calculation above is also the coherent cross-metric check. Applying the explicitly uncertain, historical 50% DRC benchmark mechanically yields a relative death-to-case reporting ratio of `(0.4390625 / 0.50) = 0.878125`; multiplied by the case median, `0.330 x 0.878125 = 0.289781`, rounded to a death-reporting median of `0.290`. This is a calibration check only, not an assertion that 2026 true CFR is 50%.

Death capture plausibly falls below case capture. `data/context-summaries/context_summary.json` reports 59.4% of deaths during 24 June–19 July and 65.4% during 13–19 July occurred before access to designated treatment centres. That file and `data/web_research/acceptance_summary.json` document post-mortem swabbing/safe-burial resistance, unsafe burials, attacks/escort needs for burial teams, and insecurity disrupting burial and mortality surveillance. These signals lower death reporting and widen its lower tail. In the other direction, `data/npi-summaries/npi_summary.json` records mortality surveillance, retrospective community-death reviews, and safe/dignified burial teams. No repository number validly converts community deaths to a death-reporting fraction, so no invented multiplier is applied.

**Combined reporting distribution:** `R = (0.180, 0.250, 0.290, 0.370, 0.530)`. Median implied total deaths are `1,405 / 0.290 = 4,844.83`, about 4,845. With the case median this implies `4,844.83 / 9,696.97 = 0.4996`, about 50.0%, a coherence consequence of the labelled historical benchmark rather than an independent severity prediction.

Transforms, done by hand:

* underreporting rate: `(1-.530, 1-.370, 1-.290, 1-.250, 1-.180) = (0.470, 0.630, 0.710, 0.750, 0.820)`;
* factor: `(1/.530, 1/.370, 1/.290, 1/.250, 1/.180) = (1.89, 2.70, 3.45, 4.00, 5.56)` after rounding.

## Uganda

### Cases

The observed CFR is `2 / 20 = 0.100 = 10.0%`. The same repository-cited WHO historical benchmark is 30% for Uganda (2007), but `data/web_research/flexible_summary.json` explicitly labels it historical, reported, and not a 2026 estimate. With only 20 cases and 2 deaths, the lower apparent CFR is too sparse and non-comparable to use as a precise hidden-case estimator.

The evidence instead supports high capture: Uganda used digital contact tracing and all listed contacts completed 21-day follow-up, imposed high-risk follow-up/quarantine, activated isolation facilities, and strengthened screening (`data/npi-summaries/npi_summary.json`). The Uganda response had pre-existing treatment facilities, trained teams and pre-positioned supplies; it was in the required 42-day countdown but not yet declared ended (`data/web_research/effectiveness_summary.json`; `data/spread-summaries/spread_summary.json`). Reporting remains below perfect because the recorded five local cases, porous-border/international-trucking exposure, and ongoing countdown leave scope for infections outside known chains; the numerical dashboard is six days behind the run date (`data/context-summaries/context_summary.json`; `data/processed/uganda/numerical_data_uganda_metadata.json`).

**Combined reporting distribution:** `R = (0.550, 0.720, 0.840, 0.910, 0.970)`. Implied median total cases are `20 / 0.840 = 23.81`, about 24. The 0.970 high endpoint deliberately does not claim perfect capture.

Transforms, done by hand:

* underreporting rate: `(1-.970, 1-.910, 1-.840, 1-.720, 1-.550) = (0.030, 0.090, 0.160, 0.280, 0.450)`;
* factor: `(1/.970, 1/.910, 1/.840, 1/.720, 1/.550) = (1.03, 1.10, 1.19, 1.39, 1.82)` after rounding.

### Deaths

There is no repository numerical community-death or unsafe-burial signal specific to Uganda. Enhanced nationwide swabbing/reporting of non-trauma deaths, especially in border districts and Kampala, plus complete listed-contact follow-up support high death capture (`data/npi-summaries/npi_summary.json`). The two-death denominator is too small to force the observed 10% CFR or the historical 30% benchmark into a death-ascertainment correction. I therefore allow lower and wider death reporting than case reporting to cover a death outside detected chains without asserting a documented hidden-death cluster.

**Combined reporting distribution:** `R = (0.400, 0.600, 0.750, 0.870, 0.960)`. Median implied total deaths are `2 / 0.750 = 2.67`, about 3. At the two medians, the implied CFR is `2.67 / 23.81 = 0.112`, or 11.2%; the difference from the historical 30% benchmark is left as small-number/severity/treatment uncertainty, not reclassified as missed deaths.

Transforms, done by hand:

* underreporting rate: `(1-.960, 1-.870, 1-.750, 1-.600, 1-.400) = (0.040, 0.130, 0.250, 0.400, 0.600)`;
* factor: `(1/.960, 1/.870, 1/.750, 1/.600, 1/.400) = (1.04, 1.15, 1.33, 1.67, 2.50)` after rounding.

## Self-check

`forecasts/underreporting/2026-07-28.csv` has the requested header, 12 rows (six per included country), no horizon fields, and the required country/metric/quantity values. Every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least 1. Each row has `lo90 <= lo50 <= median <= hi50 <= hi90`; each underreporting and factor row is the reverse-quantile transform of its reporting row, agreeing within stated rounding. The larger and wider DRC estimates are justified by documented incomplete contact follow-up, access/testing/data-quality problems, distrust, insecurity and out-of-centre deaths/burial barriers; death ascertainment is lower than case ascertainment there. Uganda remains distinct because local transmission occurred but the response documented complete listed-contact follow-up, isolation and death surveillance, while its small numbers require uncertainty and rule out a perfect-capture claim.
