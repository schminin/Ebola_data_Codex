# 2026-09-15 Ebola underreporting nowcast (offline, counts-only)

## Scope, frozen inputs, and anchors

This is a present-state estimate of the **permanent** surveillance shortfall: reported confirmed total divided by the estimated true total after ordinary late reporting has finished. It is not a count forecast, a four-week forecast, or a late-reporting/backfill estimate.

The run context fixes `forecast_date = 2026-09-15`, issue time `2026-09-15T00:49:06Z`, frozen commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, offline mode, and counts-only setting. I read only these repository files:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- the prior companion `reasoning/2026-09-08_underreporting.md` and `prior_forecasts/underreporting/2026-09-08.csv`, used for comparison/calibration only. No previous forecast quantiles were copied as this run's inputs.

**Included countries.** The task frame identifies DRC and Uganda as the countries with active/ongoing reported transmission, so both are included. Uganda is not an imported/recovered medevac-only event: its latest snapshot gives 20 cumulative confirmed cases, of which 5 are local and 15 imported. Arithmetic: `5 / 20 = 0.250`, so 25.0% of reported cases are local. No additional actively transmitting country appears in the processed inputs.

**DRC anchor: 2026-09-12.** The final daily-series row is 7,200 national cumulative confirmed cases and 3,475 confirmed deaths. The DRC metadata records the same values in its `insp_fallback` for the national INSP report dated 2026-09-12. The metadata's separately sourced series end on 2026-09-10 (7,022 cases and 3,398 deaths), so the later national-sitrep fallback is the more current authoritative matching-date count; no mixed-date aggregation is used.

**Uganda anchor: 2026-07-28.** The final case-series date, snapshot date, and metadata dashboard-as-of date all agree. The snapshot records 20 cumulative confirmed cases and 2 cumulative deaths. Its metadata says the dashboard was updated 49 days before this run; no count is extrapolated after the source anchor.

## Evidence signals and synthesis

No read repository file supplies a numerical expected BDBV case-fatality-rate (CFR) benchmark. Therefore, no external or remembered benchmark, and no CFR-to-completeness conversion, is used. The observed CFR is directional evidence only. The read files also have no current numerical community-death share, unsafe-burial measure, laboratory/testing backlog, care-seeking/distrust/abscondment measure, insecurity/M23-zone access measure, or validated count-harmonization measure. Those missing signals widen uncertainty; they are not turned into invented quantities.

### DRC — anchor 2026-09-12

**Cases.** The observed confirmed CFR is `3,475 / 7,200 = 0.482638889`, or **48.264%**. With no repository benchmark, its elevated level supports a directional possibility that less severe disease is less completely captured, but has no numerical multiplier in this calculation. The latest available under-investigation count is 13,393 on 2026-08-04 alongside 3,973 confirmed cases: `13,393 / 3,973 = 3.370500881`, or **3.371** records per confirmed case. It is stale and not a positivity denominator or an unreported-case count, but supports a broad low-reporting tail. The anchor isolation count is 923: `923 / 7,200 = 0.128194444`, or **12.819%** of confirmed cases; it similarly documents workload, not additional cases. Recent reported accrual is `(7,200 - 6,604) / 6,604 = 596 / 6,604 = 0.090248334`, or **9.025%**, from 2026-09-05 to the anchor, which indicates continuing updating but does not estimate permanent omission.

**Deaths.** The same observed CFR cannot identify death completeness because missed nonfatal disease can change the ratio. The latest suspected-death value is 91 on 2026-07-11, when confirmed deaths were 702: `91 / 702 = 0.129629630`, or **12.963%**. This is stale and is neither a current community-death share nor an increment to deaths. Reported confirmed deaths rose from 3,175 on 2026-09-05 to 3,475 at the anchor: `(3,475 - 3,175) / 3,175 = 300 / 3,175 = 0.094488189`, or **9.449%**. I centre death reporting above case reporting as a cautious ascertainment judgment, while retaining a long low-completeness tail because the files do not observe deaths outside the reporting pathway.

