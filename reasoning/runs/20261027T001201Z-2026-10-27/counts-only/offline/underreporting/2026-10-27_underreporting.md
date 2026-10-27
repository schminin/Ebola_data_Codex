# DRC permanent-underreporting nowcast: 2026-10-27

Median permanent underreporting is 57.0% of true cases, with a central 90% interval of 17.0–84.0%, and 42.0% of true deaths, with a central 90% interval of 6.0–73.0%. The corresponding factors are 2.33 (1.20–6.25) and 1.72 (1.06–3.70). These are elicited uncertainty distributions. The available aggregate counts do not identify absolute reporting completeness, and the exact numerical centers remain prior-driven.

The target is DRC events through **2026-10-24**, cases by symptom onset and deaths by date of death. Reporting rate means the fraction of true events ever reported as confirmed, including confirmations after that date. The denominator includes events whether or not ever tested. Late reports are not permanent omissions; deaths that have not yet occurred are not through-anchor deaths. This is a present-state nowcast, without future horizons, count forecasts, regime forecasts, or spillover estimates.

## Evidence, cutoff, and reference counts

Files actually read for this estimate:

- `run-context.json`: forecast_date 2026-10-27; issue_time_utc 2026-10-27T00:39:54Z; offline, counts-only, underreporting task. `bundle-metadata.json` has the same frozen availability time. These agree with the supplied runtime contract.
- `data/processed/DRC_numerical_data_daily.csv`: reference for every surveillance count used below. Its last row is October 24, with **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. Thus both metrics have anchor_date 2026-10-24 and those respective anchors. The row also contains 2,670 recoveries and 1,008 suspected cases in isolation. No later observation is available in the series.
- `data/processed/DRC_numerical_data_daily_metadata.json`: provenance, fallback observations, and source conflicts. The October 24 fallback agrees with the reference anchors. Subsidiary confirmed-series endpoints are October 21; the combined CSV incorporates later observations. The top-level checked_at is July 17 and cannot establish October publication times.
- `data/processed/outdated_INSP_reports.csv`: source supersessions, most recently an October 4 replacement of an October 1 report. It supplies no quantitative revision estimate.
- `reasoning/2026-10-20_underreporting.md` and `prior_forecasts/underreporting/2026-10-20.csv`: latest mounted prior reasoning and forecast, discovered by listing the specified directories. These supply prior judgments, not independent measurements. Earlier files mentioned in that reasoning are not mounted and were not treated as separately verified sources.

Discovery under data found the DRC series, metadata, supersession log, and Uganda numerical files. No narrative ascertainment report or direct completeness study is available. Other-country observations are not used. All dated observations used precede the cutoff. Independent original publication timestamps cannot be recovered from this bundle; eligibility relies on the runtime's frozen-availability contract, corroborated by the two runtime files. No internet or operational biological or clinical material was used.

All calculations and numerical checks were performed by hand. Tools only listed, searched, read, and wrote files; no script or executable calculation produced forecast values or intermediate quantities. No same-date outputs existed, so no rerun suffix was required.

## Reassessment against the prior

The October 20 forecast anchored on October 18, with 9,552 confirmed cases and 4,602 confirmed deaths. Those observations remain the same in the current reference series. The new anchors add 9,964−9,552=412 cases and 4,841−4,602=239 deaths. The increment ratio is 239/412: 412×0.58=238.96, leaving 0.04, so approximately 0.580097. This is a ratio of reported increments, not a cohort CFR or an estimate of missed events. The increments may contain new events and late reports of earlier events; there is no event-date allocation.

The prior's reporting-rate medians were 0.430 for cases and 0.580 for deaths, with 90% intervals [0.160,0.830] and [0.270,0.940]. New observations give neither an independent true-event denominator nor eventual confirmation status for a fixed event cohort. Consequently the prior cannot be scored against observed completeness, and additional confirmed reports do not establish that its factors were correct or incorrect.

