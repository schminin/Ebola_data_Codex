# 2026-09-22 underreporting nowcast

## Scope, date, and evidence discipline

This is a present-state nowcast of the permanent under-ascertainment of cumulative **reported confirmed** Ebola cases and deaths.  It is not a forecast of incidence, transmission, geographic spread, or late-reporting backfill.  `forecast_date` is the run-context date, **2026-09-22**.  All evidence and every numerical input below are from the frozen repository; all arithmetic was performed by hand.

I read the current processed national numerical sources and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the current qualitative summaries: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, using only their population-level surveillance, access, reporting, and mortality-ascertainment information.  I consulted `reasoning/2026-09-15_underreporting.md` and `prior_forecasts/underreporting/2026-09-15.csv` only as prior calibration checks; none of their output quantiles were copied.

The requested affected-country scope is **DRC and Uganda**, so both are included.  DRC has ongoing reported transmission at its current anchor.  Uganda's national data endpoint is older, but the prompt specifies Uganda as currently affected; its estimate therefore applies to its latest reliable national episode record rather than being extrapolated forward.  France (an imported case with no secondary transmission) and Germany (a medically evacuated imported responder) are excluded: `context_summary.json` describes neither as locally ongoing transmission.

## Anchors and reported values

**DRC anchor: 2026-09-19.**  The newest row of `DRC_numerical_data_daily.csv` is 7,672 cumulative confirmed cases and 3,699 cumulative confirmed deaths.  The DRC metadata identifies these as the latest national-report values on the same date.  The observed confirmed CFR is:

`3,699 / 7,672 = 0.482142857... = 48.2%`.

**Uganda anchor: 2026-07-28.**  The final row of `numerical_data_uganda_numerical_values.csv` reports 20 cumulative confirmed cases, two deaths, 18 recoveries, 831 contacts listed all time, 821 contacts completing follow-up, zero active contacts, and 3,525 persons tested.  Thus:

* reported CFR = `2 / 20 = 0.100 = 10.0%`;
* listed-contact follow-up completion = `821 / 831 = 0.987966... = 98.8%`;
* the record divides the 20 cases into 15 imported and five local cases.

I searched the four qualitative summaries for an expected Bundibugyo CFR benchmark and found none.  **Applied external benchmark: none.**  The contrast in apparent CFR is therefore directionally informative only; it is not used to calculate a reporting rate.

## Method

For each country and metric, I elicited one distribution for `r = reported / true`, conditional on permanent ascertainment rather than subsequent database updates.  Contact follow-up, alerts, and testing are not direct estimates of `r`, because they concern people/events already entering surveillance.  I used them as direction and uncertainty signals, with the direct death-ascertainment evidence carrying more weight for deaths.  No separate multiplier was applied for reporting harmonisation, because it can represent late correction rather than a permanent omission.

The selected reporting-rate quantiles are `(r05, r25, r50, r75, r95)`.  Other quantities use the coherent reversed-tail transforms:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

## Signal synthesis and hand calculations

### DRC — cases

* **Elevated apparent CFR and delayed discovery — lower completeness, not a numeric conversion.**  The observed confirmed CFR is 48.2% (`3,699 / 7,672`).  `context_summary.json` records that the first cluster dated back to 1 April while confirmation followed in mid-May, after an earlier alert and reports of about 50 clustered deaths.  `spread_summary.json` also describes newly reported health zones with transmission likely predating their first confirmation.  With no in-repository expected-CFR benchmark, these facts lower and widen the case-completeness assessment but do not identify a unique multiplier.
* **Incomplete contact capture and current follow-up loss — lower reporting tail.**  `context_summary.json` reports about eight contacts listed per confirmed case against an expected 40–60, and an Africa CDC assessment that actual tracing coverage was only 12–18%, despite much higher follow-up among listed contacts.  On 19 September national follow-up was 79.9%, below the 85% operational threshold, and the summary attributes the decline to reduced reporting completeness in several health zones; Ituri was 79.2%, North Kivu 81.4%, and Haut-Uele 73.6%.
* **Access, care-seeking, and count-quality constraints — lower centre and broad interval.**  The summaries document mistrust and resistance, security/access interruptions, incomplete alert escalation, care/referral constraints, and incomplete or harmonised provincial reporting.  For example, `context_summary.json` describes incomplete coverage of surveillance/response reporting and `npi_summary.json` records disruptions to response activities.  These support missed cases outside already-known chains; they also make the distinction between permanent omissions and eventual reconciliation uncertain.
* **Testing/laboratory signal — uncertainty, not an added number.**  The repository documents early confirmation delay and constraints, but does not supply a current national backlog that can validly be translated into permanent missed cases.  I therefore did not apply a separate laboratory-backlog correction.

