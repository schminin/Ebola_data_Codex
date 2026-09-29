# DRC turning-point forecast: 2026-09-29

## Scope, cutoff and interpretation

This is a non-actionable, population-level forecast of the probability that the shape of the **reported** national curve of new confirmed cases or new confirmed deaths changes at a weekly endpoint. It is not a forecast of case or death counts, transmission-control advice, or operational response activity. The four regimes are mutually exclusive endpoint classifications: `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the last three. A path that turns temporarily and returns to the anchor trajectory is classified by its net endpoint, as required.

Run contract: forecast date **2026-09-29 UTC**; shared issue time **2026-09-29T08:48:40Z**; country **DRC** only. The horizon Sundays strictly after the forecast date are **2026-10-04, 2026-10-11, 2026-10-18 and 2026-10-25**, corresponding to **+8, +15, +22 and +29 days from the anchor**. These are point-in-time snapshots, so the probabilities are not forced to increase across horizons.

## Sources and data discipline

All current-outbreak numerical inputs came from the repository reference file [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv). Its companion metadata [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json) records the latest local row as 2026-09-26 and the upstream provenance, but the local processed series—not a web page—supplies every current case/death figure in this artifact.

The newest local public-health context reviewed was:

- [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), with report histories through 2026-09-25. Relevant safe context is continued reporting/reconciliation uncertainty, access and mobility constraints, community resistance affecting ascertainment, and uneven response capacity.
- [`data/spread-summaries/run_output_2026-09-28.json`](../data/spread-summaries/run_output_2026-09-28.json) and [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), including active and geographically heterogeneous transmission through the latest local reports.
- [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), including late-September surveillance and contact-follow-up variability; the summaries report only population-health response indicators used here as uncertainty/context, not as a direct causal effect estimate.
- [`data/pharma-summaries/run_output_2026-09-28.json`](../data/pharma-summaries/run_output_2026-09-28.json) and [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json). No mature, observed pharmaceutical effect estimate by the cutoff was used; ongoing pharmaceutical or vaccine-related activities were treated as too early and too heterogeneous for a numeric within-four-week effect term.
- [`data/web_research/effectiveness_summary.json`](../data/web_research/effectiveness_summary.json), [`acceptance_summary.json`](../data/web_research/acceptance_summary.json), [`other_findings_summary.json`](../data/web_research/other_findings_summary.json), and [`flexible_summary.json`](../data/web_research/flexible_summary.json), screened locally through the latest available dates. These were used only for high-level surveillance, response, acceptance, mobility and forecasting context.

The principal bounded external context source was WHO, *Disease Outbreak News: Ebola disease caused by Bundibugyo virus — Democratic Republic of the Congo*, published **2026-09-25**: <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618>. It describes ongoing national incidence, provincial heterogeneity, a seven-day-average resurgence in early September followed by a recent decline, continued geographic expansion, and response limitations. I used those qualitative findings only; I did not use its current counts, so the numerical anchor remains traceable to the repository file. The WHO Regional Office for Africa outbreak page, data through **2026-09-20**, was also reviewed for high-level context: <https://www.afro.who.int/health-topics/ebola-disease/outbreak-drc-26>.

The mobility inventory and description were reviewed locally: [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md), [`data/raw/bdbv2026_mobility_data/manifest.json`](../data/raw/bdbv2026_mobility_data/manifest.json), and the processed/static mobility folders under [`data/raw/bdbv2026_mobility_data/`](../data/raw/bdbv2026_mobility_data/). The material is partial-coverage, static, lagged, cohort-based, or modelled rather than a current national time series; it was therefore not converted to a numeric forcing term. Its source references are Flowminder (retrieved 2026-06-08, <https://www.flowminder.org/resources/publications-reports/drc-reports-publications>) and Imperial College London MRC GIDA (retrieved 2026-05-18, <https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/>).

The reproducibility script is [`reasoning/code/turning_points_generate.py`](code/turning_points_generate.py). It reads the local series, computes diagnostics, applies the named scenario-mixture parameters below, writes the CSV, quantizes to two decimals while preserving the coherence identities, and asserts the 40-row schema and bounds.

## Anchor and horizon construction

The latest date on or before the issue cutoff with either national cumulative confirmed cases or deaths is **2026-09-26**. The metric anchors on that date are:

| metric | anchor cumulative value | anchor date |
|---|---:|---|
| confirmed cases | 8,067 | 2026-09-26 |
| confirmed deaths | 3,901 | 2026-09-26 |

The script uses the latest non-missing value for each metric on the common anchor date. The horizon table is:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

## Recent curve read

All arithmetic below is on cumulative reported series differences, which are the incidence windows for **new reported** cases/deaths. No current count is forecast in the output.

### Confirmed cases

- Recent seven-day window: **8,067 − 7,672 = 395** cases (2026-09-20 through 2026-09-26).
- Preceding seven-day window: **7,672 − 7,200 = 472** cases (2026-09-13 through 2026-09-19).
- Week-over-week ratio: **395 / 472 = 0.837**, a 16.3% decline in the reported weekly increment.
- Recent 14-day window: **8,067 − 7,200 = 867**; preceding 14-day window: **7,200 − 6,041 = 1,159**; ratio **867 / 1,159 = 0.748**.
- Fourteen-day log growth: `ln(8,067 / 7,200) / 14 = 0.008121/day`; implied doubling time **ln(2)/0.008121 = 85.35 days**.
- Twenty-eight-day log growth: `ln(8,067 / 6,041) / 28 = 0.010329/day`; implied doubling time **67.11 days**.

Read: the reported new-case curve is **still positive but decelerating**, consistent with a soft inflection rather than a confirmed peak. The recent window is smaller than the preceding window, but the cumulative series is still rising. WHO's 25 September qualitative summary supports a recent national decline after an early-September resurgence while also emphasizing provincial heterogeneity and expansion; the local spread summaries continue to record active reporting in multiple areas.

### Confirmed deaths

- Recent seven-day window: **3,901 − 3,699 = 202** deaths (2026-09-20 through 2026-09-26).
- Preceding seven-day window: **3,699 − 3,475 = 224** deaths (2026-09-13 through 2026-09-19).
- Week-over-week ratio: **202 / 224 = 0.902**, a 9.8% decline in the reported weekly increment.
- Recent 14-day window: **3,901 − 3,475 = 426**; preceding 14-day window: **3,475 − 2,911 = 564**; ratio **426 / 564 = 0.755**.
- Fourteen-day log growth: `ln(3,901 / 3,475) / 14 = 0.008260/day`; implied doubling time **83.92 days**.
- Twenty-eight-day log growth: `ln(3,901 / 2,911) / 28 = 0.010455/day`; implied doubling time **66.30 days**.

Read: the reported new-death curve is **still positive but decelerating**, with more uncertainty than cases. The local death series has a missing cumulative value on 2026-09-16; the seven- and 14-day endpoint differences above remain computable, but the within-window daily shape is more revision-sensitive. Death backfill and community-death ascertainment can make a short reported dip look like a peak, or can create a later rebound without a contemporaneous transmission change.

I did not calculate an Rt proxy. A generation time would be an additional assumption not needed for this endpoint-regime task, and the local data are reported-date cumulative series with known ascertainment and reconciliation problems. The log growth and doubling-time diagnostics are descriptive only; no halving time is applicable because both cumulative series are still increasing.

## Forecast method and parameterization

The CSV is generated by a transparent four-regime scenario mixture. First, the script computes the observed seven-day deceleration score

`D_m = max(0, 1 − recent_7_day_increment / preceding_7_day_increment)`.

This gives `D_cases = 0.163136` and `D_deaths = 0.098214`. For each metric `m` and endpoint `h`, it then computes the probability of any substantial change as:

`L_m,h = -0.65 + 0.80 D_m + 0.60 T_m + 0.50 U_m + E_h + I(deaths)·G_h`

`P(any substantial change) = logistic(L_m,h)`.

Here `T_m` is the documented turn signal, `U_m` is reporting uncertainty, `E_h` is an endpoint-specific snapshot adjustment, and `G_h` is the death-lag adjustment. The values are explicit in the script:

| parameter | cases | deaths | basis |
|---|---:|---:|---|
| `T_m`, trend-turn signal | 0.70 | 0.65 | observed deceleration plus the WHO/local qualitative recent-decline signal |
| `U_m`, reporting uncertainty | 0.35 | 0.50 | reporting reconciliation, access, community ascertainment; higher for deaths because of backfill and the missing 2026-09-16 value |
| `R_m`, reacceleration signal | 0.45 | 0.40 | geographic expansion and heterogeneous provincial trajectories preserve rebound risk |
| `geographic_expansion_signal` | 0.80 | 0.80 | common high-level expansion context, not a mobility-derived forcing term |

The point-in-time endpoint adjustments are `E_{+1..+4} = (0.00, 0.15, 0.06, 0.18)`. The non-monotone sequence is intentional: an endpoint may show a temporary turn that does not persist. Death lag adjustments are `G_{+1..+4} = (-0.18, -0.10, -0.04, 0.00)`, so a death-curve turn is less likely to be visible at the earliest endpoint than a case-curve turn. This is a qualitative ordering adjustment, not a claimed numeric case-to-death delay: the repository data are report-date cumulative series, not onset-to-death or onset-to-notification records, so no numerical lag was imposed.

The substantial-change mass is split by a softmax over three scenario scores:

```text
plateau       = 0.40 + 1.20 D_m + 0.20 U_m
peak_decline  = -0.25 + 1.00 D_m + 0.80 T_m + 0.15(h−1)/3
reacceleration= -0.75 + 1.00 R_m + 0.40 U_m + 0.10 geographic_expansion_signal
```

The resulting raw component probabilities are multiplied by `P(any substantial change)`. Finally, the script rounds the three components to two decimals, sets `any_substantial_change` to their rounded sum, and sets `continued_trend = 1 − any_substantial_change`. Thus every CSV value is generated by the same code and each row can be reconstructed from the diagnostics and parameters above.

### Generated probability matrix

Each cell is `continued_trend / any_substantial_change / plateau / peak_decline / reacceleration`.

| metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases | 0.47 / 0.53 / 0.23 / 0.19 / 0.11 | 0.44 / 0.56 / 0.24 / 0.21 / 0.11 | 0.47 / 0.53 / 0.22 / 0.20 / 0.11 | 0.44 / 0.56 / 0.23 / 0.22 / 0.11 |
| deaths | 0.53 / 0.47 / 0.21 / 0.16 / 0.10 | 0.47 / 0.53 / 0.23 / 0.19 / 0.11 | 0.48 / 0.52 / 0.22 / 0.19 / 0.11 | 0.44 / 0.56 / 0.23 / 0.21 / 0.12 |

## Balance of forces and confounders

For both metrics, the downward/turning evidence is the smaller latest seven-day increment, the 14-day window ratio below one, and WHO's qualitative report of a recent decline after a September resurgence. This supports `plateau` and `peak_decline` mass. The upward forces are that incidence remains positive, the outbreak remains geographically heterogeneous and active in multiple areas, and recent reports describe expansion and renewed activity in some provinces/health zones. Those forces preserve `reacceleration` mass.

For cases, the larger deceleration score makes a near-term plateau or soft inflection plausible, while the expansion signal prevents treating the national decline as a settled peak. For deaths, the recent decline is smaller than for cases and is subject to reporting-date lag, missing daily information, backfill, and community-death ascertainment; therefore the earliest death-turn probability is lower than the case-turn probability and the later endpoints carry more mass.

Likely reporting artifacts are backlog clearance or delayed entry, retrospective reconciliation, right-truncation near the latest report, uneven surveillance completeness across provinces, and death backfill. The local summaries also document variable contact follow-up, access/mobility limitations and community resistance affecting surveillance and death ascertainment. These artifacts can mimic a plateau/decline or a reacceleration and are included in `U_m`, not discarded. WHO's 25 September account likewise warns that the national aggregate conceals substantial provincial variation.

Within this four-week window, the evidence supports only a qualitative possibility that continued surveillance and response scale-up could help a plateau or decline; implementation is uneven, so no direct effect size is assumed. The reviewed pharmaceutical summary does not provide a mature, observed effect estimate that can be safely and defensibly translated into national reported-curve probabilities by this cutoff. Accordingly, no pharmaceutical efficacy parameter is in the generator.

## Leading indicators and key uncertainties

Indicators that would increase confidence in a genuine plateau or peak-decline are at least two comparable subsequent seven-day case windows that remain flat or fall across independent report cuts, stable or improving surveillance completeness, fewer retrospective revisions, and a later aligned stabilization/fall in the death series. Indicators of reacceleration are renewed multi-week increases in case windows across multiple areas with consistent reporting, followed by an aligned increase in deaths after the reporting lag. A single low daily value is not sufficient because of right-truncation and reporting artifacts.

The main uncertainties are the completeness and timeliness of national reporting, provincial heterogeneity, geographic expansion, changes in alert/contact follow-up, community deaths and backfill, access and security constraints, and the lack of a generation-time-based transmission model. The output deliberately forecasts regime probabilities rather than count levels, and it does not combine the WHO weekly data with the repository daily series.

## Prior-forecast comparison

The prior exact-setting memo [`reasoning/2026-09-22_turning-point-forecast-full.md`](2026-09-22_turning-point-forecast-full.md) and mounted prior CSVs [`prior_forecasts/turning_points/2026-09-22_full.csv`](../prior_forecasts/turning_points/2026-09-22_full.csv) and [`2026-09-22_full_v2.csv`](../prior_forecasts/turning_points/2026-09-22_full_v2.csv) were read as priors, not copied. No prior horizon can yet be scored against an observed endpoint: the prior +1 date was 2026-09-27, while the frozen repository series ends 2026-09-26. The newly observed 2026-09-19 to 2026-09-26 window nevertheless moved in the direction anticipated by the prior memo's deceleration read: cases fell from 472 to 395 in successive seven-day increments and deaths from 224 to 202. This rerun reanchors to 2026-09-26, uses the stronger direct evidence of recent deceleration, retains reacceleration mass for expansion and reporting uncertainty, and allows non-monotone endpoint probabilities.

## Self-check

The generator completed without assertion failures. The output has exactly 40 rows, the exact requested header, two metrics × five events × four horizons, probabilities in `[0, 1]` formatted to two decimals, and for every metric/horizon:

`continued_trend + any_substantial_change = 1`

`any_substantial_change = plateau + peak_decline + reacceleration`.

The output file is [`forecasts/turning_points/2026-09-29_full.csv`](../forecasts/turning_points/2026-09-29_full.csv).
