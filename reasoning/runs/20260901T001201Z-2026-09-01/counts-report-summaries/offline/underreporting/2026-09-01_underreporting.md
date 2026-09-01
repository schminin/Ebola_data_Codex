# 2026-09-01 underreporting nowcast

## Scope, issue date, and anchors

This is a present-state nowcast of **permanent non-ascertainment** in reported confirmed totals.  It is not a forecast of incidence, transmission, regime, spillover, or late-reporting backfill.  `forecast_date` is the run-context date, **2026-09-01**.

The task-defined affected-country scope is **DRC and Uganda**, and both are included.  DRC is active: `data/spread-summaries/spread_summary.json` records the country as active with recent confirmed cases.  The same source describes Uganda as ended, with the last confirmed case on 2026-06-21; it is retained because the task explicitly sets the current cross-border scope to DRC and Uganda.  Its estimate therefore concerns permanent undercount in the recorded Ugandan outbreak, not a claim of current transmission.  France (one imported case, no secondary transmission) and Germany (one medically evacuated imported responder, no local transmission) are excluded.

**DRC anchor: 2026-08-28 — 5,945 cumulative confirmed cases and 2,862 cumulative confirmed deaths.**  These are the latest paired values from the named daily primary series in `data/processed/DRC_numerical_data_daily_metadata.json` and occur in `data/processed/DRC_numerical_data_daily.csv`.  The later 29–30 August rows are labelled metadata fallbacks and are not credible cumulative totals (for example, 39 cases and 44 deaths on 30 August after 5,945/2,862); they are excluded rather than treated as a decline or an update.  Hand calculation: `2,862 / 5,945 = 0.48141`, an apparent confirmed CFR of **48.1%**.

