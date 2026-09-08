# 2026 Bundibugyo outbreak: complete all-forecast set

Forecast issue date: **2026-09-08**. Frozen source issue time: **2026-09-08T00:39:10Z**. Frozen source commit: **79d81d2ebb870673624d6aebb4733bad9988cfda**. This is a population-level, non-actionable forecast of reported confirmed surveillance counts and related uncertainty. No operational biological or clinical material was used.

## Shared frame

- Affected countries: **DRC; Uganda**. Uganda is retained because it has a reported outbreak chain linked to the DRC; no recovered-only or medevac-only country was added.
- Reporting week-end: **Sunday**, verified against the weekly cadence used by the prior forecast and the Sunday-dated in-repo series.
- Forecast week-ends: **2026-09-13, 2026-09-20, 2026-09-27, 2026-10-04**.
- DRC anchor: **2026-09-05**, 6,604 confirmed cases and 3,175 confirmed deaths; `days_from_anchor` at the four horizons: **8, 15, 22, 29**.
- Uganda anchor: **2026-07-28**, 20 confirmed cases and 2 confirmed deaths; `days_from_anchor`: **47, 54, 61, 68**.
- Late-reporting cohorts: DRC week ending **2026-09-06** (data observed through 2026-09-05); Uganda week ending **2026-07-26** (the latest Sunday cohort in the dashboard snapshot).
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. `source_countries` is `DRC;Uganda` in the spillover file.

All outbreak counts and anchor values come from the frozen repository files, not the web: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv`, with freshness and provenance recorded in their adjacent metadata JSON files. The DRC file ends on 2026-09-05. The Uganda cases file and dashboard snapshot end on 2026-07-28; this staleness is carried as uncertainty and is not filled from outside data. The previous full forecast under `prior_forecasts/all/` was used only for calibration comparison, not copied.

## Sources and bounded methods context

1. Repository surveillance inputs: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` (frozen for this run; accessed 2026-09-08). These are the only sources of outbreak figures in the outputs.
2. WHO, *Disease Outbreak News: Ebola disease caused by Bundibugyo virus, Democratic Republic of the Congo & Uganda*, **2026-06-13**, https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607. Used only for the high-level finding that notifications can include backlog and may not represent newly acquired infections, and for the historical BDBV CFR context and documented DRC-to-Uganda epidemiological link.
3. WHO Africa, *Ongoing outbreak in the Democratic Republic of the Congo*, page accessed **2026-09-08**, https://www.afro.who.int/health-topics/ebola-disease/outbreak-drc-26. Used for the high-level status “active outbreak—ongoing,” cross-border context, insecurity/mobility as surveillance uncertainty, and the absence of an in-window pharmaceutical-driven decline assumption. Operational response details were not used.
4. WHO Collaboratory, *Risk of Spread*, analysis cutoff **2026-08-12**, page refreshed **2026-08-19**, https://who-collaboratory.github.io/ebola-resources/risk-of-spread/. Used for the qualitative regional ordering (Uganda, South Sudan, Rwanda, Kenya, Tanzania, and Zambia among the highest near-term regional risks), the distinction between importation and onward transmission, and the warning that absolute probabilities are more uncertain than rankings. The page’s summaries of reporting-quality, mobility, and preparedness uncertainty informed wide structural priors.
5. Nakiire et al., CDC MMWR, *Population Movement Patterns Among the Democratic Republic of the Congo, Rwanda, and Uganda During an Outbreak of Ebola Virus Disease*, **2020-01-10**, https://www.cdc.gov/mmwr/volumes/69/wr/mm6901a3.htm. Used only as a historical, population-level method analogue that cross-border routes are dynamic and can shift when border measures change.
6. A bounded statistical analogue for delay handling was the reporting-delay/Rt literature identified in the search, but no external outbreak count was imported. The implementation here is deliberately simpler: trailing report increments, right-truncation bands, and quantile-preserving residual arithmetic.

The generation script is `tmp/generate_forecasts.py`; the validation script is `tmp/validate_forecasts.py`. The generated files are the persistent outputs below `forecasts/all/`.

## Evidence and trajectory read

