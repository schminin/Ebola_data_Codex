# DRC permanent underreporting nowcast — 2026-10-13

Estimated median shares of true events never reported as confirmed are 0.570 for cases (central 90% interval 0.170–0.840) and 0.420 for deaths (0.060–0.730). The corresponding factors are 2.33 (1.20–6.25) and 1.72 (1.06–3.70). These are subjective uncertainty distributions, dominated by an explicitly reassessed prior; the available counts do not identify absolute completeness.

The target is all true DRC BDBV cases by symptom onset and deaths by date of death through 2026-10-10, including events never tested. Reporting means eventual confirmed reporting, including confirmations after the anchor. Pending reports are not permanent omissions, and deaths occurring after the anchor are outside the death target. This is a present-state ascertainment nowcast with no future horizons. Reporting delay belongs to the separate late-reporting task.

## Sources, eligibility, and anchor

Files actually read:

- `run-context.json`: forecast date 2026-10-13, shared issue time 2026-10-13T00:38:29Z, offline counts-only setting, underreporting task.
- `bundle-metadata.json`: frozen information available at that issue time.
- `data/processed/DRC_numerical_data_daily.csv`: reference for every surveillance count calculation. The latest row is 2026-10-10, with 8,978 cumulative confirmed cases, 4,336 cumulative confirmed deaths, 2,356 reported recoveries, and 945 suspected cases in isolation. Both metric anchors therefore use October 10. No later row with either confirmed cumulative metric is present.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source descriptions, fallback records, and reconciliation records; used only to interpret provenance and disagreements. The top-level checked_at is July 17 despite later entries, so it does not establish publication timing of October observations.
- `data/processed/outdated_INSP_reports.csv`: source supersessions, most recently replacement on October 4 of an October 1 report.
- `reasoning/2026-10-06_underreporting.md` and `prior_forecasts/underreporting/2026-10-06.csv`: latest mounted prior reasoning and forecast for this task. These provide the prior distribution, not independent ascertainment observations.

Directory discovery found no mounted narrative DRC epidemiological summaries or ascertainment studies. No internet sources, other-country observations, or biological/clinical operational material were used. The reference series and relevant source records precede the cutoff. Individual original publication timestamps cannot be independently verified from this counts-only bundle; eligibility relies on its frozen availability contract, not file modification times. The prompt's runtime contract agrees with the two runtime files.

All arithmetic, interpolation, reciprocals, and checks below were performed by hand. Tools only discovered/read files and wrote/read literal output; no scripts or code computed estimates or intermediate quantities. The date-specific output files did not exist at discovery, so no rerun suffix was needed.

## Signals and their interpretation

### Confirmed fatality ratio, expected fatality, and timing

Current apparent confirmed CFR is 4,336 / 8,978, approximately 0.482958, or 48.296%. Hand division check: 8,978 × 0.483 = 4,336.374; subtracting 0.374 / 8,978, approximately 0.00004166, gives 0.48295834. At the prior October 2 anchor the current reference series still reports 8,442 cases and 4,080 deaths: 4,080 / 8,442 is approximately 0.483298, or 48.330%, since 8,442 × 0.4833 = 4,080.0186. The difference is approximately 48.296 − 48.330 = −0.034 percentage points. This is essentially unchanged.

An observed CFR above the eventual true fatality proportion can indicate preferential capture of severe illness and missed milder cases, but the permitted sources contain no population BDBV fatality benchmark. To expose the sensitivity rather than assume a benchmark, take hypothetical eventual true fatality proportions of 0.30, 0.40, and 0.50. With mature outcomes and equal relative reporting timeliness, they would imply case/death reporting-rate ratios of:

- 0.30 × 8,978 / 4,336 = 2,693.4 / 4,336, approximately 0.621.
- 0.40 × 8,978 / 4,336 = 3,591.2 / 4,336, approximately 0.828.
- 0.50 × 8,978 / 4,336 = 4,489 / 4,336, approximately 1.035.

These assumed fatality proportions are sensitivity scenarios, not outbreak observations or a fitted expected CFR. They illustrate why the observed ratio alone cannot determine which metric is more complete, let alone either absolute rate.