I update the anchor, CFR and pending-outcome diagnostics, contextual scaled totals, and source review. I retain the numerical distributions after reassessment: the observed changes below do not identify a signed or sized change in permanent ascertainment. This is a zero numerical update to uncertain prior judgments, not evidence that ascertainment is constant. There is no basis to narrow the intervals merely because another week of reports exists.

## Signal assessment and manual arithmetic

### Apparent CFR, expected fatality, and timing

Current apparent confirmed CFR is 4,841/9,964. Since 9,964×0.486=4,842.504, subtract 1.504/9,964, approximately 0.000150943: CFR is approximately **0.485849**, or **48.5849%**. At the prior anchor, 9,552×0.480=4,584.96, leaving 17.04; 4,602/9,552=0.480+17.04/9,552, approximately 0.481784 or 48.1784%. The change is approximately 48.5849−48.1784=**0.4065 percentage points**.

An apparent CFR above the true fatality proportion can indicate preferential omission of milder cases. However, no mounted source supplies a representative expected BDBV fatality proportion for this population. To show the scale of this uncertainty without inventing a benchmark, use hypothetical eventual fatality proportions of 0.30, 0.40, and 0.50, initially assuming mature outcomes and equal relative reporting timeliness. Then the implied case/death reporting-rate ratio is expected fatality divided by the observed CFR:

- 0.30×9,964/4,841=2,989.2/4,841, approximately 0.617. Check: 4,841×0.617=2,986.897, leaving 2.303, or approximately 0.000476 more.
- 0.40×9,964/4,841=3,985.6/4,841, approximately 0.823. Check: 4,841×0.823=3,984.143, leaving 1.457, or approximately 0.000301 more.
- 0.50×9,964/4,841=4,982/4,841=1+141/4,841, approximately 1.029.

These are sensitivity assumptions, not observed fatality estimates, historical claims, or fitted parameters. They permit materially different relative ascertainment, including a reversal at the upper scenario. CFR alone identifies neither absolute rate.

The aggregate difference between confirmed cases and recorded deaths plus recoveries is 9,964−4,841−2,670=2,453. Relative to cases this is 2,453/9,964=0.25−38/9,964, approximately **0.246186**, or **24.6186%**. It can reflect unresolved outcomes or incomplete outcome recording; it is not a verified unresolved cohort and is not a count of missing deaths. Deaths among recent cases that occur after the anchor must not be added to the current death target. Reports arriving later about earlier deaths belong in eventual reporting, not permanent loss.

Formally, let A_m be the reported anchor, E_m eventual confirmations of events through the anchor, T_m true through-anchor events, R_m=E_m/T_m, and a_m=A_m/E_m the reported-to-eventual fraction. Assuming the aggregate anchors can be aligned with these event cohorts, A_m=a_m R_m T_m. Write T_deaths/T_cases=q×pi, where pi is eventual fatality for the onset cohort and q its outcome-maturity fraction. Then:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither a_deaths/a_cases nor q is measured. At the selected rate medians and equal timeliness, the implied to-date true death/case ratio is 0.485849×0.430/0.580, approximately **0.3602**: 0.485849×43=20.891507, and dividing by 58 gives approximately 0.360198. An illustrative q=0.9 would give pi=0.360198/0.9, approximately 0.4002. This is a compatibility check, not an estimate of outcome delay or an added death correction.

Net effect: conditional support for considering missed milder cases, but no measured permanent-loss percentage. The small CFR change receives a zero-point update to the prior rate knots because timing and fatality uncertainty can explain it. These unresolved quantities retain broad uncertainty.

### Community mortality and unsafe burials

There is no community-death share or unsafe-burial measure in the permitted evidence. The most recent nonempty suspected-death entry is July 11: 91 suspected deaths alongside 702 confirmed deaths. The ratio 91/702=7/54 is approximately 0.129630, or 12.963%. This stale ratio is not a community-death share and has no established relationship to permanently unconfirmed true BDBV deaths. Some suspected events may have another cause or eventually be confirmed.

