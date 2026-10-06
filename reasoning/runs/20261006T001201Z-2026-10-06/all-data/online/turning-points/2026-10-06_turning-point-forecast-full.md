# DRC turning-point forecast: 2026-10-06

## Scope, cutoff and interpretation

This is a non-actionable, population-level forecast of the probability that the shape of the **reported** national curve of new confirmed cases or new confirmed deaths changes at a weekly endpoint. It forecasts curve regimes, not case or death totals, transmission-control advice, or operational response activity. The regimes are mutually exclusive endpoint classifications: `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the last three. A path that turns temporarily and returns to the anchor trajectory is classified by its net endpoint, as required.

Run contract: forecast date **2026-10-06 UTC**; shared information cutoff **2026-10-06T14:39:38Z**; country **DRC** only. Current-outbreak numerical values in this artifact come only from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), not from web pages. The processed series ends on 2026-10-02, which is therefore the latest usable report date on or before the cutoff.

The reproducibility script is [`reasoning/code/turning_points_generate.py`](code/turning_points_generate.py). It reads the local series, calculates the window diagnostics below, applies the named scenario-score parameters in the script, writes the CSV, quantizes to two decimals while preserving the aggregate identities, and asserts the 40-row schema and bounds.

## Evidence reviewed and source discipline

Local current-outbreak and context inputs reviewed:

- Numerical anchor and all arithmetic: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The metadata records the upstream INSP provenance and the local latest date/value; the local processed series is the sole numerical source for this forecast.
- Latest qualitative context: [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/context-summaries/context_run_2026-09-26.json`](../data/context-summaries/context_run_2026-09-26.json), [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), [`data/spread-summaries/run_output_2026-09-28.json`](../data/spread-summaries/run_output_2026-09-28.json), and [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json). These were used for high-level reporting completeness, geographic heterogeneity, access/security, community engagement, and surveillance-response context.
- Latest pharmaceutical/health-service summary reviewed: [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json) and [`data/pharma-summaries/run_output_2026-09-28.json`](../data/pharma-summaries/run_output_2026-09-28.json). No mature, observed population-level effect estimate was available by the cutoff that could defensibly be converted into a four-week curve-regime parameter, so no pharmaceutical-effect term is used.
- Web-research summaries reviewed: [`data/web_research/effectiveness_summary.json`](../data/web_research/effectiveness_summary.json), [`acceptance_summary.json`](../data/web_research/acceptance_summary.json), [`other_findings_summary.json`](../data/web_research/other_findings_summary.json), and [`flexible_summary.json`](../data/web_research/flexible_summary.json). Operational biological or clinical details were not used.
- Mobility inventory and limitations: [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md) and [`data/raw/bdbv2026_mobility_data/manifest.json`](../data/raw/bdbv2026_mobility_data/manifest.json). These are partial, static or lagged datasets rather than a current national time series, so they were not converted into a numeric forcing term.

Bounded public, non-actionable context sources (accessed 2026-10-06) were:

- WHO Disease Outbreak News, published **2026-09-25**, which described an early-September resurgence followed by a decline in the seven-day moving average, while emphasizing large provincial/health-zone differences and response constraints: <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618>.
- Associated Press, published **2026-10-02**, which described North Kivu as contributing a large share of new cases since late August, multiple local outbreaks with differing intensity, and surveillance staffing/payment problems. I used this as qualitative heterogeneity and reporting-uncertainty context, not for current counts: <https://apnews.com/article/congo-ebola-outbreak-virus-4c79b59ec81a08675d2506c9e176d125>.
- Radio Okapi, published **2026-10-03**, reporting an official assessment of fewer new cases and fewer active areas while also noting ongoing reports elsewhere. This is treated as an official qualitative claim, not an independently verified intervention effect: <https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante>.
- CDC's population-surveillance trend-method overview, accessed **2026-10-06**, for the general point that reporting delays and ordinary reporting fluctuations need adjustment when interpreting short-term trend changes; no CDC outbreak estimate was imported: <https://www.cdc.gov/cfa-behind-the-model/php/data-research/rt-estimates/index.html>.
- Held and Meyer, *Forecasting Based on Surveillance Data* (2018), accessed **2026-10-06**, for the use of probabilistic rather than point forecasts for routine surveillance counts: <https://arxiv.org/abs/1809.03735>.

