# Turning-point forecast: 2026-09-15

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of the reported case or death curve changes at each weekly endpoint. It is a regime classification, not a forecast of reported count levels, spillover, or under-ascertainment. Each endpoint is compared with the country anchor: a path that moves away and returns to the anchor trajectory is classified as a net `plateau`, as specified in the task. The endpoints are snapshots rather than cumulative probabilities, so their probabilities are not constrained to be monotone.

Run context: forecast date 2026-09-15 UTC; frozen issue time 2026-09-15T00:49:06Z; frozen source commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`; task `turning-points`; online/all-data mode. The four next Sunday week-endings after the Tuesday forecast issue date are 2026-09-20, 2026-09-27, 2026-10-04 and 2026-10-11. The use of Sunday is consistent with the weekly WHO situation-report cut-off convention in the local spread record (most recently data as of Sunday 2026-09-06); the DRC daily anchor is later and therefore retained as the numerical anchor.

## Countries included and excluded

- **DRC: included.** National reported transmission is active through the 2026-09-12 INSP data cut. The local spread summary also records newly affected DRC locations into September, including Sud Ubangi on 10 September.
- **Uganda: included at the prompt's explicit cross-border-Uganda scope, but interpreted as a closed, zero-incidence baseline.** The repository record says Uganda formally declared its episode over on 2026-07-28, with 20 confirmed cases and 2 confirmed deaths. It therefore is not represented as an active growing chain; its only material endpoint-change regime is reacceleration. This inclusion does not assert ongoing Ugandan transmission.
- France, Germany and any other single imported/recovered, non-ongoing episodes are excluded. The forecast is not an importation-risk estimate for excluded countries.

## Sources and data discipline

Outbreak figures came only from frozen repository numerical files:

- DRC cases and deaths: `data/processed/DRC_numerical_data_daily.csv`, whose metadata records the 12 September fallback from [INSP Situation Report N°121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) and its [12 September PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf). The metadata identifies this as report number 121, dated 2026-09-12. The preceding processed series has an upstream INRB/INSP source at [daily national confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [daily national confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both read only as provenance, not as a replacement data source.
- Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`; Uganda deaths and status snapshot: `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. `data/processed/uganda/numerical_data_uganda_metadata.json` sets the latest dashboard snapshot to 2026-07-28 and the case-series end to 2026-07-28. The local `data/spread-summaries/spread_summary.json` records the official closure and unchanged 20/2 national confirmed totals.
- I read the newest local qualitative files under `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, and `data/web_research/`, as well as `data/processed/README_bdbv2026_mobility_data.md` and the historical mobility files under `data/raw/bdbv2026_mobility_data/`. The mobility README describes the supplied measures as partial, lagged, limited-coverage and not a current national mobility series; I therefore did not convert them into a numeric outbreak driver.
- For high-level interpretation only, the repository's screened web-research summary includes the [WHO IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and accessed 2026-09-01. It provides a prior surveillance-adjusted growth assessment and cautions that incomplete ascertainment can make reported growth understate transmission. It is not used for current outbreak counts. The local summary also cites the [IOM DTM mobility dashboard](https://dtm.iom.int/taxonomy/term/4), accessed 2026-09-01, as a partial movement-context source rather than a quantified predictor.
- The exact-setting prior `reasoning/2026-09-08_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-09-08_full.csv` were reviewed for calibration only. Their probabilities were not copied; this run is re-anchored on 12 September data.

No operational biological or clinical details were used.

## Method

For DRC I derive exact seven-day reported incidence windows from differences in the cumulative series. For a cumulative value \(C_t\), the transparent growth diagnostic is \(r_n=\\ln(C_t/C_{t-n})/n\); the doubling time is \(\\ln(2)/r_n\), and the directional 14-day generation-time proxy is \(\\exp(14r_{14})\). The proxy is a curve-read diagnostic, not a fitted transmission model. Uganda's zero-incidence tail does not support a meaningful growth rate, doubling time, halving time, or Rt proxy.

