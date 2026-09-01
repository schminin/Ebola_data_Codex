# 2026-09-01 underreporting nowcast — Full / online / all-data

## Scope, issue date, and anchors

This is a present-state estimate of the **permanent ascertainment shortfall** at
each country's latest reliable count, not a forecast of subsequent transmission,
counts, regime, spillover, or late-reporting backfill. `reporting_rate` is
reported confirmed total divided by the true eventual total associated with that
anchor. Known events that may be reconciled in later official releases are
treated as uncertainty in the current count, not added mechanically as missed
events.

`forecast_date` is 2026-09-01; the frozen issue time is
2026-09-01T00:41:05Z. Per the task-defined affected-country set, the output
includes **DRC and Uganda**. DRC has ongoing reported transmission. Uganda is
retained as the specified cross-border affected country, although its 28 July
dashboard and prior WHO status reporting describe its recognised domestic chain
as ended; its estimate is therefore the permanent capture of that recognised
event, not evidence of a new continuing Ugandan chain. France's single
imported/recovered responder case and Germany's medical-evacuation-only case
are excluded because neither has reported local transmission.

| country | anchor date | reported confirmed cases | reported confirmed deaths | source and reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-28 | 5,945 | 2,862 | `data/processed/DRC_numerical_data_daily.csv`, corroborated by the matching latest paired official-series fields in `data/processed/DRC_numerical_data_daily_metadata.json`. The later 29–30 August fallback cells are internally inconsistent with a cumulative series (for example, 2,911 cases/61 deaths and then 39/44), so are not a reliable joint national anchor. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, the latest dashboard snapshot. It records 821 of 831 contacts completing follow-up, zero active contacts, 15 imported and five local cases, 18 recoveries, and two deaths. |

The descriptive confirmed-case CFRs at their anchors are DRC
`2,862 / 5,945 = 0.4814` (48.1%) and Uganda `2 / 20 = 0.100` (10.0%). These
are confirmation-dependent, right-censored ratios; they are not reporting
rates.

## Evidence used and benchmarks

I read the newest processed DRC and Uganda numerical series; all four summary
directories (`data/{context,spread,npi,pharma}-summaries/`); the relevant
`data/web_research` summaries; the mobility README and cross-border data; and
the 25 August reasoning note as a calibration prior rather than a result to
copy. The mobility data are used only as exposure context: the seven Uganda-side
points of entry total 4,357 mean daily passengers, but the README explicitly
states that this is a static, non-exhaustive covariate rather than incidence or
a surveillance denominator.

Two external, high-level population-health benchmarks were used:

* **CFR benchmark.** WHO reports that the two earlier recognised BDBV outbreaks
  had CFRs of about 30–50% ([WHO Disease Outbreak News, 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)). This is a broad plausibility benchmark, not an assumed true CFR: severity, outcome delay, care access, and death ascertainment may differ.
* **Early-size benchmark.** ECDC's appraisal says one model estimated the 13
  June cumulative infections at 3.0–10.2 times reported cases (90% credible
  interval), while stressing substantial data uncertainty ([ECDC, 17 June
  2026](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread)). This only informs the low tail of DRC case capture; it is not projected forward and is not copied as the current estimate.

## Signal synthesis and arithmetic

I elicited one correlated, bounded distribution of the reporting rate for each
country and metric. Signals are overlapping manifestations of surveillance and
access, so they were not multiplied as independent probabilities. Each vector
below is `(p05, p25, p50, p75, p95)` of `reporting_rate`; the judgement combines
the evidence qualitatively, with the cited numeric signals setting the central
level and uncertainty range.

