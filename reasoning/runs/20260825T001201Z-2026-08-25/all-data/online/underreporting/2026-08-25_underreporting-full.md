# 2026-08-25 underreporting nowcast — Full / online / all-data

## Scope, issue date, and anchors

This is a present-state nowcast of the **permanent ascertainment shortfall**,
not a forecast of transmission, future counts, regime, spillover, or
late-reporting backfill.  `reporting_rate` means reported confirmed total / true
eventual total, at the country-specific anchor.  Known events that may be
added in a later reconciliation are a reason to widen uncertainty, not events
mechanically added to the permanent undercount.

`forecast_date` is 2026-08-25 (frozen issue time 2026-08-25T00:24:36Z).
The task-defined affected-country set is **DRC and Uganda**. DRC has active
ongoing reported transmission. Uganda is retained as the specified
cross-border affected country, although WHO reports its domestic outbreak was
declared over on 28 July after 42 days without a new locally transmitted case;
the Ugandan estimate therefore concerns permanent capture of the recognised
cross-border event, not a claim of current local transmission. France's
single imported recovered responder case and Germany's medical-evacuation-only
case are excluded: neither is a country with reported local transmission.

| country | anchor_date | reported confirmed cases | reported confirmed deaths | reliable source and reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-20 | 5,375 | 2,557 | `data/processed/DRC_numerical_data_daily.csv`; the matching `latest_date` and `latest_value` fields in `data/processed/DRC_numerical_data_daily_metadata.json` identify 20 August as the last reliable paired official-series date. The 21 August row lacks a death value and the 22 August fallback says 2,642 cases, below the preceding cumulative total, so neither is a reliable joint national anchor. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, the latest dashboard snapshot. |

The descriptive confirmed-case CFRs at these anchors are DRC
`2,557 / 5,375 = 0.4757` (47.6%) and Uganda `2 / 20 = 0.100` (10.0%). These
are confirmation-dependent, right-censored ratios, not reporting rates.

## Evidence and applied population-level benchmarks

Repository evidence was read from the newest numerical series above, the
context, spread, NPI and pharmaceutical summaries, the web-research summaries,
and `data/processed/README_bdbv2026_mobility_data.md` plus the local
cross-border movement data. Only high-level surveillance and population-health
findings are used.

* **Applied CFR benchmark.** WHO records historical BDBV CFRs of approximately
  30–50% in the two earlier recognised outbreaks ([WHO Disease Outbreak News,
  16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)).
  This is a broad calibration benchmark, not an assumed true CFR: severity,
  outcome delay, care access, and death ascertainment can differ.
* **Applied early-size benchmark.** ECDC's appraisal reports one model's
  13-June cumulative-infection multiplier of 3.0–10.2 (90% credible interval),
  or a case reporting rate of `1/10.2 = 0.098` to `1/3.0 = 0.333`, and warns
  that current size estimates are highly uncertain ([ECDC, 17 June
  2026](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread)).
  It calibrates only the low tail of DRC case capture; it is neither copied as
  this nowcast nor extrapolated as a future trajectory.
* **Country-status corroboration.** WHO's 30-July update says DRC transmission
  was sustained and that Uganda declared its outbreak over on 28 July
  ([WHO DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614)).

## Signal synthesis and arithmetic

I elicited one **correlated**, bounded reporting-rate distribution for every
country/metric. The signals below are overlapping consequences of the same
surveillance system and were therefore not multiplied. They jointly set the
central probability and tails; the displayed vector is `(p05, p25, p50, p75,
p95)` for reporting rate. This makes the uncertainty an explicit judgemental
combination of traceable signals, rather than a spurious precision calculation.

