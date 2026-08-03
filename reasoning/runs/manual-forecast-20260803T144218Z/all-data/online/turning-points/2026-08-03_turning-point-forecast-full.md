# Turning-point forecast — 2026-08-03 (Full, online)

## Scope and frame

- **Forecast date / frozen issue time / source commit:** 2026-08-03; 2026-08-03T14:42:20Z; `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`.
- This is an endpoint-regime forecast for the **reported** case and death curves, not a forecast of counts, true infections, under-ascertainment, or spillover. At each Sunday endpoint, it asks whether the net curve shape differs substantially from the anchor trajectory; it is not the cumulative chance that a turn has occurred by then.
- **Countries output:** DRC and Uganda. DRC is explicitly `active` in the newest repository spread record. Uganda is retained because the task expressly names cross-border Uganda, but the newest Africa CDC-derived repository spread record says Uganda's Ministry of Health declared its outbreak **ended on 28 July**. Thus Uganda's rows are best read as residual cross-border surveillance/reacceleration risk around a quiescent, formally closed domestic chain, rather than as evidence of ongoing domestic transmission. This is a source-scope conflict, documented rather than concealed.
- **Excluded countries:** France had one imported case dated 24 June with no secondary transmission and completed follow-up; Germany is a medically evacuated, isolated patient, not a reported community transmission chain. Both are excluded under the single-imported/recovered-case rule. These statuses are in [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json).
- **Week ending:** Sunday. The newest WHO/AfroWHO weekly report represented in the context summary is dated Sunday 26 July; the later INSP daily situation report is dated Saturday 1 August (screened 3 August). The requested Sunday snapshot endpoints on or after the forecast date are 9, 16, 23 and 30 August 2026.

## Sources and anchors

All outbreak numbers below are from the mounted repository, not web lookups.

