# 2026 Bundibugyo outbreak: complete DRC forecast set

Issue time: **2026-10-06T14:39:38Z**  
Forecast date: **2026-10-06**  
Forecast country: **DRC only**  
Final generated stem: **2026-10-06_full_v4**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts, turning-point probabilities, cross-border event probabilities, present-state reporting completeness, and recoverable reporting delays. I used no operational biological or clinical protocol information.

## Output files and reproducibility

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-06_full_v4.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-10-06_full_v4.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-06_full_v4.csv)
- [Present-state underreporting CSV](/work/forecasts/all/underreporting/2026-10-06_full_v4.csv)
- [Recent-week late-reporting CSV](/work/forecasts/all/future_underreporting/2026-10-06_full_v4.csv)

The runtime contract is implemented in [generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py). It uses Python's standard library, seed `20261006`, and 24,000 paths. It reads the repository series, constructs one shared frame, simulates one joint path set, and derives all five deliverables from those paths. The structural and coherence checks are in [validate_all_forecasts.py](/work/reasoning/code/validate_all_forecasts.py); the final run passed all checks. `_v4` is used because three earlier same-date generations were retained as versioned reruns; v4 is the corrected final set.

## Evidence and source discipline

Current-outbreak numbers were taken only from the repository:

- DRC cumulative confirmed cases and deaths: [DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv). The newest nonmissing values on or before the cutoff are 8,442 cases and 4,080 deaths on 2026-10-02. The local [metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) records the INSP provenance; the repository series remains the reference when other sources disagree.
- Uganda's May--July 2026 outbreak precedent: [numerical_data_uganda_cases.csv](/work/data/processed/uganda/numerical_data_uganda_cases.csv) and [numerical_data_uganda_numerical_values.csv](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv), which record 20 confirmed cases and 2 deaths, including 15 imported and 5 local cases in the numerical snapshot. Uganda is used only for the spillover context, not as a forecast country.
- Qualitative signals were loaded once from the newest repository summaries under [context-summaries](/work/data/context-summaries/), [spread-summaries](/work/data/spread-summaries/), [npi-summaries](/work/data/npi-summaries/), [pharma-summaries](/work/data/pharma-summaries/), and [web_research](/work/data/web_research/). Safe high-level signals include geographically heterogeneous transmission, access and security constraints, incomplete community visibility, some response improvements, and reporting/backlog caveats.
- Mobility was used only as a relative corridor signal from [README_bdbv2026_mobility_data.md](/work/data/processed/README_bdbv2026_mobility_data.md) and the processed files below [bdbv2026_mobility_data](/work/data/raw/bdbv2026_mobility_data/). The cross-border extract is static and partial, with seven DRC--Uganda points of entry and 30,500 mean weekly passengers; it is not treated as a current time series. Provenance is the [Imperial College MRC GIDA report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/), 2026-05-18.

Bounded external context used only for public-health forecasting methods and high-level epidemiology:

