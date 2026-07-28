# Turning-point probability forecast — 28 July 2026

## Scope and endpoint interpretation

This estimates the probability that the **reported curve’s shape** at each specified Sunday endpoint differs substantially from its present trajectory. It is not a projection of case or death counts, true incidence, under-ascertainment, or spillover. `+1` through `+4` are separate point-in-time snapshots, rather than cumulative probabilities that a turn has occurred by then. Thus an upturn that has reverted by an endpoint (or a decline that has reverted) is assigned to `plateau`, and the probabilities need not be monotonic.

The run date is **2026-07-28** (frozen shared issue time `2026-07-28T00:25:52Z`). The requested Sunday endpoints are 2026-08-02, 2026-08-09, 2026-08-16 and 2026-08-23. `data/context-summaries/` is absent in this frozen workspace, so its situation-report dates cannot independently verify Sunday week-ending; the supplied outbreak convention is used. The CSV gives leads from the country-specific anchor, rather than assuming a common data cut-off.

Included countries are **DRC** (active large outbreak) and **Uganda** (a contained, not formally closed cross-border chain). Uganda is not excluded as a single imported/recovered event: its 21 July dashboard snapshot records 20 cumulative confirmed cases, of which 15 were imported and **five local**. The frozen repository contains no numerical series for any other country, so no further country is eligible for assessment and no single-import-only recovered country is forecast.

## Sources and reproducibility

All current-outbreak counts and response information below are from frozen repository inputs only; no online current-outbreak figures were used.

