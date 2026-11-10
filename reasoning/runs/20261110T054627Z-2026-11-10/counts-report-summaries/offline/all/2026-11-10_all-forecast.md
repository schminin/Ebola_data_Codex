# DRC Bundibugyo Ebola: reconciled population-level forecast

This is the complete offline forecast set issued on 2026-11-10. It estimates reported confirmed DRC counts, turning points in the reported series, cross-border reporting events, present permanent underreporting, and recoverable recent-week reporting delay. It is a non-actionable population-level artifact. I used only the repository's surveillance series and high-level epidemiological summaries; operational laboratory, diagnostic, pathogen-handling, clinical-treatment, dose/regimen, and protocol material was not used or reproduced.

## Evidence read and cutoff

The frozen information cutoff is `2026-11-10T06:09:12Z`. I read and reused:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The processed national table is the reference for every DRC count in the outputs. The metadata cache describes an earlier latest source date, but the table itself contains the later 2026-11-07 row and is therefore used directly.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, used only as cross-border precedent.
- `data/context-summaries/context_summary.json` and `data/context-summaries/context_run_2026-09-26.json`, including the latest report histories through 2026-11-08.
- `data/spread-summaries/spread_summary.json` and `data/spread-summaries/run_output_2026-09-28.json` for high-level spread and cross-border context.
- `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`, including high-level movement/control, vaccination, free-care, and medicine-supply status.
- The prior same-setting forecast `reasoning/2026-11-03_all-forecast.md` and its five CSVs under `prior_forecasts/all/`.

Safe high-level evidence used in the judgment is mixed. The DRC series shows a recent endpoint slowdown, but the summaries report missing or delayed laboratory workload in Bas-Uele, persistent access and workforce constraints, community resistance in some areas, and security-related disruption. The summaries also record free-care and medicine deployment in Ituri, a second vaccination wave in Tshopo with incomplete/declining reporting, and movement/quarantine measures relevant to regional spread; no validated national effect size is supplied for any intervention. Those observations support both intervention-compatible plateau/decline paths and rebound paths, so no deterministic pharmaceutical or NPI multiplier was applied.

The Uganda case file ends 2026-07-28 at 20 cumulative confirmed cases. Its numerical snapshot records 15 imported cases, 5 local cases, and 2 cumulative deaths. This is used as importation precedent only, not as a DRC count.

## Shared frame

- `forecast_date = 2026-11-10`.
- Information cutoff: `2026-11-10T06:09:12Z`.
- DRC is the forecast country for the DRC count, turning-point, underreporting, and late-reporting files.
- `anchor_date = 2026-11-07`, the latest table date on or before cutoff with both cumulative confirmed series present.
- Anchor confirmed cases: `10,920`; anchor confirmed deaths: `5,323`.
- `current_week_ending = 2026-11-08`, the latest Sunday on or before forecast date.

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-11-15 | 8 |
| +2 | 2026-11-22 | 15 |
| +3 | 2026-11-29 | 22 |
| +4 | 2026-12-06 | 29 |

The land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. `ANY_NEIGHBOUR` is the union event across these nine countries.

## Current dynamics and comparison with the prior forecast

Hand differences from the DRC processed table are:

| endpoint window | cases | deaths | arithmetic |
|---|---:|---:|---|
| 2026-10-10 to 2026-10-17 | 9,455 - 8,978 = 477 | 4,561 - 4,336 = 225 | complete weekly endpoint difference |
| 2026-10-17 to 2026-10-24 | 9,964 - 9,455 = 509 | 4,841 - 4,561 = 280 | complete weekly endpoint difference |
| 2026-10-24 to 2026-10-31 | 10,467 - 9,964 = 503 | 5,103 - 4,841 = 262 | complete weekly endpoint difference |
| 2026-10-31 to 2026-11-07 | 10,920 - 10,467 = 453 | 5,323 - 5,103 = 220 | latest endpoint difference |

Thus the latest case weekly ratio is `453/503 = 0.90` and the latest death ratio is `220/262 = 0.84`. These are confirmation-date endpoint proxies, not Rt estimates: no serial interval is in the repository, the table has missing rows on some dates, and reporting/backfill can move both endpoints. The latest available seven-day changes are lower than the two preceding weeks, but the latest week is not fully observed by symptom/onset date and includes reporting irregularity. The reported cumulative death-to-case ratio is `5,323/10,920 = 0.488`; it is not an outcome-fatality estimate because case and death ascertainment and delays differ.