| country / metric | surveillance signals, net direction, and arithmetic | combined reporting-rate quantiles |
|---|---|---|
| DRC cases | The apparent CFR, `2,862/5,945 = 48.1%`, is at the high end of WHO's 30–50% benchmark, which constrains the central case-capture estimate from becoming too low. But Africa CDC's 10-August reconciliation found that the reported 82.7% follow-up was over currently listed contacts only: about eight listed contacts per case versus 40–60 expected, implying actual contact-tracing coverage of only 12–18%. National follow-up was 82.4% on 29 August and 86.3% on 30 August, with weak provincial performance (Tshopo 44.0%, Haut-Uele 57.4–68.5%, Bas-Uele 62.6–63.3%) and missing Ituri reports. Nizi surveillance found 60–70% of new cases outside monitored contacts; mining mobility, insecurity, missing point-of-control reports (45% then 55%), saturated treatment/referral capacity, refusals, and unpaid-worker disruptions all lower permanent case capture. The ECDC 0.098–0.333 early reporting-rate analogue supports the lower tail, while the CFR tempers the centre. | **0.115, 0.190, 0.310, 0.420, 0.550** |
| DRC deaths | Deaths are more conspicuous than non-fatal infections, so median death capture remains above case capture. Nonetheless, 63% of confirmed deaths in the two weeks to 30 July were outside treatment centres, with independent early-August reports of 67% in communities and an Ituri daily snapshot of `35/47 = 74.5%`. Burial activities repeatedly lagged alerts and reporting, and the late-August evidence includes family removal of a body before safe procedures, release of an intercepted body before it could be tested, and interruption of a Mambasa funeral-response operation after an attack. These signals, plus access insecurity and count-harmonisation uncertainty, lower death capture and widen the lower tail, but do not justify treating every community death alert as a missed confirmed Ebola death. | **0.220, 0.340, 0.470, 0.600, 0.730** |
| Uganda cases | The dashboard records `821/831 = 98.8%` completed contact follow-ups, zero active contacts, 20 confirmed cases, and 18 recoveries. This, continued mortality/alert surveillance, and the end-of-chain status support high capture of recognised transmission. The 15 imported/five local split, tiny denominator, undocumented border movement, and the static/non-exhaustive seven-point mobility exposure (4,357 mean daily passengers) leave a tail for a wholly unrecognised importation or short chain. | **0.700, 0.830, 0.920, 0.965, 0.990** |
| Uganda deaths | Deaths are generally more detectable than non-fatal cases, and the follow-up and mortality-surveillance evidence supports a higher central capture rate. The death numerator is only two, so one missed death or a wholly unrecognised small chain changes the fraction substantially; this preserves a non-zero lower tail despite the high central rate. | **0.800, 0.900, 0.960, 0.985, 0.995** |

The DRC median cross-metric calibration is a plausibility check: the
reporting-adjusted CFR is `0.4814 × 0.310 / 0.470 = 0.317` (31.7%), within the
WHO historical 30–50% BDBV range. It is not an estimator. Uganda's two-death
numerator is too small for a meaningful analogous CFR calibration.

For every reporting-rate quantile `r`, the other quantities were transformed
before rounding:

`underreporting_rate = 1 - r`

`underreporting_factor = 1 / r`

Because both transforms decrease with `r`, their displayed bounds use the
reversed reporting-rate quantiles. For DRC cases, for example, factor p05 is
`1/0.550 = 1.818`, median is `1/0.310 = 3.226`, and p95 is
`1/0.115 = 8.696`. Implied corrected totals are context only: DRC medians are
`5,945/0.310 = 19,177` cases and `2,862/0.470 = 6,089` deaths; Uganda medians
are `20/0.920 = 21.7` cases and `2/0.960 = 2.08` deaths.

The leading uncertainty in DRC is the distinction between events permanently
missed in insecure and unevenly reachable areas and events that will appear in
official reconciliation. In Uganda it is the small denominator and the
possibility of a completely unrecognised cross-border chain, rather than
evidence of ongoing reported local transmission.

## Self-check

`forecasts/underreporting/2026-09-01_full.csv` has the exact required
ten-column header, no horizon columns, and 12 data rows: six per country. All
reporting rates are in `(0,1]`, all underreporting rates in `[0,1)`, and all
factors are at least one. Each row is ascending from `lo90` through `hi90`.
For every country/metric, underreporting rates and factors are the reversed-
quantile transforms of reporting rate before display rounding; identities hold
within the requested three-decimal rate and two-decimal factor rounding. The
case/death differences are justified by the distinct case-finding and
community-death/burial signals above.