WHO/other weekly summaries were not combined with the daily DRC count series. Their role here is qualitative interpretation only.

## Anchor and horizons

The anchor date is the latest date on or before the cutoff on which the DRC series reports either cumulative confirmed cases or cumulative confirmed deaths: **2026-10-02**.

| metric | anchor cumulative value | anchor date |
|---|---:|---|
| confirmed cases | 8,442 | 2026-10-02 |
| confirmed deaths | 4,080 | 2026-10-02 |

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

Each is a point-in-time endpoint comparison with the anchor trajectory. Probabilities are therefore not cumulative and need not be monotone across horizons.

## Recent curve read

All differences below are differences in the cumulative reported series and therefore represent windows of **new reported** cases or deaths. They are diagnostics only; no point count is forecast in the CSV.

### Confirmed cases

- Latest seven-day increment: `8,442 − 7,989 = 453` (2026-09-26 through 2026-10-02).
- Preceding seven-day increment: `7,989 − 7,614 = 375` (2026-09-19 through 2026-09-25).
- Week-over-week ratio: `453 / 375 = 1.208`, a **20.8% increase** in the reported weekly increment.
- Latest 14-day increment: `8,442 − 7,614 = 828`; preceding 14-day increment: `7,614 − 6,522 = 1,092`; ratio `828 / 1,092 = 0.758`, a **24.2% decrease**.
- Latest 28-day increment: `8,442 − 6,522 = 1,920`; preceding 28-day increment: `6,522 − 4,209 = 2,313`; ratio `1,920 / 2,313 = 0.830`, a **17.0% decrease**.
- Fourteen-day cumulative log growth: `ln(8,442 / 7,614) / 14 = 0.007374/day`; descriptive doubling time `ln(2) / 0.007374 = 94.00 days`.
- Twenty-eight-day cumulative log growth: `ln(8,442 / 6,522) / 28 = 0.009216/day`; descriptive doubling time `ln(2) / 0.009216 = 75.21 days`.

Read: the most recent reported new-case curve **reaccelerated after a short trough**, but the broader 14- and 28-day increments remain below their preceding windows. This is a rebound superimposed on a still-decelerating medium-term trajectory, not enough evidence for either a settled peak or a durable national acceleration.

### Confirmed deaths

- Latest seven-day increment: `4,080 − 3,852 = 228` (2026-09-26 through 2026-10-02).
- Preceding seven-day increment: `3,852 − 3,676 = 176` (2026-09-19 through 2026-09-25).
- Week-over-week ratio: `228 / 176 = 1.295`, a **29.5% increase** in the reported weekly increment.
- Latest 14-day increment: `4,080 − 3,676 = 404`; preceding 14-day increment: `3,676 − 3,134 = 542`; ratio `404 / 542 = 0.745`, a **25.5% decrease**.
- Latest 28-day increment: `4,080 − 3,134 = 946`; preceding 28-day increment: `3,134 − 1,916 = 1,218`; ratio `946 / 1,218 = 0.777`, a **22.3% decrease**.
- Fourteen-day cumulative log growth: `ln(4,080 / 3,676) / 14 = 0.007448/day`; descriptive doubling time `ln(2) / 0.007448 = 93.07 days`.
- Twenty-eight-day cumulative log growth: `ln(4,080 / 3,134) / 28 = 0.009421/day`; descriptive doubling time `ln(2) / 0.009421 = 73.58 days`.

Read: the reported new-death curve shows a **stronger short-term rebound than cases**, but its medium-term trajectory is also decelerating. Deaths receive more reporting-uncertainty weight because the local summaries document community-death ascertainment problems, reconciliation issues, and uneven access; a death backfill can create a late increase without a contemporaneous change in transmission.

I did not calculate an Rt proxy. A generation-time assumption is unnecessary for this endpoint-regime task, and report-date cumulative series with reporting and ascertainment uncertainty would make a numeric Rt proxy less transparent than the window ratios. The doubling times above describe cumulative reported growth; neither metric is in cumulative decline, so a halving time is not applicable.

## Forecast method and complete parameterization