For DRC, the frozen series rises from 4,294 cases and 1,960 deaths on 2026-08-08 to 6,604 and 3,175 on 2026-09-05: **+2,310 cases and +1,215 deaths in 28 days**. The latest 14-day changes are **+1,090 cases and +533 deaths**, and the latest 7-day changes are **+563 and +264**. The apparent final-week fall in the simple endpoint series is treated cautiously: 2026-08-30 to 2026-09-05 contains six observed days before the Sunday week-end, so 504 cases over that partial interval is about **588 per seven days** when normalized. This supports a central path that stays near 540–570 reported cases per week, not an imposed sharp decline.

The DRC cumulative confirmed CFR is `3175/6604 = 0.4808`; the trailing 14-day increment CFR is `533/1090 = 0.4890`, and the trailing 28-day increment CFR is `1215/2310 = 0.5260`. The forecast death increments of 260, 265, 270, and 275 therefore use a data-estimated CFR near 0.48–0.49 while keeping wide bands for lag, backlog, and ascertainment differences. This is a reported-count forecast, not an estimate of biological incidence.

For Uganda, the in-repo series reaches 20 confirmed cases on 2026-06-21 and remains at 20 through 2026-07-28; the numerical snapshot reports 2 deaths. The latest dashboard state has no active contacts under follow-up in that snapshot, but its 2026-07-28 endpoint is 42 days before the forecast date. The median therefore remains at zero weekly new cases and deaths, while upper bounds increase modestly with horizon to reflect stale surveillance and renewed importation uncertainty.

## Deliverable reasoning

### 1. Numbers

Output: `forecasts/all/numbers/2026-09-08_full.csv`.

For every country and metric, the weekly-new interval is non-negative and the cumulative interval is the anchor plus the running sum of the corresponding weekly increment interval. DRC case medians are 540, 550, 560, 570; corresponding cumulative medians are `6604 + (540, 1090, 1650, 2220) = 7144, 7694, 8254, 8824`. DRC death medians are 260, 265, 270, 275; cumulative medians are `3175 + (260, 525, 795, 1070) = 3435, 3700, 3970, 4245`. The progressively wider bands reflect both horizon uncertainty and reporting truncation. Uganda’s medians remain 0 new and 20 cumulative cases, with non-zero upper bounds retained rather than collapsing a near-zero forecast to certainty.

The case path is gently rising from a high, broadly level regime. The death path is tied to the observed CFR while allowing death ascertainment and timing to differ from case ascertainment. No pharmaceutical-driven decline is assumed.

### 2. Turning points

Output: `forecasts/all/turning_points/2026-09-08_full.csv`.

The four regime probabilities are endpoint classifications and sum to one at each country/metric/horizon. For DRC cases, `continued_trend` declines from 0.58 to 0.48 while `any_substantial_change` rises from 0.42 to 0.52; this is compatible with a slowly changing high-incidence regime, not a forced peak. The DRC case `peak_decline` probabilities remain 0.10–0.13 because the latest normalized week does not establish a sustained fall. Death `any_substantial_change` is 0.38–0.44, never above the case value at the same horizon, reflecting the extra outcome lag.

For Uganda, prolonged zero notifications make continued trend the dominant regime, but the stale endpoint and cross-border exposure leave interior probabilities for plateau, peak/decline, and reacceleration. Uganda death change probabilities are no greater than case change probabilities.

### 3. Spillover

Output: `forecasts/all/spread/2026-09-08_full.csv`.

The absolute probabilities are calibrated structural priors, not copied web estimates. They combine the realized DRC-to-Uganda precedent, ongoing DRC notification pressure, the published regional risk tier, and qualitative route ordering. South Sudan receives the highest neighbour-level probability because of the north-eastern DRC land corridor; Rwanda, Tanzania, and Kenya follow because of documented regional connectivity; the more distant or less directly connected neighbours receive smaller but non-zero interior values. Local-transmission probability is set at 40% of the corresponding imported-case probability, reflecting that importation and onward transmission are distinct events and that the Uganda chain has remained contained in the available series.

The aggregate arithmetic uses the required independence aggregation. For imported cases, the medians are `1 - product(1-p_i) = 0.171, 0.266, 0.360, 0.452` for +1 through +4. For local transmission, the corresponding values are **0.072, 0.115, 0.161, 0.210**. Each aggregate is at least the largest constituent and no larger than their sum; all country-level probabilities are cumulative and local transmission is no greater than importation.