Unseen community deaths would lower death reporting, potentially substantially, but local magnitude cannot be estimated here. I apply no quantified adjustment from this proxy, do not assume that absent evidence means zero community loss, and retain the death distribution's low reporting tail of 0.270 at p05.

### Contact follow-up, suspected cases, and final confirmation

No contact-follow-up completion fraction, unlinked-case fraction, or final classification cohort is available. The share of true suspected cases never tested or never confirmed cannot be calculated. Follow-up gaps would reduce completeness, but their magnitude is unidentified.

The current suspected isolation stock divided by cumulative confirmed cases is 1,008/9,964. One tenth of 9,964 is 996.4; the remaining 11.6/9,964 is approximately 0.001164, giving **0.101164**, or **10.1164%**. The prior-anchor ratio was 937/9,552: 9,552×0.098=936.096, leaving 0.904/9,552, approximately 0.000095, so **9.8095%**. The difference is approximately **0.3069 percentage points**. Both are stock-to-cumulative ratios, not confirmation-failure probabilities; the increase cannot be read as permanent loss.

The last nonempty suspected-case and investigation observations are August 5, respectively 282 and 14,673, alongside 4,053 confirmed cases. For scale, 282/4,053 is approximately 0.06958: 4,053×0.07=283.71, so subtract 1.71/4,053. Also 14,673/4,053 is approximately 3.62028: 4,053×3.62=14,671.86, leaving 1.14/4,053. These stale, differently defined categories do not form a mutually exclusive cohort; suspected totals can fall despite the cumulative label. An investigation-to-confirmed ratio above one cannot be used as a loss probability. Metadata endpoints stop on August 4 for these categories; the reference CSV's August 5 entries take precedence.

Net effect: zero measured numerical adjustment. Pending suspected observations can include non-BDBV events or future confirmations. No pending stock is added to permanent underreporting. Missing final classifications and contact measures sustain broad uncertainty.

### Care-seeking, access, and the case/death difference

Distrust, mild presentation, abscondments, insecurity, access gaps, and care-seeking are not quantified in this bundle. I therefore assign no local prevalence or separate numerical effect to them. They are possible mechanisms, not demonstrated current-outbreak findings.

A general surveillance judgment remains useful: less severe illness can escape recognition more readily than fatal illness, while deaths outside surveillance may also never be confirmed. This supports a lower case-reporting median than death-reporting median, conditional on unknown local conditions. The chosen difference is 0.580−0.430=**0.150**, or 15 percentage points, carried forward as a weak prior judgment. Its precise size is not measured by the series. The intervals overlap widely, and no joint distribution or probability of an ordering between rates is claimed. The CFR sensitivity analysis is compatible with these medians but does not prove them.

### Harmonization and source disagreement

The metadata records October 1, 4, 5, and 6 parser alternatives of 4 cases and 2 deaths, against the reference pairs 8,376/4,042; 8,603/4,148; 8,665/4,178; and 8,728/4,205. October 7 and 8 fallback entries also contain 4/2 while the reference confirmed fields are blank. An October 11 alternative is 9,065 cases against the retained reference 9,066. These discrepancies were already discussed in the mounted prior. Their causes are not established; they do not quantify permanent loss. I retain reference counts and leave blanks unfilled.

The latest October 24 fallback agrees with the reference series, and the source-conflict list supplies no newer direct ascertainment measurement. The source supersession log likewise gives no validated magnitude. These observations justify caution about data harmonization but no signed numerical completeness correction. Publication timing is constrained only as described above.

## Combining signals into one distribution per metric

This is expert elicitation informed by the prior and checked against new counts, rather than a fitted likelihood model. No signal in this counts-only bundle identifies an absolute permanent-loss rate. I retain the prior's five reporting-rate judgment knots because the new CFR and pending-stock changes are small and confounded, the previously reported anchors are unchanged, and direct ascertainment evidence remains absent. I do not add overlapping percentages for unmeasured mechanisms.

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

