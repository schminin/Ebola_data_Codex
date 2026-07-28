# 2026-07-28 reported-number forecast

## Scope, data basis, and sources read

This is an offline, four-week forecast of **reported cumulative confirmed cases and confirmed deaths**, and the associated weekly reported increments. It is issued on 2026-07-28, the supplied run date. It covers the two countries with an affected chain in the frozen repository: DRC (ongoing national transmission) and Uganda (cross-border chain contained but not formally closed). Medically evacuated cases in Germany and France are not country transmission chains and are excluded.

Files read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies the last 25 July values as INSP national cumulative **confirmed** series: 3,200 cases and 1,405 deaths.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The Uganda dashboard snapshot is dated 21 July and records 20 confirmed cases, 2 deaths, 0 active contacts, 821 contacts completing 21-day follow-up, 15 imported cases, and 5 local cases.
- `data/npi-summaries/npi_summary.json`. It records expanded DRC points-of-entry screening, isolation capacity, diagnostics, IPC and risk communication, but also suspended field deployment to Nizi and Bambu owing to insecurity. For Uganda it records completed contact follow-up, isolation, strengthened surveillance and border controls/restrictions.
- `data/pharma-summaries/pharma_summary.json`. It records additional DRC treatment capacity (including 100 beds operational at Rwampara by 25 July) and active Uganda clinical-management capacity at Mulago.
- `reasoning/2026-07-27_numbers-forecast.md`, treated only as a prior. The present paths and quantile construction below were recalculated from the frozen numerical series.

`data/context-summaries/`, `data/spread-summaries/`, and `data/web_research/` are absent, so they supplied no evidence. No internet source or executable forecasting code was used.

## Anchors and weekly horizons

The calendar week endings used for this outbreak forecast are Sundays: 2026-08-02, 08-09, 08-16, and 08-23. `+0` is the country anchor date; every cumulative quantile is that anchor plus the running sum of the same-quantile weekly-new values.

| Country | Anchor | Anchor date | +1 / +2 / +3 / +4 days from anchor |
|---|---:|---|---|
| DRC | 3,200 cases; 1,405 deaths | 2026-07-25 | 8 / 15 / 22 / 29 |
| Uganda | 20 cases; 2 deaths | 2026-07-21 | 12 / 19 / 26 / 33 |

## DRC: manual read of growth, reporting artefacts, and CFR

All values below are matched observations in `DRC_numerical_data_daily.csv`.

| Period | Case increase | Death increase | Same-period death/case ratio |
|---|---:|---:|---:|
| 2026-06-29 to 07-05 | 1,624 - 1,333 = 291 | 521 - 399 = 122 | 122 / 291 = 41.9% |
| 2026-07-05 to 07-12 | 1,963 - 1,624 = 339 | 719 - 521 = 198 | 198 / 339 = 58.4% |
| 2026-07-12 to 07-19 | 2,423 - 1,963 = 460 | 967 - 719 = 248 | 248 / 460 = 53.9% |
| 2026-07-19 to 07-25 (six days) | 3,200 - 2,423 = 777 | 1,405 - 967 = 438 | 438 / 777 = 56.4% |

The successive completed-week case ratios are `339 / 291 = 1.17` and `460 / 339 = 1.36`. The final interval should not be extrapolated mechanically: it is six days, and 22 July alone is `2,905 - 2,536 = 369` cases. Expansion of diagnostic capacity can increase reported confirmations, while ongoing response measures support a slower trend; insecurity and continued geographic reporting make a sharp deterministic turning point unsupported. The all-outbreak reported CFR is `1,405 / 3,200 = 43.9%`.

The independently selected DRC median weekly-new case path is **820, 865, 915, 965**, preserving growth but below a direct short-interval extrapolation. Its cumulative arithmetic is `3,200 + 820 = 4,020`; `4,020 + 865 = 4,885`; `4,885 + 915 = 5,800`; `5,800 + 965 = 6,765`. The median death path is **430, 470, 505, 540**: its incremental CFRs are `430/820 = 52.4%`, `470/865 = 54.3%`, `505/915 = 55.2%`, and `540/965 = 56.0%`, which respects the recent 53.9--58.4% values while allowing deaths to lag the first week of case reporting. Its cumulative arithmetic is `1,405 + 430 = 1,835`; then `1,835 + 470 = 2,305`; `2,305 + 505 = 2,810`; `2,810 + 540 = 3,350`.

For DRC, the 90% cumulative-increment endpoints at +4 are 1,960--5,600 cases and 850--3,325 deaths. Their endpoint increment CFRs are `850 / 1,960 = 43.4%` and `3,325 / 5,600 = 59.4%`: a data-supported band spanning the all-outbreak 43.9% estimate and the recent matched-period range. The progressively wider upper tail explicitly allows continuing detection expansion, reporting backlog and insecurity; it is not a forecast of a confirmed curve-shape change.

## Uganda: manual read and low-count uncertainty

The cases file records `20 - 19 = 1` confirmed case on 2026-06-21 and then 20 cases on every recorded date from 22 June through 21 July: 30 days without another reported confirmation. The latest numerical snapshot reports 0 active contacts and all 821 listed contacts completing follow-up. The reported anchor CFR is `2 / 20 = 10.0%`. These facts support zero median weekly cases and deaths, but do not prove formal closure or eliminate cross-border, delayed-detection, or late-reporting risk.

The 90% weekly-new case upper path is **1, 2, 2, 3**, so its cumulative path is `20 + 1 = 21`; `21 + 2 = 23`; `23 + 2 = 25`; `25 + 3 = 28`. The 50% upper path is **0, 1, 1, 2**, cumulating to 20, 21, 22, and 24. The deliberately non-zero 90% weekly-death upper path is **1, 0, 0, 1**, cumulating from the two-death anchor to 3, 3, 3, and 4. A first-week death allowance represents delayed reporting/outcome of a pre-anchor case rather than immediate transmission; the later allowance represents residual reintroduction risk. At +4 its increment CFR is `(4 - 2) / (28 - 20) = 2 / 8 = 25.0%`, while the cumulative reported CFR is `4 / 28 = 14.3%`. Given the observed `2/20 = 10.0%` and only two deaths, this is a conservative small-count tail rather than a central CFR forecast. The median remains 0 added deaths and cases, and the 50% upper cumulative endpoint is `3 / 24 = 12.5%`; evidence is too thin to estimate a stable Uganda growth rate or a narrow CFR distribution.

## Output checks

`forecasts/numbers/2026-07-28.csv` has the requested header and 32 forecast rows: 16 per country (4 horizons x 2 metrics x new/cumulative). All cells are non-negative integers, every row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`, and cumulative values equal the stated anchor plus the running sum of the displayed weekly-new value at the corresponding quantile. Cumulative intervals widen with horizon; the sparse Uganda lower tail remains at its anchor. Reported counts only are forecast: not biological curve-shape change, future spillover, or under-ascertainment.