- [ECDC modelling-evidence overview](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread), published 2026-06-17: multiple modelling groups found that true burden can exceed reported burden. I use this to widen the reporting-rate distribution, not to copy a count or multiplier.
- [CDC Behind the Model: Nowcasting](https://cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), accessed 2026-10-06, and [CDC MMWR nowcasting report](https://www.cdc.gov/mmwr/volumes/75/wr/mm7533a1.htm), published 2026-08-27: recent surveillance can be right-truncated and delay distributions require event-date/report-date histories. The DRC repository has no current line list with both dates, so the delay model below is structural rather than fitted.
- [WHO Disease Outbreak News DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612), published 2026-07-03: high-level DRC--Uganda linkage context. It is not used to replace repository counts.

No operational biological, laboratory, sample-processing, diagnostic, treatment, dose, or protocol material was searched for, transformed, or used.

## Shared frame

The latest date on or before the issue cutoff with either DRC confirmed cumulative series present is the anchor:

| Field | Value |
|---|---:|
| `forecast_date` | 2026-10-06 |
| information cutoff | 2026-10-06T14:39:38Z |
| `anchor_date` | 2026-10-02 |
| confirmed cases anchor | 8,442 |
| confirmed deaths anchor | 4,080 |
| `current_week_ending` | 2026-10-04 |
| forecast Sundays | 2026-10-11, 2026-10-18, 2026-10-25, 2026-11-01 |
| `days_from_anchor` | 9, 16, 23, 30 |

The land-border neighbour set is exactly **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. `ANY_NEIGHBOUR` is an additional union row, not a tenth country.

Recent report-date arithmetic from the repository is:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-09-28--2026-10-02, five observed days | 326 | 156 |

The latest five-day increments scale to 456.4 cases and 218.4 deaths per seven days, but are right-truncated because the current Sunday is 2026-10-04 and the repository ends at 2026-10-02. The smoothed report-rate baselines in code are `0.45*383 + 0.55*456.4 = 423.37` cases and `0.45*192 + 0.55*218.4 = 206.52` deaths per seven days. The anchor crude confirmed death-to-case ratio is `4080/8442 = 0.483`; this is a reported-surveillance ratio, not a clinical CFR.

## 1. Reported numbers

The [numbers CSV](/work/forecasts/all/numbers/2026-10-06_full_v4.csv) has 16 rows. Each path draws a metric-specific dynamic mode, a shared national shock, weekly rate innovations, and overdispersed integer report counts. The first interval is nine days, so its median is intentionally larger than the later seven-day increments. A current-cohort recoverable-backlog component is generated from the same late-reporting draw used in section 5 and added to the corresponding future intervals; it is not an underreporting multiplier.

Named dynamic parameters are in the generator: mode weights are cases `(0.45, 0.22, 0.23, 0.10)` and deaths `(0.40, 0.25, 0.23, 0.12)` for continued trend, reacceleration, plateau, and peak decline. The mode log-rate slopes, common-shock SD `0.10`, trend-noise SD `0.075`, and negative-binomial shape `12` are explicit in the code. Count draws are non-negative integers. For every path, `cumulative[k] = anchor + sum(new[0:k+1])`; quantiles are calculated after this pathwise construction, not by adding marginal quantiles.

Representative medians and central 90% intervals are:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases new | 624 (313--1,021) | 471 (230--810) | 435 (208--785) | 409 (192--782) |
| cases cumulative | 9,066 (8,755--9,463) | 9,543 (9,114--10,121) | 9,986 (9,440--10,763) | 10,402 (9,742--11,409) |
| deaths new | 314 (155--517) | 243 (117--421) | 225 (107--408) | 209 (96--397) |
| deaths cumulative | 4,394 (4,235--4,597) | 4,641 (4,418--4,941) | 4,872 (4,588--5,267) | 5,085 (4,740--5,595) |

For example, the displayed +1 cumulative medians are exactly `8442+624=9066` and `4080+314=4394`, and the +4 medians result from the pathwise cumulative sums. New-count uncertainty is widest in the nine-day bridge because it includes the longer interval and recoverable backlog. Cumulative intervals widen across horizons because they accumulate correlated count uncertainty, even though the median weekly increment declines.

The reported death/case relationship is kept coherent: the smoothed baseline ratio is `206.52/423.37 = 0.488`, while the new-count medians are about `314/624 = 0.503` at +1 and `209/409 = 0.511` at +4. This is a surveillance-series relationship, not an inference about biological severity.

## 2. Turning points

The [turning-points CSV](/work/forecasts/all/turning_points/2026-10-06_full_v4.csv) has 40 rows and is derived from the exact new-count paths used for Numbers. It never classifies cumulative counts. The current comparator is the latest provisional seven-day-equivalent report rate, 456.4 cases and 218.4 deaths. The recent complete-week ratios imply descriptive report-rate halving times of about 23 days for cases (`7*ln(2)/abs(ln(475/586))`) and 24 days for deaths (`7*ln(2)/abs(ln(222/284))`); these are not fitted biological doubling times or an Rt estimate. The latest partial-week increase is treated as a noisy right-truncated signal.

For each path and horizon, the +1 count is normalized from nine to seven days. `plateau` means endpoint log-rate within `+/-0.08` of the current comparator. A higher endpoint is `reacceleration`; a lower endpoint after a prior path maximum above the same band is `peak_decline`; other lower endpoints are `continued_trend`. Thus the labels are endpoint/net labels: an up-then-down path is peak decline, not reacceleration. Probabilities are path proportions, rounded to two decimals after constructing the mutually exclusive labels.

| Metric/horizon | continued trend | reacceleration | plateau | peak decline | any substantial change |
|---|---:|---:|---:|---:|---:|
| cases +1 | .34 | .48 | .18 | .00 | .66 |
| cases +2 | .23 | .45 | .17 | .15 | .77 |
| cases +3 | .23 | .37 | .16 | .24 | .77 |
| cases +4 | .25 | .31 | .15 | .29 | .75 |
| deaths +1 | .29 | .54 | .17 | .00 | .71 |
| deaths +2 | .17 | .53 | .16 | .14 | .83 |
| deaths +3 | .18 | .45 | .16 | .21 | .82 |
| deaths +4 | .20 | .38 | .16 | .26 | .80 |

The path sums enforce `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` in the displayed file. The non-monotonicity requirement is respected conceptually because these are point-in-time regime probabilities, not cumulative event probabilities.

## 3. Cross-border spillover

The [spillover CSV](/work/forecasts/all/spread/2026-10-06_full_v4.csv) defines `imported_case` exactly as requested: at least one new officially confirmed BDBV case of any origin in the neighbour after the cutoff and by the horizon, including countries that had prior cases. `local_transmission` is a confirmed case acquired within the neighbour during that same window. The model uses the same simulated DRC case trajectory as Numbers, with named +4 imported-event priors and conditional local-transmission probabilities in the generator.

The +4 imported priors are Angola .009, Burundi .065, Central African Republic .028, Republic of the Congo .018, Rwanda .075, South Sudan .100, Tanzania .055, Uganda .120, and Zambia .014. They are structural judgements based on border proximity to the active eastern DRC areas, the repository's Uganda May--July precedent, the partial cross-border and short-trip mobility signals, and uneven preparedness/access information. Current neighbour-specific, time-aligned surveillance and readiness were not available in a comparable form and could not be assessed directly. Uganda is highest because the repository records the realized DRC-linked outbreak precedent and substantial eastern-corridor exposure; South Sudan is next because the qualitative spread material places activity near the north-eastern corridor. Rwanda, Burundi, and Tanzania retain material eastern risk; western and south-western neighbours are lower because the available active-transmission summaries are less proximate.

The cumulative `ANY_NEIGHBOUR` probabilities are:

| Horizon | imported case | local transmission |
|---|---:|---:|
| +1 | .143 | .036 |
| +2 | .242 | .062 |
| +3 | .324 | .087 |
| +4 | .398 | .110 |

The dependence assumption is conditional independence across neighbour reporting systems given the shared DRC trajectory, with common dependence retained through the simulated DRC path. The union is evaluated pathwise as “any neighbour,” not by summing marginals. At +4, imported risk satisfies `max_i p_i=.121 <= .398 <= sum_i p_i=.488`; local risk satisfies `.036 <= .110 <= .115`. Local risk is generated only after an importation and is therefore no greater than imported risk for every neighbour and horizon.

## 4. Present-state underreporting

The [underreporting CSV](/work/forecasts/all/underreporting/2026-10-06_full_v4.csv) represents never-confirmed true events up to the anchor; pending reports are excluded and handled in section 5. The generator samples one reporting-rate draw per path: Beta `(7,14)` for cases and Beta `(6,16)` for deaths. These broad distributions are judgemental, not fitted line-list estimates. They combine the ECDC modelling signal that true burden can exceed reported burden with repository evidence of community/access gaps, suspected cases not resolving into confirmed reports, incomplete contact-follow-up visibility, and reporting/backlog disruption. The higher death underreporting is a conservative visibility judgement because community deaths and date-of-death ascertainment were less directly observable.

The medians and central 90% ranges are:

| Metric | reporting rate | underreporting rate | underreporting factor |
|---|---:|---:|---:|
| cases | .328 (.176--.507) | .672 (.493--.824) | 3.05 (1.97--5.67) |
| deaths | .266 (.131--.437) | .734 (.563--.869) | 3.76 (2.29--7.64) |

All three quantities come from the same reporting-rate paths: `underreporting_rate=1-reporting_rate` and `underreporting_factor=1/reporting_rate`; decreasing-transform bounds are reversed before quantile display. The observed anchor ratio `4080/8442=.483` is not used as a clinical CFR because it mixes timing, ascertainment, and geography. I could not separately assess a complete community-death denominator, a current suspected-case testing denominator, or a stable contact-follow-up denominator.

## 5. Recent-week late reporting

The [future-underreporting CSV](/work/forecasts/all/future_underreporting/2026-10-06_full_v4.csv) covers the cohort ending **2026-10-04**. Because the repository is observed only through 2026-10-02, the cohort is right-truncated by at least two calendar days. Cases use Beta `(7,14)` and deaths Beta `(7,10)` for the fraction of eventually confirmed cohort events not yet reported at the week ending; Dirichlet arrival shares then allocate that recoverable fraction over +1, +2, +3, +4, and after +4. Deaths have a heavier tail. No current onset/death-date line list was available, so this is a structural delay scenario rather than an empirically fitted delay curve.

Median fractions are:

| Metric | unreported at current week end | late +1 | late +2 | late +3 | late +4 | still unreported +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cases | .329 | .152 | .087 | .038 | .010 | .164 | .066 | .018 | .001 |
| deaths | .408 | .152 | .110 | .061 | .025 | .239 | .113 | .040 | .006 |

On every simulated path, `unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4`, and `still_+k = unreported_this_week - sum(late_+j, j<=k)`. The identities are exact before marginal quantiles and rounding; displayed medians need not add because quantiles are not additive. Using the section-4 median reporting rates, the implied share of all true cohort events reported by +1 through +4 is approximately cases `.328*(1-.164,.066,.018,.001) = (.274,.306,.322,.328)` and deaths `.266*(1-.239,.113,.040,.006) = (.202,.236,.255,.264)`. These are plausible under the explicit separation between permanent non-reporting and recoverable delay. I could not assess the actual onset/death-to-report delay distribution, the final cohort size by onset/death date, or whether the missing 2026-10-03--04 information would be routine reports or a backlog update.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Turning-point labels are sums of path weights from the exact new-count paths behind Numbers; no median-only classification is used. The regimes therefore include reporting artifacts and are allowed to be non-monotone over horizons.
2. **Numbers ↔ underreporting.** Numbers are reported confirmed counts. Permanent ascertainment is held stable over the forecast window; it is not used to inflate projected reported counts. Only dynamic mode uncertainty and recoverable backlog affect the count paths. The separate case/death reporting distributions are reflected in the underreporting artifact, while the reported death increments remain near one-half of case increments.
3. **Late reporting ↔ underreporting.** The partitions are disjoint: section 4 is the never-confirmed share, and section 5 is the delay among reports that eventually arrive. The implied reported-by-+k fractions above are the required `reporting_rate*(1-still_unreported_+k)` transform.
4. **Late reporting ↔ Numbers.** The same current-cohort delay draw supplies the backlog component in the numbers paths. The +1 number interval is a nine-day bridge and includes recoverable arrivals; a provisional dip in the latest report-date series is therefore not treated as proof of a transmission peak.
5. **Spillover ↔ the rest.** Spillover hazards use each path's DRC case-rate trajectory, so a rebound path increases its border hazard and a declining path reduces it. The largest risks remain Uganda and South Sudan, matching the eastern hotspot and repository mobility/precedent evidence; aggregate union probabilities are pathwise and satisfy the requested bounds.
6. **Intervention effects.** Repository pharmaceutical summaries do not support a quantified in-window causal multiplier that can be safely or defensibly applied here. Other response effects are not excluded: they are represented by the continued-trend, plateau, reacceleration, and peak-decline mixture, with uncertainty widened for uneven access and response coverage rather than imposing a step change.

## Previous forecast comparison

The mounted prior is [2026-09-29_all-forecast-full.md](/work/reasoning/2026-09-29_all-forecast-full.md), with prior CSVs under [prior_forecasts](/work/prior_forecasts/). The prior +1 median for the period ending 2026-10-04 was 496 cases and 240 deaths; the new repository series had added 326 cases and 156 deaths by 2026-10-02, so it was below that prior median but still incomplete by at least two days. This is not a strict score because the observation and forecast windows do not share an endpoint. The new run moves the anchor to 2026-10-02, uses a nine-day +1 bridge, retains broad uncertainty, raises the case reporting-rate median from the prior 0.294 to 0.328 based on continued repository reporting plus the same qualitative evidence, and keeps the death reporting-rate median near the prior 0.266. The prior +4 `ANY_NEIGHBOUR` risks (.413 imported, .115 local) and the new +4 values (.398, .110) are broadly consistent after shifting the horizon one week later; the small decrease reflects the down-weighted current DRC trajectory rather than a changed border definition.

## Final self-check and summary

The final files contain 16, 40, 80, 6, and 18 rows respectively. Headers match the requested schemas. Interval columns are ordered, numbers are nonnegative integers with cumulative monotonicity and +1 shift identities, turning-point partitions sum to one, spillover curves are cumulative with local risk no larger than importation and valid `ANY_NEIGHBOUR` bounds, underreporting quantities are coherent transforms, and late-reporting still-unreported fractions decline pathwise and in the displayed intervals. The shared anchor and horizon dates are identical wherever those fields are required.

In short, the repository shows a recent fall in complete-week reported activity but a right-truncated latest week, so the central forecast is a high +1 bridge followed by declining weekly reported increments with wide uncertainty. Turning-point paths put substantial mass on reacceleration and later peak-decline, reflecting the observed backlog ambiguity and geographic heterogeneity. Present-state ascertainment is estimated at about 0.328 for cases and 0.266 for deaths, with most uncertainty assigned to never-reported events rather than pending reports. Spillover is concentrated in Uganda and South Sudan, with any-neighbour imported-case risk 0.398 by 2026-11-01 and local-transmission risk 0.110. The five artifacts are mutually coherent because they share the same anchor, DRC trajectory, path construction, reporting partition, and cross-border dependence assumption.
