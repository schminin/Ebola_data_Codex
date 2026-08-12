# Turning-point regime forecast — 12 August 2026

## Scope and interpretation

This is a non-actionable, population-level forecast of the **reported-curve shape at each endpoint**. It estimates whether the reported case or death trajectory will show a substantial change by the named weekly endpoint relative to the current anchor trajectory; it does not forecast counts, spillover, biological properties, clinical outcomes, or under-ascertainment. Each horizon is a point-in-time endpoint comparison, so probabilities are not cumulative and need not be monotone.

Run context: forecast date **2026-08-12**; frozen issue time **2026-08-12T15:46:48Z**; frozen source commit **59a55cc42b97df638d8a414001e7f8b1fd45199b**; task **turning-points**; execution mode **online**; data setting **all-data**.

The latest situation-report cadence in the repository is Sunday data/reporting-day aligned: the newest Africa CDC file is `2026-08-09_bundibugyo_sitrep.pdf`, reported 10 August, and the DRC numerical series includes the Sunday 9 August observation. The four endpoints are therefore **16 August, 23 August, 30 August, and 6 September 2026**.

## Countries included and excluded

- **Included: DRC.** The country-level spread record in `data/spread-summaries/spread_summary.json` is active, with confirmed transmission still reported through 9 August.
- **Included: Uganda.** The repository records Uganda's national chain as ended after the 28 July declaration, with 20 cumulative cases, 2 deaths and 18 recoveries, and no new case after 21 June/through the 28 July dashboard snapshot. The task explicitly frames the current country set as DRC and Uganda and asks for the cross-border Uganda row; Uganda is therefore retained as a quiescent/reintroduction-monitoring forecast. Its salient substantial-change regime is reacceleration, not a claim that national transmission is currently active.
- Single imported/recovered cases in **France and Germany** are excluded. They do not meet the requested active-country frame and have no reported local transmission in the repository summaries. DRC health zones are not emitted as separate country rows.

## Evidence and provenance

Current-outbreak figures come only from repository files:

- DRC: `data/processed/DRC_numerical_data_daily.csv`. Its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, identifies the INRB/INSP upstream daily files. The recorded upstream URLs are [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv); the local series is current through 2026-08-10.
- Uganda: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The metadata records a dashboard snapshot as of 2026-07-28. No web figure was substituted for the missing post-28-July series.
- Qualitative context: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{effectiveness,acceptance,other_findings,flexible}_summary.json`. The latest repository report history includes Africa CDC's 9-August reporting-day brief filed 10 August and INSP's 7-August report filed 8 August. I used only surveillance, reporting-quality, response, access, community, and mobility findings.
- Mobility: `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data`. These are dated/static or historical movement products, so they were used only as qualitative support for a non-zero cross-border reintroduction tail, not as a time-aligned forcing series or a spillover probability.
- High-level forecasting context: the [CDC MMWR branching-scenario analysis](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm), published 2026-06-11, illustrates that short-horizon outbreak trajectories are sensitive to detection/isolation and uncertain death totals; the [ECDC modelling-evidence review](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf), published 2026-06-17 and accessed from the repository record on 2026-08-12, documents materially different plausible trajectories under surveillance uncertainty. These sources inform calibration only; they do not supply the outbreak figures in the CSV.

The prior `reasoning/2026-08-11_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-08-11_full.csv` were inspected as prior solutions for comparison and calibration. Probabilities below were reassessed from the current frozen anchor and were not copied.

## Method

For a cumulative series, the recent exponential-growth diagnostic is

`r = ln(C_t / C_{t-n}) / n`.

The corresponding descriptive doubling time is `ln(2)/r` when `r > 0`, and a 14-day growth proxy is `exp(14r)`. These are descriptive trend diagnostics, not fitted Rt estimates. Regime probabilities were elicited from the recent weekly progression, the 7- and 14-day diagnostics, qualitative response and reporting evidence, and uncertainty from missing or revised observations.

The four mutually exclusive endpoint regimes are:

- `continued_trend`: the current growth/decline regime persists;
- `reacceleration`: a substantial upward change, or renewed sustained transmission for a quiescent chain;
- `plateau`: net near-zero change at the endpoint;
- `peak_decline`: a clear peak followed by sustained decline.

`any_substantial_change` is exactly `plateau + peak_decline + reacceleration`. The death-change probability is constrained below the corresponding case-change probability at every country and horizon because the reported death curve is expected to lag cases.

## Anchors and arithmetic

| Country | Metric | Anchor | Recent arithmetic | Current reported read |
|---|---|---:|---|---|
| DRC | cases | **4,449 on 2026-08-10** | Last comparable 7-day ratio: `4,449/3,874 = 1.1484`; `r = ln(1.1484)/7 = 0.0198/day`; doubling time `= 35.0 days`; 14-day proxy `= exp(14r) = 1.319`. Sunday additions were **+540** (26 Jul–2 Aug) and **+579** (2–9 Aug), after **+839** (19–26 Jul). | Positive growth persists, with relative growth easing from late July but no confirmed national plateau. Latest weekly addition rose slightly in absolute terms, leaving a meaningful reacceleration tail. |
| DRC | deaths | **2,061 on 2026-08-10** | Last comparable 7-day ratio: `2,061/1,751 = 1.1770`; `r = 0.0233/day`; doubling time `= 29.7 days`; 14-day proxy from 1,487 deaths on 27 Jul: `2,061/1,487 = 1.386`. Sunday additions were **+270** (26 Jul–2 Aug) and **+304** (2–9 Aug). | Still increasing and broadly consistent with a lagged, high-growth case regime; a near-term death plateau/decline is less immediate than a case-shape change. |
| Uganda | cases | **20 on 2026-07-28** | The case series reached 20 on 21 June and records **0 new cases on every date through 28 July**; `r=0/day`, so no finite doubling/halving time and 14-day proxy `=1.00`. | Quiescent/contained in the available national series. The 15-day age at the forecast date is a major uncertainty. |
| Uganda | deaths | **2 on 2026-07-28** | The latest numerical snapshot gives 2 cumulative deaths, 18 recoveries, 0 active contacts under follow-up and 0 current admissions. No newer death series is present. | Quiescent reported deaths, with greater uncertainty than cases because the time series is only available as sparse snapshots. |

### DRC reporting artifact

The DRC series has **3,636 cases/1,551 deaths on 7 August**, lower than **4,053/1,850 on 5 August**, followed by **4,209/1,916 on 8 August** and **4,381/2,011 on 9 August**. The metadata identifies 7 August as an INSP fallback/partial-report episode. I treat the one-day drop as a reporting/backfill artifact, not evidence of a true peak or decline. The current anchor therefore uses the latest 10-August cumulative values, while retaining uncertainty around revision and right-truncation.

## Probability balance

The CSV contains the full country × metric × event × horizon rows. The regime components underlying the forecast are:

| Country | Metric | Horizon | Continued | Plateau | Peak/decline | Reacceleration | Any change |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | +1 / +2 / +3 / +4 | 0.58 / 0.52 / 0.49 / 0.50 | 0.20 / 0.22 / 0.24 / 0.23 | 0.06 / 0.10 / 0.14 / 0.16 | 0.16 / 0.16 / 0.13 / 0.11 | 0.42 / 0.48 / 0.51 / 0.50 |
| DRC | deaths | +1 / +2 / +3 / +4 | 0.67 / 0.61 / 0.56 / 0.55 | 0.15 / 0.19 / 0.22 / 0.23 | 0.04 / 0.08 / 0.12 / 0.14 | 0.14 / 0.12 / 0.10 / 0.08 | 0.33 / 0.39 / 0.44 / 0.45 |
| Uganda | cases | +1 / +2 / +3 / +4 | 0.89 / 0.88 / 0.87 / 0.86 | 0.02 / 0.02 / 0.02 / 0.02 | 0.01 / 0.01 / 0.02 / 0.02 | 0.08 / 0.09 / 0.09 / 0.10 | 0.11 / 0.12 / 0.13 / 0.14 |
| Uganda | deaths | +1 / +2 / +3 / +4 | 0.94 / 0.93 / 0.92 / 0.91 | 0.02 / 0.02 / 0.02 / 0.02 | 0.01 / 0.01 / 0.02 / 0.02 | 0.03 / 0.04 / 0.04 / 0.05 | 0.06 / 0.07 / 0.08 / 0.09 |

### DRC cases

The dominant force is continued positive growth: active transmission is documented across multiple DRC health zones, the latest comparable weekly addition is still large, and border/mobility corridors and uneven access leave room for renewed upward reporting. Forces toward a plateau or peak are the fall in relative weekly growth from the 26-July to 2-August interval to the 2-August to 9-August interval, response scale-up, and the additional time available at later endpoints. The plateau component is larger than peak/decline at every horizon because a net levelled endpoint is more plausible than a clearly sustained fall while the anchor curve is still rising. The reacceleration component remains material because surveillance gaps, incomplete contact listing, community-death detection gaps, insecurity and newly reporting areas can make the reported curve resume a steeper rise.

### DRC deaths

Deaths remain on a positive trajectory, with +304 in the latest Sunday week versus +270 in the preceding week, but the death curve is treated as lagged relative to cases. This shifts probability toward continued trend at +1 and toward plateau/peak-decline only at later endpoints. Community deaths, delayed ascertainment, backfill and uneven reporting make an apparent short-run death decline unreliable; this is why peak/decline remains below plateau and why death `any_substantial_change` stays below the case probability at every horizon.

### Uganda cases

The strong base case is continued quiescence because the repository's latest 20-case series is flat for more than five weeks, the latest dashboard has no active contacts under follow-up or current admissions, and the national chain was declared over. A small but increasing reacceleration tail reflects the stale anchor and continued DRC transmission with cross-border connectivity; it is an endpoint probability of renewed reported transmission, not a spillover estimate. Plateau and peak/decline remain small bookkeeping possibilities for a near-zero series and do not represent expected count levels.

### Uganda deaths

Continued quiescence dominates. Death reacceleration is lower than case reacceleration because any renewed death reporting would ordinarily follow renewed case reporting, and the available death data are sparse. The small non-zero plateau/peak components preserve calibration against reporting revision and delayed notification without asserting a current death trend.

## Leading indicators and key uncertainties

Leading indicators for updating these probabilities are: whether DRC's positive growth continues after reconciliation of the 7-August fallback; two consecutive comparable Sunday intervals with lower relative growth; new confirmed cases in previously quiet or newly affected zones; the completeness and timeliness of alert investigation, contact listing/follow-up and community-death reporting; evidence that access and response interruptions persist or improve; and any new locally linked or imported report in Uganda after its stale 28-July snapshot.

Key uncertainties are DRC reporting revisions and backfill, right-truncation around the latest dates, incomplete community-death ascertainment, heterogeneous surveillance across provinces and health zones, security/access constraints, the effect of response scale-up, non-time-aligned mobility data, and Uganda's lack of observations after 28 July. These uncertainties justify interior probabilities and make the 7-August dip unsuitable as a standalone turning-point signal.

## Output and checks

Output: `forecasts/turning_points/2026-08-12_full.csv`.

The CSV has 80 data rows: 40 for DRC and 40 for Uganda. It uses the required header, four Sunday endpoints, and two-decimal probabilities. The validation was performed after writing the file; it checks row counts, event completeness, probability range/precision, both probability identities within 0.01, and the death-change ≤ case-change constraint. No executable or persistent calculation script was needed; all persistent outputs are below `forecasts/` and `reasoning/`.

