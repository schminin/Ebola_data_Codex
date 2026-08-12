# Four-week reported-count forecast: 2026-08-12

## Scope and forecast frame

This is an offline, population-level forecast of **reported confirmed counts**, not infections, transmission intensity, spillover risk, or under-ascertainment. The run date is `2026-08-12`; the frozen source issue time is `2026-08-12T15:46:48Z`. The affected-country set is DRC and Uganda, as specified by the task frame: Uganda is retained because the chain is contained/near-zero rather than treated as closed.

The next Sunday reporting week-endings are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. Thus the DRC anchor-to-horizon day offsets are 6, 13, 20, and 27 days from the 2026-08-10 anchor; Uganda's are 19, 26, 33, and 40 days from the 2026-07-28 anchor. The CSV's `new` rows are weekly reported increments for those endpoints. Every cumulative row is the stated anchor plus the running sum of the corresponding weekly-new quantile path.

## Sources read and evidence use

Numerical anchors and recent dynamics were taken from the following files actually read in this repository:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, using confirmed cumulative cases and the confirmed cumulative deaths field.
- The prior solution `prior_forecasts/numbers/2026-08-11.csv` was used only as a calibration comparison. No prior reasoning file was present in `reasoning/`.
- The newest local qualitative evidence was read from `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the local web-research summaries under `data/web_research/`. Relevant safe findings were delayed initial detection, persistent gaps and harmonisation problems in surveillance, incomplete contact listing/alert escalation, and evidence that a flat reported curve can be affected by detection saturation. These findings widen the DRC bands and argue against over-interpreting a sharp apparent turning point. Operational biological, clinical, laboratory-protocol, treatment, and trial-implementation material was not used or reproduced.
- The mobility description `data/processed/README_bdbv2026_mobility_data.md`, manifest, and local mobility files were read. Their static or historical windows are not a time-aligned weekly surveillance series, so they were not used as a numeric forcing term. No mobility number is carried into the forecast.

The processed DRC metadata identifies 2026-08-10 as the latest date for both confirmed series, with values 4,449 cases and 2,061 deaths. Uganda metadata identifies 2026-07-28 as the latest snapshot, with 20 confirmed cases; the numerical-values snapshot reports 2 cumulative deaths.

## Anchors and data-quality handling

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-10 | 4,449 | 2,061 | Latest local processed daily national confirmed series |
| Uganda | 2026-07-28 | 20 | 2 | Latest local Uganda snapshot and case series |

The DRC daily file contains a non-monotone 2026-08-07 entry (3,636 cases and 1,551 deaths) between 4,120 cases on 2026-08-06 and 4,209 cases on 2026-08-08. It is treated as a reporting/reconciliation artifact, not as a real decrease; the surrounding values and the metadata's latest 2026-08-10 authoritative values support the anchor above. The DRC intervals are intentionally wide because the local summaries document delayed detection, retrospective harmonisation, incomplete provincial reporting, and incomplete contact listing. Uganda is data-thin: the case file records no new confirmed case after 2026-06-21, with cumulative cases remaining 20 through 2026-07-28. Its median therefore remains zero, but its upper tails remain non-zero.

## Growth read and arithmetic

For DRC, Sunday-to-Sunday cumulative differences from the daily file are:

- 2026-07-19 to 2026-07-26: cases `3262 - 2423 = 839`; deaths `1437 - 967 = 470`.
- 2026-07-26 to 2026-08-02: cases `3802 - 3262 = 540`; deaths `1707 - 1437 = 270`.
- 2026-08-02 to 2026-08-09: cases `4381 - 3802 = 579`; deaths `2011 - 1707 = 304`.

The latest two complete weekly case increments average `(540 + 579) / 2 = 559.5`; the latest two death increments average `(270 + 304) / 2 = 287`. The latest case increment is only `579 / 540 - 1 = 7.2%` above the preceding week, while the preceding transition fell from 839 to 540 (`540 / 839 - 1 = -35.6%`). This is volatile, near-flat recent reporting rather than evidence for a defensible exponential continuation. I therefore use the central weekly-new case path `560, 560, 550, 540`, a modest easing around the latest-two-week average, without imposing a sharp turning point.

For Uganda, the local case series shows a last non-zero weekly/daily increment of 1 on 2026-06-21, followed by cumulative 20 on every listed date through 2026-07-28. With no later confirmed increment in the local series, the central weekly-new case path is `0, 0, 0, 0`; the upper paths are retained at `1, 1, 2, 2` for the 50% high bound and `3, 4, 6, 8` for the 90% high bound. This preserves a small reporting tail rather than collapsing all upside uncertainty to zero.

## Deaths and CFR read

The DRC anchor crude confirmed death-to-case ratio is `2061 / 4449 = 0.463`, or 46.3%. The two latest complete weekly new-count ratios are `270 / 540 = 0.500` and `304 / 579 = 0.525`. I use a central lag-informed reported CFR near 52%: `290 / 560 = 0.518`, `290 / 560 = 0.518`, `285 / 550 = 0.518`, and `280 / 540 = 0.519`. This is a reported-count relationship, with deaths carried forward from the recent case burden rather than interpreted as same-cohort fatality risk. The DRC weekly interval endpoints stay in a broad 40%-60% compatibility band: for example, the first-week 90% endpoints are `100 / 250 = 40%` and `600 / 1000 = 60%`; the remaining endpoint pairs are similarly bounded. The resulting cumulative death-increment paths also remain within that broad band.

Uganda's observed cumulative confirmed ratio is `2 / 20 = 0.10`, but the denominator is small and there are no recent reported incident counts. The death median is therefore zero. Upper death increments are `0, 0, 1, 1` at the 50% high bound and `1, 1, 2, 2` at the 90% high bound. The 90% cumulative upper death additions are `1, 2, 4, 6` against cumulative upper case additions `3, 7, 13, 21`, or approximately 33%, 29%, 31%, and 29%; this is a deliberately broad small-count compatibility tail containing the observed 10% ratio, not a new CFR estimate.

## Forecast construction and assumptions

- Point forecasts are non-negative integer weekly reported increments. DRC cases use the recent two-week level with modest easing; DRC deaths use the recent lagged weekly death level and a roughly 52% reported CFR.
- DRC 50% and 90% bands widen with horizon and are wider than Uganda's relative to its median because the DRC series is noisy and contains documented reporting and ascertainment artifacts. Quantile paths are rounded to integers while preserving the required ordering.
- Uganda is retained as an active/contained chain. Its zero median reflects the observed no-new-case run, while its non-zero upper bounds reflect small-number and reporting-delay uncertainty. The Uganda forecast is less defensible than the DRC forecast because the latest snapshot is static and the post-June case series is mostly zeros.
- No spillover, mobility, intervention-effect, or under-ascertainment multiplier is applied. The CSV forecasts reported confirmed counts only.

## Self-check

- Header matches the requested schema; there are 32 forecast rows: 16 per country.
- Each country has four horizons for cases/deaths × new/cumulative. Dates and day offsets are as stated above.
- All values are non-negative integers and every interval is ascending.
- DRC cumulative paths equal 4,449 cases or 2,061 deaths plus running sums of the displayed weekly-new paths. Uganda cumulative paths equal 20 cases or 2 deaths plus those running sums.
- Cumulative interval widths are non-decreasing with horizon for every country/metric; reported weekly-new upper bounds remain non-zero where the median is zero.
- The DRC death path remains consistent with the broad 40%-60% reported CFR compatibility band. Uganda's sparse-data upper death path remains at or below one-third of its corresponding upper case additions and contains the observed 10% crude ratio.
- No figure in the CSV is taken from memory or outside the repository; the numerical figures trace to the local processed time series, and qualitative sources are used only for uncertainty framing.