Outcome maturity also matters. The aggregate residual is 8,978 − 4,336 − 2,356 = 2,286, and 2,286 / 8,978 is approximately 25.46%. This is a reporting residual, not a measured unresolved cohort and not missing deaths. It may reflect unresolved outcomes or incomplete outcome recording. Deaths among recent cases that occur after October 10 must not be added to this death target; reports arriving later about earlier events must not be classified as permanent omissions.

Formally, let A_m be the reported anchor, E_m eventual confirmed reports of events through the anchor, T_m the true events through it, R_m = E_m/T_m, and a_m = A_m/E_m. Then A_m = a_m R_m T_m. If the to-date true death/case ratio is q times eventual onset-cohort fatality pi, the identity is:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither relative timeliness nor q is identified here. At the selected median reporting rates, equal timeliness would imply a to-date true death/case ratio of (4,336/8,978) × (0.430/0.580), approximately 0.358. An illustrative q = 0.9 would imply pi approximately 0.358/0.9 = 0.398. This is a compatibility check, not a delay estimate or evidence of a particular fatality proportion. No a or q adjustment is embedded in the CSV.

Net signal: conditional, weak support for considering missed milder cases, with no identified magnitude. The stable new CFR warrants zero numerical change in permanent-completeness quantiles.

### Community deaths and unsafe burials

No community-death share, burial measure, or denominator is available. The last nonempty suspected-death entry in the reference series is July 11: 91 suspected deaths alongside 702 confirmed deaths. The ratio 91/702 = 7/54, approximately 0.129630 or 12.963%, is stale and is not a community-death fraction. Suspected deaths can include other causes or later confirmations; they cannot all be counted as permanently missed BDBV deaths.

Unobserved community mortality would lower death completeness, but its frequency and any unsafe-burial pattern are unmeasured in these files. No additive loss percentage is assigned. This uncertainty supports a substantial lower tail for death reporting, rather than a signed update from the new counts.

### Contact follow-up, suspected cases never confirmed, and pending reports

The files contain no contact-follow-up completion rates, unlinked-case fraction, or final classification cohorts establishing how many true suspected cases were never tested or never confirmed. Such gaps could lower eventual case completeness, but neither their presence nor magnitude is established here.

Current suspected isolation stock relative to cumulative confirmed cases is 945/8,978, approximately 0.105257 or 10.526%. The prior ratio was 846/8,442, approximately 0.100213 or 10.021%. The increase is about 0.505 percentage points. These compare a stock with a cumulative total and cannot measure permanent loss. Pending suspected cases may be non-BDBV events or may eventually be confirmed.

The latest nonempty suspected-case and investigation entries are August 5: 282 and 14,673, alongside 4,053 confirmed cases. Ratios are 282/4,053, approximately 0.069578 or 6.958%, and 14,673/4,053, approximately 3.620281. The latter exceeds one; the categories are not established as mutually exclusive cumulative cohorts, and the ratio cannot be interpreted as a probability. Suspected counts also decline at times despite the column's cumulative label. None of these ratios is an omission probability or an amount to add to true cases. Metadata subsidiary endpoints for these categories are older, on August 4; all arithmetic uses the reference CSV instead.

Net signal: no numerical adjustment from pending categories or unmeasured follow-up gaps. Missing final classification data sustains broad uncertainty; pending reports contribute no permanent-omission count.

### Care-seeking and access

No mounted DRC source quantifies mild presentation, care-seeking, distrust, abscondments, insecurity, or access gaps. They are plausible surveillance mechanisms, not documented local findings in this assessment. General epidemiological knowledge supplies a weak prior that less-severe or nonfatal illness is less visible than fatal illness, while deaths outside surveillance can also be entirely missed.

This visibility judgment supports lower median case completeness than death completeness. The retained difference is 0.580 − 0.430 = 0.150, or 15 percentage points. Its exact magnitude is an elicited prior judgment, not a measured local effect. The broad overlapping marginal intervals allow substantial uncertainty about that difference; no joint dependence or probability that deaths are more complete is claimed. There is no new measured access signal warranting a percentage-point update.

### Count harmonization and observed changes since the prior

