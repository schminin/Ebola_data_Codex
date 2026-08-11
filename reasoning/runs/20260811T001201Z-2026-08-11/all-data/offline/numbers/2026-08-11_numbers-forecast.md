# 2026-08-11 reported-numbers forecast

## Scope and forecast frame

This is an offline, all-data forecast made on **2026-08-11** from repository files only.  It forecasts reported **confirmed** cases and reported confirmed deaths, separately by country; it is not an estimate of infections, under-ascertainment, transmission regime, curve-shape change, or spillover probability.

The task specification identifies the affected countries as DRC and Uganda (a contained chain that is not treated as a medevac-only event).  Sunday is the reporting-week end used here: the next four Sundays after the Tuesday issue date are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.  `new` is the forecast increment from the preceding forecast point (with `+0` equal to the country anchor); consequently, the first Uganda increment spans its stale anchor to the first Sunday.

| Country | Anchor date | Confirmed-case anchor | Confirmed-death anchor | Days from anchor at +1/+2/+3/+4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-08 | 4,209 | 1,916 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

## Evidence read

### Numerical anchors and recent dynamics

- `data/processed/DRC_numerical_data_daily.csv` is the numerical source for DRC.  Its final 2026-08-08 row is 4,209 cumulative confirmed cases and 1,916 cumulative confirmed deaths.  The 2026-08-07 row (3,636 cases, 1,551 deaths) is lower than surrounding entries, and is not treated as a fall in the epidemic.
- `data/processed/DRC_numerical_data_daily_metadata.json` identifies the 2026-08-08 values as the latest values of the INSP-linked confirmed-case and confirmed-death series.  It also records fallback/revision handling, supporting the choice to use the later, paired 8 August values rather than the anomalous 7 August row.
- `data/processed/uganda/numerical_data_uganda_cases.csv` reaches 20 confirmed cases on 2026-06-21 and records zero new confirmed cases through 2026-07-28.  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives the latest national anchor as 20 confirmed cases and 2 deaths on 2026-07-28; it also records zero active contacts, 15 imported cases, 5 local cases, and 18 recoveries.  `data/processed/uganda/numerical_data_uganda_metadata.json` confirms 2026-07-28 as the dashboard/series end.
- No prior companion `reasoning/<date>_numbers-forecast.md` was present in `reasoning/` for this run.  The available prior CSV, `prior_forecasts/numbers/2026-08-03.csv`, was read for comparison only and was not copied.

### Context used for uncertainty, not for replacement counts

- `data/context-summaries/context_summary.json` reports provisional DRC data subject to laboratory investigation, reclassification, retrospective allocation, harmonisation and batch reporting; it specifically notes reporting delays/progressive consolidation and incomplete reporting.  It also describes incomplete contact follow-up, limited alert reporting, community resistance, insecurity and movement-related surveillance constraints.
- `data/spread-summaries/spread_summary.json` contains active DRC health-zone reports into early August, so the DRC median does not assume a sudden end to reported transmission.
- `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were read.  They document ongoing response measures and uneven service capacity, but provide no country-level observed effect size that would justify forcing an abrupt turning point.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json` were read.  The effectiveness summary supports wide DRC upper uncertainty (weak contact coverage and workforce disruption) and a zero-centred Uganda median (completed follow-up and no further transmission in the reported national series).  The reported true-scale discrepancies are not substituted for official counts.
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` were read.  They describe sparse, static Uganda-bound border-passenger means rather than a current time series; they inform Uganda’s non-zero upper tail only and are not used as a numerical incidence multiplier.

## Arithmetic and central paths

### DRC cases

All differences below are from `DRC_numerical_data_daily.csv`.

- 19--26 July: `3,262 - 2,423 = 839` reported confirmed cases.
- 26 July--2 August: `3,802 - 3,262 = 540` cases.
- 2--8 August: `4,209 - 3,802 = 407` cases in six days, or `407 / 6 × 7 = 474.8`, rounded to about 475 per seven days.

The observed sequence is therefore 839, 540, and about 475 per seven days.  The central reported-case increments are a cautious continuation of that reduction: **440, 410, 390, 370**.  This is not a claim that underlying transmission has turned; the 90% upper tail permits 780, 880, 1,000 and 1,150 reported cases per forecast interval because of active spread, incomplete detection and reporting consolidation.

The case cumulative median arithmetic is:

`4,209 + 440 = 4,649; + 410 = 5,059; + 390 = 5,449; + 370 = 5,819`.

Each cumulative interval endpoint is the anchor plus the running sum of the matching weekly-new endpoint.  For example, the +4 DRC 90% case interval is `4,209 + (180 + 120 + 80 + 50) = 4,639` to `4,209 + (780 + 880 + 1,000 + 1,150) = 8,019`.

### DRC deaths and CFR

- Full-anchor reported CFR: `1,916 / 4,209 = 0.4552`, or **45.5%**.
- 19--26 July incremental reported CFR: `(1,437 - 967) / (3,262 - 2,423) = 470 / 839 = 56.0%`.
- 26 July--2 August incremental reported CFR: `(1,707 - 1,437) / (3,802 - 3,262) = 270 / 540 = 50.0%`.
- 2--8 August incremental reported CFR: `(1,916 - 1,707) / (4,209 - 3,802) = 209 / 407 = 51.4%`.
- The last observed seven-day comparison (1--8 August) is `(1,916 - 1,657) / (4,209 - 3,748) = 259 / 461 = 56.2%`; this is interpreted cautiously because death reporting lags cases and the data are revised.

The death median increments **240, 230, 220, 210** deliberately sit near the recent 50--56% reported incremental CFR read, with lag allowed.  Median cumulative deaths are `1,916 + 240 = 2,156; + 230 = 2,386; + 220 = 2,606; + 210 = 2,816`.  The median cumulative reported CFR changes from 45.5% at anchor to `2,816 / 5,819 = 48.4%` at +4; the percentile paths retain a broadly 46--50% cumulative reported CFR over the later horizons, consistent with the observed 45.5--56.2% reads while avoiding a mechanical same-week case/death link.

### Uganda cases, deaths and thin-data treatment

- The case series has no new reported confirmed case from 2026-06-22 through 2026-07-28: `20 - 20 = 0` over 37 days after the final recorded increase.
- Anchor reported CFR: `2 / 20 = 0.10`, or **10%**, based on only 20 cases.

The median therefore remains zero new reports and cumulative 20 cases/2 deaths.  The upper intervals do not collapse to zero because the national series is 14 days stale at issue, the task retains Uganda as affected, and the repository’s static cross-border dataset is a risk-context signal rather than proof of future cases.  Uganda death upper tails are rounded and lagged versions of the small-number 10% CFR read; at +4 the paired 90% cumulative endpoints are 6 deaths and 41 cases (`6 / 41 = 14.6%`), a deliberately broad but still low-count uncertainty allowance.

## Interval construction and checks

The CSV’s `lo50`/`hi50` are the 25th/75th percentiles and `lo90`/`hi90` are the 5th/95th percentiles.  Endpoints are non-negative integers and are ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.  Cumulative endpoints were formed by running sums of the matching new-count endpoints, so they are at least their country anchor and their widths increase across the four horizons.  The DRC bands are much wider than Uganda’s because of active multi-area transmission plus documented revision/delay and response constraints; Uganda’s zero median is accompanied by an explicitly non-zero upper tail.