Judgment calls: the medians express potentially substantial permanent omission and the weak severity-visibility prior. Lower knots allow large hidden burdens, including unrecorded community mortality; upper knots allow relatively good capture. Quartiles specify broad central uncertainty rather than an empirical calibration. Both 90% widths equal 0.670: 0.830−0.160 and 0.940−0.270. Equal widths are an elicitation choice, not evidence of equally precise measurement. The death interval extends closer to full capture while still allowing substantial loss. Alternative centers inside these ranges remain plausible.

For each metric, define R by a continuous piecewise-linear quantile function through the five knots. Complete the support with Q_cases(0)=0.050, Q_deaths(0)=0.100, and Q_cases(1)=Q_deaths(1)=1.000. These judgment endpoints ensure strictly positive rates and do not affect requested quantiles. All other quantities are transformations of this same R: U=1−R and F=1/R.

Hand interpolation for each five-percentile step:

- Cases: p05–p25 increment (0.280−0.160)/4=0.030; p25–p50 increment (0.430−0.280)/5=0.030; p50–p75 increment (0.630−0.430)/5=0.040; p75–p95 increment (0.830−0.630)/4=0.050.
- Deaths: p05–p25 increment (0.430−0.270)/4=0.040; p25–p50 increment (0.580−0.430)/5=0.030; p50–p75 increment (0.780−0.580)/5=0.040; p75–p95 increment (0.940−0.780)/4=0.040.

## Manual ledger: every output quantile

Because both transforms decrease, Q_U(p)=1−Q_R(1−p) and Q_F(p)=1/Q_R(1−p). For rates n/100, hand reciprocal division uses 100/n. For example, 1/0.190=100/19=5.263157... rounds to 5.26, and 1/0.580=100/58=1.724137... rounds to 1.72. Each ledger row gives the unrounded elicited/interpolated reporting rate, its exact complement, and the reciprocal rounded to two decimals.

| R percentile | Case R | Case 1−R | Case 1/R | Death R | Death 1−R | Death 1/R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 0.160 | 0.840 | 6.25 | 0.270 | 0.730 | 3.70 |
| 10 | 0.190 | 0.810 | 5.26 | 0.310 | 0.690 | 3.23 |
| 15 | 0.220 | 0.780 | 4.55 | 0.350 | 0.650 | 2.86 |
| 20 | 0.250 | 0.750 | 4.00 | 0.390 | 0.610 | 2.56 |
| 25 | 0.280 | 0.720 | 3.57 | 0.430 | 0.570 | 2.33 |
| 30 | 0.310 | 0.690 | 3.23 | 0.460 | 0.540 | 2.17 |
| 35 | 0.340 | 0.660 | 2.94 | 0.490 | 0.510 | 2.04 |
| 40 | 0.370 | 0.630 | 2.70 | 0.520 | 0.480 | 1.92 |
| 45 | 0.400 | 0.600 | 2.50 | 0.550 | 0.450 | 1.82 |
| 50 | 0.430 | 0.570 | 2.33 | 0.580 | 0.420 | 1.72 |
| 55 | 0.470 | 0.530 | 2.13 | 0.620 | 0.380 | 1.61 |
| 60 | 0.510 | 0.490 | 1.96 | 0.660 | 0.340 | 1.52 |
| 65 | 0.550 | 0.450 | 1.82 | 0.700 | 0.300 | 1.43 |
| 70 | 0.590 | 0.410 | 1.69 | 0.740 | 0.260 | 1.35 |
| 75 | 0.630 | 0.370 | 1.59 | 0.780 | 0.220 | 1.28 |
| 80 | 0.680 | 0.320 | 1.47 | 0.820 | 0.180 | 1.22 |
| 85 | 0.730 | 0.270 | 1.37 | 0.860 | 0.140 | 1.16 |
| 90 | 0.780 | 0.220 | 1.28 | 0.900 | 0.100 | 1.11 |
| 95 | 0.830 | 0.170 | 1.20 | 0.940 | 0.060 | 1.06 |

