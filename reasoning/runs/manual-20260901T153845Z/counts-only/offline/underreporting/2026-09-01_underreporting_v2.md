# 2026-09-01 Ebola underreporting nowcast (offline, counts-only)

## Scope, source files, and anchors

This is a present-state estimate of the **permanent** surveillance shortfall: reported confirmed total divided by the estimated true total after normal late reporting has finished. It is not a count forecast, four-week forecast, transmission/regime/spillover forecast, or estimate of routine reporting backfill.

The run context fixes `forecast_date = 2026-09-01`, issue time `2026-09-01T16:01:42Z`, frozen commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`, offline mode, and counts-only setting. I read the newest processed numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; and
- the eligible mounted companion prior, `reasoning/2026-09-01_underreporting.md`, plus `prior_forecasts/underreporting/2026-09-01.csv`, as prior comparison/calibration material only. The current anchors and distributions below were selected afresh; no prior output values were copied.

**Included countries.** DRC and Uganda are included because the task identifies them as currently affected with active/ongoing reported transmission. Uganda is not a single imported/recovered medevac-only event: its 2026-07-28 snapshot reports 20 cases, of which 15 are imported and 5 are local. Arithmetic: `5 / 20 = 0.250`, so 25.0% are local. No other country with active transmission appears in the frozen processed inputs.

**DRC anchor: 2026-08-30.** The DRC metadata identifies the national cumulative confirmed-case and confirmed-death primary series as current through this date, with values 6,100 and 2,950. The matching final row of the daily file is therefore the latest common reliable reported-count anchor: **6,100 reported confirmed cases and 2,950 reported confirmed deaths**. The metadata’s `fallback_changed_output` flag applies to gaps in other indicators; it is retained as harmonization uncertainty, but does not displace the current primary count series.

**Uganda anchor: 2026-07-28.** Both Uganda processed series and their metadata end at the dashboard as-of date 2026-07-28, with **20 reported confirmed cases and 2 reported deaths**. The forecast date is later, but no count is extrapolated; the nowcast applies strictly to this source anchor.

## Evidence signals and direction

### DRC — anchor 2026-08-30

**Cases.** Reported CFR is `2,950 / 6,100 = 0.483606557`, or **48.361%**. No read repository file supplies an expected BDBV CFR band, so no external or remembered CFR benchmark or multiplier is applied. The elevated apparent CFR is directional evidence compatible with preferential detection of severe illness and therefore a lower permanent case-reporting rate; it does not quantify an adjustment by itself. The latest under-investigation workload is 13,393 on 2026-08-04, when reported confirmed cases were 3,973: `13,393 / 3,973 = 3.370500881` (3.371 records per confirmed case). The latest isolation count is 814 on the anchor: `814 / 6,100 = 0.133442623`, or **13.344%** of reported confirmed cases. These are neither positivity denominators nor unreported-confirmed counts and are not added to the case total; together they support a low, wide case-reporting distribution.

**Deaths.** The same apparent CFR cannot identify death completeness because missed nonfatal disease can produce it. The latest cumulative suspected-death value is 91 on 2026-07-11, alongside 702 confirmed deaths: `91 / 702 = 0.129629630`, or **12.963%**. This stale indicator is not a current community-death share and is not converted into missed confirmed deaths. Death reporting is centred above case reporting because deaths are generally more observable within the documented surveillance pathway, while the stale death indicator, access uncertainty, and harmonization uncertainty retain a substantial lower-reporting tail.

The read DRC files contain no quantitative community-death share, unsafe-burial measure, contact-follow-up gap, testing/laboratory backlog, care-seeking/distrust/abscondment measure, insecurity/M23-zone access gap, or validated permanent-count-harmonization measure. Those missing signals widen uncertainty rather than being replaced with invented corrections.

### Uganda — anchor 2026-07-28

**Cases.** The numerical snapshot records 831 listed contacts, 821 completing 21-day follow-up, 604 alerts, 594 verified alerts, and 3,525 persons tested. Arithmetic: contact completion is `821 / 831 = 0.987966306` (**98.797%**); verified-alert share is `594 / 604 = 0.983443709` (**98.344%**); and persons tested per alert is `3,525 / 604 = 5.836092715`. These high observed-pathway measures support a higher case-reporting centre than DRC. They do not measure disease that made no alert and was never a listed contact, so they cannot support perfect ascertainment.

**Deaths.** Observed CFR is `2 / 20 = 0.100`, or **10.0%**. No read repository file gives an expected-CFR benchmark, so none is applied. The documented contact follow-up and alert verification support high death reporting, but only two reported deaths make death ascertainment uncertain; the distribution retains a low-reporting tail for unobserved pathways.

The read Uganda files contain no quantitative community-death/unsafe-burial measure, laboratory backlog, care-seeking/access/distrust or abscondment measure, insecurity gap, or count-harmonization measure. These absences are uncertainty, not numerical corrections.

## Reporting-rate synthesis, transforms, and context totals

I combined the signals judgmentally into reporting-rate quantiles `[p05, p25, p50, p75, p95]` for `r = reported / true`. This is a transparent population-surveillance synthesis, not a fitted biological, clinical, transmission, or delay model. DRC’s high apparent CFR, unresolved workload, and unquantified access/harmonization uncertainty set a lower and wider case distribution. Death observability raises its DRC death centre, but not to complete reporting. Uganda’s observed 98.8% contact completion and 98.3% alert verification set higher centres, while unobserved pathways and the small death count retain uncertainty.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.160, 0.280, 0.420, 0.580, 0.740]` |
| DRC deaths | `[0.280, 0.420, 0.580, 0.720, 0.860]` |
| Uganda cases | `[0.650, 0.780, 0.870, 0.940, 0.985]` |
| Uganda deaths | `[0.540, 0.720, 0.880, 0.950, 0.992]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`; interval tails therefore reverse. Example, DRC cases: median `u = 1 - 0.420 = 0.580`; median `f = 1 / 0.420 = 2.380952...` (2.38 displayed); 90% factor interval `[1 / 0.740, 1 / 0.160] = [1.351351..., 6.25]` (1.35–6.25 displayed). Uganda deaths: median `u = 1 - 0.880 = 0.120`; median `f = 1 / 0.880 = 1.136363...` (1.14 displayed); 90% factor interval `[1 / 0.992, 1 / 0.540] = [1.008064..., 1.851851...]` (1.01–1.85 displayed).

Implied median corrected totals are context only, not forecasts: DRC cases `6,100 / 0.420 = 14,523.809...`; DRC deaths `2,950 / 0.580 = 5,086.206...`; Uganda cases `20 / 0.870 = 22.988506...`; Uganda deaths `2 / 0.880 = 2.272727...`.

## Output validation

`forecasts/underreporting/2026-09-01.csv` has the required header and 12 rows: six for each included country. Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; and every factor is at least 1. At the median and all displayed bounds, the rate and factor rows are reverse-tail transforms of the reporting-rate quantiles: `u = 1 - r` and `f = 1 / r`, within the specified rounding (rates to three decimals; factors to two). Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; country and metric differences follow the signals documented above; and every numerical input traces to a read in-repository file. No external benchmark was applied.
