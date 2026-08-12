# 2026-08-12 Ebola underreporting nowcast (offline, counts-only)

## Scope, sources, and anchors

This is a present-state nowcast of the **permanent** undercount at each anchor: the reported confirmed total divided by the estimated true total after ordinary late reporting has finished.  It is not a forecast of future case or death counts, transmission, regime, spillover, or routine backfill.

The run contract fixes `forecast_date = 2026-08-12`, frozen issue time `2026-08-12T15:46:48Z`, source commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`, offline mode, and counts-only setting.  I read the newest processed numerical series and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the eligible prior companion, `reasoning/2026-08-11_underreporting.md`, and `prior_forecasts/underreporting/2026-08-11.csv`, solely as prior calibration; their figures were not copied.

The DRC processed series ends on **2026-08-10** with **4,449 confirmed cases** and **2,061 confirmed deaths**.  The metadata independently identifies 2026-08-10 and those same values as the latest case and death source values; this is the DRC anchor.  Uganda's case series and metadata end on **2026-07-28** at **20 confirmed cases**, and the matching numerical snapshot has **2 deaths**; this is the Uganda anchor.  The affected countries included are DRC and Uganda, as specified in the task.  Uganda remains included because its snapshot records 5 local and 15 imported cases: `5 / 20 = 0.250`, so it is not a single imported/recovered medevac-only case.  No other country with active reported transmission is represented in these frozen processed sources.

## Evidence signals and their use

### DRC — anchor 2026-08-10

**Cases.** The observed national CFR is `2,061 / 4,449 = 0.463250...` (**46.325%**).  The read repository sources supply no expected BDBV CFR benchmark, so no CFR-derived numerical multiplier is applied.  The high apparent CFR is used directionally only: it is compatible with preferential capture of severe illness and thus supports a lower case-reporting centre, but it is not an estimator of completeness.

The newest under-investigation figure is 14,673 on 2026-08-05, against 4,053 confirmed cases on that same date: `14,673 / 4,053 = 3.620281...` unresolved records per reported confirmed case.  The anchor has 716 suspected cases in isolation: `716 / 4,449 = 0.160935...` (16.094%).  Neither measure is a confirmed-infection count or a positivity denominator, so neither is added to the total; together they indicate a large unresolved surveillance workload, lowering the case-reporting centre and retaining a broad low-reporting tail.  The 2026-08-07 incomplete/fallback record (3,636 cases, 1,551 deaths) is below both its surrounding records and is flagged in the metadata as an incomplete fallback; it is count-harmonization/late-reporting uncertainty, not evidence of a permanent undercount, and is not added.

**Deaths.** The observed CFR above can reflect missed nonfatal illness; it is not a death-completeness estimator.  The most recent suspected-death value is 91 on 2026-07-11, with no current matching community-death denominator, so it is not converted into a community-death share.  Death reporting is centred above case reporting because death events are more observable in the available surveillance frame, while its low-rate tail remains material because no current community-death or unsafe-burial measure is available.

For both DRC metrics, the read files contain no quantitative contact-follow-up gap, laboratory/backlog, care-seeking/distrust, abscondment, insecurity/access, unsafe-burial, or mortality-harmonization measure beyond the incomplete fallback noted above.  These mechanisms are therefore not assigned invented increments; their absence widens the uncertainty.

### Uganda — anchor 2026-07-28

**Cases.** The same-date snapshot records 20 cases, 2 deaths, 18 recoveries, 5 local cases, 15 imported cases, 831 contacts listed, 821 completing 21-day follow-up, 604 alerts, 594 verified alerts, and 2,482 persons tested.  Arithmetic: observed CFR `2 / 20 = 0.100` (10.0%); contact completion `821 / 831 = 0.987966...` (98.797%); verified-alert share `594 / 604 = 0.983444...` (98.344%); tests per alert `2,482 / 604 = 4.109272...`; and recovered share `18 / 20 = 0.900`.

The documented follow-up, alert verification, and testing volume support substantially higher case reporting than in DRC.  They cannot observe infections that generated no alert or were not listed contacts, and the frozen snapshot is 15 days before the forecast date, so the upper reporting tail remains below one.

**Deaths.** The observed CFR is again `2 / 20 = 0.100`.  The same process measures support a somewhat higher reporting centre for deaths than for cases, but only two deaths are reported.  That small denominator cannot establish death completeness, so the death distribution retains a wider low-reporting tail than the apparent process coverage alone would suggest.

The Uganda files contain no quantitative community-death/unsafe-burial share, laboratory backlog, care-seeking/access/distrust, abscondment, insecurity, or count-harmonization measure.  These are uncertainty sources only, not numerical corrections.

## Combined reporting distributions and transforms

I combined the signals judgementally, rather than fitting a model, into reporting-rate (`r = reported / true`) quantiles `[p05, p25, p50, p75, p95]`.  Compared with the prior calibration, the DRC case centre is modestly lower because the latest dated unresolved-workload ratio is larger (`3.620281...` versus the earlier 2026-08-04 ratio); no new quantified Uganda process signal is present.  Case/death distinctions follow the different observability and the missing death-completeness data described above.

| Country / metric | `r` at p05, p25, p50, p75, p95 |
| --- | --- |
| DRC cases | `[0.170, 0.300, 0.450, 0.600, 0.770]` |
| DRC deaths | `[0.300, 0.450, 0.610, 0.770, 0.880]` |
| Uganda cases | `[0.700, 0.820, 0.890, 0.940, 0.980]` |
| Uganda deaths | `[0.660, 0.800, 0.910, 0.960, 0.990]` |

For every country and metric, `underreporting_rate = u = 1 - r` and `underreporting_factor = f = 1 / r`.  The transformations reverse interval tails: `u_p05 = 1 - r_p95`, `u_p25 = 1 - r_p75`, `f_p05 = 1 / r_p95`, and likewise at the upper tail.  Examples: DRC cases have median `u = 1 - 0.450 = 0.550` and `f = 1 / 0.450 = 2.222222...` (2.22 displayed), with factor 90% interval `[1 / 0.770, 1 / 0.170] = [1.298701..., 5.882352...]` (1.30–5.88).  DRC deaths have median `f = 1 / 0.610 = 1.639344...` (1.64), with 90% interval `[1 / 0.880, 1 / 0.300] = [1.136363..., 3.333333...]` (1.14–3.33).

Implied median corrected totals are context only, not forecasts: DRC cases `4,449 / 0.450 = 9,886.666...` (about 9,887); DRC deaths `2,061 / 0.610 = 3,378.688...` (about 3,379); Uganda cases `20 / 0.890 = 22.4719...` (about 22.5); and Uganda deaths `2 / 0.910 = 2.1978...` (about 2.2).

## Output checks

`forecasts/underreporting/2026-08-12.csv` has the exact required header and 12 rows: six for each of DRC and Uganda.  Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1.  Within display rounding, each country's case and death rows obey `u = 1 - r` and `f = 1/r` at the median and both interval bounds, with the expected reversed tails.  All rows obey `lo90 <= lo50 <= median <= hi50 <= hi90`; rates are printed to three decimal places and factors to two.  The differences by country and metric are grounded in the figures above, and no missing surveillance mechanism is converted into an unsupported numerical adjustment.