The prior forecast was anchored at 2026-10-31 with 10,467 cases and 5,103 deaths. By 2026-11-07, the observed increases were 453 cases and 220 deaths, below the prior +1 medians of 580 and 300 but compatible with the prior broad intervals. Relative to that forecast, this run lowers the central reported-count paths, retains broad upper tails for backlog/rebound, increases the current-week late-reporting median because the current week ends on 2026-11-08 while the table stops on 2026-11-07, lowers reporting-rate medians from 0.410 to 0.400 for cases and from 0.530 to 0.520 for deaths, and lowers `ANY_NEIGHBOUR` imported/local +1 probabilities from 0.520/0.190 to 0.500/0.170. The changes respond to the observed endpoint slowdown and the new access/laboratory/workforce evidence; they do not treat the missing days as evidence of eradication.

## One shared scenario frame

I used one hand-built ensemble of 100 equal-weight population-level scenarios. Each scenario carries reported new cases and deaths, a shared current-regime state, a stable permanent ascertainment state, a recoverable-delay state for the 2026-11-02 through 2026-11-08 cohort, and a shared border-pressure state. The displayed interval columns are the 5th, 10th, 15th, 20th, 25th, 30th, 35th, 40th, 45th, 50th, 55th, 60th, 65th, 70th, 75th, 80th, 85th, 90th, and 95th percentiles, in the CSV order `lo90` through `hi90`.

The scenario states are: continued near-current trend; intervention-compatible plateau; peak followed by decline; and rebound/reacceleration. The recent endpoint ratios give more weight to plateau/decline than the prior run, while the documented access, resistance, and pending-workload problems preserve the upper rebound tail. Pharmaceutical and other interventions are therefore represented as probability-weighted plateau/decline states, not assumed absent and not assigned an unsupported fixed effect size. Permanent ascertainment is held stable through the four-week count window; the underreporting nowcast changes the interpretation of reported counts but is not multiplied into them.

## Numbers: reported confirmed counts

The exact percentile vectors are the rows in `forecasts/all/numbers/2026-11-10.csv`. The +1 cumulative rows are hand additions of the anchors to the corresponding +1 new vectors. Examples:

- cases: `10,920 + 500 = 11,420` at the median, `10,920 + 250 = 11,170` at lo90, and `10,920 + 1,500 = 12,420` at hi90;
- deaths: `5,323 + 280 = 5,603` at the median, `5,323 + 130 = 5,453` at lo90, and `5,323 + 930 = 6,253` at hi90.

For +2 to +4, cumulative values are taken from the same-path joint scenarios rather than adding independently selected marginal quantiles. This is why, for example, the case +2 median is 11,620 and not `11,420 + 440`: quantiles do not add. Cumulative values are at least their anchor and non-decreasing at each displayed percentile. Cases' cumulative median is 11,420, 11,620, 11,780, 11,950 across +1 to +4; deaths' is 5,603, 5,673, 5,818, 5,898. Cases' cumulative lo90-to-hi90 width grows from `12,420 - 11,170 = 1,250` at +1 to `14,800 - 11,590 = 3,210` at +4. Deaths' width grows from `6,253 - 5,453 = 800` to `6,763 - 5,628 = 1,135` at +4; the wider count tails reflect accumulated regime, backlog, and access uncertainty, not a deterministic acceleration.

The recent dip is read as partly real and partly reporting-sensitive. Late reports that arrive inside the horizon are already part of the reported-count paths; the upper portions of the +1 and +2 vectors include those arrivals. The stable-ascertainment assumption prevents permanent underreporting from being double-counted in the reported totals.

## Turning points

Turning points classify new reported cases and new reported deaths on each scenario path, never the cumulative series. A path that rises and returns near its starting level is classified as plateau; an up-then-down path is peak decline. The path weights, rounded to two decimals, are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .38 | .25 | .20 | .17 | .62 |
| cases | +2 | .36 | .27 | .22 | .15 | .64 |
| cases | +3 | .35 | .29 | .23 | .13 | .65 |
| cases | +4 | .34 | .30 | .24 | .12 | .66 |
| deaths | +1 | .42 | .22 | .20 | .16 | .58 |
| deaths | +2 | .40 | .24 | .21 | .15 | .60 |
| deaths | +3 | .39 | .25 | .22 | .14 | .61 |
| deaths | +4 | .38 | .26 | .23 | .13 | .62 |

