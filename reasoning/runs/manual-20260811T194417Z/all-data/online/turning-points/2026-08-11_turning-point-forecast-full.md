# Turning-point regime forecast — 11 August 2026

## Scope, timing, and interpretation

This is a population-level forecast of the **reported-curve regime at each endpoint**, not a forecast of case or death counts, transmission totals, spillover, or ascertainment. `any_substantial_change` is the sum of `plateau`, `peak_decline`, and `reacceleration`; it is deliberately not a cumulative probability that a change will have happened at some point before the horizon. A path that rises and then returns to its current regime is coded `plateau` at the endpoint. Thus the four horizons are not constrained to be monotonic.

Issue date is **2026-08-11** (frozen issue time `2026-08-11T20:16:00Z`; source commit `06f36b347e4fdac7aeeee9dac65ae9a605d30113`). The next Sunday week-endings on or after issue date are 16 August, 23 August, 30 August, and 6 September. The Sunday convention is supported by the newest DRC series observation, dated Sunday 9 August, and by the situational-summary material current through 8 August.

Included countries are **DRC** and **Uganda**, as specified by the task's current-country frame. Uganda's country entry in `data/spread-summaries/spread_summary.json` says its Ministry declared the previous imported event over on 28 July, while the task frame retains its contained cross-border chain; it is therefore included as a near-zero/reintroduction-risk regime, not treated as a growing national epidemic. France (one imported case, no reported secondary transmission) and Germany (an individual imported case) are excluded under the instruction to exclude single imported/recovered cases. DRC health zones marked ended or silent are not separate country forecasts; the national DRC series remains active, with new confirmed cases reported in multiple zones through 5 August.

## Evidence and provenance

All current-outbreak count inputs below come from the repository, not from web searching:

