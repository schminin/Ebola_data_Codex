# Four-week reported-numbers forecast — 28 July 2026

## Scope, method, and evidence read

This offline, all-data forecast is issued on **2026-07-28** using the frozen repository data only. It forecasts **reported laboratory-confirmed cases and reported deaths**, not infections, under-ascertainment, curve-shape change, or future spillover. `forecast_date` is the supplied run date. The 27 July reasoning file was read as a prior only; all anchors, arithmetic, and forecast choices below were recalculated from the current frozen source files.

Sources read and used:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the latter identifies the series as INSP/INRB processing and confirms the 25 July national values. I use the **confirmed** columns, not the suspected columns.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the last dashboard snapshot is 21 July, with 20 confirmed cases; the numerical-values snapshot gives 2 deaths, zero active contacts, zero admissions, and 18 recoveries.
- `data/spread-summaries/spread_summary.json`: DRC remained active through 25 July, with five active provinces and 48 health zones. Uganda was silent but not ended; its latest confirmed case was 21 June, its last patient was discharged on 16 July, and it was in the 42-day countdown. Germany is excluded because the summary describes a medevac patient, not domestic ongoing transmission.
- `data/context-summaries/context_summary.json`: DRC reporting is provisional and delayed; 25 July contact follow-up was below target (75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, and 90.9% Tshopo). It also documents resistance, insecurity, diagnostic/data-integration constraints, and high treatment-bed occupancy (121.3% North Kivu, 75.1% Ituri).
- `data/npi-summaries/npi_summary.json`: DRC had 22 treatment/care facilities and about 841 beds by 19 July, 16 testing units, and active border screening; Uganda had contact monitoring, quarantine, isolation, IPC, and enhanced death surveillance. These mitigate, but do not establish, a near-term DRC turning point.
- `data/pharma-summaries/pharma_summary.json`: care capacity was still being added; therapeutic, post-exposure, and vaccine trials were ongoing. They are not assumed to change reported-count growth or CFR in four weeks because the file supplies no realised effectiveness estimate.
- `data/web_research/{acceptance_summary,effectiveness_summary,other_findings_summary,flexible_summary}.json`: recent DRC evidence records poor contact monitoring, trust/resistance, response-worker disruption, and improved detection/testing. Uganda's containment response was reported working, but it was not yet Ebola-free. The model-evidence summary cautions that multiple trajectories fit surveillance data; this informs interval width only, not an infection multiplier.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Confirmed deaths | Transmission classification |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | active |
| Uganda | 2026-07-21 | 20 | 2 | silent/contained, not closed |

The DRC series supplies its immediately preceding weekly points on 5, 12, and 19 July (all Sundays), confirming the Sunday reporting-week convention used here. The horizon week-endings are therefore Sundays: 2, 9, 16, and 23 August 2026. `days_from_anchor` is 8, 15, 22, and 29 for DRC, and 12, 19, 26, and 33 for Uganda. `+0` is the respective anchor date. The Uganda case-series and numerical snapshot agree on 20 cases on 21 July; the snapshot supplies the corresponding two deaths, so no cross-source date conflict requires reconciliation.

## DRC: hand read of reported growth and deaths

All quantities in this section are hand-calculated from the confirmed cumulative columns of `DRC_numerical_data_daily.csv`.

Recent comparable weekly changes are:

- 5–12 July: cases `1,963 - 1,624 = 339`; deaths `719 - 521 = 198`.
- 12–19 July: cases `2,423 - 1,963 = 460`; deaths `967 - 719 = 248`.
- 19–25 July (six days): cases `3,200 - 2,423 = 777`; deaths `1,405 - 967 = 438`. Scaled mechanically to seven days, this is `777 × 7 / 6 = 906.5` cases and `438 × 7 / 6 = 511.0` deaths.

