# 2026-07-28 Ebola underreporting nowcast (offline, counts-only)

## Scope, date, and evidence read

This is a present-state estimate of the permanent fraction of cases and deaths never captured in the confirmed reports.  It is neither a forecast at a future horizon nor an estimate of late-reporting backfill.  `forecast_date` is 2026-07-28, supplied by the run contract.

I read the newest available processed count series and their metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read `reasoning/2026-07-27_underreporting.md` as the required prior, but independently reassessed the frozen data below.  A file listing found no `data/context-summaries`, `data/spread-summaries`, `data/npi-summaries`, `data/pharma-summaries`, or `data/web_research` directory in this workspace, so none can be used as evidence.

The DRC metadata records the final 2026-07-25 observations as INSP national cumulative confirmed cases and deaths: 3,200 and 1,405.  Thus `anchor_date = 2026-07-25` for DRC.  Uganda's metadata says the dashboard snapshot is as of 2026-07-21, and the final numerical snapshot gives 20 cumulative confirmed cases and 2 deaths, so Uganda's anchor is 2026-07-21.  The anchors intentionally remain country-specific.

DRC and Uganda are included because they are the currently affected countries specified in the task.  Uganda is not excluded as a medevac-only event: its 2026-07-21 snapshot explicitly separates 20 confirmed cases into 5 local and 15 imported cases.  No numerical outbreak series for another country occurs in the frozen repository.

## Direct numerical signals and their direction

### DRC, anchor 2026-07-25

The final row reports cases `C = 3,200`, deaths `D = 1,405`, 773 suspected cases in isolation, and 12,010 suspected cases under investigation.  Hand arithmetic gives the reported all-case fatality ratio `D / C = 1,405 / 3,200 = 0.4390625`, or 43.9%.  There is no expected BDBV CFR band or outcome-delay model in any read repository file; this apparent CFR is therefore recorded as context and is **not** converted into a numerical capture adjustment.

The active unconfirmed workload is substantial: `12,010 / 3,200 = 3.753125` suspected-under-investigation records per confirmed case and `773 / 3,200 = 0.2415625` in isolation per confirmed case.  These are directionally adverse for confirmed-case capture and support a low case-reporting centre plus a broad lower tail.  They are not added to the true case total: no source gives their positivity, final disposition, or person-level duplication.  The final row's cumulative suspected cases is 340, and its suspected-deaths cell is empty; the metadata identifies the last suspected-death observation as 91 on 2026-07-11.  Neither is a current community-death measure and neither is used as a current missed-death count.

There is no current community-death share, unsafe-burial indicator, contact-follow-up measure, test turnaround/backlog, care-seeking/distrust measure, abscondment measure, or insecurity/M23 access measure in the read DRC files.  Those missing signals prevent a more precise death estimate and widen the tails; they do not justify an invented directional numeric correction.  In the absence of evidence that deaths are as incompletely detected as nonfatal cases, the death distribution is centred at higher reporting than the case distribution, while retaining material uncertainty for deaths outside the formal system.

### Uganda, anchor 2026-07-21

The final dashboard snapshot reports `C = 20`, `D = 2`, 5 local cases, 15 imported cases, 18 recoveries, zero current admissions, 831 contacts listed all time, 821 contacts completing 21-day follow-up, 604 total alerts, 594 verified alerts, and 2,482 persons tested.  Hand calculations are: reported fatality ratio `2 / 20 = 0.100`, or 10.0%; contact completion `821 / 831 = 0.987966...`, or 98.8%; alert verification `594 / 604 = 0.983444...`, or 98.3%; and tests per alert `2,482 / 604 = 4.10927...`.  Again, no repository expected-CFR benchmark exists, so the 10.0% ratio does not calibrate ascertainment.

The very high recorded completion/verification fractions and testing volume point toward high case capture compared with DRC.  They support a high reporting-rate centre but cannot rule out infections that never became listed contacts or alerts, so they do not support a value of 1.0.  Death capture is similarly supported, but only two reported deaths and no repository community-death/unsafe-burial evidence leave a deliberately broad lower-reporting tail.  `active_contacts_under_follow_up = 0` is compatible with completed follow-up, not proof of no historical undercount.

## Distribution combination and arithmetic

I combined the signals as structured five-number judgements for reporting rate `r = reported / true`, listed in percentile order `[p05, p25, p50, p75, p95]`.  This is not a fitted model: the DRC adverse case signal is the large unconfirmed-investigation burden, Uganda's favourable signals are the three surveillance-coverage measures above, and absent qualitative evidence widens rather than shifts the distributions.

* DRC cases: `[0.250, 0.400, 0.550, 0.700, 0.850]`.  The `3.753` investigation-to-confirmed ratio drives the 0.550 median and 0.250 lower tail.
* DRC deaths: `[0.400, 0.550, 0.700, 0.820, 0.920]`.  No current community-death observation exists, so its 0.700 centre is a cautious higher-capture judgement, not a claim of complete death reporting.
* Uganda cases: `[0.750, 0.860, 0.920, 0.960, 0.985]`.  The 98.8% contact completion, 98.3% alert verification, and 4.109 tests/alert support the high centre; the lower tail covers cases outside those pathways.
* Uganda deaths: `[0.720, 0.860, 0.950, 0.980, 0.995]`.  The same surveillance evidence raises its centre, while the denominator of two deaths and absence of community-death evidence widen its lower tail.

For coherent output transformations, an underreporting-rate quantile is `u_q = 1 - r_(1-q)` and an underreporting-factor quantile is `f_q = 1 / r_(1-q)`.  For example, the DRC-case median is `u_50 = 1 - 0.550 = 0.450` and `f_50 = 1 / 0.550 = 1.81818...`, written as 0.450 and 1.82.  Its factor 90% interval is `[1 / 0.850, 1 / 0.250] = [1.17647..., 4.00000]`, written as [1.18, 4.00].  The same tail reversal was applied to every country and metric before display rounding.

For context only, median implied true totals are DRC cases `3,200 / 0.550 = 5,818.18...` (about 5,818), DRC deaths `1,405 / 0.700 = 2,007.14...` (about 2,007), Uganda cases `20 / 0.920 = 21.739...` (about 22), and Uganda deaths `2 / 0.950 = 2.105...` (about 2.1).  These are explanatory, not count forecasts.

## Self-check

`forecasts/underreporting/2026-07-28.csv` has the specified header and 12 rows: six for each country (three quantities by two metrics).  All reporting-rate values are in `(0,1]`, all underreporting-rate values are in `[0,1)`, and all factors are at least 1.  After tail reversal and within the required display rounding, each row set satisfies `u = 1 - r` and `f = 1 / r` at its median and interval bounds; the intervals obey `lo90 <= lo50 <= median <= hi50 <= hi90`.  Rates are displayed to three decimals and factors to two decimals; country and case/death differences follow the evidence described above.
