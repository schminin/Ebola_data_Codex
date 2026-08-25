# Four-week reported-numbers forecast — 25 August 2026

## Scope, evidence, and anchors

This is an offline, counts-only forecast of population-level **reported confirmed cases and reported deaths**. It forecasts reported counts only, not infections, under-ascertainment, spillover, or curve-shape change. Per the run brief, the active/ongoing-transmission countries are DRC and Uganda; no recovered medevac-only country is included.

Files actually read:

* `data/processed/DRC_numerical_data_daily.csv` — dated DRC national cumulative confirmed case and death values through 22 August.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the structured case and death series as both current through 20 August (5,375 cases and 2,557 deaths), and explicitly labels the 22 August values as an INSP fallback.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's dated reported confirmed-case series through 28 July.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — the matching 28 July snapshot of 20 confirmed cases and two deaths.
* `reasoning/2026-08-18_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-18.csv` — prior companion artifacts consulted only for calibration comparison, not copied as current observations or forecast values.

The reporting week ending is Sunday, as shown by the prior companion forecast and its Sunday endpoints. From Tuesday, 25 August, the next four Sunday endpoints are 30 August, 6 September, 13 September, and 20 September. `+0` is the anchor date.

| Country | Case anchor | Death anchor | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---:|---|
| DRC | 2026-08-21 | 2026-08-20 | 5,458 | 2,557 | Latest reliable case-only national-report fallback; latest metadata-confirmed structured death endpoint |
| Uganda | 2026-07-28 | 2026-07-28 | 20 | 2 | Latest numerical snapshot; cases match the case series |

The DRC 21 August fallback supplies a monotonic, internally usable case value (5,458), but no death value; it is the newest reliable case anchor. The latest reliable death anchor remains the structured 20 August value (2,557). The 22 August fallback is 2,642 cases and 2,065 deaths, which conflicts with the higher structured-series values and is flagged as a fallback in the metadata; it is not used. Anchors are therefore kept separate by metric rather than mixing the conflicting 22 August fields.

## DRC recent-count read and arithmetic

The DRC series shows 4,566 cases and 2,128 deaths on 11 August; 4,945 and 2,325 on 15 August; 5,105 and 2,420 on 17 August; 5,290 and 2,516 on 19 August; 5,375 and 2,557 on 20 August; and 5,458 cases on 21 August. The recent matched changes are:

* 11–20 August cases: `5,375 - 4,566 = 809` in nine days, or `809 / 9 × 7 = 629.2` reported cases/week.
* 11–20 August deaths: `2,557 - 2,128 = 429` in nine days, or `429 / 9 × 7 = 333.7` reported deaths/week.
* 15–20 August cases: `5,375 - 4,945 = 430` in five days, or `430 / 5 × 7 = 602.0` reported cases/week.
* 15–20 August deaths: `2,557 - 2,325 = 232` in five days, or `232 / 5 × 7 = 324.8` reported deaths/week.
* 17–21 August cases: `5,458 - 5,105 = 353` in four days, or `353 / 4 × 7 = 617.8` reported cases/week.
* 17–20 August deaths: `2,557 - 2,420 = 137` in three days, or `137 / 3 × 7 = 319.7` reported deaths/week.

These mutually consistent recent readings support a central weekly-new path with a small taper: cases `620, 615, 610, 605`, and deaths `330, 327, 324, 321`. Case cumulative arithmetic is `5,458 + 620 = 6,078`, then `+615 = 6,693`, `+610 = 7,303`, and `+605 = 7,908`. Death cumulative arithmetic is `2,557 + 330 = 2,887`, then `+327 = 3,214`, `+324 = 3,538`, and `+321 = 3,859`.

The observed reported-count CFRs are:

* Matched 20 August anchor: `2,557 / 5,375 = 0.4757`, or 47.6%.
* 11–20 August added counts: `429 / 809 = 0.5303`, or 53.0%.
* 15–20 August added counts: `232 / 430 = 0.5395`, or 54.0%.
* 17–20 August added counts: `137 / 270 = 0.5074`, or 50.7%.
* Central forecast increment: `(330 + 327 + 324 + 321) / (620 + 615 + 610 + 605) = 1,302 / 2,450 = 0.5314`, or 53.1%.

The data contain visible extraction/reporting irregularities (missing deaths on 6, 18, and 21 August; a lower 7 August fallback; and conflicting fallback values on 12–14, 16, and 22 August). The central estimate therefore follows the stable matched 11–20 August read, while asymmetric, widening upper bands accommodate reporting batches and revision risk. At +4, paired same-quantile cumulative CFRs are: lower 90%, `3,097 / 6,338 = 48.9%`; lower 50%, `3,487 / 7,158 = 48.7%`; median, `3,859 / 7,908 = 48.8%`; upper 50%, `4,397 / 8,978 = 49.0%`; and upper 90%, `5,074 / 10,658 = 47.6%`. These remain within the observed 47.6% matched-anchor to 54.0% recent-added-count range.

## Uganda recent-count read and uncertainty

Uganda reaches 20 cumulative confirmed cases on 21 June after one reported case (`20 - 19 = 1`). Every dated observation from 22 June through 28 July records zero new confirmed cases: 37 zero-new observations. The 28 July numerical snapshot confirms 20 cases and two deaths. Observed reported CFR is `2 / 20 = 0.10`, or 10.0%.

There is no source-supported positive central weekly increment. Medians are consequently zero new reported cases/deaths and remain at 20 cases/two deaths cumulatively. The first endpoint is 33 days after the latest snapshot, so the available series is too stale and thin to estimate a defensible positive central trend or a detailed death delay; upper bands allow delayed or renewed **reported** notifications. At +4, the same-quantile upper-50 endpoint is four deaths over 30 cases (`4 / 30 = 13.3%`) and upper-90 is seven deaths over 56 cases (`7 / 56 = 12.5%`), close to the observed 10.0% relationship while acknowledging integer and reporting uncertainty.

## Construction and self-check

The CSV has the requested header and 32 rows: 16 each for DRC and Uganda (four horizons for each of case/death × new/cumulative). Each cumulative quantile is the anchor plus the running sum of its weekly-new quantile; for example, DRC +4 case upper 90% is `5,458 + 1,000 + 1,200 + 1,400 + 1,600 = 10,658`, while Uganda +4 death upper 90% is `2 + 1 + 1 + 1 + 2 = 7`.

All output values are non-negative integers. Every row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; cumulative values are at least their anchors; and cumulative interval widths widen at each horizon. The DRC paired cumulative CFR check above stays in the data-supported range; Uganda’s sparse evidence supports only its 10.0% observed reference and deliberately broad count intervals. This forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