* **DRC counts:** `data/processed/DRC_numerical_data_daily.csv`, read through 2026-07-25. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the source as INSP national situation report no. 72, dated 2026-07-25, with the retained [INSP report page](https://insp.cd/sitrep-n072-mvb_25-07-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf).
* **Uganda counts:** `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` records dashboard-as-of 2026-07-21 (updated relative to 2026-07-28). The frozen metadata retains no public dashboard URL; I did not replace it with a web value.
* **Context:** `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`, including INSP/AfroWHO/Africa CDC report histories through 2026-07-25 (DRC facilities), 2026-07-24 (Ituri post-exposure/vaccine-study summaries), and 2026-07-05 (Uganda border measures). `data/{context,spread}-summaries/` and `data/web_research/` are absent, hence unavailable rather than reconstructed. The preceding `reasoning/2026-07-27_turning-point-forecast-full.md` was used as a prior check only and was not copied.

The online method sources were consulted on 2026-07-28 and contribute no 2026 outbreak figures. CDC’s [real-time Ebola modelling review](https://www.cdc.gov/mmwr/volumes/65/su/su6503a12.htm) explicitly distinguishes acceleration, peak/deceleration and extinguishing phases. A DRC real-time analysis of [reporting delays and effective reproduction number](https://www.sciencedirect.com/science/article/pii/S175543651830166X) supports treating contemporaneous reported counts as delay-sensitive, while a later [DRC nowcasting/forecasting analysis](https://www.sciencedirect.com/science/article/pii/S1755436519300234) shows that unadjusted recent counts can be underestimated and that a moving average of reproduction numbers can improve short-term forecasts. The [multi-model DRC forecast comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC7482568/) similarly identifies under-reporting, misclassification, and reporting delays as real-time limitations. These motivate a deliberately conservative probability elicitation, not a numerical count forecast.

`tmp/turning_point_metrics.py` is the reproducible script. It reads the DRC series, calculates the displayed growth diagnostics, writes the CSV, and checks the row counts and probability identities. The displayed `exp(14r)` is only a transparent growth-rate **Rt proxy** using the approximately 14-day generation-time framing stipulated in the task; it is not a formal Rt estimate or a web-imported parameter.

## Anchors and observed recent dynamics

| Country / metric | Reliable anchor | Arithmetic and current curve read |
| --- | --- | --- |
| DRC cases | 3,200 cumulative confirmed, 2026-07-25 | Seven-day increments were 287 (27 Jun–4 Jul), 365, 418 and **856** (18–25 Jul); latest/prior weekly-increment ratio 2.05. `ln(3200/2344)/7 = 0.0445/day`, doubling 15.6 days, proxy `exp(14r)=1.86`. Over 14 days: increment 1,274; `r=ln(3200/1926)/14=0.0363/day`, doubling 19.1 days, proxy 1.66. Reported curve: accelerating. |
| DRC deaths | 1,405 cumulative confirmed, 2026-07-25 | Seven-day increments were 146, 196, 228 and **475**; ratio 2.08. `ln(1405/930)/7 = 0.0589/day`, doubling 11.8 days, proxy 2.28. Over 14 days: increment 703; `r=ln(1405/702)/14=0.0496/day`, doubling 14.0 days, proxy 2.00. Reported deaths: accelerating, but they lag infections and are especially backfill-prone. |
| Uganda cases | 20 cumulative confirmed, 2026-07-21 | One case was reported on 21 June, then 30 days with zero new reported cases to the anchor; Sunday-ended weeks through 19 July are all zero. `r=0`; no finite doubling/halving time or useful Rt proxy. Reported chain: quiescent/contained. |
| Uganda deaths | 2 cumulative deaths, 2026-07-21 | The 17, 20 and 21 July numerical snapshots are each 2 deaths, so `r=0` across the available four-day snapshot interval; no finite doubling/halving time. There is no dated daily death-incidence series, so this is a stable-snapshot read rather than an incidence estimate. |

## Confounders and balance of forces

### DRC

The baseline is continued fast reported growth. The biggest immediate confounder is the one-day 22 July jump from 2,536 to 2,905 cases (+369) and 1,033 to 1,269 deaths (+236), following a missing 16 July report. It is compatible with backlog processing, retrospective confirmation, or expanded ascertainment and cannot by itself identify transmission acceleration. The subsequent increments on 23–25 July—cases +68, +102, +125; deaths +40, +45, +51—remain high, so the apparent jump is not enough evidence to call either a true peak or a new sustained acceleration. Right truncation, changing testing availability, and death backfill could also manufacture an apparent turning point.

Forces toward plateau/peak include national alert investigation, active case finding, contact follow-up, mortality and cross-border surveillance; expanded laboratory capacity (16 diagnostic laboratories/testing units in Ituri and North Kivu by 19 July); risk communication; and operational treatment/care capacity of about 841 beds at 22 facilities by 19 July. The repository also records ongoing post-exposure and vaccine-study activities through 24 July. Countervailing forces are the fast rising burden, newly expanded facilities and surveillance footprint (which can reflect geographically broad response demand as well as case detection), and uncertainty over whether report-date backlog will continue. That balance keeps `continued_trend` dominant at every endpoint, moves modest mass into plateau/peak later in the month, and retains re-acceleration as the largest single alternative early on. Death probabilities are lower than matching case probabilities because deaths normally follow a case change by roughly 1–3 weeks and can be posted late.

| DRC: P(any substantial endpoint change) | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| Cases | 0.22 | 0.27 | 0.33 | 0.38 |
| Deaths | 0.15 | 0.20 | 0.25 | 0.30 |

At +1 cases, the 0.22 decomposes into plateau 0.05, peak-decline 0.04 and re-acceleration 0.13; by +4 it decomposes into 0.13, 0.12 and 0.13. The equivalent death decomposition moves from 0.04/0.03/0.08 to 0.10/0.09/0.11. These are net endpoint classifications, so the increased plateau/peak mass at longer leads does not assert a monotone chance that a turn has happened.

### Uganda

For cases and deaths, the baseline is continued quiescence, not a peak. Zero cases for 30 days after 21 June, zero active contacts under follow-up, zero admissions, 821 contacts completing 21-day follow-up, and 18 recoveries support containment. The NPI summary also records contact tracing and cross-border-cluster investigation, isolation, enhanced non-trauma death surveillance, screening at official and unofficial crossings, risk communication, and temporary transport restrictions/patrols. Those measures support continued low reported incidence.

The counterweight is ongoing neighbouring DRC transmission, porous-border movement, and a six-day-old Uganda dashboard anchor. A newly detected locally acquired cluster or delayed surveillance signal would make re-acceleration the pertinent change, but an isolated late report alone would not. Thus re-acceleration is the main Uganda change alternative (cases 0.04 at +1 to 0.09 at +4); plateau and peak-decline retain small non-zero mass only for a brief discovered cluster that has net levelled or declined at the endpoint. Death-change probability stays below the corresponding case-change probability because a fatal outcome would lag a newly detected case chain.

| Uganda: P(any substantial endpoint change) | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| Cases | 0.06 | 0.08 | 0.11 | 0.13 |
| Deaths | 0.03 | 0.04 | 0.06 | 0.08 |

## Leading indicators and uncertainty

For DRC, the indicators most likely to resolve the regime are incidence by symptom-onset date (with reporting-delay adjustment), explicit correction/backlog flags, testing volume and turnaround, the share isolated promptly, contacts listed/followed/missed, safe-burial coverage, and geographic spread by health zone. A sustained onset-date decrease across at least a generation interval would move mass to plateau/peak-decline; repeated high, non-backfilled incidence or expansion into new zones would raise re-acceleration.

For Uganda, the key indicators are a new locally acquired case, alert-test positivity, active contact counts and follow-up completion, cross-border links, non-trauma death alerts, and dashboard refreshes. The dominant uncertainty is border surveillance completeness and reporting timeliness, not arithmetic noise in a 20-case cumulative series. No probability should be read as the chance of a particular case count, unobserved infection burden, or international spread.

## Validation

The output contains 80 rows (40 per country): 2 metrics × 5 events × 4 endpoints. `tmp/turning_point_metrics.py` passed all checks: header and horizon fields, probabilities in [0,1], each event set complete, `continued_trend + any_substantial_change = 1`, `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01, and every matched death change probability no greater than the case change probability. All values are two-decimal interior probabilities; none are forced to zero or one.
