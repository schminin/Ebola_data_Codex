# Four-week reported-numbers forecast — 18 August 2026

## Scope, evidence, and anchors

This is an offline, counts-only forecast of population-level **reported confirmed cases and reported deaths**. It estimates neither infections nor under-ascertainment, spillover, or a curve-shape change. The active/ongoing-transmission countries specified for this run are DRC and Uganda; no recovered medevac-only country is included.

Files actually read:

* `data/processed/DRC_numerical_data_daily.csv` — the dated DRC national cumulative confirmed case and death series.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the upstream structured-series endpoints as 11 August 2026: 4,566 confirmed cases and 2,128 confirmed deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's dated new and cumulative confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — the 28 July snapshot of 20 confirmed cases and two deaths.
* `reasoning/2026-08-12_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-12.csv` — prior companion artifacts, used only to compare the prior anchor and uncertainty calibration, not copied as current observations or forecast values.

The reporting week ending is Sunday: from the Tuesday, 18 August issue date, the four Sunday endpoints are 23 August, 30 August, 6 September, and 13 September. `+0` is each country's anchor date.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-11 | 4,566 | 2,128 | Latest structured-series endpoint, confirmed by DRC metadata |
| Uganda | 2026-07-28 | 20 | 2 | Latest Uganda numerical snapshot and matching case series |

The DRC CSV has later (12–15 August) fallback rows, but they are not reliable numerical anchors: the 12–14 August rows record one confirmed case alongside 1,726–1,791 deaths, and the 15 August row records one case with 4,194 deaths. The same metadata labels the fallback as used and the structured values as ending on 11 August. Those post-11-August rows are therefore treated as extraction artifacts, not outbreak observations. The DRC interval widths explicitly retain revision/batching risk. This reconciles the data on the authoritative structured-series endpoint rather than treating the malformed later fields as a decrease in reported counts.

## DRC recent-count read and arithmetic

Source values in `DRC_numerical_data_daily.csv` are 3,802 cases and 1,707 deaths on 2 August; 3,973 and 1,801 on 4 August; 4,209 and 1,916 on 8 August; and the metadata-confirmed 4,566 and 2,128 on 11 August. The recent reported-count changes are:

* 2–11 August cases: `4,566 - 3,802 = 764` in nine days, or `764 / 9 × 7 = 594.2` cases per week.
* 2–11 August deaths: `2,128 - 1,707 = 421` in nine days, or `421 / 9 × 7 = 327.4` deaths per week.
* 4–11 August cases: `4,566 - 3,973 = 593` in seven days, or `593 / 7 × 7 = 593` cases per week.
* 4–11 August deaths: `2,128 - 1,801 = 327` in seven days, or `327 / 7 × 7 = 327` deaths per week.
* 8–11 August cases: `4,566 - 4,209 = 357` in three days, or `357 / 3 × 7 = 833.0` cases per week.
* 8–11 August deaths: `2,128 - 1,916 = 212` in three days, or `212 / 3 × 7 = 494.7` deaths per week.

The three-day rate is susceptible to the visible reporting irregularity: 5 August is 4,053/1,850; the 6 August death value is blank; and the 7 August fallback is 3,636/1,551 before the series resumes at 4,209/1,916 on 8 August. I therefore center on the stable 2–11 and 4–11 weekly readings (about 593–594 cases and 327 deaths), with a modest central taper rather than extrapolating the three-day rate.

Central DRC weekly new-count path is cases `600, 590, 580, 570` and deaths `330, 325, 320, 315`. Case cumulative arithmetic is `4,566 + 600 = 5,166`, then `5,166 + 590 = 5,756`, `+580 = 6,336`, and `+570 = 6,906`. Death cumulative arithmetic is `2,128 + 330 = 2,458`, then `+325 = 2,783`, `+320 = 3,103`, and `+315 = 3,418`.

The observed reported-count CFRs are:

* Anchor: `2,128 / 4,566 = 0.4660`, or 46.6%.
* 2–11 August added counts: `421 / 764 = 0.5510`, or 55.1%.
* 4–11 August added counts: `327 / 593 = 0.5514`, or 55.1%.
* Central forecast increment: `(330 + 325 + 320 + 315) / (600 + 590 + 580 + 570) = 1,290 / 2,340 = 0.5513`, or 55.1%.

Deaths are consequently tied to the recently observed aggregate reported-count relationship, while allowing delayed death reporting to be absorbed in the broad cumulative bands rather than assuming an individual-level lag. At +4, paired same-quantile cumulative CFRs are: lower 90%, `2,533 / 5,196 = 48.8%`; lower 50%, `3,008 / 5,996 = 50.2%`; median, `3,418 / 6,906 = 49.5%`; upper 50%, `4,338 / 8,356 = 51.9%`; and upper 90%, `4,968 / 10,046 = 49.5%`. These sit within the observed 46.6% anchor to about 55.1% recent-added-count range. The asymmetric and widening upper bands account for batching and revision uncertainty visible in the data.

## Uganda recent-count read and uncertainty

The Uganda case series reaches 20 cumulative confirmed cases on 21 June after one added case (`20 - 19 = 1`), then records zero new confirmed cases for every dated entry from 22 June through 28 July: 37 zero-new observations. The separate numerical snapshot on 28 July confirms 20 cases and two deaths. Observed reported CFR is `2 / 20 = 0.10`, or 10.0%.

There is no source-supported positive central weekly increment, so medians remain zero new cases and deaths, and 20 cases/two deaths cumulatively. The first forecast endpoint is already 26 days after the Uganda anchor, and the available observations are sparse; non-zero upper bounds therefore allow for delayed or renewed **reported** count notifications without making a central prediction of them. Case 90% upper weekly allowances are 5, 7, 9, and 11; death 90% upper allowances are 1, 1, 2, and 2. At +4, the same-quantile upper-90 endpoint is 8 deaths over 52 cases (`8 / 52 = 15.4%`), while the median remains 2/20 = 10.0%. The data are too thin to estimate a more detailed reported death delay or a positive central trend defensibly.

## Construction and self-check

The CSV has the requested header and 32 rows: 16 for each country (four horizons for each case/death × new/cumulative combination). Each cumulative quantile is its country anchor plus the running sum of the corresponding weekly-new quantile; for example DRC +4 case upper 90% is `4,566 + 1,080 + 1,280 + 1,470 + 1,650 = 10,046`, and Uganda +4 death upper 90% is `2 + 1 + 1 + 2 + 2 = 8`.

All output values are non-negative integers and every row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`. Cumulative values are at least their anchors, cumulative interval widths widen at each horizon, and the reported-case/death relationships above are retained in the paired DRC endpoints. This forecasts reported counts only — not curve-shape change, spillover, or under-ascertainment.
