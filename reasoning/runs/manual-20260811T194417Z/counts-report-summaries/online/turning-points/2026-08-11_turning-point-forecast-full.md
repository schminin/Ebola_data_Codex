# Turning-point forecast — 2026-08-11

## Scope

This is a population-level forecast of the probability that the reported curve's endpoint regime changes by each Sunday horizon. It is not a forecast of reported counts, true infections, severity, individual risk, or operational response needs. Plateau, peak_decline, and reacceleration are mutually exclusive endpoint states; any_substantial_change is their sum. A short-lived rise followed by a return to the anchor trajectory is classified plateau, not counted twice.

Issue time is 2026-08-11T20:16:00Z and forecast date is 2026-08-11. The newest WHO situation-report date represented in data/context-summaries is 2026-08-02, a Sunday. The weekly reporting end points are Sunday 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

Countries assessed are DRC and Uganda, as specified by the task's cross-border scope. DRC is actively transmitting. Uganda has an important qualification: the repository spread summary says Africa CDC reported that the Uganda Ministry of Health declared the episode over on 2026-07-28. It is retained only because the task explicitly identifies DRC and cross-border Uganda as currently affected; its forecast is consequently a contained cross-border surveillance scenario, where reacceleration means a new sustained reported chain. It is not evidence that the officially closed Ugandan episode has re-opened. No other country was included; ended South Kivu and silent/ended subnational episodes are not countries with an ongoing national chain.

## Sources and reproducibility

### Frozen outbreak data

