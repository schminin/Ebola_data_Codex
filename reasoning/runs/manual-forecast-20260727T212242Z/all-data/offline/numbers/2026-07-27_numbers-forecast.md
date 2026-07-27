# Four-week reported-numbers forecast — 27 July 2026

## Scope and evidence

This is an offline, all-data forecast issued on **2026-07-27**. It forecasts reported, laboratory-confirmed cumulative and weekly-new **counts** only. It does not attempt to estimate infections, under-ascertainment, curve-shape changes, or future spillover.

I read the numerical files and metadata first:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The latter identifies the DRC series as INSP/INRB data and gives the 25 July latest values: 3,200 confirmed cases and 1,405 confirmed deaths. I use those confirmed counts rather than suspected counts.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The latest dashboard snapshot is 21 July: 20 confirmed cases and 2 deaths. The cases series is zero from 2–21 July and all contacts under follow-up are zero in the 17, 20 and 21 July snapshots.
- `data/spread-summaries/spread_summary.json`: DRC was active through 25 July (five provinces and 48 health zones); Uganda was silent, not ended, with its last confirmed case dated 21 June and a 42-day countdown after last-patient discharge on 16 July. Germany is excluded because the file describes only a medically evacuated patient, not ongoing transmission.
- `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{acceptance_summary.json,effectiveness_summary.json,other_findings_summary.json}`. The material current evidence is DRC geographic expansion and very-high risk; confirmation and data delays; only 77% contact monitoring; insecurity, burial resistance and workforce disruption; and, offsetting that, 22 treatment/care facilities with about 841 beds and 16 testing units. Uganda had no evidence of an active chain but remained at high reintroduction risk from DRC, while all listed contacts had completed 21 days of follow-up and border screening/surveillance continued.

No prior `reasoning/2026-07-27_numbers-forecast.md` was present to use as a prior.

## Anchors and horizons

| Country | anchor_date | confirmed cases | confirmed deaths | status used |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | active transmission |
| Uganda | 2026-07-21 | 20 | 2 | contained/silent but not closed |

The issue date is Monday 27 July. The requested outbreak reporting week-end is Sunday, so the horizons are 2, 9, 16 and 23 August 2026. `days_from_anchor` is therefore 8, 15, 22 and 29 for DRC and 12, 19, 26 and 33 for Uganda. `+0` is each country anchor date.

## Hand calculation of DRC trend and fatality ratio

All arithmetic below uses cumulative confirmed values in `DRC_numerical_data_daily.csv`.

Recent one-week case changes (chosen at the closest reported dates) were:

- 29 Jun–5 Jul: `1,624 - 1,333 = 291` cases; `521 - 399 = 122` deaths.
- 5–12 Jul: `1,963 - 1,624 = 339` cases; `719 - 521 = 198` deaths.
- 12–19 Jul: `2,423 - 1,963 = 460` cases; `967 - 719 = 248` deaths.
- 19–25 Jul: `3,200 - 2,423 = 777` cases; `1,405 - 967 = 438` deaths.

The 19–25 July week contains a 22 July change of `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths. This single-day jump is far larger than adjacent daily additions (50–125 cases and 32–51 deaths on 20–21 and 23–25 July), and the qualitative files document confirmation/data delays and testing expansion. I therefore treat it as partly a backlog/reporting artifact: it raises uncertainty and supports a high reported baseline, but is not extrapolated as a repeated daily rate.

The non-backlog recent weekly case changes are 291, 339 and 460, while the latest week is 777 including the jump. The central weekly reported-case sequence is deliberately between the underlying recent pace and the latest elevated observed pace: **650, 700, 750, 800**. It does not impose a turning point because the spread summary reports newly affected and active zones through 25 July, and poor contact coverage, insecurity and strikes offset the expanded care/testing capacity. The 50% and 90% ranges are widened from week to week for that reporting noise and continuing geographical expansion.

Observed confirmed CFR is `1,405 / 3,200 = 0.439 = 43.9%` at the anchor. The recent incremental ratios are `122/291 = 41.9%`, `198/339 = 58.4%`, `248/460 = 53.9%`, and `438/777 = 56.4%`; death reporting is lagged relative to cases. The DRC central death sequence applies 48%, 48.6%, 50% and 50% to the central case increments: `312/650 = 48.0%`, `340/700 = 48.6%`, `375/750 = 50.0%`, `400/800 = 50.0%`. Matched interval endpoints retain an approximately 43–54% incremental CFR (for example, week 1: `150/350 = 42.9%`, `220/500 = 44.0%`, `400/800 = 50.0%`, `550/1,100 = 50.0%`). This is a data-supported reported-CFR band, not an infection-fatality estimate.

Thus, for example, the DRC week-4 case median cumulative is `3,200 + 650 + 700 + 750 + 800 = 6,100`; its 90% upper cumulative is `3,200 + 1,100 + 1,350 + 1,650 + 2,000 = 9,300`. The corresponding death calculations are `1,405 + 312 + 340 + 375 + 400 = 2,832` and `1,405 + 550 + 675 + 825 + 1,000 = 4,455`.

## Uganda calculation and uncertainty

The only numerical case time series has zero newly confirmed cases for 2–21 July; the 21 July snapshot records 20 cases, 2 deaths, zero active contacts, zero admissions and 18 recoveries. The all-outbreak observed reported CFR is `2/20 = 10%`, but it is based on only two deaths. Consequently all four weekly medians are zero, yet their upper bounds do not collapse to zero: the country remains in its 42-day countdown and the summaries state high reintroduction risk from ongoing DRC transmission and cross-border movement.

The Uganda 90% new-case upper sequence is 4, 6, 8, 12, giving cumulative upper increments `4`, `4+6 = 10`, `4+6+8 = 18`, and `4+6+8+12 = 30` (cumulative cases 24, 30, 38 and 50). The matched 90% death upper sequence is 1, 1, 2, 2, summing to 1, 2, 4 and 6 additional deaths; the four-week upper implied overall ratio is `8/50 = 16%`, and the week-4 50% upper is `3/27 = 11.1%`. These remain compatible with the thin observed 10% reported-CFR signal while allowing small-count uncertainty. There are too few Uganda data to infer a defensible growth rate or a more precise CFR.

## Checks

- The CSV has 32 data rows: 16 rows each for DRC and Uganda (4 horizons × 2 metrics × new/cumulative).
- All values are non-negative integers and every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative medians and each interval endpoint equal the anchor plus the running sum of their corresponding weekly-new values; cumulative values never fall below the anchor.
- Cumulative interval widths widen by horizon, and DRC new-count intervals also widen each week. The near-zero Uganda medians retain non-zero upside ranges.
- DRC death paths retain the observed/recent reported-CFR range after allowing for reporting lag; Uganda uses only its thin 2/20 reported signal and explicitly wide small-count uncertainty.
