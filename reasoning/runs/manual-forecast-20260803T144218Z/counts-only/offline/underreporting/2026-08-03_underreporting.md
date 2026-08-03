# 2026-08-03 Ebola underreporting nowcast (offline, counts-only)

## Scope, date, and evidence read

This is a present-state nowcast of the permanent fraction of cases and deaths never captured as confirmed reports.  It is keyed to the country-specific `anchor_date`; it is not a +1--+4-week count forecast and does not estimate late-reporting backfill.  The run contract supplies `forecast_date = 2026-08-03` and frozen issue time `2026-08-03T14:42:20Z`.

I read the newest processed numerical series: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the required companion prior, `reasoning/2026-07-28_underreporting.md`, and `prior_forecasts/underreporting/2026-07-28.csv` for comparison only; the present distributions below are independently reassessed from the current frozen counts.  `data/processed/outdated_INSP_reports.csv` was read only to identify itself as a supersession register, not as an additional count source.

The DRC series's last row is 2026-08-01: 3,748 national cumulative confirmed cases and 1,657 national cumulative confirmed deaths.  The accompanying metadata attributes the current fallback to INSP SitRep 79 dated 2026-08-01 and identifies the same values, so this more authoritative national source is the selected DRC anchor: `anchor_date = 2026-08-01`.

Uganda's processed case series ends on 2026-07-28 at 20 cumulative confirmed cases.  Its metadata names the dashboard snapshot as of 2026-07-28, and the matching numerical snapshot supplies two deaths, so `anchor_date = 2026-07-28` for Uganda.  The two different anchors reflect the newest reliable count date available per country.

DRC and Uganda are included as the currently affected countries specified by the task.  Uganda is not treated as a single recovered medevac-only event: its final numerical snapshot splits its 20 confirmed cases into 5 local and 15 imported.  No numerical series for another currently transmitting country is present in the frozen repository; no country is excluded on a medevac-only classification from the data supplied here.

## Signals, hand arithmetic, and interpretation

### DRC, anchor 2026-08-01

The national counts give reported all-case fatality ratio `D/C = 1,657 / 3,748 = 0.442102...`, or **44.2%**.  This is an elevated apparent CFR only in the descriptive sense: no read repository file provides an expected BDBV CFR band, outcome-delay distribution, or other benchmark.  Therefore, no external benchmark was applied and this ratio is **not** mechanically converted to a numerical ascertainment adjustment.  It is compatible with missed milder confirmed-case candidates, but cannot distinguish that from outcome timing or severity selection in the supplied data.

The final row has 13,988 suspected cases under investigation and 690 suspected cases in isolation.  Relative to confirmed cases, the hand calculations are `13,988 / 3,748 = 3.73266...` (3.733 under investigation per confirmed case) and `690 / 3,748 = 0.18410...` (0.184 in isolation per confirmed case).  From the 2026-07-25 row, the under-investigation value rose from 12,010 to 13,988 while confirmed cases rose from 3,200 to 3,748: `1,978 / 548 = 3.609...` additional under-investigation records per additional confirmed case over those recorded dates.  The field has no positivity, disposition, duplication, or person-level linkage, so I do **not** add it to true cases; it does, however, support a lower case-reporting centre and a long low-reporting tail.

The last suspected-deaths observation is 91 on 2026-07-11 (metadata), while the 2026-08-01 cell is missing.  It is not a current community-death share and is not used as a missed-death count.  The read DRC numerical files contain no current community-death share, unsafe-burial count, contact-follow-up coverage, testing turnaround/backlog, care-seeking/distrust, abscondment, insecurity/M23 access, or count-harmonization measure.  Each absent signal broadens uncertainty; it is not assigned an invented numeric effect.  With no evidence that fatal events outside care are as poorly captured as all infections, deaths are centred at higher reporting than cases, but their distribution retains a low-reporting tail because community death ascertainment is unmeasured.

### Uganda, anchor 2026-07-28