### 4. Present-state underreporting

Output: `forecasts/all/underreporting/2026-09-08_full.csv`.

The DRC case reporting-rate distribution has median **0.55** (underreporting rate 0.45; factor 1.82), with 90% reporting-rate interval 0.20–0.85. The DRC death reporting-rate median is **0.70** (underreporting rate 0.30; factor 1.43). The relatively higher death ascertainment than case ascertainment is a cautious reconciliation to the observed CFR near the upper end of the historical BDBV range, while still allowing substantial mortality undercount.

Uganda has higher medians because the chain is older and the series is flat: case reporting rate **0.82** (underreporting 0.18; factor 1.22) and death reporting rate **0.90** (underreporting 0.10; factor 1.11). The stale dashboard and absent line-list signals produce wide 90% intervals, not certainty. Uganda’s median underreporting is no greater than DRC’s for either metric. The transforms are exact monotone transforms of the same quantiles, subject only to displayed rounding.

### 5. Recent-week late reporting

Output: `forecasts/all/future_underreporting/2026-09-08_full.csv`.

For the DRC current cohort, median `unreported_this_week` is **0.750** for cases and **0.700** for deaths. The case backfill fractions are 0.120, 0.080, 0.050, 0.030, leaving **0.470** still unreported after +4; the death backfill fractions are 0.130, 0.080, 0.050, 0.030, leaving **0.410**. These residuals are of the same order as the permanent underreporting medians (0.45 and 0.30), so recoverable delay is not silently treated as a second permanent undercount.

For Uganda, median unreported fractions are **0.250** for cases and **0.180** for deaths. The cumulative late fractions are 0.040 and 0.020 respectively by +4, leaving **0.210** and **0.160** still unreported. For every quantile, the construction satisfies `still_unreported_+k = unreported_this_week − sum(late_report_+j)` and the residual is non-increasing. The large DRC current-cohort uncertainty is also why near-term DRC number intervals are wide and why the partial last week is not read as a sharp epidemic decline.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC weekly-new medians move 540→570, so continued trend remains the largest regime and reacceleration is retained as a minority possibility; peak-decline remains limited. Uganda’s zero medians align with dominant continued trend and non-zero but small change probabilities.
2. **Numbers ↔ underreporting:** DRC has the wider present-state underreporting distribution and correspondingly broad count intervals. Death medians track a roughly 0.48–0.49 CFR path, while death reporting-rate medians exceed case reporting-rate medians; this avoids interpreting the high observed CFR as evidence that all cases are captured.
3. **Late reporting ↔ underreporting:** DRC +4 residuals 0.470/0.410 and Uganda residuals 0.210/0.160 are same-order with the permanent underreporting medians and are kept conceptually separate. Late-reporting uncertainty is cohort-specific; it does not multiply the permanent underreporting factor.
4. **Late reporting ↔ numbers:** DRC’s 0.75/0.70 current-cohort unreported medians and six-day final observed interval lead to wide +1 intervals and a cautious read of the latest dip. Uganda’s late-reporting bands are narrower in the central path but wider in relative uncertainty because the source is stale.
5. **Spillover ↔ the rest:** DRC remains the active high-volume source and Uganda remains an affected linked country, so the same `DRC;Uganda` source set is used throughout. Spillover probabilities are higher for the nearest/high-connectivity regional routes and remain cumulative over the four-week horizon; Uganda is not listed as a neighbour because it is already affected.

## Self-check result

`tmp/validate_forecasts.py` passed all checks: interval ordering; non-negative integer numbers; cumulative anchor-plus-increments; 16 number rows per country; 40 turning-point rows per country with regime sums and death-change bound; 8 rows per neighbour plus 8 aggregate spillover rows with monotonicity, local≤imported, and aggregate bounds; 6 underreporting rows per country with coherent transforms and Uganda≤DRC underreporting; and 18 late-reporting rows per country with quantile identities and non-increasing residuals. The shared forecast-date, anchor-date, days-from-anchor, horizon-date, and country frame values are consistent across the applicable files.
