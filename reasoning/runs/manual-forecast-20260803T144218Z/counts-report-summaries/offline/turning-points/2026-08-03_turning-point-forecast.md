# Turning-point forecast — 2026-08-03

## Scope, issue time, and sources

This is an offline, counts-and-summaries forecast issued on 2026-08-03 (frozen issue time 2026-08-03T14:42:20Z). It estimates the probability that the *reported curve's regime at a specified horizon* differs materially from the trajectory at the anchor; it does not forecast counts, total burden, spillover probability, or under-ascertainment.

I read the newest repository series and metadata: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and the current qualitative files `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. No prior companion reasoning file or prior forecast output was present.

**Included: DRC.** The newest national spread summary calls DRC active, with 74 newly confirmed cases through 31 July in Ituri, North Kivu, and Haut-Uélé; the country series then supplies the authoritative INSP fallback snapshot for 1 August. **Excluded: Uganda.** Its processed series has stayed at 20 cases since 21 June, 2 deaths, and zero active contacts/admissions at the 28 July dashboard snapshot. More importantly, the country entry in `spread_summary.json` says Africa CDC reported the Ugandan Ministry of Health formally declared the imported-and-linked episode over on 28 July. This takes precedence over the task text's statement that Uganda is currently affected: the requested rule excludes formally closed chains. France's single imported recovered/silent episode and Germany's evacuated patient are also not active domestic-transmission countries and are excluded.

The newest situation-report publication represented in the qualitative summaries is dated Sunday 2 August (INSP report dated 1 August); WHO weekly reports in the same source are dated Sundays, including 26 July. Thus the next reporting week-end Sundays on or after the issue date are 9, 16, 23, and 30 August.

| Horizon | Horizon date | DRC days after 2026-08-01 anchor |
|---|---:|---:|
| +1 | 2026-08-09 | 8 |
| +2 | 2026-08-16 | 15 |
| +3 | 2026-08-23 | 22 |
| +4 | 2026-08-30 | 29 |

## DRC anchor and recent reported dynamics

The DRC anchor is the latest INSP fallback snapshot in `DRC_numerical_data_daily.csv`: **3,748 cumulative confirmed cases and 1,657 cumulative confirmed deaths on 2026-08-01**. The metadata identifies it as INSP Situation Report 79 dated 1 August, so it is preferred over the older 31 July GitHub-derived series (3,674 cases and 1,621 deaths). Cases and deaths are treated separately below.

### Cases

The reported case curve is still growing but has **decelerated**, rather than reached a confirmed plateau. Using the matched daily cumulative series:

* Seven-day increments: 1,926 to 2,344 from 11–18 July = **+418**; 2,344 to 3,200 from 18–25 July = **+856**, a week-over-week ratio of **856 / 418 = 2.05**; 3,200 to 3,748 from 25 July–1 August = **+548**, ratio **548 / 856 = 0.64**. The latest weekly addition is 64% of the preceding one, but still exceeds the +418 two weeks earlier.
* Fourteen-day cumulative growth from 18 July to 1 August: **3,748 / 2,344 = 1.598**. `r = ln(1.598) / 14 = 0.469 / 14 = 0.0335` per day; the cumulative doubling-time equivalent is `ln(2) / 0.0335 = 20.7` days. A 14-day generation-time proxy is `exp(0.0335 × 14) = exp(0.469) = 1.60`. This is a reported-growth proxy, not a transmission-model estimate of Rt.

The 22 July increment alone was +369 confirmed cases, versus +68 on 23 July and +102 on 24 July. Along with the context summary's explicit warning that counts remain provisional and subject to laboratory investigation, reclassification, harmonization, and batch reporting, it makes the 18–25 July surge—and part of the apparent subsequent slowing—an important reporting artifact risk. It should not be read as direct proof of a real peak.

Countervailing forces support a substantial chance of a plateau/decline over several weeks: contact follow-up was improving (80.1% nationally on 1 August), case finding, safe burials, IPC ring actions and community outreach were ongoing, and 1,050 treatment/transit/isolation beds were reported. Forces against that turning point remain substantial: active transmission persisted across five provinces; 74 new cases were reported through 31 July; coverage remained below the 95% target with missing usable data in several Ituri zones; trust/refusal problems and insecurity continued; North Kivu occupancy was 128.4%; and local diagnostic capacity and IPC readiness were incomplete. The near-term modal endpoint is therefore continued reported growth/deceleration, while by +4 a plateau or peak-then-decline has a modestly higher combined probability. Re-acceleration remains interior because geographical spread, missed chains, and delayed detection can offset control, but it is less likely than a slowing turn given the latest weekly decline.

### Deaths

The reported death curve is also growing and has **decelerated**, but it lags infections by roughly 1–3 weeks and is particularly vulnerable to date-of-death and certification backfill. Matched calculations are:

* Seven-day increments: 702 to 930 from 11–18 July = **+228**; 930 to 1,405 from 18–25 July = **+475**, ratio **475 / 228 = 2.08**; 1,405 to 1,657 from 25 July–1 August = **+252**, ratio **252 / 475 = 0.53**.
* Fourteen-day cumulative growth: **1,657 / 930 = 1.782**. `r = ln(1.782) / 14 = 0.578 / 14 = 0.0413` per day; the cumulative doubling-time equivalent is `ln(2) / 0.0413 = 16.8` days; the comparable 14-day growth proxy is `exp(0.0413 × 14) = 1.78`.

The +236 reported deaths on 22 July is the same potential batch-reporting discontinuity that complicates the case series. It can make the most recent fall in reported deaths look stronger than a genuine mortality turn. The case slowdown and response measures support later death plateau/decline, but their lag, ongoing transmission, strained care capacity, incomplete diagnosis, and potential death backfill make a death change less likely than the corresponding case change at every matched endpoint.

## Probability assessment

Each row is a mutually exclusive endpoint regime relative to the anchor trajectory: `continued_trend` means continued reported expansion/deceleration without a substantial new regime; `plateau` is net near-zero incidence change at that horizon; `peak_decline` is a clear peak followed by sustained decline; and `reacceleration` is a material upward shift. A transient reversal that returns to the anchor trajectory is classified as `plateau`, so horizon probabilities are not forced to be monotone. `any_substantial_change` is the sum of the final three regimes.

| Metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases: continued / any change | 0.65 / 0.35 | 0.57 / 0.43 | 0.47 / 0.53 | 0.42 / 0.58 |
| Deaths: continued / any change | 0.70 / 0.30 | 0.63 / 0.37 | 0.55 / 0.45 | 0.47 / 0.53 |

Within each `any change` allocation, plateau rises first as weekly additions decelerate; peak-decline gains more weight at longer lead times as control effects have time to propagate; and re-acceleration is retained for missed-chain, access, and reporting-risk scenarios. The death allocations are constrained not to exceed the same-horizon case-change probabilities.

## Leading indicators and uncertainties

Leading indicators for a true turning point are two successive, non-backfilled weekly declines in new confirmed cases; falling active isolation occupancy alongside stable testing; improved contact follow-up toward 95% with complete zone data; fewer new health zones; and a later decline in deaths after the expected lag. Signals of re-acceleration are rising weekly additions after adjusting for report-date batches, deterioration in contact-follow-up coverage, newly affected zones, treatment-capacity overload, or continued resistance/refusal and insecurity. The biggest uncertainty is that reported confirmation and death series mix event timing with laboratory, reconciliation, and batch-reporting timing; the conspicuous 22 July jump therefore should not be mistaken for a clean biological inflection.

## Self-check

The CSV has 40 rows for the one included country (2 metrics × 5 events × 4 horizons), exact requested header and event labels, and two-decimal probabilities in [0,1]. For every metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration = 1.00 - continued_trend`; death `any_substantial_change` is no greater than the matched case probability. All horizons are point-in-time Sunday endpoints, not cumulative probabilities of a turn occurring by then.
