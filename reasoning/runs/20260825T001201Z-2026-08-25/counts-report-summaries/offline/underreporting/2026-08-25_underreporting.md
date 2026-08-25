# 2026-08-25 underreporting nowcast

## Scope and anchors

This is a present-state estimate of **permanent non-ascertainment** in reported confirmed totals, not an incident-count forecast, a transmission forecast, or an estimate of late-reporting backfill. `forecast_date` is 2026-08-25.

The requested current-country scope is **DRC** and **Uganda**, and both are included. DRC has active reported transmission: `data/spread-summaries/spread_summary.json` records a last confirmed case date of 2026-08-22 and active status. Uganda's source record says the Ministry of Health declared its outbreak over on 2026-07-28; it is nevertheless retained because this task explicitly defines the current cross-border country scope as DRC and Uganda. Thus the Uganda estimate is a nowcast of permanent undercount in its recorded outbreak, not a claim of current Ugandan transmission. France is excluded because the same source describes one imported case with no secondary transmission and ended status; Germany is excluded because it describes one medically evacuated imported responder case with no local transmission.

For DRC the anchor is **2026-08-20: 5,375 cumulative confirmed cases and 2,557 cumulative confirmed deaths**, from `data/processed/DRC_numerical_data_daily.csv`. These are also the latest paired values in `data/processed/DRC_numerical_data_daily_metadata.json` from its named daily indicator sources. The later 21 August row has no death value and the 22 August fallback is 2,642 cases and 2,065 deaths, internally incompatible with the already published 20 August cumulative series; it is therefore not a reliable current count pair. Hand calculation: `2,557 / 5,375 = 0.47572`, an apparent confirmed CFR of **47.6%**.