For example, cases +2 has `.27 + .22 + .15 = .64` and `.36 + .64 = 1.00`; deaths +4 has `.26 + .23 + .13 = .62` and `.38 + .62 = 1.00`. These are sums of scenario weights from the same new-count distribution used in Numbers, not classifications of the median. They need not be monotone because they are endpoint regime probabilities. Cases have a slightly higher rebound tail than deaths because the case series is more exposed to confirmation backlog; deaths have a somewhat higher continued-trend mass because the death endpoint still follows the preceding case burden with a lag.

## Spillover

The exact 80 rows are in `forecasts/all/spread/2026-11-10.csv`. I used a cumulative-hazard judgment: Uganda is highest because the repository's Uganda snapshot documents 15 imported and 5 local confirmed cases in this outbreak; Rwanda, South Sudan, Burundi, and Tanzania follow because of eastern/northern movement corridors and proximity; Central African Republic is elevated on the northern corridor; Republic of the Congo is lower; Angola and Zambia are lowest in this four-week window. The DRC recent plateau/decline lowers every value relative to the prior run, but the active national count and access constraints prevent near-zero probabilities.

The neighbour-level imported/local vectors (horizon order +1,+2,+3,+4) are:

| neighbour | imported | local |
|---|---|---|
| Angola | .025,.050,.085,.120 | .003,.008,.014,.022 |
| Burundi | .100,.180,.270,.350 | .016,.035,.063,.095 |
| Central African Republic | .130,.230,.340,.440 | .022,.048,.080,.118 |
| Republic of the Congo | .035,.070,.115,.160 | .004,.011,.020,.032 |
| Rwanda | .150,.260,.370,.470 | .028,.058,.100,.145 |
| South Sudan | .140,.250,.360,.470 | .024,.058,.103,.155 |
| Tanzania | .080,.150,.230,.310 | .012,.028,.050,.078 |
| Uganda | .300,.480,.630,.750 | .085,.155,.235,.325 |
| Zambia | .025,.050,.085,.120 | .003,.008,.014,.022 |
| ANY_NEIGHBOUR | .500,.650,.790,.880 | .170,.280,.400,.500 |

`local_transmission` is below `imported_case` for every neighbour and horizon. For `ANY_NEIGHBOUR`, I assume positive dependence through shared DRC intensity and movement conditions but not perfect dependence: the union probability is a calibrated value between the largest neighbour probability and the sum of neighbour probabilities. For example, imported +1 has maximum .300 and sum well above .500, so .500 satisfies `max_i p_i <= ANY <= min(1,sum_i p_i)`; local +4 has maximum .325 and union .500, also within bounds. Probabilities are cumulative and non-decreasing by horizon. Preparedness differences are only partially assessable from the repository, so they are included as broad judgment uncertainty rather than as country-specific operational claims.

## Underreporting nowcast

This file concerns reports that never arrive as confirmed by the anchor, not reports still pending. I triangulated the national reported death-to-case ratio (`5,323/10,920 = .488`), the latest weekly ratio (`220/453 = .486`), the fact that death reporting and case reporting have different delays, high alert volumes with uneven investigation/reporting, community resistance and care-access gaps, and recent laboratory/workforce constraints. The repository does not provide a complete onset-linked line list, a validated expected CFR, a national community-death fraction, or a complete contact-follow-up denominator; those signals could not be directly quantified. Recent harmonisation and pending-workload evidence also means the current reported ratio is not treated as a complete outcome ratio.

The single reporting-rate distributions used were:

- cases: `0.170,0.210,0.260,0.300,0.340,0.360,0.380,0.390,0.395,0.400,0.410,0.425,0.445,0.475,0.515,0.565,0.625,0.700,0.780`;
- deaths: `0.230,0.280,0.320,0.370,0.410,0.450,0.480,0.500,0.515,0.520,0.530,0.550,0.570,0.600,0.640,0.680,0.730,0.780,0.840`.

Underreporting-rate values are the pointwise transform `1 - reporting_rate` with percentile order reversed; factor values are `1/reporting_rate`, also with the bound order reversed. Thus, for cases, the median transforms as `.400 -> .600 -> 2.50`; for deaths, `.520 -> .480 -> 1.92`. The full transformed vectors, with the exact output rounding, are in the CSV. The lower case reporting rate reflects harder case ascertainment under access and testing gaps; deaths receive a different distribution because death recognition/reporting follows a different process and recent death backfill is visible in the series.

## Late reporting: recent-week backfill

The cohort is the seven days ending 2026-11-08, by symptom onset for cases and date of death for deaths. The count table has no 2026-11-08 row and has an earlier 2026-11-02 gap, while the summaries document a Buta laboratory generator failure and incomplete reporting. I therefore increased the right-truncation uncertainty relative to the prior week. This section excludes never-reported events; those remain in Underreporting.