Between the prior October 2 anchor and October 10, the reference series adds 8,978 − 8,442 = 536 confirmed cases and 4,336 − 4,080 = 256 confirmed deaths. These are approximately 536/8,442 = 6.35% and 256/4,080 = 6.27% increases. The increment ratio is 256/536 = 32/67, approximately 47.76%; it is not a cohort CFR. The increments mix new events and potentially late reports without event-date allocation, so they cannot establish how many events will never be confirmed.

New metadata conflicts show parser alternatives of 4 cases and 2 deaths on October 4, 5, and 6, against retained reference cumulative values of 8,603/4,148, 8,665/4,178, and 8,728/4,205 respectively. October 7 and 8 fallback records also contain 4/2, whereas the corresponding confirmed entries in the reference series are blank. I neither fill these blanks nor interpret the alternative values as incidence, cumulative totals, or missed events. The discrepancy's cause is not established by the metadata. The next populated confirmed row is October 9, with 8,914 cases and 4,315 deaths; October 10 then supplies the anchor.

Earlier recorded conflicts include October 1 alternatives of 4/2 against retained 8,376/4,042; August 8 alternatives of 4,209/1,916 against retained 4,294/1,960; August 25 alternative deaths of 2,755 against retained 2,744; and August 2 alternative investigations of 14,466 against retained 14,050. These are disclosed as source disagreements only. The supersession log records replacement of the October 1 report on October 4, but no validated revision magnitude. Every count-based calculation in this assessment uses the reference series.

Net signal: reporting continues, but source inconsistencies and gaps remain. They justify caution about measurement and timeliness, not treating absent or reconciled reports as permanent losses. They supply no identified signed change in eventual reporting completeness.

## Combination, prior comparison, and distribution

The mounted October 6 forecast used the October 2 anchors of 8,442 cases and 4,080 deaths; both agree with today's reference series. Its reporting-rate medians were 0.430 for cases and 0.580 for deaths, with central 90% intervals [0.160, 0.830] and [0.270, 0.940]. The subsequent observations preserve essentially the same apparent CFR, while offering no true-event denominator or new direct ascertainment measurements. Additional reports cannot validate or falsify the prior permanent-omission rates; no calibration claim is possible.

After reassessment, I retain those marginal distributions. The anchor, diagnostics, contextual totals, and discussion of source conflicts change. The completeness quantiles do not change or narrow merely because counts grew. The combination is an expert elicitation: the general visibility prior determines the median case/death difference, while absent ascertainment measurements, unknown underlying fatality, timing uncertainty, and source harmonization justify wide tails. All newly reviewed proxy signals receive zero numerical update because they do not identify permanent loss; this does not mean the real mechanisms have zero effect. Alternative centres within these intervals remain plausible.

The five elicited reporting-rate knots per metric are:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

Each knot is a judgment retained from the reassessed prior, not fitted from counts. The case lower tail permits extensive omission; the upper tail permits relatively good completeness. The death tail permits substantial unseen mortality but also near-complete capture. Each 90% reporting-rate interval spans 0.670: 0.830 − 0.160 and 0.940 − 0.270. The broad intervals and their overlap reflect weak identification, including uncertainty in the median differential.

Define ONE continuous distribution for each metric with a piecewise-linear quantile function through these knots. Add support endpoints Q_cases(0)=0.050, Q_deaths(0)=0.100, and Q_cases(1)=Q_deaths(1)=1.000. These extra judgment endpoints complete the distribution with strictly positive rates; they do not affect requested quantiles. No independent distributions are fitted for underreporting rate or factor.

Hand interpolation for each five-percentile step:

- Cases: p05–p25 step (0.280−0.160)/4=0.030; p25–p50 step (0.430−0.280)/5=0.030; p50–p75 step (0.630−0.430)/5=0.040; p75–p95 step (0.830−0.630)/4=0.050.
- Deaths: p05–p25 step (0.430−0.270)/4=0.040; p25–p50 step (0.580−0.430)/5=0.030; p50–p75 step (0.780−0.580)/5=0.040; p75–p95 step (0.940−0.780)/4=0.040.

## Complete hand calculation of CSV quantiles

Let U=1−R and F=1/R. Both transforms decrease with R, so Q_U(p)=1−Q_R(1−p) and Q_F(p)=1/Q_R(1−p). Transform exact elicited/interpolated rates, then round rates to three decimal places and factors to two. All reporting-rate values below are exact knots or hand interpolations.

