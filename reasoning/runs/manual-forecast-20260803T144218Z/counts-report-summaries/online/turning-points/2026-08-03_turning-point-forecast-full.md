# Turning-point forecast — 2026-08-03 (Full, counts/report summaries)

## Scope and output

Issue time: 2026-08-03T14:42:20Z. Forecast date: **2026-08-03**. Frozen source commit supplied with the run: `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`. The output is `forecasts/turning_points/2026-08-03_full.csv`.

I assessed **DRC**. I excluded **Uganda** from the CSV because the repository's current country-level spread entry is `status: ended` and says that the Uganda Ministry of Health declared the outbreak over on **2026-07-28**. Its case series is unchanged at 20 from 2026-06-21 through the 2026-07-28 dashboard anchor, and the snapshot reports 2 deaths, 0 active contacts, and 0 current admissions. This is more authoritative for the active/ongoing-transmission scope rule than treating cross-border exposure as an active outbreak. Uganda remains at high risk of *reintroduction* from DRC according to the context summary, but reintroduction risk is not an ongoing domestic chain and is not forecast here. It is also not a single imported/recovered case (it had 20 cases), so the reason for exclusion is formal closure, not the single-import exclusion criterion.

There was no matching prior `reasoning/<date>_turning-point-forecast-full.md` mounted for this run, and no prior solution was copied. The four endpoints are Sundays: 2026-08-09, 2026-08-16, 2026-08-23, and 2026-08-30. This Sunday convention was checked against the newest WHO weekly-report dates represented in the repository summaries (2026-07-19 and 2026-07-26); the newest INSP sitrep is dated 2026-08-01/02 and is a more frequent national update. Horizons are endpoint snapshots relative to the anchor, not cumulative chances that a change has happened by then.

## Sources and data handling

All outbreak numbers and operational facts below come from the frozen repository, not the web:

* `data/processed/DRC_numerical_data_daily.csv`, latest row **2026-08-01**; its metadata identifies the official INSP source and the 1 August SitRep 079 fallback: [INSP post](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) and [SitRep 079 PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf), both dated 2026-08-01. The metadata also preserves the INRB/UMIE processed-series URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), latest dated 2026-07-31 before that fallback.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and metadata: Uganda dashboard as-of **2026-07-28**. `data/spread-summaries/spread_summary.json` is the source of the 2026-07-28 Ministry declaration as reported by Africa CDC and the 2026-06-21 last case.
* Newest qualitative evidence: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, screened through 2026-08-03 and containing evidence through the 1 August INSP report (recorded in summaries on 2 August).