- data/processed/DRC_numerical_data_daily.csv: national cumulative confirmed cases and deaths through 2026-08-09. Its metadata records the upstream INRB/INSP processed [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest date 2026-08-09 in the frozen repository.
- data/processed/uganda/numerical_data_uganda_cases.csv and data/processed/uganda/numerical_data_uganda_numerical_values.csv: Uganda dashboard snapshot dated 2026-07-28 in the accompanying metadata.
- data/{context,spread,npi,pharma}-summaries/*_summary.json, latest material through 2026-08-09: active DRC status, reporting revision, geographic spread, cross-border exposure, contact follow-up, and Ugandan closure. The DRC metadata links the INSP [7 August situation report](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) (report date 2026-08-07).

### High-level method context, not outbreak counts

- Cori et al., [time-varying reproduction-number framework](https://pubmed.ncbi.nlm.nih.gov/24043437/) (2013; accessed 2026-08-11): recent incidence growth can be used as a transmissibility-oriented proxy. No formal Rt estimate is claimed here.
- WHO, [Alert and Response](https://www.who.int/emergencies/alert-and-response) (accessed 2026-08-11): figures updated from government situation reports can undergo retrospective revision.
- EpiNowcast, [guide to reporting delays](https://www.epinowcast.org/GuideToSTLTReportingDelays/paper/) (accessed 2026-08-11): recent changes and gaps can be reporting-delay signals rather than transmission turns.

The previous forecast CSV, prior_forecasts/turning_points/2026-08-03_full.csv, was reviewed only as a calibration reference. No prior reasoning file for this exact run was present. The calculation and validation script is tmp/validate_turning_points.py.

## Anchor and trajectory read

All arithmetic uses cumulative confirmed reports and the last observation on or before the stated look-back date. For a window of n days, r = ln(Ct/Ct-n)/n; the descriptive Rt proxy is exp(14r), using the task's approximate 14-day generation time. These are descriptive proxies, not fitted transmission estimates.

| Country / metric | Anchor | Recent arithmetic | Anchor regime |
|---|---:|---|---|
| DRC cases | 4,381 on 2026-08-09 | 3,802 on 08-02 to 4,381: +579 in 7 d (82.7/d; ratio 1.152; r=0.0202/d; doubling 34.2 d; proxy 1.33). 3,262 on 07-26 to 4,381: +1,119 in 14 d (79.9/d; r=0.0211/d; doubling 32.9 d; proxy 1.34). | Sustained growth, recently broadly steady rather than a clear inflection. |
| DRC deaths | 2,011 on 2026-08-09 | 1,707 on 08-02 to 2,011: +304 in 7 d (43.4/d; ratio 1.178; r=0.0234/d; doubling 29.6 d; proxy 1.39). 1,437 on 07-26 to 2,011: +574 in 14 d (41.0/d; r=0.0240/d; doubling 28.9 d; proxy 1.40). | Sustained reported growth, read with a 1–3-week lag. |
| Uganda cases | 20 on 2026-07-28 | No new confirmed case after 2026-06-21 through the snapshot; 15 imported and 5 local in the numerical snapshot. | Quiescent/contained; relevant change is reacceleration. |
| Uganda deaths | 2 on 2026-07-28 | No new reported deaths in the latest snapshot; 0 active contacts under follow-up on 07-28. | Quiescent/contained, with an additional lag. |

For longer DRC context, cases rose by 1,958 from 2,423 on 07-19 to 4,381 on 08-09 (r=0.0282/d; proxy 1.48); deaths rose by 1,044 from 967 to 2,011 (r=0.0349/d; proxy 1.63). The lower 7- and 14-day values do not establish a plateau because the raw series has revisions and batch effects.

## Confounders and probability balance

### DRC

The 7 August record falls to 3,636 cases and 1,551 deaths before rebounding to 4,209 and 1,916 on 8 August and 4,381 and 2,011 on 9 August. This discontinuity, alongside explicit summary warnings about reclassification, retrospective allocation, harmonisation, batch reporting, and incomplete reporting, is a reporting-artifact signal—not evidence of a one-day peak or decline. A missing death value on 6 August compounds right-edge uncertainty. Incomplete community-death reporting and deaths occurring outside facilities can create death backfill.

The plateau and peak-decline mass reflects national contact follow-up at 84.6% on 8 August, case finding, isolation, cross-border surveillance, and risk communication. Positive recent growth, active spread across 53 health zones/five provinces, and geographic expansion keep continued_trend the modal endpoint through +3 and leave material reacceleration mass. Insecurity, community resistance, incomplete alerts/contacts, saturation in several areas, movement along connected corridors, and postponed burials support the upward alternative and weaken confidence that a reported slowing is genuine.

Deaths are constrained to lower total change probability than cases at every matching horizon because they lag cases. Their residual change probability reflects rising reports and delayed ascertainment/backfill, not a mortality-count prediction.

### Uganda

The steady force is strong: prolonged zero reported cases, no active contacts, and the 28 July closure declaration. The DRC context summary nevertheless rates Uganda's reintroduction risk high on 2 August because transmission persisted across nearby mobility corridors. The minority change mass is therefore mostly reacceleration, not plateau or peak-decline. The snapshot is 14 days older than the forecast date, so reporting-staleness uncertainty is retained rather than assigning zero. Death change probability is lower than case change probability because a reported case turn precedes deaths.

## Endpoint probability summary

Each group is the probability at that specific endpoint relative to the anchor trajectory, not cumulative probability of a change occurring by then. C = continued trend; A = any substantial change; P/D/R = plateau/peak-decline/reacceleration. Within every group C + A = 1 and A = P + D + R.

| Country / metric | +1 (16 Aug) C/A/P/D/R | +2 (23 Aug) C/A/P/D/R | +3 (30 Aug) C/A/P/D/R | +4 (6 Sep) C/A/P/D/R |
|---|---|---|---|---|
| DRC cases | .70/.30/.12/.08/.10 | .61/.39/.16/.12/.11 | .53/.47/.18/.16/.13 | .47/.53/.20/.19/.14 |
| DRC deaths | .75/.25/.11/.07/.07 | .67/.33/.14/.11/.08 | .59/.41/.17/.14/.10 | .53/.47/.19/.16/.12 |
| Uganda cases | .84/.16/.03/.02/.11 | .82/.18/.04/.02/.12 | .80/.20/.04/.03/.13 | .78/.22/.05/.03/.14 |
| Uganda deaths | .90/.10/.03/.02/.05 | .88/.12/.03/.02/.07 | .86/.14/.04/.02/.08 | .84/.16/.04/.03/.09 |

## Leading indicators and uncertainty

For DRC, watch several reconciled reporting weeks of consistent increments, geographic concentration versus expansion, alert investigation/contact follow-up, and treatment/isolation occupancy interpreted with data completeness. For Uganda, watch a newly reported linked cluster that persists across successive reports, active contacts, and reconciliation of the stale dashboard date.

The core uncertainty is that these are report-date cumulative series rather than onset-date incidence. Revision, backlog, under-ascertainment, incomplete subnational flows, and DRC death-reporting gaps can mimic a turning point. The forecast therefore avoids extremes and treats a one-report apparent turn as an artifact unless it persists after reconciliation.

## Mechanical checks

python tmp/validate_turning_points.py checks the exact header, 40 rows per country (80 total), probability bounds, all event identities within 0.01, all four horizons, and that death any_substantial_change is not greater than the matching case probability.