- **DRC numerical anchor:** 1 August 2026, **3,748 cumulative confirmed cases and 1,657 cumulative confirmed deaths**, from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv). The associated metadata identifies INSP situation report no. 79, dated 1 August: [INSP post](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) and [report PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf). It was the most recent reliable reported national series within the frozen data.
- **Uganda numerical anchor:** 28 July 2026, **20 cumulative confirmed cases and 2 cumulative deaths**, from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv). Its metadata says the official dashboard snapshot was as of Tuesday 28 July; the mounted metadata does not retain a resolved dashboard URL. The same snapshot has 15 imported and 5 local cases, 18 recoveries, zero active contacts under follow-up and zero admissions.
- **Qualitative evidence:** the newest entries in [`context_summary.json`](../data/context-summaries/context_summary.json), [`spread_summary.json`](../data/spread-summaries/spread_summary.json), [`npi_summary.json`](../data/npi-summaries/npi_summary.json), [`pharma_summary.json`](../data/pharma-summaries/pharma_summary.json), and the acceptance/effectiveness findings under [`data/web_research`](../data/web_research) trace chiefly to INSP's 1 August report (screened 3 August), Africa CDC's 27 July sitrep, and WHO/AfroWHO's 26 July weekly report. URLs for the two cited external-effectiveness summaries are [AP, 25 July](https://apnews.com/article/ebola-congo-strike-4e61d1c9ae80c892efa38db95a23dd9e) and [The Guardian, 16 July](https://www.theguardian.com/global-development/2026/jul/16/uganda-travel-restrictions-last-ebola-patient-discharged); these are qualitative context only, not a source of the anchors.
- **Mobility:** [`README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md) and the selected-PoE vector report seven Uganda-side crossings, assigned to nearest DRC zones, averaging 4,357 passenger entries/day (30,500/week) in a static 18 May source snapshot. The underlying report link is [Imperial College London, 18 May 2026](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/). These are incomplete static averages, not a current mobility time series, so they only support a non-zero Uganda reintroduction prior.
- **Prior:** [`reasoning/2026-07-28_turning-point-forecast-full.md`](2026-07-28_turning-point-forecast-full.md) was consulted as a prior/check on calibration, not copied as data or probabilities. The mounted prior forecast CSV was used only for comparison.

## Method

I calculated calendar-day log growth from cumulative reported totals, `r = ln(C_t/C_0)/n`, the descriptive doubling/halving time `ln(2)/r`, and the task-specified directional proxy `exp(14r)`. The latter is **not an estimated Rt**: a valid instantaneous-R estimate needs incidence and an infectivity/generation-time distribution, as described by [Cori et al. (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3816335/) (published 2013). The growth-rate-to-R relationship depends on the generation-interval distribution ([Wallinga & Lipsitch, 2007](https://pubmed.ncbi.nlm.nih.gov/17476782/)); the 14-day value is supplied by the task, not estimated for this outbreak. For context, a West African EVD analysis estimated mean serial interval/generation time of 15.3 days ([WHO Ebola Response Team, 2014](https://www.nejm.org/doi/full/10.1056/NEJMoa1411100)).

The four mutually exclusive outcomes at each endpoint are `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`; `any_substantial_change` is the sum of the latter three. Probabilities are evidence-conditioned judgement, rounded to two decimals, with no artificial monotonicity across endpoints. Death outcomes are restricted not to exceed the matched case `any_substantial_change`, reflecting the required roughly 1–3-week case-to-death reporting/outcome lag. This is also directionally supported by EVD reviews reporting onset-to-death delays around 9 days on average, with heterogeneity and reporting delay ([systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616620/), published 2024).

`tmp/build_turning_point_forecast.py` writes the CSV and validates: exact header; 80 rows and 40 per country; all probabilities in range; both sum identities within 0.01; and death change probability no higher than cases at each country/horizon.

## Quantitative read of the reported curves

### DRC cases

**Anchor/current state: decelerating growth, not a demonstrated plateau.** Cumulative reported cases rose 2,344 to 3,200 from 18–25 July (+856), then 3,200 to 3,748 from 25 July–1 August (+548). The week-over-week increment ratio is `548/856 = 0.64`. The most recent 7-day growth is `ln(3748/3200)/7 = 0.02258/day`, implying a 30.7-day doubling time and 14-day proxy `exp(14×0.02258) = 1.37`; across 18 July–1 August it is 0.03353/day, 20.7-day doubling, proxy 1.60. The short-window slowing is material, but both windows remain above zero and the underlying incidence/onset series is unavailable, so I do not label it a true peak.

### DRC deaths

**Anchor/current state: decelerating reported growth, lagged and especially vulnerable to revision.** Cumulative deaths rose 930 to 1,405 from 18–25 July (+475), then 1,405 to 1,657 from 25 July–1 August (+252): a week-over-week increment ratio of `252/475 = 0.53`. The corresponding 7-day `r` is `ln(1657/1405)/7 = 0.02357/day` (29.4-day doubling; proxy 1.39); the 14-day value is 0.04126/day (16.8-day doubling; proxy 1.78). This signals reported deceleration but is not an independent contemporaneous transmission estimate: deaths lag cases and can be batch-entered after mortality investigation.

### Uganda cases and deaths

**Anchor/current state: quiescent/closed chain.** The daily case series records the final new case on 21 June and zero new reported cases from 22 June through its 28 July anchor—37 days without a recorded addition. At zero incidence, a log growth, doubling time and Rt proxy are undefined rather than zero. There is no daily Uganda death series; its 28 July aggregate snapshot is unchanged at two deaths. Therefore `continued_trend` means continued quiescence, and the only material adverse endpoint change is sustained `reacceleration`, not a one-off imported/recovered case.

## Confounders and probability balance

### DRC

**For continued decelerating growth or renewed acceleration.** The 1 August INSP-derived summaries still document active transmission across five provinces, 74 newly confirmed cases through 31 July, contact follow-up of 80.1% (13,988/17,472) rather than the 95% target, missing or low-quality indicators in several zones, poor local diagnostic capacity, and unresolved surveillance/laboratory harmonisation. Mistrust and refusals of isolation, post-mortem swabbing and safe burial persisted; capacity was severely strained locally (North Kivu 128.4% occupancy; Nizi 278%), and insecurity/IPC gaps and workforce/payment disruptions can sustain or reaccelerate spread. Connectivity and static cross-border passenger volumes increase the opportunity for dispersed chains, but do not constitute a recent transmission signal.

**For plateau or peak/decline.** Substantial control activity continued: active case finding, contact follow-up, alert investigation, traveller screening (98.1% of 266,159 reporting-site travellers screened on 1 August), isolation, safe burial, decentralised testing, IPC support and community outreach. Nationally reported beds rose to 1,050 with 690 occupied, and the latest seven-day reported increments slowed sharply. These inputs support a sizeable chance of endpoint plateau/decline by weeks 2–4, but the data do not establish stable high-coverage control or a causal intervention effect.

**Artifact guardrail.** The context summary explicitly says figures are provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation, harmonisation and batch reporting; it identifies non-reconciling Tshopo records. The DRC series also has no rows on 28–29 July. Thus the apparent late-July slowing (and any subsequent jump) may be partly due to reporting cadence/backfill rather than a biological turn. This is why the forecast maintains interior plateau, decline and reacceleration probabilities and does not infer peak from a single week.

### Uganda

**For continued quiescence.** The anchor has no active contacts or admissions, 18 recoveries, and 37 days without a new reported case; Africa CDC's record says the country declared the outbreak ended on 28 July. The qualitative effectiveness summary reports pre-established treatment capacity, teams and supplies, though it is low-confidence contextual reporting.

**For reacceleration.** Ongoing high-volume, incompletely observed DRC–Uganda movement and active DRC transmission justify a non-zero chance of renewed *sustained* Uganda transmission or a reporting signal over the next month. It remains small because an isolated import/recovery is excluded by the task and is not a domestic curve-regime change. A death change is lower at each matching endpoint because a new chain would appear in cases first and deaths would lag.

## Endpoint probabilities and leading indicators

`any_substantial_change` is included only for compact review; its components are in the CSV and sum exactly to it.

| Country / metric | +1 (9 Aug) | +2 (16 Aug) | +3 (23 Aug) | +4 (30 Aug) | Modal endpoint read |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.42 | 0.47 | 0.49 | 0.47 | Continued decelerating growth at every endpoint (0.58, 0.53, 0.51, 0.53); plateau is the leading alternative through +3, peak/decline at +4. |
| DRC deaths | 0.34 | 0.40 | 0.45 | 0.44 | Continued lagged/decelerating reported growth (0.66, 0.60, 0.55, 0.56). |
| Uganda cases | 0.07 | 0.09 | 0.10 | 0.11 | Continued quiescence (0.93, 0.91, 0.90, 0.89); reacceleration is the main alternative. |
| Uganda deaths | 0.04 | 0.05 | 0.06 | 0.07 | Continued quiescence (0.96, 0.95, 0.94, 0.93). |

The highest-value updates are onset-date incidence (rather than cumulative totals), case/death revisions and backfill fractions, contact follow-up by health zone, safe-burial/referral acceptance, facility occupancy and IPC stockouts, laboratory turnaround, and spread into new connected DRC zones. For Uganda, the leading signals are new locally acquired confirmations, active contacts, admissions and border-alert investigation—not an isolated imported case. The dominant uncertainties are under-ascertainment, missing daily rows/right truncation, data harmonisation, death backfill, lack of a daily Uganda death series, and the conflict between the task's named Uganda scope and the repository's declared-end status.

## Validation

[`forecasts/turning_points/2026-08-03_full.csv`](../forecasts/turning_points/2026-08-03_full.csv) contains 80 rows: 40 per country. The build script passed the exact-header, range, row-count, probability-identity and case/death lag checks. Each horizon is an endpoint snapshot; the non-monotone DRC values are intentional, not a cumulative-event interpretation.