Method references obtained from the web, used only for the analytic framework rather than figures: Cori et al.'s [time-varying reproduction-number framework](https://pubmed.ncbi.nlm.nih.gov/24043437/) (2013) motivates treating recent growth as a transmission-regime signal; Chowell et al.'s [Ebola parameter review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4443880/) (2015) supports explicit uncertainty about Ebola delay/generation parameters; and the [change-point epidemic-curve framework](https://www.sciencedirect.com/science/article/pii/S0304407620302633) (Jiang et al., 2020) motivates evaluating shifts in growth rate rather than extrapolating counts. I used the prompt-specified ~14-day generation-time approximation only as an interpretable Rt proxy, not as a fitted Rt estimate. It is `exp(14r)` and should not be read as a formal EpiEstim estimate because the series is report-date cumulative data and has no onset-date incidence or generation-interval distribution.

Calculations and CSV checks are in `tmp/turning_points_2026-08-03_checks.py`. The script reads the frozen processed DRC CSV, calculates the displayed growth metrics, and validates schema, 40-row count, bounds, additivity, and the death-change ≤ case-change constraint.

## Anchors and current dynamics

### DRC — cases

Anchor: **3,748 cumulative confirmed cases on 2026-08-01**. The recent current regime is still increasing but has **materially decelerated** after a very fast late-July rise:

| 7-day interval | Cumulative cases | New reported cases | r/day from cumulative | Doubling time | 14-day Rt proxy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-07-11 to 2026-07-18 | 1,926 to 2,344 | 418 | 0.0281 | 24.7 d | 1.48 |
| 2026-07-18 to 2026-07-25 | 2,344 to 3,200 | 856 | 0.0445 | 15.6 d | 1.86 |
| 2026-07-25 to 2026-08-01 | 3,200 to 3,748 | 548 | 0.0226 | 30.7 d | 1.37 |

Thus the most recent weekly incidence ratio is 548/856 = **0.64**, but the proxy remains above one and the aggregate curve is not yet a plateau. The DRC active-spread summary has recent confirmed cases across multiple provinces and new/recently affected health zones, so national growth can persist despite a slowing aggregate rate.

### DRC — deaths

Anchor: **1,657 cumulative confirmed deaths on 2026-08-01**. Deaths likewise continue to rise but decelerated more sharply: 228, 475, then 252 newly reported deaths in the same three 7-day comparisons; the most-recent weekly ratio is 252/475 = **0.53**. Corresponding cumulative-growth values are `r=0.0402, 0.0589, 0.0236/day`, doubling times **17.3, 11.8, 29.4 days**, and Rt proxies **1.76, 2.28, 1.39**.

Deaths lag infection/case ascertainment by roughly 1–3 weeks for this forecasting purpose. Therefore, even though they show a contemporaneous reporting deceleration, their probability of a true endpoint regime change is deliberately lower than the cases probability at every horizon.

## Interpretation, confounders, and probability balance

The explicit current comparator is continued, decelerating positive growth. `continued_trend` does not mean the case count stops changing; it means no *substantial additional* regime shift from that still-growing state. `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive net states at the named endpoint. A curve which changed temporarily and then returned to the current net state is classified as `plateau`, per the requested rule.

The evidence favouring a plateau/peak is substantial: active case finding, contact tracing and surveillance continued across all five affected provinces; **80.1%** of 17,472 contacts under follow-up were seen on 1 August; 98.1% of 266,159 travellers at reporting points were screened; treatment/isolation capacity had increased to 1,050 beds with 690 occupied; and IPC, safe-burial and risk-communication activities continued. Together with the observed fall in weekly reported increments, these forces justify rising plateau/peak probability to weeks 3–4.

Countervailing forces support continued transmission and a non-negligible reacceleration tail: confirmed transmission continues in many zones, with very recent cases in Ituri, North Kivu, Haut-Uélé and Tshopo; distrust, refusals of isolation/referral and post-mortem swabbing, and resistance to burials persist; insecurity impedes investigations, referrals, burials and access; North Kivu capacity was still reported above 100% occupancy; and uncontrolled movement, including cross-border corridors, raises seeding risk. These risks keep `continued_trend` the modal case regime through +3, prevent extreme plateau/decline probabilities, and retain 0.07–0.08 reacceleration probability.

The notable 2026-07-22 jump (+369 confirmed cases and +236 deaths in one report) is a potential backlog/reconciliation artifact rather than evidence of a one-day transmission acceleration. Missing daily report dates (for example, 28–29 July) and expansion of diagnostic capacity also make report-date growth imperfect. Conversely, a late-report/right-truncation effect can make the final days look artificially low. These ascertainment artifacts are why the recent deceleration is not treated as a confirmed peak, why probabilities remain interior, and why the death forecast is more conservative.

The CSV distribution reflects that balance:

| Metric | +1 | +2 | +3 | +4 | Most likely endpoint reading |
| --- | ---: | ---: | ---: | ---: | --- |
| Cases: P(any substantial change) | 0.28 | 0.38 | 0.46 | 0.53 | Continued decelerating growth is still the largest single regime through +4 (0.47); plateau plus peak/decline is close at 0.45, and peak/decline alone is 0.24. |
| Deaths: P(any substantial change) | 0.20 | 0.29 | 0.38 | 0.46 | Continued lagged growth is modal at every endpoint; peak/decline becomes more plausible later. |

At +4, cases have a 0.21/0.24/0.08 distribution across plateau/peak-decline/reacceleration; deaths have 0.19/0.20/0.07. The sequence is not intended as a monotone cumulative probability: each column is a separate endpoint snapshot, though here the growing intervention effect makes a later endpoint change more plausible.

## Leading indicators and uncertainties

Leading indicators for a genuine turn are: onset-date (not report-date) incidence; the share of cases already known contacts and their time from listing to isolation; the fraction of alerts investigated and tests returned promptly; new health-zone count and geographic dispersion; safe-burial and isolation/referral acceptance; treatment capacity and occupancy by province; and whether three successive complete reporting weeks retain the observed lower increments. A confirmed rise in recent-onset cases, refusal incidents, untraced contacts, or new zones would shift mass toward reacceleration; falling recent-onset incidence plus high, timely contact follow-up and declining geographic spread would shift it toward plateau/peak-decline.

Key uncertainty remains reporting-date versus symptom-onset timing, late laboratory/death reconciliation, incomplete contact follow-up, geographically heterogeneous transmission, and the amount of hidden transmission in insecure or resistant communities. The probabilities estimate the chance that the **curve shape/regime** at the endpoint differs substantially from the current trajectory; they are not forecasts of case/death levels, spillover, or under-ascertainment.

## Self-check result

Running `python tmp/turning_points_2026-08-03_checks.py` passed: one assessed country × two metrics × five events × four horizons = **40 rows**; the header and allowed labels match; every probability is within [0,1] and has two decimals; at every group `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01; and death P(any substantial change) is no greater than case P(any substantial change) at each matched horizon.