The generator uses a deterministic scenario mixture over four mutually exclusive endpoint regimes. It does not simulate or output future counts. For metric `m`, the script computes:

```text
q7  = latest_7_day_increment / preceding_7_day_increment
q14 = latest_14_day_increment / preceding_14_day_increment
q28 = latest_28_day_increment / preceding_28_day_increment
recent_reacceleration_7 = max(0, q7 - 1)
recent_deceleration_14 = max(0, 1 - q14)
recent_deceleration_28 = max(0, 1 - q28)
```

The latest observed diagnostics are therefore:

| metric | `q7` | `q14` | `q28` | recent 7-day reacceleration | 14-day deceleration | 28-day deceleration |
|---|---:|---:|---:|---:|---:|---:|
| cases | 1.208000 | 0.758242 | 0.830091 | 0.208000 | 0.241758 | 0.169909 |
| deaths | 1.295455 | 0.745387 | 0.776683 | 0.295455 | 0.254613 | 0.223317 |

For each endpoint, the script forms four scores and applies a softmax. The exact code is the runtime contract; the score structure is shown here so every CSV value can be reconstructed:

```text
continued_trend = 0.58 + 0.55*recent_reacceleration_7
                       + 0.25*(1 - recent_deceleration_14)
                       - 0.20*reporting_uncertainty
                       + continued_endpoint[h]

plateau = -0.18 + 1.10*recent_deceleration_14
                   + 0.55*recent_deceleration_28
                   + 0.40*reporting_uncertainty
                   + plateau_endpoint[h]

peak_decline = -0.34 + 0.85*recent_deceleration_14
                       + 0.45*recent_deceleration_28
                       + 0.30*recent_deceleration_14*(1 - recent_reacceleration_7)
                       + death_peak_uncertainty_bonus
                       + peak_endpoint[h]

reacceleration = -0.28 + 1.35*recent_reacceleration_7
                         + 0.75*geographic_heterogeneity
                         + 0.55*reporting_uncertainty
                         + reacceleration_endpoint[h]
```

The `death_peak_uncertainty_bonus` is zero for cases and 0.12 for deaths. `reporting_uncertainty` is 0.42 for cases and 0.62 for deaths. `geographic_heterogeneity` is 0.75 for both. The endpoint vectors, in `+1` through `+4` order, are:

```text
continued_endpoint       = ( 0.10, 0.02, -0.03, 0.04 )
plateau_endpoint         = ( 0.00, 0.10,  0.16, 0.08 )
peak_endpoint            = (-0.02, 0.08,  0.18, 0.20 )
reacceleration_endpoint  = ( 0.16, 0.08,  0.02, 0.06 )
death_endpoint_turn_adjustment = (-0.12, -0.06, 0.00, 0.04)
```

The remaining judgment parameters are `recent_reacceleration_weight = 1.35`, `medium_deceleration_weight = 1.10`, and `long_deceleration_weight = 0.55`; the latter two are used in the score expressions above. For deaths, `death_endpoint_turn_adjustment` is added to each of the three substantial-change scores. This is a qualitative visibility adjustment for a separate, lagged death-reporting curve, not a numerical case-to-death lag.

The softmax first gives the four raw regime probabilities. The script rounds `plateau`, `peak_decline`, and `reacceleration` to two decimals, sets `any_substantial_change` to their rounded sum, and sets `continued_trend = 1 − any_substantial_change`. This makes the CSV identities exact after two-decimal output.

### Generated probability matrix

Each cell is `continued_trend / any_substantial_change / plateau / peak_decline / reacceleration`:

| metric | +1 (2026-10-11) | +2 (2026-10-18) | +3 (2026-10-25) | +4 (2026-11-01) |
|---|---|---|---|---|
| cases | 0.31 / 0.69 / 0.18 / 0.12 / 0.39 | 0.29 / 0.71 / 0.20 / 0.14 / 0.37 | 0.29 / 0.71 / 0.21 / 0.15 / 0.35 | 0.30 / 0.70 / 0.19 / 0.15 / 0.36 |
| deaths | 0.29 / 0.71 / 0.17 / 0.12 / 0.42 | 0.27 / 0.73 / 0.19 / 0.14 / 0.40 | 0.24 / 0.76 / 0.21 / 0.16 / 0.39 | 0.25 / 0.75 / 0.19 / 0.16 / 0.40 |

