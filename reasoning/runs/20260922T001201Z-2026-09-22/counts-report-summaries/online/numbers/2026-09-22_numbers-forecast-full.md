# Reported-count forecast — 2026-09-22

## Scope and timing

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only; it does not forecast curve-shape change, spillover, or under-ascertainment. The frozen-data issue time is 2026-09-22T00:29:23Z and the source commit is `5d8c5f60beb980063a5fc21c652e4582461adfe0`.

Per task definition, the affected countries are DRC and Uganda. Uganda is retained because its transmission chain is contained but not closed; recovered medevac-only cases are excluded. Sunday is the reporting week-end: the horizons are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. `+0` is each country's anchor; every cumulative quantile in the CSV is its anchor plus the running sum of the corresponding weekly-new quantile.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Frozen repository evidence and provenance |
|---|---:|---:|---:|---|
| DRC | 2026-09-19 | 7,672 | 3,699 | `data/processed/DRC_numerical_data_daily.csv`. Its metadata identifies both latest values as 19 September and links the primary [INSP SitRep 128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) (reporting day 2026-09-19), plus the underlying [confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; the metadata records the [Uganda MoH Ebola Updates dashboard](https://evd-daily.health.go.ug/) snapshot as Tuesday, 28 July 2026. |

I read the newest qualitative repository summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, whose report histories extend through 20 September. I used only their population-level surveillance and response context: national contact follow-up fell to 79.9% on 19 September, below the stated 85% threshold, with incomplete reporting and access constraints in several provinces. Those signals support broad uncertainty around DRC reports; they do not establish a numerical turning point. The Uganda snapshot is 56 days behind the issue date and showed no active contacts, so its central path remains zero while its upper tail remains non-zero.

The prior `reasoning/2026-09-15_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-09-15_full.csv` were read as prior forecast artifacts for calibration only; no prior forecast quantiles were copied. No web-derived outbreak count, biological/clinical detail, or external epidemiological parameter was used.

## Quantitative read and construction

The five most recent complete seven-day DRC increments, ending 22 August, 29 August, 5 September, 12 September, and 19 September, were:

| Week ending | New confirmed cases | New confirmed deaths | Weekly reported death/case ratio |
|---|---:|---:|---:|
| 2026-08-22 | 569 | 317 | 55.7% |
| 2026-08-29 | 527 | 269 | 51.0% |
| 2026-09-05 | 563 | 264 | 46.9% |
| 2026-09-12 | 596 | 300 | 50.3% |
| 2026-09-19 | 472 | 224 | 47.5% |

The last four-week mean is 540 cases and 264 deaths per week. The latest case increment is lower, but a single lower week amid reporting incompleteness is not enough to assert a turning point. I therefore use a modestly declining DRC central new-case path of **540, 525, 515, 505**; the first value covers eight days from the Saturday anchor to the Sunday week-end. Deaths use **265, 255, 250, 245**, retaining a small reporting lag before falling with cases. The DRC anchor reported CFR is `3,699 / 7,672 = 48.2%`; recent weekly reported ratios span 46.9%--55.7%. Paired cumulative quantiles in the output remain within 47.8%--49.1% through +4 (central +4: `4,714 / 9,757 = 48.3%`).

For DRC, the 50% and 90% weekly-new bands expand by horizon to represent reporting consolidation, uneven surveillance, and geographically dispersed uncertainty. Cumulative bands are constructed exactly by summing each corresponding new-count quantile. For Uganda, all reported incident cases after 21 June through its 28 July snapshot were zero; the median stays at zero, while the +4 90% cumulative case/death values reach 76/8. This is an uncertainty allowance for the stale, not-formally-closed reporting snapshot, not evidence of a new event. Its central cumulative CFR remains 10%; the upper-tail paired cumulative CFR stays approximately 10%--11% despite integer rounding.

The reproducible construction and validation script is [numbers_forecast_2026-09-22.py](code/numbers_forecast_2026-09-22.py). It reads the frozen source files to confirm anchors, writes the CSV, and checks the required shape and arithmetic.

## Validation

The script completed successfully. It checked the exact header; 32 rows total and 16 per country; all non-negative integer quantiles; quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`); Sunday horizons; cumulative values at or above anchors; non-decreasing cumulative interval widths; exact anchor-plus-running-new arithmetic at every quantile; and the paired DRC cumulative CFR range. The delivered file is `forecasts/numbers/2026-09-22_full.csv`.