The table presents each reporting percentile and its hand subtraction and reciprocal. R columns are read top to bottom for their CSV rows; U and F columns are read bottom to top because percentile order reverses. For example, 1/0.190=100/19, approximately 5.26316, rounds to 5.26. All reciprocals use this same integer-fraction division.

| R percentile | Case R | Case 1−R | Case 1/R rounded | Death R | Death 1−R | Death 1/R rounded |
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

CSV mapping: lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95. The table and reversal therefore specify every numeric CSV value, including every interior interval.

Explicit median and boundary checks:

- Cases: median U=1−0.430=0.570; median F=100/43=2.325581... → 2.33. U lo90=1−0.830=0.170; U hi90=1−0.160=0.840. F lo90=100/83=1.204819... → 1.20; F hi90=100/16=6.25.
- Deaths: median U=1−0.580=0.420; median F=50/29=1.724138... → 1.72. U lo90=1−0.940=0.060; U hi90=1−0.270=0.730. F lo90=50/47=1.063830... → 1.06; F hi90=100/27=3.703704... → 3.70.
- Interior checks: case F lo40=1/0.590=100/59=1.694915... → 1.69; death F hi40=1/0.460=50/23=2.173913... → 2.17; death U hi40=1−0.460=0.540.

## Contextual corrected totals, excluding any delay adjustment

Using the unrounded reporting rates, scaling the current anchors by permanent-omission factors alone gives:

- Cases: median 8,978/0.430=897,800/43, approximately 20,879.07; central 90% scaled range 8,978/0.830=897,800/83, approximately 10,816.87, to 8,978/0.160=897,800/16=56,112.50.
- Deaths: median 4,336/0.580=433,600/58, approximately 7,475.86; central 90% scaled range 4,336/0.940=433,600/94, approximately 4,612.77, to 4,336/0.270=433,600/27, approximately 16,059.26.

These are illustrative scaled anchors, not fully corrected true-event totals or forecasts of future counts. Let B_m be additional eventual confirmations of events through the anchor that are missing from the current anchor. Then E_m=A_m+B_m and T_m=(A_m+B_m)/R_m. B_m is not estimated in this task and is not replaced with pending suspected counts or report increments. Scaling A_m alone implicitly sets B_m=0 for context. The interpretation also presumes the reported series represents events through its stated date; individual onset and death dates cannot be audited here.

## Manual self-check and limitations

Outputs are `forecasts/underreporting/2026-10-13.csv` and `reasoning/2026-10-13_underreporting.md`. The CSV contains six data rows: cases and deaths each crossed with reporting_rate, underreporting_rate, and underreporting_factor. All labels use forecast_date 2026-10-13, anchor_date 2026-10-10, and country DRC. The exact requested header has five label columns and nineteen quantile columns, with neither horizon nor days_from_anchor.

Manual checking against the complete table confirms all reporting-rate entries lie in (0,1], all underreporting-rate entries in [0,1), and all factors are at least 1. The tabulated reporting-rate ranges are 0.160–0.830 and 0.270–0.940; underreporting ranges are 0.170–0.840 and 0.060–0.730; factors range from 1.20–6.25 and 1.06–3.70. Each row satisfies lo90 ≤ lo80 ≤ lo70 ≤ lo60 ≤ lo50 ≤ lo40 ≤ lo30 ≤ lo20 ≤ lo10 ≤ median ≤ hi10 ≤ hi20 ≤ hi30 ≤ hi40 ≤ hi50 ≤ hi60 ≤ hi70 ≤ hi80 ≤ hi90. All medians and bounds are transforms of the same metric-specific reporting distribution, with reversed bounds and stated rounding.

Every CSV value traces to the elicited knots, hand interpolation, and hand transforms above. Every current-outbreak observation cited here traces to the repository files read; alternative metadata values are expressly separated from the authoritative counts. The case/death difference is justified as a weak general visibility prior compatible with, but not identified by, the fatality ratio. Missing community, contact, access, and final-classification measurements prevent direct mechanism-based estimates. Unknown true-event denominators, unknown expected fatality, reporting and outcome timing, and count harmonization dominate uncertainty. The new observations do not identify a basis for updating or validating the mounted prior's completeness rates.