## Balance of forces and confounders

For both metrics, the upward force is the latest seven-day rebound: the newest window is 20.8% larger for cases and 29.5% larger for deaths than the preceding window. Geographic heterogeneity and multiple active local outbreaks support retaining `reacceleration` mass. The WHO 25 September account likewise described a national decline after an early-September resurgence while warning that the aggregate concealed large local differences. The AP account of concurrent local outbreaks and surveillance staffing/payment problems supports both real heterogeneity and a reporting-availability explanation for a short-term rebound.

The countervailing forces are the below-one 14- and 28-day ratios for both metrics, which support `plateau` and `peak_decline` as endpoint possibilities. An official 2 October assessment reported fewer new cases and fewer active areas, but this is not treated as a causal evaluation; the latest repository series still shows a short-term increment rebound. Continued surveillance scale-up and community engagement could support a plateau or decline, but the reviewed summaries do not provide a measured effect size that can be safely assigned within four weeks.

Likely reporting artifacts are delayed entry, reconciliation/backfill, right-truncation near the latest report, changing completeness across provinces, and locally inconsistent surveillance fields. The current context summaries document internal inconsistencies in a late-September/early-October situation report, contact-follow-up coverage below the stated target, and an unavailable late-period health-worker indicator. Death backfill and under-ascertainment of community deaths are especially important for the deaths metric. These artifacts are not discarded: they are represented through the higher death reporting uncertainty and the substantial reacceleration/turn probabilities.

No numerical pharmaceutical or other intervention effect is imposed. The local pharmaceutical summary contains response and health-service activity, but not a mature observed national curve-effect estimate by the cutoff; the intervention evidence therefore informs uncertainty and the qualitative balance only.

## Leading indicators and key uncertainties

Evidence that would increase confidence in a genuine plateau or peak-decline would be two or more comparable subsequent seven-day windows that are flat or falling, stable reporting completeness, fewer revisions, and a consistent pattern across the main affected areas. Evidence for reacceleration would be repeated week-over-week increases across multiple areas under stable reporting, with a matching increase in the separate death series after its reporting lag. A single low or high daily value is insufficient because reporting artifacts can mimic a turn.

Key uncertainties are national reporting completeness and timeliness, provincial heterogeneity, access/security constraints, changing alert and contact-follow-up coverage, community-death ascertainment and backfill, and the absence of a generation-time-based transmission model. Mobility data are too partial and non-current to support a national forcing term. Each CSV probability is a net endpoint probability for the relevant new reported series versus its current trajectory; it is not a cumulative probability that a turning point will have emerged by that horizon.

## Comparison with the prior mounted forecast

The prior exact-setting memo and CSV were [`reasoning/2026-09-29_turning-point-forecast-full.md`](2026-09-29_turning-point-forecast-full.md) and [`prior_forecasts/turning_points/2026-09-29_full.csv`](../prior_forecasts/turning_points/2026-09-29_full.csv). No prior horizon is fully scoreable against the current repository series: the prior +1 endpoint was 2026-10-04, while the current series ends on 2026-10-02. However, the newly observed window changed the evidence materially: the prior run saw cases 472→395 and deaths 224→202 in successive seven-day windows, whereas the new post-anchor window shows cases 375→453 and deaths 176→228. I therefore shifted the model from the prior roughly 0.53–0.56 case substantial-change range and 0.47–0.56 death range to the present 0.69–0.71 case and 0.71–0.76 death ranges, with larger `reacceleration` components, while retaining plateau/peak-decline mass because the 14- and 28-day ratios remain below one.

## Self-check

The generator completed with assertions for:

- exactly 40 rows and the exact requested header;
- two metrics × five events × four horizons;
- probabilities in `[0, 1]`, formatted to two decimals;
- `continued_trend + any_substantial_change = 1` at every metric/horizon; and
- `any_substantial_change = plateau + peak_decline + reacceleration` at every metric/horizon.

The output is [`forecasts/turning_points/2026-10-06_full.csv`](../forecasts/turning_points/2026-10-06_full.csv).