The last period includes the 22 July reporting addition `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths. The adjacent additions are much smaller (20–21 July: `63` cases and `34` deaths; 23–25 July: `295` cases and `136` deaths over three days). I treat the 22 July result as a mixture of incident reporting and delayed/improved detection rather than repeating it as a daily rate. This is supported by the context file's reporting-delay/data-revision caveat and the effectiveness summary's 27 July report that new infections were attributed to improved detection/testing. It is **not** treated as evidence that transmission has turned down: active geographic expansion, poor follow-up, resistance, insecurity and workforce disruption support continuing growth and wide upside uncertainty.

The central reported-new case path is consequently `900, 1,000, 1,100, 1,200` per week: close to the mechanically scaled latest pace but with only gradual growth, rather than a second backlog-sized step. Its cumulative median arithmetic is `3,200 + 900 = 4,100`; `4,100 + 1,000 = 5,100`; `5,100 + 1,100 = 6,200`; `6,200 + 1,200 = 7,400`. The cumulative interval endpoints in the CSV are the anchor plus the running sum of the matching weekly-new endpoint; for example, the 90% upper is `3,200 + 1,450 + 1,800 + 2,200 + 2,700 = 11,350` at +4.

The anchor reported CFR is `1,405 / 3,200 = 0.4391 = 43.9%`. Recent incremental reported ratios are `198 / 339 = 58.4%`, `248 / 460 = 53.9%`, and `438 / 777 = 56.4%`; deaths lag case reporting, so the central death increments use moderated ratios of 50%, 52%, 52.7%, and 54.2%: `450 / 900`, `520 / 1,000`, `580 / 1,100`, and `650 / 1,200`. The matched interval endpoints retain reported-CFR arithmetic in roughly the observed anchor-to-recent range: at +4 the cumulative 90% lower is `2,215 / 5,000 = 44.3%`, the median is `3,605 / 7,400 = 48.7%`, and the 90% upper is `5,905 / 11,350 = 52.0%`. These are reported-CFR paths, not estimates of biological severity.

## Uganda: thin-data calculation

`numerical_data_uganda_cases.csv` records zero newly confirmed cases from 2–21 July, and its 21 July cumulative is 20. The matching 21 July numerical-values snapshot reports 2 deaths, no active contacts, no admissions, and 18 recoveries. The observed reported CFR is therefore `2 / 20 = 10%`; it has only two deaths and is too thin to estimate a growth rate or tight fatality interval.

Accordingly, all weekly median new counts are zero. The 90% new-case upside is deliberately non-zero and widens (`3, 4, 5, 6`) because Uganda is still in the 42-day countdown while DRC is actively expanding and the sources describe porous/cross-border movement risk. The corresponding 90% cumulative case calculations are `20 + 3 = 23`; `20 + 3 + 4 = 27`; `20 + 3 + 4 + 5 = 32`; and `20 + 3 + 4 + 5 + 6 = 38`. The 90% death increments are one in each week (a conservative integer reporting-risk allowance); the cumulative upper path is 3, 4, 5, and 6 deaths. Its implied cumulative ratios are `3/23 = 13.0%`, `4/27 = 14.8%`, `5/32 = 15.6%`, and `6/38 = 15.8%`: an intentionally wide small-count upper tail around, rather than a replacement for, the observed 10% signal. There is insufficient in-repo Uganda data for a more defensible growth or CFR fit.

## Checks performed

- The CSV has the specified header and 32 data rows: 16 for each of DRC and Uganda (`2 metrics × 2 types × 4 horizons`).
- All values are non-negative integers, and every row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
- Every cumulative median and interval endpoint is its country anchor plus the running sum of the matching weekly-new median or endpoint. Cumulative values are never below their anchors.
- Cumulative uncertainty bands are non-decreasing in width by horizon. DRC new-count bands also widen each week; Uganda retains explicit non-zero upside despite zero medians.
- The DRC death path stays within the data-derived reported-CFR range after allowing for death-reporting lag. Uganda is explicitly labelled thin-data, and its upper tail remains close to the observed 10% reported-CFR signal in cumulative terms.