**Uganda anchor: 2026-07-28 — 20 cumulative confirmed cases and 2 deaths.**  These matching totals appear in `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with the same 20-case endpoint in `data/processed/uganda/numerical_data_uganda_cases.csv` and metadata.  The Uganda extract reports 831 contacts listed, 821 completing follow-up, zero active contacts, 18 recoveries, and 3,525 persons tested.  Hand calculations: `2 / 20 = 0.100` (10.0% reported CFR) and `821 / 831 = 0.98797` (98.8% completion among listed contacts).

## Evidence read and combination method

I read the latest processed DRC and Uganda time series and metadata; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; and the prior companion `reasoning/2026-08-25_underreporting.md`.  I used the prior only as a comparison prior, not as current evidence or a source to copy.  `prior_forecasts/underreporting/2026-08-25.csv` was likewise comparison-only.

No repository file supplies an expected true Bundibugyo CFR band.  **Applied benchmark: none.**  The apparent CFRs are therefore used only as directional evidence: a high apparent CFR is consistent with missed less-severe cases, but is not mechanically converted to an ascertainment rate.

For each country and metric I elicited one reporting-rate distribution, `r = reported / true`, with its 5th, 25th, 50th, 75th and 95th percentiles.  This is a transparent judgemental triangulation, not an assertion that a contact-follow-up percentage equals a case-reporting percentage.  The CSV carries its other two quantities through the monotone transforms with tail reversal:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

## Signals and distributions

### DRC cases

* **Apparent CFR and detection delay — downward pressure on case reporting.**  The 48.1% apparent CFR is high.  `context_summary.json` documents delayed outbreak detection (health signal 5 May, official notification 8 May, confirmation 14–15 May after a cluster dating to 1 April) and `spread_summary.json` documents clearance of laboratory-result backlog, retrospective reallocations, and subsequent data cleaning/harmonisation.  With no in-repo expected-CFR benchmark, this supports direction and uncertainty rather than a numerical CFR correction.
* **Contact-network gaps — strong downward pressure.**  `context_summary.json` says the 82.7% headline follow-up covered listed contacts only, about eight listed contacts per confirmed case versus an expected 40–60, and cites Africa CDC’s 12–18% estimate of actual tracing coverage.  At the latest dates, national follow-up was 84.4% on 28 August and 82.4% on 29 August, with substantially lower provincial results and missing health-zone submissions.  These are not substituted for `r`, but support a broad unseen component.
* **Surveillance, reporting, and access gaps — lower central rate and wider lower tail.**  The context summary records erratic/missing Tshopo alerts and laboratory/point-of-entry reporting, samples awaiting results, divergent surveillance/laboratory data requiring harmonisation, and incomplete reporting.  It also records insecurity, insufficient mobility and care capacity, stockouts, refusals and people leaving care.  Those failures are compatible with permanently missed infections; the explicitly rejected non-cumulative fallback rows additionally show count-harmonisation uncertainty rather than evidence of lower incidence.

Combined DRC case reporting-rate quantiles are **0.120, 0.200, 0.300, 0.430, 0.580**.  Implied true cases for context only: median `5,945 / 0.300 = 19,816.7`; endpoints `5,945 / 0.580 = 10,250.0` and `5,945 / 0.120 = 49,541.7`.  These are not output forecasts of counts.

### DRC deaths

* **Community deaths and burial disruption — direct downward pressure on death reporting.**  `spread_summary.json` records periods in which many newly confirmed deaths were community deaths (for example, 59 of 70 on 6 July).  The context and NPI summaries document bodies removed before assessment, refusal of safe-and-dignified burial/decontamination, insecurity and shortages blocking ten burial operations in Mangala, and a potential community death released before assessment at Isiro.  These are direct mechanisms for deaths never receiving confirmation.
* **Geographic/access and reporting gaps — downward pressure.**  The same incomplete alerts, delayed results, missing provincial submissions, access limits and inconsistent data systems can prevent deaths outside facilities from being identified and classified.
* **Offsetting signal — higher reporting than cases, but not complete.**  Deaths and community-death alerts are generally more conspicuous than less-severe infections, and the summaries show active community-death and burial response where teams can reach the event.  That supports a higher central `r` than for cases, while the observed refusals and access gaps require a broad lower tail.

Combined DRC death reporting-rate quantiles are **0.180, 0.300, 0.440, 0.600, 0.750**.  Implied true deaths for context only: median `2,862 / 0.440 = 6,504.5`; endpoints `2,862 / 0.750 = 3,816.0` and `2,862 / 0.180 = 15,900.0`.

### Uganda cases

* **High observed surveillance coverage — upward pressure.**  The Uganda numerical extract records 20 cases, 831 listed contacts, 821 completing follow-up, zero active contacts, and 18 recoveries; the processed metadata dates the dashboard to 28 July.  The context/spread summaries describe no new case after 21 June and the later end-of-outbreak declaration, with ongoing community surveillance and border alert management.  This supports high ascertainment in the recorded outbreak.
* **Residual blind spot — keeps the upper tail below perfect.**  Completion applies only to listed contacts, five of the 20 cases were local, and the summaries continue to identify porous cross-border movement from an active DRC outbreak as a surveillance challenge.  The small 20-case denominator makes a small unseen cluster consequential.

Combined Uganda case reporting-rate quantiles are **0.750, 0.850, 0.930, 0.970, 0.990**.  Implied true cases for context only: median `20 / 0.930 = 21.5`; endpoints `20 / 0.990 = 20.2` and `20 / 0.750 = 26.7`.

### Uganda deaths

* The ended, small recorded outbreak, completed listed-contact follow-up, and ongoing surveillance support a modestly higher central death reporting rate than case reporting.
* Only two deaths are reported.  One permanently missed death would materially change the rate, and listed-contact coverage does not establish completeness of mortality ascertainment.  This gives the death distribution a wider low-reporting tail despite its high median.

Combined Uganda death reporting-rate quantiles are **0.700, 0.840, 0.940, 0.980, 0.995**.  Implied true deaths for context only: median `2 / 0.940 = 2.13`; endpoints `2 / 0.995 = 2.01` and `2 / 0.700 = 2.86`.

## CSV arithmetic and self-check

`forecasts/underreporting/2026-09-01.csv` has the required header, no horizon fields, and 12 data rows: six per country.  Rates are shown to three decimals and factors to two.

Hand-transform examples:

* DRC cases: median `1 - 0.300 = 0.700`; `1 / 0.300 = 3.3333`, shown as 3.33.  Factor 90% interval: `1 / 0.580 = 1.7241` to `1 / 0.120 = 8.3333`, shown as 1.72–8.33.
* DRC deaths: median `1 - 0.440 = 0.560`; `1 / 0.440 = 2.2727`, shown as 2.27.  Factor 90% interval: `1 / 0.750 = 1.3333` to `1 / 0.180 = 5.5556`, shown as 1.33–5.56.
* Uganda deaths: median `1 - 0.940 = 0.060`; `1 / 0.940 = 1.0638`, shown as 1.06.  Factor 90% interval: `1 / 0.995 = 1.0050` to `1 / 0.700 = 1.4286`, shown as 1.01–1.43.

Self-check passed by direct inspection:

* Every `reporting_rate` is in `(0,1]`; every `underreporting_rate` is in `[0,1)`; every `underreporting_factor` is at least 1.
* For every country/metric, the rate and factor rows are the reversed-tail transforms of the reporting-rate quantiles, within display rounding.
* Each row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
* There are six rows per country; country and metric differences follow the documented surveillance/access/burial evidence and Uganda’s much more complete recorded follow-up.
