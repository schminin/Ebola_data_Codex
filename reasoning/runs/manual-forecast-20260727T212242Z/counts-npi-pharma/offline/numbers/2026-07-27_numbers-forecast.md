# 2026-07-27 reported-number forecast

## Scope and evidence

This is an offline forecast of **reported confirmed** cases and reported confirmed deaths, issued on 2026-07-27. The affected countries in scope are DRC (active national transmission) and Uganda (the cross-border chain is contained but not formally closed). Medically evacuated cases in third countries are excluded.

Files read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` — the metadata identifies the latest values as INSP national cumulative confirmed series, 25 July: 3,200 cases and 1,405 deaths.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` — Uganda dashboard snapshot as of 21 July: 20 confirmed cases and 2 deaths; 0 active contacts, 821 contacts completing 21-day follow-up, 15 imported and 5 local cases.
- `data/npi-summaries/npi_summary.json` — DRC surveillance, diagnostics, isolation, IPC and risk-communication expansion remained ongoing; it also records a suspension of response-team deployment in Nizi/Bambu because of insecurity. Uganda maintained contact follow-up, isolation, border screening and cross-border controls; the Uganda entry says all contacts completed 21-day follow-up.
- `data/pharma-summaries/pharma_summary.json` — DRC treatment capacity expanded to roughly 841 beds in 22 facilities by 19 July, with clinical studies ongoing in Ituri through 24 July. These measures are not taken to imply an immediate reversal of reporting growth.

`data/context-summaries/`, `data/spread-summaries/`, and `data/web_research/` were absent in this workspace. No prior `reasoning/*_numbers-forecast.md` was present. The date of the data freeze (2026-07-27) was used as the issue date; no external data were used.

## Anchors and horizons

| Country | Reliable anchor (source) | Anchor date | Sunday week endings (+1 to +4) | Days from anchor |
|---|---:|---|---|---|
| DRC | 3,200 confirmed cases; 1,405 confirmed deaths (INSP) | 2026-07-25 | 2026-08-02, 08-09, 08-16, 08-23 | 8, 15, 22, 29 |
| Uganda | 20 confirmed cases; 2 deaths (dashboard) | 2026-07-21 | 2026-08-02, 08-09, 08-16, 08-23 | 12, 19, 26, 33 |

The requested `+0` reference is each anchor date. Cumulative forecast values equal the anchor plus the running sum of the respective weekly-new path at the same percentile.

## DRC manual dynamics and arithmetic

Confirmed cumulative cases/deaths from the DRC series:

| Matched period | Cases: end − start | Deaths: end − start | Same-period death/case ratio |
|---|---:|---:|---:|
| 2026-06-29 to 07-05 | 1,624 − 1,333 = 291 | 521 − 399 = 122 | 122 / 291 = 41.9% |
| 2026-07-05 to 07-12 | 1,963 − 1,624 = 339 | 719 − 521 = 198 | 198 / 339 = 58.4% |
| 2026-07-12 to 07-19 | 2,423 − 1,963 = 460 | 967 − 719 = 248 | 248 / 460 = 53.9% |
| 2026-07-19 to 07-25 (6 days) | 3,200 − 2,423 = 777 | 1,405 − 967 = 438 | 438 / 777 = 56.4% |

The all-outbreak anchor CFR is `1,405 / 3,200 = 43.9%`. Recent weekly case growth was `339 / 291 = 1.17` then `460 / 339 = 1.36`; the final period is shorter and includes a 369-case rise on 22 July (`2,905 − 2,536`), so it is treated as a mixture of real reporting growth and a reporting/detection artefact rather than extrapolated mechanically.

The DRC central weekly-new case path is therefore 800, 850, 900, 950: still increasing, but less steep than the late, short reporting period. Its central cumulative calculation is `3,200 + 800 = 4,000`; `4,000 + 850 = 4,850`; `4,850 + 900 = 5,750`; `5,750 + 950 = 6,700`. DRC central weekly-new deaths are 440, 470, 500, 530, giving increment CFRs of 55.0%, 55.3%, 55.6%, and 55.8%, within the recent 53.9–58.4% read. Central cumulative deaths are `1,405 + 440 = 1,845`; then 2,315, 2,815, and 3,345.

For interval calibration, the 90% cumulative-increment endpoints use 1,500 to 6,200 cases and 675 to 3,720 deaths by +4. Their implied increment CFRs are `675 / 1,500 = 45.0%` and `3,720 / 6,200 = 60.0%`, spanning the all-outbreak 43.9% CFR and the recent 54–58% experience, while allowing reporting lag. The broader upper tail reflects testing expansion, geographic spread, the late reporting jump, and insecurity; ongoing response and treatment capacity prevent assuming unbounded acceleration.

## Uganda manual dynamics and assumptions

Uganda's cases series has `20 − 19 = 1` newly confirmed case on 21 June and remains at 20 from 22 June through the latest 21 July entry: 30 days with no recorded additional confirmed case. The 21 July snapshot gives `2 / 20 = 10.0%` reported CFR, 0 active contacts, and all 821 listed contacts completing follow-up. This supports a zero median for each next reporting week, not a declaration that the chain is closed.

The low-count 90% case upper path is deliberately non-zero: 1, 1, 2, 3 weekly new cases, which cumulates as `20 + 1 = 21`, then 22, 24, and 27. It represents residual cross-border/reintroduction and delayed-detection risk, rather than a central resurgence. The corresponding 90% death upper path is 0, 0, 1, 1 (cumulative 2, 2, 3, 4); its +4 upper cumulative CFR is `4 / 27 = 14.8%`, close enough to the data-estimated 10.0% to be a cautious discrete-count band. Evidence is too thin to identify a defensible Uganda growth rate or a more detailed curve shape.

## Output and checks

The CSV is `forecasts/numbers/2026-07-27.csv`. It has 16 rows per country (4 horizons × 2 metrics × new/cumulative), integer non-negative values, the prescribed header, and `lo90 <= lo50 <= median <= hi50 <= hi90` in every row. Cumulative medians and every displayed cumulative quantile are formed from the anchor plus the running weekly-new values at that quantile; cumulative values never fall below their anchor. Cumulative interval widths widen with horizon (with the expected zero-increment lower tail in contained Uganda).
