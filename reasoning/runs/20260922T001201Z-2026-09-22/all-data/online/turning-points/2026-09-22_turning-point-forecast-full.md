# Turning-point forecast: 2026-09-22

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of the reported case or death curve changes at each weekly endpoint. It is a regime classification, not a forecast of count levels, spillover, or under-ascertainment. Each endpoint is compared with the country anchor; probabilities are point-in-time snapshots and are not forced to be monotone. A path that rises and returns to the current trajectory is classified by its net endpoint as `plateau`, per the task definition.

Run context: forecast date **2026-09-22 UTC**; issue time **2026-09-22T00:29:23Z**; frozen source commit `5d8c5f60beb980063a5fc21c652e4582461adfe`; task `turning-points`; online/all-data mode. The next Sunday reporting week-endings on or after the forecast date are **2026-09-27, 2026-10-04, 2026-10-11 and 2026-10-18**. This follows the Sunday WHO weekly-cut convention represented in the local spread summary (including the 2026-09-06 weekly data cut); the DRC numerical anchor is the later reliable INSP daily report dated 2026-09-19.

## Countries included and excluded

- **DRC: included.** The local spread summary marks ongoing active transmission, and the newest local INSP-linked record (SitRep N°128, reporting date 2026-09-19) records new confirmed cases in multiple affected health zones.
- **Uganda: included because the request explicitly scopes cross-border Uganda.** Its in-repository series is a formally closed outbreak as of 2026-07-28, with 20 confirmed cases and 2 confirmed deaths. It is not treated as an active growing chain: its small change mass is almost entirely `reacceleration`, meaning renewed reported transmission after closure. This is not an importation or spillover forecast.
- France, Germany, and other single imported/recovered or formally closed episodes are excluded. No excluded country is assigned rows.

## Sources and data discipline

Numerical outbreak figures came only from the frozen repository files:

