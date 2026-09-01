# 2026-09-01 reported-numbers forecast (Full, online)

## Scope and artifact

This is a four-week, population-level forecast of **reported confirmed** case and death counts only. It covers the currently affected countries specified for this run: Democratic Republic of the Congo (DRC) and Uganda. It does not forecast transmission mechanisms, curve-shape changes, under-ascertainment, or spillover risk.

The machine-readable artifact is `forecasts/numbers/2026-09-01_full.csv`. It has 16 rows per country (case/death × new/cumulative × four horizons). Forecast date is 2026-09-01. The reporting week-ending convention is Sunday, so the horizons are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. Because the anchors are not Sundays, the first period is a bridge interval, not exactly seven days.

## Source register and data handling

### Numerical outbreak inputs (all forecast figures trace here)

| Country | Repository input | Latest reliable anchor used | Why this was selected |
|---|---|---:|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-08-28: 5,945 confirmed cases; 2,862 confirmed deaths | Metadata identifies 28 August as the latest valid national series observation. The merged file has later fallback rows with internally impossible reversions (for example 39 cases on 30 August), so those were excluded rather than treated as updates. |
| Uganda | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_cases.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28: 20 confirmed cases; 2 deaths | The dashboard snapshot is explicitly dated 28 July and contains no newer observation. This old anchor is retained rather than filling it from the web. |

The DRC cumulative confirmed series is the national INSP-derived series documented in the metadata (latest source value, 28 August); Uganda is the archived Ministry of Health dashboard snapshot. The earlier `prior_forecasts/numbers/2026-08-25_full.csv` was inspected only as a prior forecast for calibration and was not copied. No prior reasoning file was present for this exact task/setting.

### Qualitative/calibration context (not used as replacement case counts)

* `data/{context,spread,npi,pharma}-summaries/` and `data/web_research/{effectiveness,acceptance,other_findings,flexible}_summary.json` were read. They describe persistent surveillance/reach problems, incomplete contact follow-up, insecurity and response interruptions in several DRC locations; late-August reports also document attacks/disruption. These support broad, asymmetric DRC upper intervals rather than a mechanically narrow extrapolation.
* `data/processed/README_bdbv2026_mobility_data.md` and the local cross-border PoE table were read. The table gives a static, non-time-aligned mean of 30,500 weekly passengers at seven Uganda-facing PoEs. It is used only to avoid assigning a literal zero upper tail for Uganda; it is not a forecast forcing series.
* High-level external calibration: the WHO IHR Emergency Committee meeting report (published 2026-08-28, accessed 2026-09-01) describes a case-based growth estimate below its mortality-based estimate and cautions that ascertainment affects both. It supports retaining an upside tail and a lag-aware death projection, not substituting WHO figures for the repository anchor: [WHO meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report). The WHO Disease Outbreak News update, published 2026-08-28 and used only as high-level context, likewise describes continuing expansion and reporting/surveillance effects: [WHO DON 616](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616).

No operational biological, clinical, laboratory, or treatment material was used.

## Forecast arithmetic and choices

### DRC

Recent valid reported-case change was +487 from 5,458 (2026-08-21) to 5,945 (2026-08-28): about 69.6 per day or 487 per seven days. The nearby 22–28 August change was +431 over six days (about 503 per seven days); the 20–28 August change was +570 over eight days (about 499 per seven days). I therefore centre the first 9-day bridge at 650 reported cases (72.2/day), then use weekly medians of 600, 650, and 700. This is a cautious continuation around the observed late-August rate, with modest growth rather than an unsupported turning point.

Recent valid reported deaths increased +305 from 2,557 (2026-08-20) to 2,862 (2026-08-28), or about 267 per seven days; the 22–28 August change was +220, about 257 per seven days. The anchor crude reported CFR is 2,862 / 5,945 = 48.1%. Death medians are 340, 315, 345, and 380, reflecting reporting lag and the recent death-to-case increment ratio while retaining an end-horizon median cumulative CFR of 4,242 / 8,545 = 49.6%. Paired 90% cumulative endpoints imply 48.7% (3,197/6,565) to 50.4% (6,577/13,045), a narrow CFR change relative to the deliberately wider incidence/reporting uncertainty.

For each quantile, cumulative values equal anchor plus the running sum of that quantile's `new` values. For example, DRC case median at +2 is 5,945 + 650 + 600 = 7,195; the +4 90% upper endpoint is 5,945 + 1,300 + 1,600 + 1,900 + 2,300 = 13,045. The bands widen with horizon and are intentionally more right-skewed because of reporting revisions, spatial expansion, and uncertain reach.

### Uganda

The last repository dashboard observation (28 July) is 20 cases and 2 deaths, with zero active contacts and admissions in that snapshot. This supports a zero median of newly reported cases/deaths. The 90% upper path nevertheless grows to 30 reported cases and 10 deaths beyond the anchor by +4 (cumulative upper endpoints 50 and 12): the deliberately wide tail reflects the stale surveillance anchor, continued DRC pressure, and the local static cross-border exposure information. The small observed Uganda denominator has a 10% cumulative reported CFR (2/20); the upper death path is not a point CFR estimate and allows a conservative 0–50% event-level reported-CFR range in a sparse-count setting.

## Validation

Validation script: `tmp/validate_numbers_forecast_2026-09-01.awk`.

Run:

```sh
awk -f tmp/validate_numbers_forecast_2026-09-01.awk forecasts/numbers/2026-09-01_full.csv
```

It checks exact header, 32 data rows (16 per country), allowed scheduled horizons/dates, non-negative ordered integer quantiles, widening cumulative intervals, and the identity `cumulative = anchor + running sum(new)` for every percentile. The forecast intentionally does not interpret the malformed late DRC fallback observations as real epidemiological reversals.