The final matching snapshot gives `C = 20`, `D = 2`, 5 local cases, 15 imported cases, 18 recoveries, no current admissions, 831 contacts listed all time, 821 contacts completing 21-day follow-up, 604 alerts total, 594 alerts verified, and 2,482 persons tested.  Hand arithmetic is: apparent CFR `2 / 20 = 0.100` (10.0%); contact completion `821 / 831 = 0.987966...` (98.8%); alert verification `594 / 604 = 0.983444...` (98.3%); and tests per alert `2,482 / 604 = 4.10927...`.  As in DRC, the repository contains no expected BDBV CFR benchmark, so no CFR-based numeric adjustment is applied.

The recorded completion, verification, and testing coverage point toward substantially higher case capture than DRC and support a high reporting-rate centre.  They cannot see infections that never generated a listed contact or alert, and a small denominator makes death capture uncertain, so neither cases nor deaths is assigned perfect reporting.  The read Uganda files have no community-death share, unsafe-burial, laboratory-backlog, care-seeking/access, abscondment, insecurity, or count-harmonization measure; absent information widens the lower reporting tail rather than shifting the estimate.  Death reporting is centred slightly above case reporting as a cautious structural judgement, not as a directly measured coverage rate.

## Combined reporting-rate distributions and transforms

I combined the signals into deliberately transparent five-point elicited distributions for reporting rate `r = reported / true`, in percentile order `[p05, p25, p50, p75, p95]`.  This is a judgemental triangulation, not a fitted model.  The dominant DRC case signal is the large unresolved investigation burden; the dominant Uganda signals are recorded contact completion, alert verification, and testing.  The change from the 2026-07-28 prior is small and evidence-led: DRC's still larger 3.733 investigation/confirmed ratio moves its case median from 0.550 to 0.520 and widens the lower tail; Uganda's source values are unchanged but its anchor is advanced to the metadata-stated 2026-07-28 snapshot.

* DRC cases: `r = [0.220, 0.370, 0.520, 0.670, 0.820]`.
* DRC deaths: `r = [0.380, 0.530, 0.680, 0.810, 0.920]`.
* Uganda cases: `r = [0.740, 0.850, 0.910, 0.955, 0.985]`.
* Uganda deaths: `r = [0.700, 0.840, 0.940, 0.975, 0.995]`.

For every distribution, `u = underreporting_rate = 1 - r` and `f = underreporting_factor = 1 / r`.  Quantiles reverse for these decreasing transformations: `u_q = 1 - r_(1-q)` and `f_q = 1 / r_(1-q)`.  Example, DRC cases: median `u = 1 - 0.520 = 0.480` and `f = 1 / 0.520 = 1.92307...`, displayed as 0.480 and 1.92.  Its 90% factor interval is `[1 / 0.820, 1 / 0.220] = [1.21951..., 4.54545...]`, displayed as [1.22, 4.55].  The same manual tail reversal was applied to all four country-metric distributions.

For context only, median implied true totals are DRC cases `3,748 / 0.520 = 7,207.69...` (about 7,208), DRC deaths `1,657 / 0.680 = 2,436.76...` (about 2,437), Uganda cases `20 / 0.910 = 21.978...` (about 22), and Uganda deaths `2 / 0.940 = 2.12766...` (about 2.1).  These are explanatory corrected totals, not count forecasts.

## Self-check

`forecasts/underreporting/2026-08-03.csv` has exactly the required header and 12 rows: six per country, with three quantities for each of cases and deaths.  Every reporting rate is in `(0, 1]`, every underreporting rate is in `[0, 1)`, and every factor is at least one.  For each country-metric, the median and both interval bounds satisfy `u = 1 - r` and `f = 1/r` after reversed-tail transformation and within required display rounding; each interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.  Rates are displayed to three decimals, factors to two decimals, and the systematic country and metric differences are justified by the numerical surveillance signals and explicitly identified data gaps above.