For every country × metric × endpoint, the CSV gives five rows. `continued_trend`, `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive/exhaustive endpoint regimes. `any_substantial_change` is derived as `plateau + peak_decline + reacceleration`; it is not a separate scenario. Death change probabilities are constrained to be no greater than the case value at the same country and horizon, reflecting the expected reporting lag and greater registration/backfill uncertainty.

The output was generated by `tmp/turning_points_generate.py`, which reads the DRC numerical CSV, writes this note and the forecast CSV, and asserts row counts, header, bounds, both coherence identities, and the death-change constraint.

## Anchor and recent curve read

### DRC cases

Anchor: **7,200 cumulative confirmed cases on 2026-09-12**. The latest exact seven-day window is 7,200 − 6,604 = **596** reported cases, versus 6,604 − 6,041 = **563**, a week-on-week ratio of **1.06**. Over 14 days, 7,200/6,041 = 1.192, so \(r_{14}=0.0125/day\), doubling time **55.3 days**, and 14-day directional proxy **1.19**. Over 28 days, 7,200/4,945 = 1.456, \(r_{28}=0.0134/day\), doubling time **51.7 days**.

Read: **slow positive growth, close to steady rather than a demonstrated plateau**. The latest week is only modestly above the preceding week, and the 14- and 28-day growth rates are lower than earlier outbreak growth. But ongoing positive incidence and late geographic expansion leave a meaningful reacceleration tail.

### DRC deaths

Anchor: **3,475 cumulative confirmed deaths on 2026-09-12**. The latest exact seven-day window is 3,475 − 3,175 = **300** reported deaths, versus 3,175 − 2,911 = **264**, a ratio of **1.14**. Over 14 days, 3,475/2,911 = 1.194, so \(r_{14}=0.0126/day\), doubling time **54.8 days**, and proxy **1.19**. Over 28 days, 3,475/2,325 = 1.495, \(r_{28}=0.0144/day\), doubling time **48.3 days**.

Read: **still growing, with a modest latest-week acceleration in reported deaths**. This is not treated as clean evidence of a transmission acceleration: deaths lag cases by roughly 1–3 weeks and late community-death registration or backfill can create an apparent short-run rise. Hence a death reacceleration component is retained at the early endpoint, but total death-change probability remains below the corresponding case probability.

### Uganda cases and deaths

Anchor: **20 cumulative confirmed cases and 2 cumulative deaths on 2026-07-28**. The case series records zero new confirmed cases from 2026-06-21 through the final 2026-07-28 observation, and the numerical snapshot leaves both case and death totals unchanged. The curve read is **quiescent / closed reported chain**. Because the anchor is 49 days old at issue time and the series has no newer in-repository update, uncertainty is mostly reporting-status uncertainty; the small change mass is placed mainly on reacceleration, not on a numerical importation forecast.

## Endpoint probabilities and balance of forces

Cells list: `continued_trend / any_substantial_change / plateau / peak_decline / reacceleration`.

| Country, metric | +1 (20 Sep) | +2 (27 Sep) | +3 (4 Oct) | +4 (11 Oct) |
|---|---|---|---|---|
| DRC cases | 0.51 / 0.49 / 0.22 / 0.07 / 0.20 | 0.45 / 0.55 / 0.25 / 0.11 / 0.19 | 0.40 / 0.60 / 0.28 / 0.15 / 0.17 | 0.37 / 0.63 / 0.29 / 0.18 / 0.16 |
| DRC deaths | 0.56 / 0.44 / 0.16 / 0.06 / 0.22 | 0.50 / 0.50 / 0.22 / 0.10 / 0.18 | 0.45 / 0.55 / 0.26 / 0.14 / 0.15 | 0.40 / 0.60 / 0.28 / 0.17 / 0.15 |
| Uganda cases | 0.94 / 0.06 / 0.01 / 0.01 / 0.04 | 0.92 / 0.08 / 0.01 / 0.01 / 0.06 | 0.90 / 0.10 / 0.01 / 0.01 / 0.08 | 0.88 / 0.12 / 0.01 / 0.01 / 0.10 |
| Uganda deaths | 0.96 / 0.04 / 0.01 / 0.01 / 0.02 | 0.94 / 0.06 / 0.01 / 0.01 / 0.04 | 0.92 / 0.08 / 0.01 / 0.01 / 0.06 | 0.90 / 0.10 / 0.01 / 0.01 / 0.08 |

For DRC cases, continued slow growth is the most likely individual endpoint regime at +1 (0.51), while `any_substantial_change` reaches 0.63 at +4. The downward/turning forces are the much slower multi-week reported growth and a nearly level pair of recent case windows. The counterweights are continuing positive reported incidence, newly affected DRC locations in September, and the incomplete/heterogeneous surveillance record. Plateau receives more change mass than peak-decline because the data do not yet show sustained negative reported incidence; reacceleration remains material because the local summaries describe continued access, follow-up, and geographic-spread constraints.

For DRC deaths, the recent seven-day increase makes reacceleration the largest individual *change* component at +1, but `continued_trend` remains most likely (0.56). The later probability moves toward plateau/peak-decline only as there is time for the case trajectory to be reflected in deaths. This deliberately avoids reading one death-window increase as a biological or transmission turning point.

For Uganda, continued zero reported incidence dominates at every endpoint (0.94 to 0.88 for cases, 0.96 to 0.90 for deaths). The low change probability rises modestly with lead time and is largely reacceleration because a zero baseline cannot meaningfully "peak"; these figures quantify an endpoint regime change in the reported curve, **not** the probability of cross-border spread or of a specific new event.

## Confounders, leading indicators, and key uncertainties

The dominant DRC uncertainty is whether the reported series is measuring a transmission change or a reporting change. The local context/spread summaries identify provisional and harmonised figures, incomplete contact listing/follow-up, uneven alert investigation, access and security constraints, community resistance, late detection, and high community-death reporting. These can create backlog additions, death backfill, testing/ascertainment changes or right-truncation that resemble a plateau or reacceleration. The 12 September DRC anchor is a Saturday daily report; the first Sunday endpoint is especially revision-sensitive.

For a genuine DRC plateau or peak-decline, the most informative leading indicators would be consecutive falling or near-flat exact seven-day case windows across separate report cuts, fewer retrospective changes, stable surveillance completeness, and then a lagged stabilization or fall in deaths. A reacceleration signal would be a renewed multi-week increase in case windows with geographically consistent reporting and a subsequent aligned death rise. For Uganda, the key indicator would be a confirmed post-closure report corroborated in subsequent routine summaries; a single isolated report would not by itself establish sustained curve reacceleration.

The largest residual uncertainties are incomplete reporting, the short post-anchor DRC window, possible revisions of community deaths, uneven regional surveillance, and the 49-day gap between the Uganda anchor and forecast issue date. These are why all probabilities remain interior and why an apparent near-term turn should be treated as potentially a reporting artifact until it persists across reporting weeks.
