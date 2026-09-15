# Recoverable reporting-delay nowcast — 2026-09-15

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for the most recent occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent ascertainment. `unreported_this_week` is the fraction of the 2026-09-13 cohort absent from that week's report. `late_report_fraction` apportions the fraction expected to arrive in each of the next four reporting weeks, while `still_unreported_fraction` is the cumulative fraction still absent at each horizon. The `+4` quantity is an unresolved reporting-delay tail: a bridge to, but not an estimate of, permanent undercount.

The frozen issue time is 2026-09-15T00:49:06Z and source commit is `5f29e89228320ed3229b0a017fb1fe86389ee8e5`; `forecast_date` is 2026-09-15. The most recent Sunday-ended reporting week is **2026-09-13**. The active-transmission countries in scope are **DRC** and **Uganda**. No medevac-only or single imported/recovered country is included. Country-specific anchors are **2026-09-12 (DRC)** and **2026-07-28 (Uganda)**. The Uganda anchor is retained rather than filled from the internet because the repository is the required source for current-outbreak figures.

## Sources and method

All outbreak counts below are from the frozen repository, inspected 2026-09-15; no web source supplied current-outbreak figures.

- `data/processed/DRC_numerical_data_daily.csv` (through 2026-09-12) and `data/processed/DRC_numerical_data_daily_metadata.json`. At the anchor, national confirmed cumulative totals are 7,200 cases and 3,475 deaths. The metadata identifies the processed national case and death feeds as the INRB-UMIE [confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). It documents that the 2026-09-12 endpoint comes from the linked national [INSP sitrep 121 (12 September 2026)](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/), used as the fallback reconciliation for values not yet present in the referenced upstream file.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard series and snapshot end 2026-07-28 at 20 cumulative confirmed cases and 2 deaths. The frozen metadata records that endpoint explicitly (and an “Updated 49 days ago” status at collection); it does not retain a public dashboard URL, so none is claimed here.
- Prior calibration only: `reasoning/2026-09-08_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-08_full.csv`. These were read as a prior, not copied; the current PMFs below use the newer DRC endpoint and the longer Uganda publication gap.
- Method context only: McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-09-15. It supports modeling report-by-delay probabilities and wider uncertainty when delay-0 reporting is low or variable. A fitted model is not possible here: the repository has no linked occurrence-date/report-date revision triangle. The PMFs are therefore transparent, evidence-elicited reporting-delay assumptions, not fitted biological or clinical parameters.

Calculations used direct arithmetic from the processed CSVs (no persistent script was created). The output CSV is `forecasts/future_underreporting/2026-09-15_full.csv`.

## Reporting-dynamics evidence

**DRC.** The daily national cumulative feed reaches Saturday 12 September, one day short of the Sunday 13 September week-end. From Sunday 6 September to the anchor it adds **514 cases** (6,686 to 7,200) and **249 deaths** (3,226 to 3,475) in six reported days. The daily additions on 7–12 September are 71/41, 86/43, 99/39, 80/49, 91/39, and 87/38 (cases/deaths): continuous reporting with no zero-reporting break or conspicuous one-day backlog dump. The preceding full Sunday-ended weekly increments are 579/304 (9 August), 640/367 (16 August), 563/302 (23 August), 516/270 (30 August), and 586/276 (6 September). The regular daily flow and broadly stable weekly levels support early, primarily +1 to +2 week catch-up. The unobserved Sunday, lack of an occurrence-to-report linkage, and documented source reconciliation retain a material delay-0 gap. Deaths are assigned lower same-week completeness and a heavier +2 to +4 tail than cases because retrospective death attribution can lag case confirmation.

**Uganda.** The case series is flat at 20 from 21 June through its 28 July endpoint, and the numerical snapshot retains 2 deaths. The endpoint is **47 days before the 13 September cohort** and 49 days before the issue time. It is a publication-availability signal, not evidence that the current-week cohort has zero events or that its reporting is complete. Accordingly, the nowcast places nearly all current-week cohort events outside horizon 0, shifts the plausible recovery mode to +3/+4, and leaves a broad beyond-four-week residual. Deaths have slightly lower delay-0 completeness and a wider residual. No current Uganda report-date count exists for an implied-count conversion.

## Delay PMFs and arithmetic

Each value is a fraction of that metric's true current-week cohort. `P0` is the fraction present in the week itself; +1 through +4 are incremental late reports; `>+4` is the fraction still absent after four following reporting weeks. Each median row sums to 1.000.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.715 | 0.125 | 0.055 | 0.022 | 0.010 | 0.073 |
| DRC deaths | 0.625 | 0.155 | 0.085 | 0.047 | 0.023 | 0.065 |
| Uganda cases | 0.005 | 0.045 | 0.130 | 0.200 | 0.190 | 0.430 |
| Uganda deaths | 0.004 | 0.035 | 0.095 | 0.170 | 0.190 | 0.506 |

For DRC cases, `0.285 = 0.125 + 0.055 + 0.022 + 0.010 + 0.073`; cumulative still-missing fractions at +1 through +4 are 0.160, 0.105, 0.083, and 0.073. For deaths, `0.375 = 0.155 + 0.085 + 0.047 + 0.023 + 0.065`, giving 0.220, 0.135, 0.088, and 0.065. For Uganda cases, `0.995 = 0.045 + 0.130 + 0.200 + 0.190 + 0.430`, giving 0.950, 0.820, 0.620, and 0.430; for deaths, `0.996 = 0.035 + 0.095 + 0.170 + 0.190 + 0.506`, giving 0.961, 0.866, 0.696, and 0.506. The four horizons end 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11.

For scale-only context, treating DRC's six anchor-week report-date additions as same-cohort on-time reports yields about 719 true cases (`514 / 0.715`) and 398 true deaths (`249 / 0.625`). The median PMFs imply roughly 90, 40, 16, and 7 late cases, and 62, 34, 19, and 9 late deaths, with about 52 cases and 26 deaths still absent after +4. These are not count forecasts: report-date additions cannot be linked to the occurrence-week cohort in the available data.

## Uncertainty and self-check

DRC uncertainty chiefly reflects the missing Sunday and unavailable reporting-delay triangle; the uninterrupted daily feed constrains the immediate tail. Uganda uncertainty is much greater: a prolonged publication gap can represent quiet reporting, a delayed publication batch, unobserved events, or combinations of these. Intervals are deliberately broad in Uganda and avoid exact 0 or 1.

The CSV contains the requested header and 36 rows (18 per country). All fractions are in [0,1]; intervals obey `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; medians close at displayed precision under `unreported_this_week = sum(late_report_fraction) + still_unreported_fraction(+4)`; and cumulative remaining fractions decline at every horizon. The `+4` residual is an unresolved recoverable-delay tail, not a permanent-undercount estimate.