- `data/processed/DRC_numerical_data_daily.csv`, whose metadata identifies the INRB–UMIE/INSP source files and records the 9 August values. The upstream series URLs recorded in the metadata are [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) (data date 2026-08-09).
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json` recording a Uganda dashboard snapshot as of 2026-07-28. Its local acquisition metadata does not retain a dashboard URL, so no web replacement figure was used.
- `data/{context,spread,npi,pharma}-summaries/`, `data/web_research/{effectiveness,acceptance,other_findings,flexible}_summary.json`, and `data/processed/README_bdbv2026_mobility_data.md`. I used only their high-level surveillance, response, data-quality, mobility, and contextual findings; no operational biological or clinical detail was used.

Two external, high-level modelling references are context rather than count sources: the [CDC MMWR branching-scenario analysis](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) (published 2026-06-11; accessed in the repository 2026-07-27), which emphasizes sensitivity to isolation and uncertain death totals, and the [ECDC model-evidence appraisal](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread) (published 2026-06-17; accessed 2026-07-27), which concludes that multiple trajectories can match surveillance. For contemporaneous high-level context, the repository records [WHO's 17 July outbreak notice](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613) (published 2026-07-17; accessed 2026-07-27) and an [INRB–UMIE data-repository description](https://www.epidemiological.org/t/bundibugyo-ebola-outbreak-2026-real-time-decision-support-with-open-source-data-collation-and-an-interactive-dashboard/14) (published 2026-06-12; accessed 2026-08-11). These sources support uncertainty-aware regime assessment; they do not supply the forecast's outbreak figures.

The mobility README reports static mean cross-border exposure at seven selected points of entry and other historical/dated mobility products. I use this only qualitatively: it supports a non-zero Uganda reintroduction tail, not a time-aligned forcing series or a numerical spillover forecast.

The previous 3 August CSV in `prior_forecasts/turning_points/2026-08-03_full.csv` was inspected only as a calibration reference; no probabilities were copied. No prior reasoning file matching this task was present in `reasoning/`.

## Method

For a cumulative series, the recent growth-rate diagnostic is `r = ln(C_t/C_(t-7))/7`; the descriptive doubling/halving time is `ln(2)/r`, and the stated 14-day generation-time proxy is `exp(14r)`. These are trend diagnostics, not fitted reproductive-number estimates. I used the recent progression, qualitative factors, and data-quality uncertainty to elicit interior probabilities over the four mutually exclusive endpoint regimes. Death-regime change probabilities are kept below corresponding case-regime probabilities at every horizon to respect the expected 1–3-week lag.

The forecast values are entered directly in the CSV rather than generated by a statistical-count model. `tmp/validate_turning_points.py` checks header, 80-row count, probability range/precision, 40 rows per country, event completeness, both probability identities, and the case/death lag constraint.

## Anchors and observed read

| Country | Metric | Reliable anchor | Recent arithmetic and read |
|---|---|---:|---|
| DRC | cases | 4,381 on 2026-08-09 | Weekly cumulative additions were +460 (12–19 Jul), +839 (19–26 Jul), +540 (26 Jul–2 Aug), and +579 (2–9 Aug). Latest ratio 4,381/3,802 = 1.152; `r=0.0202/day`, doubling time 34.2 days, proxy 1.33. Growth has materially decelerated from late July but remains positive; latest weekly addition is slightly higher than the preceding week. Current regime: slower growth, not plateau. |
| DRC | deaths | 2,011 on 2026-08-09 | Weekly additions were +248, +470, +270, and +304 over the same intervals. Latest ratio 2,011/1,707 = 1.178; `r=0.0234/day`, doubling time 29.6 days, proxy 1.39. The cumulative death curve slowed markedly after 26 July but remains growing and may reflect the lagged case regime. Current regime: slower growth. |
| Uganda | cases | 20 on 2026-07-28 | The case series records 0 new cases from 17–28 July and the cumulative value stays 20. The implied `r` is 0/day and the 14-day proxy is 1.00; there is no finite doubling/halving time. Operational read: quiescent/contained. The 19-day data age at +1 is itself an uncertainty. |
| Uganda | deaths | 2 on 2026-07-28 | Latest dashboard snapshot has 2 cumulative deaths and no reported current admissions; no newer death series is available in the repository. Read: quiescent/contained, with the same stale-anchor caveat. |

For DRC, the 7 August entries (3,636 cases and 1,551 deaths) are lower than the preceding 6 August entries, then the 8–9 August values resume upward. Metadata identifies that date as an INSP fallback/partial-report episode. I therefore treat that drop as a retrospective-reporting artifact, rather than as a real clear peak or decline. More generally, incomplete alert investigation, low burial-reporting completeness in Ituri, and heterogeneous provincial reporting make reported turning points uncertain.

## Balance of forces and probability judgements

**DRC cases.** The base case is continued, slower positive reported growth (0.60 at +1, 0.55 at +2, 0.52 at +3, 0.53 at +4). Support for a plateau or peak grows into the middle horizons because growth has already fallen from the 19–26 July rate and monitoring/response activity is broad. Offsetting this, active transmission in many zones through 5 August, the latest weekly increment of +579, incomplete investigation and community-death reporting, movement corridors, and uneven response access support the re-acceleration tail. A clear decline is least likely at +1 because it requires both a genuine peak and enough time for sustained lower reporting.

**DRC deaths.** The same deceleration supports plateau/decline possibilities, but a death turning point is deferred and damped relative to cases. The higher probability of peak/decline at +3/+4 (0.12/0.14) rather than +1 (0.06) reflects the lag, while incomplete death ascertainment and potential backfill rule out a confident interpretation of a short-run fall.

**Uganda cases.** Continued no-new-reporting is most likely (0.91 to 0.88). The re-acceleration component rises modestly from 0.06 to 0.08 because the context summary records WHO's 2 August assessment of high reintroduction risk amid continuing DRC transmission and major cross-border mobility; it remains low because the prior contact follow-up was complete and no new Ugandan infection is in the frozen series. The small plateau/peak components allow for a transient, net-zero endpoint disturbance rather than asserting a future count.

**Uganda deaths.** Continued quiescence is still more likely (0.95 to 0.92), with change probabilities constrained below the case probabilities. A meaningful reported death-regime turn should lag any renewed case transmission; reporting age and absence of a newer death time series widen uncertainty but do not justify a large near-term death-change probability.

Leading indicators for an update are: revised DRC daily/weekly counts after report reconciliation; whether the slowed DRC growth persists for at least two reporting weeks; geographic spread to new active zones; proportions of alerts and deaths with timely investigation; sustained contact-follow-up and community-surveillance completeness; and any new Uganda locally linked report. Key uncertainties are reporting delay/backfill, incomplete community-death ascertainment, surveillance coverage variation, the stale Uganda anchor, and whether response and access constraints offset observed control activity.

## Output and checks

Output: `forecasts/turning_points/2026-08-11_full.csv`. It contains 80 data rows: 40 each for DRC and Uganda; all horizons retain endpoint semantics. The validation script reports the two required identities within 0.01, all probabilities within [0,1], two-decimal precision, and death change probability no greater than case change probability at the corresponding country/horizon.