Read R top to bottom to obtain its CSV row. Read 1−R and 1/R bottom to top to obtain their CSV rows. Column mapping is lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95.

Median checks: cases U=1−0.430=0.570 and F=100/43=2.325581...→2.33; deaths U=1−0.580=0.420 and F=100/58=1.724137...→1.72. Case 90% bounds: U=[1−0.830,1−0.160]=[0.170,0.840]; F=[100/83,100/16]=[1.204819...,6.25]→[1.20,6.25]. Death 90% bounds: U=[1−0.940,1−0.270]=[0.060,0.730]; F=[100/94,100/27]=[1.063830...,3.703704...]→[1.06,3.70]. Interior examples: case F lo40=100/59=1.694915...→1.69; death F hi40=100/46=2.173913...→2.17. All other reciprocals use the same division shown in the ledger. Rates have three decimals and factors two; rounded factors are never inverted to generate rates.

## Contextual implied totals, without a delay correction

Using unrounded reporting-rate quantiles to scale the reported anchors gives:

- Cases: median 9,964/0.430=996,400/43=23,172+4/43, approximately **23,172.09**. Central 90% scaled range: 996,400/83=12,004+68/83, approximately **12,004.82**, to 996,400/16=**62,275**.
- Deaths: median 4,841/0.580=484,100/58=8,346+32/58, approximately **8,346.55**. Central 90% scaled range: 484,100/94=**5,150**, to 484,100/27=17,929+17/27, approximately **17,929.63**.

These are omission-only scaled anchors, not fully corrected estimates of true event-date totals. If B_m is future confirmation of events already occurring through the anchor, E_m=A_m+B_m and the relevant total is T_m=(A_m+B_m)/R_m. Scaling A_m alone sets B_m=0 solely for illustration; this task neither estimates B_m nor assumes actual reporting delay is zero. Aggregate report-date counts do not allow an event-date audit, so applying the elicited R distributions to the requested onset/death-date target is a modeling assumption. This limitation and unknown relative timeliness are explicitly retained, rather than converted into permanent loss.

## Manual self-check

The CSV is `forecasts/underreporting/2026-10-27.csv`; this reasoning is `reasoning/2026-10-27_underreporting.md`. There are six data rows: cases and deaths, each with reporting_rate, underreporting_rate, and underreporting_factor. All rows use forecast_date 2026-10-27, anchor_date 2026-10-24, and country DRC. The header matches the requested five label columns and nineteen quantile columns exactly. It contains neither horizon nor days_from_anchor.

Manual review against the ledger confirms that every reporting-rate entry lies in (0,1], every underreporting-rate entry in [0,1), and every factor is at least one. The displayed ranges are: case R 0.160–0.830, U 0.170–0.840, F 1.20–6.25; death R 0.270–0.940, U 0.060–0.730, F 1.06–3.70. Every row is ascending in the specified order lo90 through lo10, median, hi10 through hi90. Both decreasing transforms reverse quantiles, including every interior bound, and match the same reporting distribution within rounding.

Every numeric CSV value traces to the judgment knots, manual interpolation, and transformation ledger. Every current-outbreak observation used in this reasoning traces to the in-repository series or clearly identified metadata alternatives actually read. The case/death difference is justified as a weak general surveillance judgment and is not claimed as a locally measured effect. Main uncertainties are the true fatality proportion, outcome maturity, event-date alignment, reporting delay, unrecorded community mortality, unknown contact/access gaps, final classification, and data harmonization. New evidence does not support changing or narrowing the prior distributions. This remains a nowcast of events never reported as confirmed, distinct from the separate late-reporting task.