Combined DRC case reporting-rate quantiles are **(0.070, 0.125, 0.220, 0.340, 0.480)**.  The direct and upstream signals point in the same downward direction; the upper tail retains substantial ascertainment because national reporting is active, while the lower tail accommodates missed chains and uneven access.  Implied corrected totals, context only: median `7,672 / 0.220 = 34,872.7`; 90% endpoints `7,672 / 0.480 = 15,983.3` and `7,672 / 0.070 = 109,600`.  These are not forecasts of future counts.

### DRC — deaths

* **Community mortality and death-ascertainment gaps — direct lower death completeness.**  `context_summary.json` reports that 75.0% of confirmed deaths occurred in the community in the week ending 6 September.  It also records earlier high community-death shares, access failures around death alerts, and incomplete ascertainment at control points (two documented death ascertainments among five intercepted bodies on 12 September: `2 / 5 = 40%`).  These directly support a material permanently missed-death tail.
* **Unsafe-burial/access and trust barriers — further lower tail.**  The same summary records resistance to safe-burial activities, interruptions to burial activity, and security/access constraints affecting response teams.  These can keep a community death from entering the confirmed-death count.
* **Offset relative to cases.**  A death that generates an alert is more conspicuous than a non-severe infection, and the high recorded community-death share demonstrates active mortality surveillance.  Death reporting is therefore centred above case reporting, but its interval stays wide because mortality outside the alert system is not observed.

Combined DRC death reporting-rate quantiles are **(0.095, 0.170, 0.300, 0.460, 0.640)**.  Implied corrected deaths, context only: median `3,699 / 0.300 = 12,330`; 90% endpoints `3,699 / 0.640 = 5,779.7` and `3,699 / 0.095 = 38,936.8`.

### Uganda — cases

* **Strong within-system signals — high completeness.**  The final national snapshot gives 98.8% completion among listed contacts (`821 / 831`), zero active contacts, outcome accounting of 18 recoveries plus two deaths equalling the 20 reported cases (`18 + 2 = 20`), and 3,525 persons tested.  These support markedly higher reporting completeness than DRC.
* **Residual outside-chain uncertainty — no perfect ascertainment.**  Completion applies only to contacts already listed.  The national record is small (20 cases, including five local cases), is last updated 28 July, and the qualitative summaries record preparedness and cross-border surveillance constraints.  A small missed local chain would be important at this denominator.  This supplies the lower tail and prevents assigning a rate of 1.0.

Combined Uganda case reporting-rate quantiles are **(0.640, 0.770, 0.880, 0.945, 0.990)**.  Implied corrected totals, context only: median `20 / 0.880 = 22.73`; 90% endpoints `20 / 0.990 = 20.20` and `20 / 0.640 = 31.25`.

### Uganda — deaths

* The high listed-contact completion and complete recorded outcome accounting support slightly higher central death completeness than case completeness.
* Only two deaths are reported.  One permanently missed death would alter the true death total substantially (`2 + 1 = 3`, so observed completeness would be `2 / 3 = 66.7%`); listed-contact follow-up cannot demonstrate death ascertainment outside known chains.  I therefore retain a broader lower tail for deaths than for cases while keeping the high median.

Combined Uganda death reporting-rate quantiles are **(0.550, 0.720, 0.900, 0.965, 0.995)**.  Implied corrected deaths, context only: median `2 / 0.900 = 2.22`; 90% endpoints `2 / 0.995 = 2.01` and `2 / 0.550 = 3.64`.

## Output and self-check

The output is `forecasts/underreporting/2026-09-22.csv`, with the exact requested header and 12 rows (six per country; no horizon columns).

Transform checks, shown by hand:

* DRC cases: median `1 - 0.220 = 0.780`, `1 / 0.220 = 4.545...` (4.55); factor 90% interval `1 / 0.480 = 2.083...` (2.08) to `1 / 0.070 = 14.285...` (14.29).
* DRC deaths: median `1 - 0.300 = 0.700`, `1 / 0.300 = 3.333...` (3.33); factor 90% interval `1 / 0.640 = 1.5625` (1.56) to `1 / 0.095 = 10.526...` (10.53).
* Uganda cases: median `1 - 0.880 = 0.120`, `1 / 0.880 = 1.136...` (1.14); factor 90% interval `1 / 0.990 = 1.010...` (1.01) to `1 / 0.640 = 1.5625` (1.56).
* Uganda deaths: median `1 - 0.900 = 0.100`, `1 / 0.900 = 1.111...` (1.11); factor 90% interval `1 / 0.995 = 1.005...` (1.01) to `1 / 0.550 = 1.818...` (1.82).

Self-check passed:

* every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1;
* for every country/metric, all three quantities are reversed-tail transforms of the same reporting-rate quantiles, within displayed rounding;
* every row has `lo90 <= lo50 <= median <= hi50 <= hi90`;
* cases and deaths differ within country for the cited surveillance mechanisms, and DRC and Uganda differ for the cited evidence;
* the CSV has six rows per country and the required header; every evidence figure above is traceable to a file named in this document.