**Combination.** The persistent high apparent CFR, the `3.371` stale unresolved-workload ratio, and no direct access/community-death measure lead to a low, wide case reporting distribution. For deaths, observed pathway visibility supports a higher centre, but stale suspected-death information and unobserved off-pathway deaths retain substantial uncertainty. I combined these signals judgmentally (not with a fitted biological, clinical, transmission, or delay model) into `r = reported / true` quantiles:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cases | 0.140 | 0.250 | 0.400 | 0.550 | 0.700 |
| deaths | 0.250 | 0.380 | 0.550 | 0.690 | 0.840 |

### Uganda — anchor 2026-07-28

**Cases.** The observed confirmed CFR is `2 / 20 = 0.100`, or **10.0%**; as above, no expected-CFR benchmark exists in the read files, so it does not supply a numerical correction. The snapshot records 831 contacts listed all time and 821 completing 21-day follow-up: `821 / 831 = 0.987966306`, or **98.797%**. It records 604 total alerts and 594 verified alerts: `594 / 604 = 0.983443709`, or **98.344%**. It also records 3,525 persons tested: `3,525 / 604 = 5.836092715` persons tested per alert. These observed-pathway measures support a considerably higher case-reporting centre than DRC, but cannot observe disease that never became an alert or contact.

**Deaths.** The same high follow-up and alert-verification measures support high death reporting within observed pathways. The total has only two reported deaths, so permanent death ascertainment remains uncertain and the low-reporting tail is deliberately broader than the case tail. No community-death or unsafe-burial measure is present to narrow that tail.

**Combination.** High measured follow-up and alert verification move both Uganda distributions upwards; unobserved pathways prevent a perfect-ascertainment assumption. The small death total leads to a wider death distribution. The resulting judgmental reporting-rate quantiles are:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cases | 0.620 | 0.750 | 0.850 | 0.920 | 0.980 |
| deaths | 0.500 | 0.680 | 0.860 | 0.940 | 0.990 |

## Transforms, arithmetic, and context totals

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`. The interval tails reverse under both transforms. Displayed values are rounded to three decimals for rates and two decimals for factors.

- DRC cases: median `u = 1 - 0.400 = 0.600`; median `f = 1 / 0.400 = 2.50`. Factor 90% interval: `[1 / 0.700, 1 / 0.140] = [1.428571..., 7.142857...]`, or **1.43–7.14**. Implied median corrected total: `7,200 / 0.400 = 18,000` cases.
- DRC deaths: median `u = 1 - 0.550 = 0.450`; median `f = 1 / 0.550 = 1.818181...`, or **1.82**. Factor 90% interval: `[1 / 0.840, 1 / 0.250] = [1.190476..., 4.00]`, or **1.19–4.00**. Implied median corrected total: `3,475 / 0.550 = 6,318.181...` deaths.
- Uganda cases: median `u = 1 - 0.850 = 0.150`; median `f = 1 / 0.850 = 1.176470...`, or **1.18**. Factor 90% interval: `[1 / 0.980, 1 / 0.620] = [1.020408..., 1.612903...]`, or **1.02–1.61**. Implied median corrected total: `20 / 0.850 = 23.529...` cases.
- Uganda deaths: median `u = 1 - 0.860 = 0.140`; median `f = 1 / 0.860 = 1.162790...`, or **1.16**. Factor 90% interval: `[1 / 0.990, 1 / 0.500] = [1.010101..., 2.00]`, or **1.01–2.00**. Implied median corrected total: `2 / 0.860 = 2.326...` deaths.

The corrected totals are context only. They are not forecasts of future incidence and must not be interpreted as estimates of ordinary reporting lag.

## Self-check

`forecasts/underreporting/2026-09-15.csv` has the exact requested header and 12 rows: six per included country. All reporting-rate values are in `(0,1]`; all underreporting-rate values are in `[0,1)`; all factors are at least 1; and no reporting rate equals 1.0. For each country/metric, median and interval bounds use reverse-tail transforms of the same reporting-rate quantiles (`u = 1 - r`, `f = 1 / r`) within display rounding. Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; country and metric differences are supported by the documented data availability and observed-pathway indicators. Every numerical input above is from an in-repository file listed in the inputs section.