| country / metric | signal values and net effect | combined reporting-rate quantiles |
|---|---|---|
| DRC cases | `2,557/5,375 = 47.6%` apparent CFR is near the top of the WHO 30–50% benchmark, so it prevents an extremely low central case-capture estimate. In the latest context, only `32.4%` of confirmed infections were detected through contact follow-up; on 7 August only `305/443 = 68.8%` validated suspected cases were investigated. Daily contact follow-up was `16,130/19,630 = 82.2%` on 16 August, below the stated target. Incomplete laboratory-result/reporting flows, absent/partial Tshopo data, absconding, insecurity, displacement, distrust and backlog/harmonisation all lower capture. On 12 August only `7/20 = 35%` priority Tshopo control points were active, with 51% reporting completeness. The early ECDC 0.098–0.333 interval supports the low tail, while the high current apparent CFR tempers the median. | **0.140, 0.220, 0.340, 0.440, 0.570** |
| DRC deaths | Deaths are more conspicuous than non-fatal infections, so their central capture is above cases. But WHO/context evidence says `55.4%` of confirmed deaths were outside designated facilities through 2 August; on 5 August `33/49 = 67.3%` newly confirmed deaths were community deaths. The local retrospective signal is `45` unnotified community deaths alongside `57` hospital deaths in Mongbwalu, and IPC/burial reporting on 7 August covered only `10/29 = 34.5%` Ituri health zones. Insecurity, distrust and incomplete death investigation lower the tail; confirmation/harmonisation uncertainty widens it rather than being added as permanent loss. | **0.260, 0.380, 0.510, 0.630, 0.760** |
| Uganda cases | The dashboard has `821/831 = 98.8%` completed contact follow-ups, zero active contacts, 20 confirmed cases and 18 recoveries; NPI summaries say alert and mortality surveillance continued. These support high capture of recognised chains. The 15 imported and five local cases, tiny denominator, and non-exhaustive border exposure keep a tail for an entirely unrecognised importation/short chain. The local mobility README identifies seven Uganda-bound PoEs and `4,357` mean daily passengers, explicitly a static non-exhaustive exposure covariate rather than an incidence denominator. | **0.700, 0.830, 0.920, 0.965, 0.990** |
| Uganda deaths | Deaths should be more visible than non-fatal infections, and follow-up plus continuing mortality surveillance support higher capture. With only two reported deaths, however, one unrecognised death or short chain materially affects the fraction. This produces a higher central rate but retains a lower tail than would be defensible for a large, fully enumerated mortality series. | **0.800, 0.900, 0.960, 0.985, 0.995** |

The DRC median cross-metric calibration is explicitly checked using the CFR
benchmark: corrected CFR is `0.4757 × 0.340 / 0.510 = 0.317` (31.7%), near the
low end of WHO's 30–50% historical range. It is a plausibility check, not an
estimator. No analogous CFR calibration is used for Uganda because its death
numerator is two.

For each distribution, calculations were done before rounding:

`underreporting_rate = 1 - reporting_rate`

`underreporting_factor = 1 / reporting_rate`

Both transforms decrease as reporting rate increases, so their reported p05,
p25, p75 and p95 bounds are the reversed reporting-rate quantiles. For example,
DRC cases have factor p05 `1/0.570 = 1.754`, median `1/0.340 = 2.941`, and
p95 `1/0.140 = 7.143`.

Implied corrected totals are context only, not forecasts: DRC median totals
are `5,375/0.340 = 15,809` cases and `2,557/0.510 = 5,014` deaths; Uganda
median totals are `20/0.920 = 21.7` cases and `2/0.960 = 2.08` deaths. The
main uncertainty is separating permanently unobserved DRC events from later
capture in a heterogeneous, harmonising system. For Uganda it is the small
denominator and the possibility of a wholly unrecognised cross-border chain,
not evidence of continuing local transmission.

## Self-check

`forecasts/underreporting/2026-08-25_full.csv` has the exact required
ten-column header, no horizon columns, and 12 data rows: six for each country.
All reporting rates are in `(0,1]`, underreporting rates are in `[0,1)`, and
factors are at least one. Every row is ascending from `lo90` through `hi90`.
For every country/metric, rate and factor values are the reversed-quantile
transforms of reporting rate before rounding; rates display to three decimals
and factors to two, so identities hold within rounding. Case/death differences
follow the distinct mechanisms documented above.
