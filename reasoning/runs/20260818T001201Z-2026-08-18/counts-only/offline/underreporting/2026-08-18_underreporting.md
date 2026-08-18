# 2026-08-18 Ebola underreporting nowcast (offline, counts-only)

## Scope, sources, and anchors

This is a present-state nowcast of the **permanent** undercount at each stated anchor: reported confirmed total divided by estimated true total after ordinary late reporting has finished.  It is not a forecast of later counts, transmission, regime, spillover, or routine reporting backfill.

The run contract sets `forecast_date = 2026-08-18`, frozen issue time `2026-08-18T00:22:18Z`, offline mode, counts-only setting, and source commit `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`.  I read the newest processed numerical series and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the eligible prior companion `reasoning/2026-08-12_underreporting.md` and prior output `prior_forecasts/underreporting/2026-08-12.csv` for calibration only; no earlier output values were copied.

The authoritative DRC metadata identifies **2026-08-11** as the latest source date for both confirmed cases (**4,566**) and confirmed deaths (**2,128**), which is the DRC anchor.  The later combined rows are not reliable anchors: their case value is `1` on 2026-08-12--15, and the metadata labels them as incomplete fallback material.  Uganda's case series and metadata end on **2026-07-28** at **20 confirmed cases**; its same-date numerical snapshot records **2 deaths**.  This is the Uganda anchor.

The included affected countries are DRC and Uganda, as specified by the task.  Uganda is not excluded as a single imported/recovered medevac-only case: its snapshot reports 5 local and 15 imported cases, so `5 / 20 = 0.250` local share.  No further country with active reported transmission is represented in the frozen processed sources.

## Evidence signals and interpretation

### DRC — anchor 2026-08-11

**Cases.** The observed national CFR is `2,128 / 4,566 = 0.466053...` (**46.605%**).  No read repository file provides an expected BDBV CFR benchmark; therefore no external or remembered CFR band, and no CFR-derived numerical multiplier, is applied.  The high apparent CFR is directionally compatible with preferential capture of severe illness and supports a lower case-reporting centre, but does not identify completeness by itself.

The latest under-investigation value is 13,393 on 2026-08-04 versus 3,973 confirmed cases on that date: `13,393 / 3,973 = 3.371004...` unresolved records per reported confirmed case.  At the anchor, 570 suspected cases are in isolation: `570 / 4,566 = 0.124836...` (**12.484%**) of reported confirmed cases.  These are neither confirmed infections nor a positivity denominator, so they are not added to reported cases; they indicate sizeable unresolved surveillance workload and support a broad low-reporting tail.

**Deaths.** The same observed CFR can arise from missed nonfatal illness and is not a death-completeness estimator.  The newest suspected-death value is 91 on 2026-07-11; without a matching current community-death denominator, it is not converted to a community-death share.  Death reporting is centred above case reporting because a death event is more observable in this surveillance frame, while the low-reporting tail remains material.

For both DRC metrics, the files read contain no quantitative community-death share, unsafe-burial measure, contact-follow-up gap, laboratory backlog, care-seeking/distrust or abscondment measure, insecurity/access (including M23-zone) gap, or validated mortality-harmonization measure.  The incomplete fallback records demonstrate count-harmonization uncertainty but are not evidence of a permanent undercount.  Missing measures widen uncertainty; they are not converted into invented numerical corrections.

### Uganda — anchor 2026-07-28

**Cases.** The same-date snapshot gives 20 cases, 2 deaths, 18 recoveries, 5 local cases, 15 imported cases, 831 contacts listed, 821 completing follow-up, 604 alerts, 594 verified alerts, and 2,482 persons tested.  Arithmetic: observed CFR `2 / 20 = 0.100` (**10.0%**); contact completion `821 / 831 = 0.987966...` (**98.797%**); verified-alert share `594 / 604 = 0.983444...` (**98.344%**); tests per alert `2,482 / 604 = 4.109272...`; recovered share `18 / 20 = 0.900`.

These documented process measures support much higher case reporting than in DRC.  They do not observe infections producing no alert or not named as contacts; neither the CFR nor the testing volume supplies a completeness denominator.  The source snapshot is 21 days older than the forecast date, so the estimate applies strictly to the stated 2026-07-28 anchor rather than inferring a later count.

**Deaths.** The observed CFR remains `2 / 20 = 0.100`.  The follow-up and verified-alert measures support a higher centre for death reporting than case reporting, but only two reported deaths make that conclusion fragile.  This gives deaths a slightly higher median reporting rate but a wider low-rate tail than their apparently strong process coverage might otherwise suggest.

The Uganda files provide no quantitative community-death or unsafe-burial share, laboratory backlog, care-seeking/access/distrust or abscondment measure, insecurity gap, or count-harmonization measure.  These absent signals are uncertainty sources only, not numerical adjustments.

## Combined reporting distributions and transforms

I combined the above signals judgmentally into reporting-rate (`r = reported / true`) quantiles `[p05, p25, p50, p75, p95]`; this is not a fitted transmission or delay model.  The DRC unresolved-workload ratio, high apparent CFR, and unreliable fallback rows justify lower and more uncertain reporting than Uganda.  Uganda's high contact completion and alert verification justify higher reporting; its small death count retains a lower death-reporting tail.  The distributions are distinct by country and metric:

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.180, 0.320, 0.480, 0.630, 0.780]` |
| DRC deaths | `[0.320, 0.480, 0.630, 0.780, 0.890]` |
| Uganda cases | `[0.660, 0.800, 0.880, 0.940, 0.980]` |
| Uganda deaths | `[0.600, 0.780, 0.900, 0.960, 0.990]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`; transforms reverse interval tails.  For example, DRC cases have median `u = 1 - 0.480 = 0.520` and `f = 1 / 0.480 = 2.083333...` (2.08 displayed), and 90% factor interval `[1 / 0.780, 1 / 0.180] = [1.282051..., 5.555555...]` (1.28--5.56).  Uganda deaths have median `u = 1 - 0.900 = 0.100` and `f = 1 / 0.900 = 1.111111...` (1.11 displayed), and 90% factor interval `[1 / 0.990, 1 / 0.600] = [1.010101..., 1.666666...]` (1.01--1.67).

Implied median corrected totals are context only, not count forecasts: DRC cases `4,566 / 0.480 = 9,512.5`; DRC deaths `2,128 / 0.630 = 3,377.777...`; Uganda cases `20 / 0.880 = 22.727272...`; and Uganda deaths `2 / 0.900 = 2.222222...`.

## Output checks

`forecasts/underreporting/2026-08-18.csv` has the exact required header and 12 rows: six per included country.  Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1.  At the median and each interval bound (with expected reversed tails), `u = 1 - r` and `f = 1 / r` hold within displayed rounding.  All rows satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`; rate values have three decimal places and factors two.  Every input figure above is traced to a read in-repository file; no unrecorded benchmark or external source was used.