For cases, the median fractions are: unreported at week end `.420`; late reports in weeks +1,+2,+3,+4 `.070,.060,.050,.055`; still unreported after +1,+2,+3,+4 `.350,.290,.240,.185`. For deaths, the corresponding medians are `.440`; `.090,.050,.035,.035`; and `.350,.300,.265,.230`. The percentile rows in the CSV were built from the same scenario partition. At each scenario, the identity is exact:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`;

`still_unreported_+k = unreported_this_week - sum(late_report_+j, j <= k)`.

For example, the case median has `.420 = .070 + .060 + .050 + .055 + .185`, and its still-unreported sequence is `.420-.070=.350`, then `.350-.060=.290`, then `.290-.050=.240`, then `.240-.055=.185`. Deaths similarly give `.440 = .090+.050+.035+.035+.230`. Every displayed still-unreported vector is non-increasing across +1 to +4 and is no larger than the current-week unreported fraction. The remaining uncertainty is mostly right truncation and delay-shape uncertainty; a full onset-to-confirmation line list and complete laboratory turnaround distribution were not available.

## Cross-deliverable coherence

1. **Numbers and turning points:** both use the same 100-path new-count ensemble. The turning-point values are path-weight sums, so each row satisfies `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`.
2. **Numbers and underreporting:** Numbers are reported confirmed counts. Stable permanent ascertainment is assumed over the four-week window, so the nowcast is not used to inflate the reported-count forecast. The distinct case/death reporting-rate distributions preserve their different ascertainment processes.
3. **Late reporting and underreporting:** permanent non-reporting and recoverable delay partition the missing reports. Under the stated matching-ascertainment assumption, the implied share of a current-week true cohort reported by +k is `reporting_rate * (1 - still_unreported_+k)`. At medians this is cases `.400*(1-.350)=.260` at +1 and `.400*(1-.185)=.326` at +4; deaths `.520*(1-.350)=.338` at +1 and `.520*(1-.230)=.400` at +4. These are plausible because they are below one, rise with backfill, and leave permanent underreporting outside the recoverable delay partition.
4. **Late reporting and Numbers:** late reports arriving in +1 through +4 are included in the reported new-count scenarios, especially their upper tails. The current observed dip is therefore not interpreted as a final incidence decline until the right-truncated cohort backfills.
5. **Spillover and the DRC trajectory:** spillover uses the same 2026-11-07 active DRC anchor and the same near-plateau/decline versus rebound mixture. Border probabilities are highest on the eastern/northern corridors, with Uganda's recorded imported/local precedent and Rwanda/Burundi/South Sudan/Tanzania proximity increasing their values; lower-pressure borders receive lower values. The national slowdown lowers, but does not remove, the spillover hazard.

## Self-check

- Numbers: 16 data rows; +1 cumulative equals anchor plus +1 new at every percentile; all cumulative rows are at least the anchor and non-decreasing across horizons; all intervals are ordered.
- Turning points: 40 data rows; regimes are based on new cases/deaths, not cumulative counts; complement and partition identities hold to the written two-decimal precision.
- Spillover: 80 data rows; all probabilities are cumulative/non-decreasing; local is no greater than imported; the stated `ANY_NEIGHBOUR` values obey the union bounds.
- Underreporting: 6 data rows; rates and factors are monotone transforms of one reporting-rate distribution, with the required bound reversal.
- Late reporting: 18 data rows; the scenario identities above hold, and still-unreported fractions are non-increasing by horizon and bounded by the horizon-0 fraction.
- All five files carry the identical forecast date and anchor date; the files with horizons carry the identical days-from-anchor and horizon dates; the late-reporting file additionally carries the shared current week ending and matching week-ending dates.

## Output paths and concise summary

- [numbers CSV](/work/forecasts/all/numbers/2026-11-10.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/2026-11-10.csv)
- [spillover CSV](/work/forecasts/all/spread/2026-11-10.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/2026-11-10.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-11-10.csv)

The anchor is 2026-11-07 at 10,920 confirmed cases and 5,323 confirmed deaths. The central reported paths are near-plateau to gently declining, with substantial upper-tail probability for rebound and backlog-driven increases. Permanent underreporting is substantial, with median reporting rates of 0.400 for cases and 0.520 for deaths, while the current week has larger recoverable delay because it is right-truncated. Uganda is the highest spillover concern in this set, but union risk remains spread across the eastern and northern neighbours. The five artifacts use one shared frame and scenario logic and are mutually coherent under the stated stable-ascertainment, delay-partition, and partial-dependence assumptions.
