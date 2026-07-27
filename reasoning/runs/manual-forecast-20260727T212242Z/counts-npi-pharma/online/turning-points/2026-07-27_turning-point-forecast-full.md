# Turning-point probability forecast — 27 July 2026

## Scope and interpretation

This is a forecast of the **shape** of the reported curve at each endpoint, not of case, death, spillover, or under-ascertainment levels.  `+1` through `+4` are independent endpoint snapshots: whether the regime at that Sunday differs substantially from the anchor trajectory.  A rise followed by a return to the present trajectory is classified as `plateau`, as specified for this run; probabilities therefore are not constrained to be monotone.

The forecast date is 2026-07-27 (frozen issue time 2026-07-27T21:22:44Z).  The Sunday endpoints are 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23.  `data/context-summaries/` is absent from this mounted dataset, so there was no situation-report-date file against which to independently verify the week-ending convention; I used the Sunday convention supplied in the task.

Included countries are DRC (ongoing large outbreak) and Uganda (a contained but not formally closed cross-border chain). Uganda is included rather than treated as a single imported/recovered case: its 21 July snapshot explicitly records 20 cumulative confirmed cases, 15 imported and 5 local. No other country has a numerical series in the frozen repository. Thus no single-import-only, recovered country was forecast.

## Sources and reproducibility

All outbreak counts and intervention facts below come only from the frozen repository, not from web reporting:

* `data/processed/DRC_numerical_data_daily.csv`, anchored 2026-07-25. Its metadata identifies the national INSP situation report no. 72 dated 25 July: [INSP post](https://insp.cd/sitrep-n072-mvb_25-07-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf). The URLs and report date are carried in `data/processed/DRC_numerical_data_daily_metadata.json`.
* `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json` recording dashboard-as-of 2026-07-21. The frozen metadata does not retain a public dashboard URL, so no web figure was substituted for it.
* `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` (latest relevant source reports through 2026-07-24). `data/{context,spread}-summaries/`, `data/web_research/`, and a prior `reasoning/2026-07-27_turning-point-forecast-full.md` were absent; no unavailable source was reconstructed.

Method references were consulted on 2026-07-27, but supplied no current-outbreak numbers. The [CDC's Ebola real-time modelling review (8 July 2016)](https://www.cdc.gov/mmwr/volumes/65/su/pdfs/su6503a12.pdf) distinguishes acceleration, peak/deceleration, and extinguishing phases; it also documents that reporting delays can make incidence difficult to calculate. The [DRC real-time analysis of reporting delays and effective reproduction number (2019)](https://www.sciencedirect.com/science/article/pii/S175543651830166X) supports treating delayed reports as material to real-time EVD inference. The [multi-model DRC forecast comparison (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7482568/) supports flexible growth/decline models and emphasizes uncertainty in real-time EVD forecasts.

`tmp/turning_point_metrics.py` is the reproducible read-only calculation and CSV-coherence check. It computes the displayed cumulative growth rates, doubling times, and the deliberately simple 14-day proxy `exp(14r)`; this is a growth-rate diagnostic, **not** a formally estimated case-based Rt. The approximately 14-day generation-time framing is the run specification, not an externally imported parameter.

## Anchors and recent dynamics

| Country / metric | Anchor | Recent reported arithmetic and read |
| --- | --- | --- |
| DRC cases | 3,200 cumulative confirmed, 2026-07-25 | Weekly increments: 287 (27 Jun–4 Jul), 365, 418, then 856 (18–25 Jul): latest/prior ratio 2.05. Cumulative growth over the last 7 days was `ln(3200/2344)/7 = 0.0445/day`, doubling 15.6 days, with `exp(14r)=1.86`; this is accelerating reported growth. |
| DRC deaths | 1,405 cumulative confirmed, 2026-07-25 | Weekly increments: 146, 196, 228, then 475: latest/prior ratio 2.08. Last-7-day cumulative growth was `ln(1405/930)/7 = 0.0589/day`, doubling 11.8 days, and `exp(14r)=2.28`; reported mortality is accelerating, though it lags cases and is especially exposed to backfill. |
| Uganda cases | 20 cumulative confirmed, 2026-07-21 | One case was added on 21 June, then 30 days of zero new cases through the anchor; the four Sunday-ended weeks through 19 July each show zero. Cumulative `r=0`; no finite doubling/halving time or useful Rt proxy. This is quiescent/contained, not an upward case trajectory. |
| Uganda deaths | 2 cumulative deaths, 2026-07-21 | The three available numerical snapshots (17, 20, and 21 July) all report 2 deaths; `r=0` over those four days. A dated daily death series is unavailable, so this is a stable snapshot read rather than an incidence-based death-rate estimate. |

For context, the 14-day DRC cumulative diagnostics are less extreme but still positive: cases `ln(3200/1926)/14 = 0.0360/day` (doubling 19.2 days; proxy 1.66), deaths `ln(1405/702)/14 = 0.0494/day` (doubling 14.0 days; proxy 2.00). Cumulative counts cannot identify transmission intensity by themselves, so these are intentionally paired with weekly increments and qualitative evidence.

## Reporting quality, forces, and probabilities

### DRC

The primary baseline is continued fast reported growth. The latest weekly increase is heavily influenced by the 22 July single-day revision/report: cases rose 2,536 to 2,905 (+369) and deaths 1,033 to 1,269 (+236). It follows a missing 16 July row and therefore cannot be read as an onset-date transmission acceleration. Subsequent 23–25 July increases (cases +68, +102, +125; deaths +40, +45, +51) nevertheless keep the observed trajectory high. This is why the immediate probability favours continued trend rather than declaring a peak, while retaining a non-trivial re-acceleration probability.

Forces supporting a future plateau/peak are the ongoing case finding, contact follow-up, cross-border surveillance, IPC, risk communication, and points-of-entry response; the NPI summary says those measures were expanded nationally and in newly affected areas. Treatment capacity and trials were also being expanded or launched (including facilities in Mongbwalu, Bunia, Beni, Rwankole, Kasenyi, Bambu, Nia-Nia and Lita, and the PARTNERS/EBO-PEP studies). Those are plausible mechanisms for a turn but are too recent/operationally heterogeneous to assume one within a week.

Forces supporting continued trend or re-acceleration are the large, still-rising reported burden, broad response build-out that signals strain/geographic spread, and uncertainty about whether the 22 July report reflects delayed ascertainment that will persist. Backlog dumps, retrospective confirmation, testing-scale changes, right truncation, and death backfill can all imitate an epidemiological turn. Therefore the DRC probability mass moves gradually from continued trend to plateau/peak by +4 rather than treating the one-day jump as proof of either a worsening or a peak. Death-change probability is below the case-change probability at each matching horizon because deaths ordinarily reflect earlier infections and their reporting lag.

| DRC: P(any substantial endpoint change) | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| Cases | 0.21 | 0.26 | 0.32 | 0.37 |
| Deaths | 0.14 | 0.19 | 0.24 | 0.30 |

The accompanying CSV decomposes each of these into mutually exclusive plateau, peak-decline, and re-acceleration probabilities. For cases, re-acceleration is the largest change alternative at +1/+2 (0.11 each), while plateau/peak-decline collectively become more plausible by +4 (0.27). For deaths the analogous delayed shift is smaller at each endpoint.

### Uganda

The baseline is continued quiescence, not a near-term peak. The zero case series after 21 June, zero active contacts under follow-up, zero current admissions, and 821 contacts completing 21-day follow-up support that read. Listed measures—digital contact tracing, isolation, enhanced mortality surveillance, border screening/patrols, and temporary transport/gathering restrictions—also pull toward containment.

The countervailing force is ongoing intense transmission in neighbouring DRC plus the fact that the chain is not formally closed and the Uganda dashboard is six days old at the issue date. Porous-border movement, delayed case detection, and the coarseness of a small cumulative series mean a renewed sustained local chain is possible; that is the dominant Uganda change outcome, growing from 0.04 for cases at +1 to 0.09 at +4. A lone late report would not necessarily be re-acceleration, so it is not assigned a large probability. With no active transmission visible, plateau and peak-decline retain small interior probabilities only for a brief detected cluster that has net levelled or declined by the endpoint. Death-change probabilities remain below case-change probabilities because a fatal outcome would lag any new case signal.

| Uganda: P(any substantial endpoint change) | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| Cases | 0.06 | 0.08 | 0.10 | 0.12 |
| Deaths | 0.03 | 0.04 | 0.06 | 0.08 |

## Leading indicators and uncertainty

For DRC, the most decision-relevant leading indicators are onset-date (not report-date) incidence, the fraction of recent cases already isolated, contacts listed/followed and missed, turnaround time and testing volume, district-level geographic spread, safe-burial coverage, and whether daily reports are explicitly backfilled. A sustained fall in onset-date cases across at least one generation interval, rather than a single report correction, would shift mass toward plateau/peak-decline; repeated high non-backfill incidence or spread into new areas would shift it to re-acceleration.

For Uganda, the leading indicators are a new locally acquired case, number and completion status of contacts, alert-testing positivity, cross-border cluster links, and dashboard recency. The central uncertainty is surveillance/reporting completeness at the border rather than the arithmetic of the current zero series. These probabilities classify the net endpoint regime only; they do not estimate counts, unobserved infection, or probability of international spillover.

## Validation

The CSV has 80 rows: 40 per country (2 metrics × 5 events × 4 horizons). `tmp/turning_point_metrics.py` verifies every probability is within [0,1], every group has all five events, `continued_trend + any_substantial_change = 1`, `any_substantial_change = plateau + peak_decline + reacceleration` to ±0.01, and death `any_substantial_change` is no greater than the matching case value. It passed on this file.