For Uganda the anchor is **2026-07-28: 20 cumulative confirmed cases and 2 deaths**, from `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The same dashboard extract records 15 imported and 5 local cases, 18 recoveries, zero active contacts, 831 listed contacts and 821 completed follow-up. Hand calculations: `2 / 20 = 0.100` (**10.0%** reported CFR), and `821 / 831 = 0.98797` (**98.8%**) completion among listed contacts. The latter is evidence only for the listed cohort, not for the completeness of listing.

## Sources and method

I read the newest available processed DRC and Uganda numerical series and metadata; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; and the prior companion `reasoning/2026-08-18_underreporting.md`. The prior was used only as a prior to reassess, not copied. `prior_forecasts/underreporting/2026-08-18.csv` was read for comparison only.

All qualitative material is used only for high-level surveillance, access, and reporting evidence. No repository numerical benchmark for the expected true Bundibugyo CFR was found. Accordingly, the apparent CFR is a directional signal of possible missed milder cases, not a mechanical conversion to ascertainment, and **no external CFR benchmark has been applied**.

For each country and metric I elicited one five-quantile distribution for reporting rate `r = reported / true`: 5th, 25th, 50th, 75th, and 95th percentiles. It is a transparent judgemental combination of the evidence below, not a claim that a contact-follow-up percentage is a case-reporting percentage. The output's other quantities are exact monotone transforms, with quantile tails reversed:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

## Evidence and distributions

### DRC cases

* **Apparent CFR (downward pressure on case reporting):** the 47.6% reported CFR above is high. The context and spread summaries document delayed detection, delayed confirmation/reporting, retrospective reallocation, and data harmonisation. Without an in-repository expected-CFR benchmark, this supports a lower case-reporting rate directionally only.
* **Contact-network gap (strong downward pressure):** `context_summary.json` reports that the 82.7% headline follow-up covered only listed contacts, with about eight listed contacts per confirmed case versus an expected 40--60; Africa CDC estimated actual tracing coverage at **12--18%**. By 22 August, national follow-up was 83.4%, below the operational threshold, with Haut-Uele at 77.9%, Bas-Uele at 53.4%, and eight Ituri health zones missing follow-up submissions. These figures are not substituted for `r`, because listed contacts are not cases, but they support a broad unobserved component.
* **Surveillance and reporting gaps (downward pressure and wider lower tail):** Tshopo alert, laboratory, and point-of-entry reporting was repeatedly missing or erratic; Bas-Uele alert data were unavailable for the period ending 14 August; and the summaries identify weak alert escalation, incomplete contact listing, delayed laboratory-result reporting, and incomplete provincial reporting. The DRC numerical series itself requires rejecting an inconsistent later fallback row.
* **Access and care-seeking barriers (downward pressure):** the summaries record denial, screening refusals, people leaving care, insecurity, constrained mobility, supply gaps, and insufficient treatment/referral capacity. Continued national reporting and response activity keep the upper reporting tail well below an assumption that most infections are wholly unseen.

Combined DRC case reporting-rate quantiles are **0.150, 0.240, 0.340, 0.460, 0.600**. Median implied true cases are `5,375 / 0.340 = 15,808.8`; the 5th--95th reporting-rate implications are `5,375 / 0.600 = 8,958.3` to `5,375 / 0.150 = 35,833.3`. These totals provide context only and are not forecast outputs.

### DRC deaths

* **Community deaths and burial disruption (direct downward pressure):** the context and NPI summaries report community deaths, resistance to safe-and-dignified burial, bodies removed before assessment, and missed burial operations. On 22 August, a body was removed for funeral ceremonies; on 17--19 August, family resistance prevented decontamination and safe-burial procedures for a suspected death; and insecurity and input shortages had blocked 10 burial operations in Mangala. These directly support missed deaths and the broad lower reporting tail.
* **Geographic/access gaps (downward pressure):** erratic alert investigation, incomplete provincial reporting, insecurity, and constrained mobility reduce the chance that deaths outside facilities are identified and classified.
* **Offsetting signal (higher reporting than cases):** deaths and community alerts are more conspicuous than mild infection, and summaries show that many community deaths are detected once an alert reaches response teams. Therefore the central death reporting rate is above the case reporting rate, but is not assumed complete.

Combined DRC death reporting-rate quantiles are **0.220, 0.350, 0.500, 0.640, 0.770**. Median implied true deaths are `2,557 / 0.500 = 5,114.0`; the 5th--95th reporting-rate implications are `2,557 / 0.770 = 3,320.8` to `2,557 / 0.220 = 11,622.7`.

### Uganda cases

* **High observed containment and surveillance (upward pressure):** the processed dashboard records 20 cases, 831 listed contacts, 821 completed follow-up, no active contacts, and 18 recoveries. `context_summary.json` records no new confirmed case since 22 June and the 28 July end-of-outbreak declaration, with community surveillance, nationwide alert management, and point-of-entry screening continuing. This supports high case ascertainment.
* **Residual blind spot (limits the upper tail):** there were five local cases, recorded contact completion applies only to those listed, and the DRC outbreak and cross-border mobility maintained a reintroduction risk. These facts, plus the 20-case denominator, justify material uncertainty and no perfect-ascertainment point estimate.

Combined Uganda case reporting-rate quantiles are **0.750, 0.850, 0.930, 0.970, 0.990**. Median implied true cases are `20 / 0.930 = 21.5`; the 5th--95th reporting-rate implications are `20 / 0.990 = 20.2` to `20 / 0.750 = 26.7`.

### Uganda deaths

* The documented closure, completed listed-contact follow-up, ongoing mortality surveillance, and small, contained recorded outbreak support a somewhat higher central death-reporting rate than case reporting.
* Only two deaths are reported, so one unobserved event would change the rate substantially. The small denominator and cross-border exposure justify the lower reporting tail and rule out perfect reporting.

Combined Uganda death reporting-rate quantiles are **0.700, 0.840, 0.940, 0.980, 0.995**. Median implied true deaths are `2 / 0.940 = 2.13`; the 5th--95th reporting-rate implications are `2 / 0.995 = 2.01` to `2 / 0.700 = 2.86`.

## CSV arithmetic and self-check

`forecasts/underreporting/2026-08-25.csv` has the requested header, no horizon columns, and 12 data rows: six per country. Rates are displayed to three decimals and factors to two.

Examples of hand transforms:

* DRC cases: median `1 - 0.340 = 0.660` and `1 / 0.340 = 2.94118`, displayed as 0.660 and 2.94. The factor 90% interval is tail-reversed: `1 / 0.600 = 1.66667` to `1 / 0.150 = 6.66667`, displayed as 1.67 to 6.67.
* DRC deaths: median `1 - 0.500 = 0.500` and `1 / 0.500 = 2.00`; its factor 90% interval is `1 / 0.770 = 1.29870` to `1 / 0.220 = 4.54545`, displayed as 1.30 to 4.55.
* Uganda deaths: median `1 - 0.940 = 0.060` and `1 / 0.940 = 1.06383`, displayed as 0.060 and 1.06. Its factor 90% interval is `1 / 0.995 = 1.00503` to `1 / 0.700 = 1.42857`, displayed as 1.01 to 1.43.

Self-check passed by direct inspection and the arithmetic above:

* Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1.
* For every country/metric, underreporting rate is `1 - reporting rate` and factor is `1 / reporting rate` at the median and each interval bound after reversing quantile tails, within displayed rounding.
* Every row has `lo90 <= lo50 <= median <= hi50 <= hi90`.
* There are six rows per country. Country and metric differences are evidence-based: DRC has far stronger surveillance, access, and burial gaps; Uganda has high but non-perfect ascertainment; and death reporting is centrally higher than case reporting in both countries.
