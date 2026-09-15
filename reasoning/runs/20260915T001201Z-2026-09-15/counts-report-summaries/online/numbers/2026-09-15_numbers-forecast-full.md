# Reported-count forecast — 2026-09-15

## Scope and timing

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only; it does not forecast curve-shape change, spillover, total infections, or under-ascertainment. The frozen-data issue time is 2026-09-15T00:49:06Z and the source commit is `5f29e89228320ed3229b0a017fb1fe86389ee8e5`. Per task definition, the affected countries are DRC and Uganda; Uganda is retained because its chain is contained but not closed, while recovered medevac-only cases are excluded.

Sunday is the reporting week-end. The four horizons are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. `+0` is the country-specific anchor; every cumulative quantile in the CSV is that anchor plus the running sum of the same weekly-new quantile.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Source |
|---|---:|---:|---:|---|
| DRC | 2026-09-12 | 7,200 | 3,475 | `data/processed/DRC_numerical_data_daily.csv`; provenance: [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) (reporting date 2026-09-12), with the underlying [INSP confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), accessed in the frozen repository. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; provenance: [Uganda MoH Ebola Updates dashboard](https://evd-daily.health.go.ug/) snapshot dated 2026-07-28. |

I also reviewed the newest repository summaries: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` (each contains source material through 2026-09-13), plus the 2026-09-08 reasoning and forecast as calibration only. The high-level reading is continued geographically dispersed DRC reporting, ongoing surveillance and response activity, and incomplete follow-up in some areas. This supports continuation of the reported DRC pace and broadening uncertainty rather than a data-free turning point. No current-outbreak figures were sourced from the web, and no operational biological or clinical material was used.

## Quantitative read and construction

The last four complete DRC seven-day increments (week-ends 22 August, 29 August, 5 September, and 12 September) were respectively **569, 527, 563, and 596** confirmed cases, and **317, 269, 264, and 300** confirmed deaths. Their means are 564 cases and 288 deaths per week. The last week increased from 6,604/3,175 to 7,200/3,475, or 596 cases and 300 deaths; this is consistent with the preceding reported pace, not evidence for a downturn. The central case increments are therefore 600, 605, 610, and 615, and the central death increments are 300, 305, 310, and 315. The 50% and 90% increment bands widen with horizon to allow for continued geographic uncertainty, reporting variation, and delayed consolidation without treating a near-zero outcome as certain.

The DRC anchor reported CFR is `3,475 / 7,200 = 48.3%`; the four recent weekly reported ratios span 46.9% to 55.7%. The central +4 result is 9,630 cases and 4,705 deaths (`48.9%`). The paired +4 90% cumulative bounds are 8,520 cases / 4,100 deaths (`48.1%`) and 11,120 / 5,460 (`49.1%`), keeping the cumulative death forecast in the observed reported-CFR range while allowing wide case-count uncertainty.

Uganda has no newer repository count after 28 July: the series remains at 20 confirmed cases and two deaths, with no reported incident cases after 21 June and no active contacts listed in its last snapshot. Its central weekly-new path is therefore zero. Its 90% case upper path remains non-zero (8, 12, 16, 20 weekly reports) because the stale snapshot cannot establish that reporting is closed or rule out delayed reported additions; the corresponding +4 90% cumulative result is 76 cases and eight deaths (`10.5%`), close to the 10% anchor CFR. These upper tails are uncertainty allowances, not evidence of a new event.

The standard-library construction and validation script is `tmp/numbers_forecast_2026-09-15.py`; it writes `forecasts/numbers/2026-09-15_full.csv`.

## Validation

The script checks the requested header, 32 total rows and 16 per country, non-negative integers, quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`), Sunday horizon dates, cumulative values at or above anchors, non-decreasing cumulative 50% and 90% widths, data-supported paired cumulative CFR bands, and exact anchor-plus-running-new arithmetic for every quantile. It completed successfully for the delivered CSV.