- DRC cases and deaths: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), with metadata identifying the latest DRC record as INSP report N°128 for 2026-09-19. The authoritative public report page is [INSP SitRep N°128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) (report date 2026-09-19; published 2026-09-20), with the [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf). The processed file's upstream provenance also records the INRB-UMIE daily confirmed-case and confirmed-death series, but this run uses the local processed file as required.
- Uganda cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv). Uganda cases and deaths/status: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) recording the 2026-07-28 dashboard snapshot. The local spread summary records the Africa CDC executive brief N°71 statement that Uganda's Ministry of Health declared the outbreak over on 2026-07-28; a public contemporaneous report is [Al Jazeera, 2026-07-28](https://www.aljazeera.com/news/2026/7/28/uganda-declares-end-to-ebola-outbreak). The local series, not that web article, supplies the numbers.
- Qualitative current-outbreak context: [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json), and [`data/web_research/other_findings_summary.json`](../data/web_research/other_findings_summary.json), screened through 2026-09-21. The context/spread records linked to the latest INSP files dated 2026-09-18 and 2026-09-19 were read for surveillance quality, access, community acceptance, and geographic spread.
- High-level external context only: the [WHO IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and accessed in the repository research on 2026-09-01, gives a prior surveillance-adjusted growth assessment and cautions that incomplete ascertainment can make reported growth understate transmission. It is not used for current outbreak counts. The historical mobility material and [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md) were reviewed; the mobility files are partial/static or lagged and were not converted into a numeric forcing term.

No operational biological or clinical details were used. The prior exact-setting memo [`reasoning/2026-09-15_turning-point-forecast-full.md`](2026-09-15_turning-point-forecast-full.md) and prior CSV were used only for calibration comparison; probabilities below were re-anchored and regenerated.

## Method

For a cumulative series (C_t), reported-window growth is computed as (r_n=\ln(C_t/C_{t-n})/n). The doubling time is (\ln(2)/r_n), and the directional 14-day curve proxy is (\exp(14r_{14})). These are descriptive curve diagnostics, not a fitted transmission model or a count forecast. Seven-day incidence windows are compared with the preceding seven-day window. For Uganda's zero-incidence tail, a growth rate, doubling time, and Rt-like proxy are not meaningful.

For every country × metric × horizon, the CSV contains mutually exclusive endpoint regimes: `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`. `any_substantial_change` is exactly the sum of the last three. Death change mass is no higher than case change mass at the same horizon, reflecting the lag and additional registration/backfill uncertainty in deaths.

The artifact was generated and validated by [`reasoning/code/turning_points_generate.py`](code/turning_points_generate.py), which reads the frozen numerical files, selects the next Sunday endpoints, writes the CSV, and asserts row counts, bounds, coherence identities, and the death constraint.

## Anchors and recent curve read

### DRC cases

Anchor: **7,672 cumulative confirmed cases on 2026-09-19**. The latest seven-day window is **7,672 − 7,200 = 472** reported cases, versus **7,200 − 6,604 = 596** in the preceding seven days; the week-over-week window ratio is **472/596 = 0.79**. Over 14 days, **7,672/6,604 = 1.162**, so (r_{14}=0.0107/day), doubling time **64.7 days**, and directional 14-day proxy **1.162**. Over 28 days, **7,672/5,514 = 1.391**, (r_{28}=0.0118/day), doubling time **58.8 days**.

Read: **positive but decelerating reported growth, near a soft inflection rather than a confirmed peak**. The newest seven-day window is below the previous one, and the 14-day rate is slower than the 28-day rate. Countervailing forces are ongoing positive incidence, new affected health-zone notifications in the latest local spread record, and continued access/community/surveillance heterogeneity that could either conceal growth or cause reporting to rebound.

### DRC deaths

Anchor: **3,699 cumulative confirmed deaths on 2026-09-19**. The latest seven-day endpoint difference is **3,699 − 3,475 = 224** reported deaths, versus **3,475 − 3,175 = 300** in the preceding seven days; the window ratio is **224/300 = 0.75**. Over 14 days, **3,699/3,175 = 1.165**, so (r_{14}=0.0109/day), doubling time **63.5 days**, and directional proxy **1.165**. Over 28 days, **3,699/2,642 = 1.400**, (r_{28}=0.0120/day), doubling time **57.7 days**.

Read: **still cumulatively growing but with a recent deceleration in reported deaths**. The daily death series has a missing value on 2026-09-16, so the endpoint differences are retained but the daily shape is more revision-sensitive. The apparent softening is therefore balanced against the expected case-to-death lag, community-death ascertainment gaps, unswabbed bodies, incomplete alert entry, access constraints, and the possibility of backfill; a short-lived death dip is not treated as proof of a transmission peak.

### Uganda cases and deaths

Anchors: **20 cumulative confirmed cases and 2 cumulative confirmed deaths on 2026-07-28**. The processed Uganda case series has its last new case on **2026-06-21** and zero new cases through the 2026-07-28 snapshot; the deaths/status snapshot is unchanged at 2 deaths. The chain is **quiescent and formally closed**, so no meaningful positive growth, doubling time, halving time, or Rt-like proxy is estimated. The only material endpoint-change regime is a renewed upward reported curve (`reacceleration`); `plateau` and `peak_decline` retain 0.01 each as calibration floors for endpoint classification uncertainty.

## Endpoint probability balance

The main endpoint distributions are:

| Country/metric | +1 27 Sep | +2 4 Oct | +3 11 Oct | +4 18 Oct |
|---|---|---|---|---|
| DRC cases | 0.50 / 0.50 / 0.25 / 0.08 / 0.17 | 0.44 / 0.56 / 0.29 / 0.11 / 0.16 | 0.40 / 0.60 / 0.32 / 0.14 / 0.14 | 0.36 / 0.64 / 0.34 / 0.17 / 0.13 |
| DRC deaths | 0.56 / 0.44 / 0.24 / 0.08 / 0.12 | 0.51 / 0.49 / 0.27 / 0.10 / 0.12 | 0.46 / 0.54 / 0.31 / 0.13 / 0.10 | 0.42 / 0.58 / 0.34 / 0.15 / 0.09 |
| Uganda cases | 0.95 / 0.05 / 0.01 / 0.01 / 0.03 | 0.93 / 0.07 / 0.01 / 0.01 / 0.05 | 0.91 / 0.09 / 0.01 / 0.01 / 0.07 | 0.89 / 0.11 / 0.01 / 0.01 / 0.09 |
| Uganda deaths | 0.97 / 0.03 / 0.01 / 0.01 / 0.01 | 0.95 / 0.05 / 0.01 / 0.01 / 0.03 | 0.93 / 0.07 / 0.01 / 0.01 / 0.05 | 0.91 / 0.09 / 0.01 / 0.01 / 0.07 |

Each cell is `continued_trend / any_substantial_change / plateau / peak_decline / reacceleration`. For DRC cases, the most likely individual regime is continued trend at +1, but the latest slowing windows shift substantial-change mass toward plateau and peak-decline by +4; reacceleration remains material because geographic expansion and surveillance gaps can produce renewed reported growth. For DRC deaths, change mass is deliberately lower at every same-date horizon than for cases; plateau becomes the leading change component, but death backfill, community ascertainment, and the missing 2026-09-16 death value reduce confidence in a near-term decline. Uganda's continued zero-reporting regime dominates, while the small increasing mass is a reacceleration risk after formal closure, not an estimate of cross-border spread.

## Confounders, leading indicators, and key uncertainties

The most important DRC confounders are reporting completeness, backlog clearance, delayed data entry, death backfill, right-truncation, uneven laboratory/alert reporting, unrecorded or unswabbed community deaths, community resistance, security, and access constraints. The latest local context records low entry of point-of-entry alerts in Ituri, national contact follow-up falling below the operational threshold on 2026-09-19, incomplete reporting in several provinces, resistance around case investigation and burials, near-saturated North Kivu treatment capacity, and ongoing response mobility constraints. These factors can mimic either a turn or a rebound in reported curves.

Leading indicators of a genuine DRC plateau or peak-decline would be at least two consecutive, comparable seven-day case windows that remain flat or fall across separate report cuts, fewer retrospective revisions, stable surveillance completeness, and subsequent lagged stabilization/fall in deaths. A reacceleration signal would be renewed multi-week increases in case windows across multiple affected areas with consistent reporting, followed by an aligned death increase after the expected lag. For Uganda, the key indicator is a confirmed post-closure case followed by evidence of a sustained chain; a single isolated report would not establish a regime change.

The largest residual uncertainties are incomplete ascertainment, the short DRC post-anchor window, a missing DRC death observation on 2026-09-16, geographic heterogeneity, death-registration delay/backfill, and the 56-day gap between Uganda's data anchor and the forecast date. An apparent near-term turn—especially in deaths—should therefore be treated as a possible reporting artifact until it persists across reporting weeks.
