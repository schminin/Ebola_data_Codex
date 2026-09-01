# Four-week reported-numbers forecast — 1 September 2026 (v2)

## Scope and evidence

This offline, counts-only forecast covers population-level **reported confirmed cases** and reported deaths only. It does not estimate infections, under-ascertainment, spillover, or a curve-shape change. Per the run brief, the currently affected countries are DRC and Uganda; both are included.

Repository evidence read:

* `data/processed/DRC_numerical_data_daily.csv`: the dated DRC national cumulative confirmed-case and confirmed-death series through 30 August 2026.
* `data/processed/DRC_numerical_data_daily_metadata.json`: the two structured source series both report 30 August 2026 as their latest date, at 6,100 confirmed cases and 2,950 confirmed deaths. This is the reliability check for the combined file.
* `data/processed/uganda/numerical_data_uganda_cases.csv`: dated Uganda reported-confirmed case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: matching 28 July snapshot, with 20 cumulative confirmed cases and two cumulative deaths.
* `reasoning/2026-09-01_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-01.csv`: prior companion artifacts consulted only to check calibration. They were not copied. The prior used the 28 August DRC endpoint; the current metadata establishes the newer, matching 30 August structured endpoint, which governs this version.

| Country | Anchor date | Confirmed-case anchor | Death anchor | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-30 | 6,100 | 2,950 | Latest matching structured-series endpoints |
| Uganda | 2026-07-28 | 20 | 2 | Latest numerical snapshot; case series agrees |

The run date is Tuesday, 1 September 2026. The next four reporting week endings are Sundays 6, 13, 20, and 27 September (the DRC anchor, 30 August, is also a Sunday). They are 7, 14, 21, and 28 days after the DRC anchor, and 40, 47, 54, and 61 days after the Uganda anchor. `+0` is each country's anchor date.

## DRC recent-count read and arithmetic

The DRC series gives 5,105 cases/2,420 deaths on 17 August; 5,375/2,557 on 20 August; 5,656/2,715 on 24 August; 5,794/2,786 on 26 August; and 6,100/2,950 on 30 August. Direct recent reported-count readings are:

* 23--30 August: `6,100 - 5,584 = 516` cases in seven days, or `516 / 7 x 7 = 516.0` cases/week; deaths are `2,950 - 2,680 = 270`, or `270.0` deaths/week.
* 26--30 August: `6,100 - 5,794 = 306` cases in four days, or `306 / 4 x 7 = 535.5` cases/week; deaths are `2,950 - 2,786 = 164`, or `164 / 4 x 7 = 287.0` deaths/week.
* 17--30 August: `6,100 - 5,105 = 995` cases in 13 days, or `995 / 13 x 7 = 535.8` cases/week; deaths are `2,950 - 2,420 = 530`, or `530 / 13 x 7 = 285.4` deaths/week.

The 23 August values (5,584 cases and 2,680 deaths) are directly present in the DRC file. These compatible readings support central weekly new-count paths of cases `535, 530, 525, 520` and deaths `280, 278, 276, 274`: close to the observed 516--536 case/week and 270--287 death/week range, with only a small taper. There is no numerical evidence for a stronger turning point. The source includes uneven daily increments and some missing non-anchor fields, so quantile widths deliberately expand with horizon.

Case median cumulative arithmetic: `6,100 + 535 = 6,635`; `+530 = 7,165`; `+525 = 7,690`; `+520 = 8,210`. Death median cumulative arithmetic: `2,950 + 280 = 3,230`; `+278 = 3,508`; `+276 = 3,784`; `+274 = 4,058`.

Reported-count CFR checks:

* Anchor: `2,950 / 6,100 = 0.4836`, or 48.4%.
* 23--30 August additions: `270 / 565 = 0.4779`, or 47.8%.
* 26--30 August additions: `164 / 306 = 0.5359`, or 53.6%.
* 17--30 August additions: `530 / 995 = 0.5327`, or 53.3%.
* Central four-week increments: `(280 + 278 + 276 + 274) / (535 + 530 + 525 + 520) = 1,108 / 2,110 = 0.5251`, or 52.5%.

At +4, paired same-quantile cumulative CFRs are lower 90% `3,430 / 6,970 = 49.2%`, lower 50% `3,750 / 7,630 = 49.1%`, median `4,058 / 8,210 = 49.4%`, upper 50% `4,520 / 9,165 = 49.3%`, and upper 90% `5,130 / 10,610 = 48.4%`. They remain within the 47.8--53.6% recent reported-count range.

## Uganda recent-count read and uncertainty

Uganda reaches 20 cumulative confirmed cases on 21 June after one reported case: `20 - 19 = 1`. Every dated observation from 22 June through 28 July records zero new confirmed cases (37 dated zero-new observations). The 28 July numerical snapshot gives 20 confirmed cases and two deaths. The observed reported CFR is `2 / 20 = 0.10`, or 10.0%.

The data offer no support for a positive central weekly reported increment; medians therefore remain at zero new cases/deaths and at the anchors cumulatively. The final snapshot is 40 days old at the first forecast endpoint and the record is too thin to estimate a defensible non-zero central trend or a reporting-delay model. Upper intervals widen to accommodate delayed or renewed reported notifications. At +4, the upper-50 cumulative pair is four deaths over 30 cases (`4 / 30 = 13.3%`) and the upper-90 pair is seven deaths over 56 cases (`7 / 56 = 12.5%`), reasonably close to the observed 10.0% given small integers and notification uncertainty.

## Construction and self-check

The CSV has the required header and 32 rows: 16 per country (four horizons for each of cases/deaths × new/cumulative). Every cumulative quantile equals the country/metric anchor plus the running sum of its weekly-new quantile. For example, DRC +4 upper-90 cases are `6,100 + 850 + 1,030 + 1,220 + 1,410 = 10,610`; DRC +4 upper-90 deaths are `2,950 + 440 + 510 + 580 + 650 = 5,130`; Uganda +4 upper-90 deaths are `2 + 1 + 1 + 1 + 2 = 7`.

All values are non-negative integers and each row has `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative outputs are at least their anchors, the cumulative bands widen with horizon, and interval widths do not contract across weekly new-count horizons. The DRC paired-CFR check is data-supported; Uganda's sparse, stale data support only its 10.0% observed reference and broad notification uncertainty. This forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
