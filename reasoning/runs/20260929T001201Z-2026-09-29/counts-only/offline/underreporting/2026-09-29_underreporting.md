# DRC permanent underreporting nowcast, issued 2026-09-29

This estimates the fraction of true BDBV cases (by symptom onset) and deaths (by date of death) through 2026-09-26 that will ever enter confirmed reporting. It includes future confirmations of those past events in the reporting-rate numerator. Pending reports are not permanently missed events. This is a present-state, DRC-only ascertainment judgment, with no future horizons or reporting-delay estimate. The limited counts-only evidence does not identify completeness: the intervals below are subjective uncertainty intervals, not fitted confidence intervals.

## Frozen evidence and provenance

Repository files actually read and used:

- `run-context.json`: forecast date 2026-09-29, shared cutoff 2026-09-29T08:48:40Z, offline counts-only setting.
- `bundle-metadata.json`: bundle available at that same cutoff. This supplies the frozen-information boundary; individual original publication timestamps are not all available.
- `data/processed/DRC_numerical_data_daily.csv`: authoritative source for every current-outbreak count below; the last row is 2026-09-26, with 8,067 confirmed cases and 3,901 confirmed deaths. Both metrics therefore have anchor_date 2026-09-26 and those respective anchors.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source reconciliation and missingness context. I used its opening series descriptions and ending conflict/override records. Its top-level checked_at is stale (July 17), despite entries extending through September 26, so I do not use that field as a fresh publication timestamp or substitute its stale subsidiary values for the CSV.
- `data/processed/outdated_INSP_reports.csv`: documents supersession of a September 22 report on September 25, without a numerical revision magnitude.
- `reasoning/2026-09-22_underreporting.md` and `prior_forecasts/underreporting/2026-09-22.csv`: prior judgment and comparison only, not independent outbreak evidence. Only their DRC estimates inform this task.

Directory discovery found only processed data, with no mounted epidemiological narrative reports or direct ascertainment studies. No internet sources, linked PDFs, operational material, or other-country data were used. All outbreak observations used are dated before the cutoff. The original publication times cannot be independently audited beyond the frozen bundle contract; this is a provenance limitation, not a reason to move the anchor past the last reported row.

The metadata records same-date disagreements: August 8 alternative case/death values were 4,209/1,916 versus the preferred series values 4,294/1,960; August 25 alternative deaths were 2,755 versus the preferred 2,744; August 2 investigation counts were 14,466 versus the preferred 14,050. These alternatives are cited only to describe harmonization uncertainty. All arithmetic uses the processed series. None establishes a permanently missed-event fraction.

## Hand assessment of the signals

All arithmetic in this document and the CSV was performed by hand. File tools were used only to discover/read inputs and write/read literal outputs; no calculation scripts, executable forecast code, or automated numerical checks were run.

**Confirmed fatality ratio and outcome timing.** At the anchor, 3,901 / 8,067 = approximately 0.483575, or 48.358%. At the prior anchor, September 19, 3,699 / 7,672 = 0.482143, or 48.214%. Using the unrounded ratios, the difference is approximately 0.143 percentage points. Thus the updated counts give little reason to move the centre of the ascertainment judgment. A relatively high apparent fatality ratio can reflect preferential capture of severe illness, but it can also reflect actual mortality, incomplete outcomes, and different reporting delays. It cannot establish an absolute reporting rate by itself.

There is no population-level expected BDBV CFR benchmark in the mounted evidence. I therefore do not claim the observed ratio exceeds an established outbreak-specific expected CFR. For an explicit sensitivity check only, if eventual true CFR were 30%, 40%, or 50%, with mature outcomes and equal relative reporting timeliness, the reporting-rate ratio r_cases/r_deaths would be approximately 0.30/0.4836 = 0.620, 0.40/0.4836 = 0.827, or 0.50/0.4836 = 1.034. These are assumed comparison values, not observed epidemiological estimates or a likelihood used to fit the rates. They show that even the direction of differential completeness depends on assumptions.

The series reports 2,070 recoveries at the anchor. The residual is 8,067 - 3,901 - 2,070 = 2,096, or 2,096 / 8,067 = approximately 25.98% of confirmed cases. This is an unresolved reporting residual, not an estimate of people who will die or of missing deaths. Some eventual deaths among recent cases have not occurred by the anchor; such deaths are outside this task's death denominator. Delayed reports of deaths that have occurred belong to the separate delay task. I make no automatic underreporting adjustment for either group.

For clarity, an aggregate sensitivity identity is C_obs = a_C r_C T_C and D_obs = a_D r_D T_D, where T denotes true events through the anchor and a denotes the fraction of eventual confirmations already reported. If T_D/T_C = q times an eventual onset-cohort fatality proportion pi, then D_obs/C_obs = (a_D/a_C)(r_D/r_C)q*pi. Neither q nor a_D/a_C is identified here. Setting both to 1 is only a diagnostic simplification. The chosen median rates imply a to-date true death/case ratio of approximately 0.483575 times 0.430/0.580 = 0.3585 under equal timeliness. An illustrative q = 0.9 would imply pi approximately 0.3585/0.9 = 0.3983, showing how incomplete outcomes change the comparison without creating permanent missing deaths. No value of q or a is forecast or built into the CSV.

**Community deaths and unsafe burials.** No share or denominator is available. The latest nonempty suspected-death entry is 91 on July 11, alongside 702 confirmed deaths: 91/702 = 0.129630, or 12.963%. It is stale and not a community-death measure; the suspected category can include other causes and later confirmations. It supplies zero direct numerical adjustment. Unobserved community deaths remain a reason for a substantial low-reporting tail for deaths, not an observed 12.963% loss rate.

**Contact-follow-up gaps.** No DRC contact-list, follow-up completion, or unlinked-case measure is present. Direction, prevalence, and magnitude cannot be assessed. No percentage loss is added; missing evidence leaves the reporting-rate distributions broad.

**Suspected cases never confirmed.** The anchor isolation stock is 773; 773/8,067 = approximately 0.095823, or 9.582%, versus 886/7,672 = approximately 11.548% at the prior anchor. The decline is approximately 1.966 percentage points. This is a stock-to-cumulative-count comparison, not a backlog clearance or completeness rate. It could change with incidence or reporting practices. It does not justify raising the permanent reporting-rate median.

The latest nonempty investigation entry in the authoritative series is 14,673 on August 5, alongside 4,053 confirmed cases: 14,673/4,053 = approximately 3.62028. The same date has 282 suspected cases: 282/4,053 = approximately 6.958%. The labels and nonmonotone suspected series do not establish mutually exclusive cohorts or identify how many true infections never become confirmed. These ratios cannot be added to true cases. Pending investigations and eventual reports are expressly excluded from the permanent omission calculation. The stale investigation stock therefore receives zero direct quantitative weight.

**Care-seeking, milder illness, distrust, abscondments, insecurity, and access.** The available DRC files provide no direct measures of these mechanisms. General surveillance knowledge supports the possibility that nonfatal, less-severe illness is less visible than fatal illness. That supplies a weak prior ordering, r_cases below r_deaths, not a measured local effect. Fatal events can also be missed entirely, especially outside observed pathways; the files cannot quantify that. These unknowns motivate wide tails for both metrics. They are not asserted as documented conditions of this outbreak.

**Continuing reporting and harmonization.** Between September 19 and 26, reported cases increased by 8,067 - 7,672 = 395, or 395/7,672 approximately 5.15%; deaths increased by 3,901 - 3,699 = 202, or 202/3,699 approximately 5.46%. This is evidence that reporting continues, not that permanent completeness improved. The increment ratio 202/395 approximately 51.14% is not a cohort CFR. The source conflicts and report supersession described above add measurement uncertainty but have no identifiable signed effect on permanent omissions. No revision or late report is counted as a permanently unreported event.

## Combining the evidence and revisiting the prior

The September 22 DRC prior used reporting-rate medians 0.430 for cases and 0.580 for deaths, with 90% intervals [0.150, 0.720] and [0.280, 0.850]. Its median factors were 2.33 and 1.72. The September 19 anchors in that prior match the current series, but there is no observed true-event denominator against which to score its underreporting forecast. The newly reported 395 cases and 202 deaths cannot validate or falsify a permanent-omission estimate, and their onset/death dates are unavailable.

I retain those central prior judgments because the CFR is essentially stable and there is no direct new completeness evidence. I change the uncertainty assessment rather than mechanically copy the prior distribution. The prior treated continuing reports and a shrinking isolation-to-case ratio as grounds for increasing completeness, and treated investigation workload as support for a low-reporting tail. Those inferences are too strong for these denominators. It also cited August 4 investigation data from stale metadata; the current reference series has an August 5 entry, as shown above. That correction improves the evidence accounting, but it does not identify permanent ascertainment.

The combination is an explicit expert elicitation, not a weighted average of proxy ratios or a statistically identified posterior. Stable CFR supports no median movement. General visibility of fatal versus nonfatal illness retains the 15-percentage-point median difference: 0.580 - 0.430 = 0.150. Missing direct ascertainment measures and uncertain true CFR broaden uncertainty, particularly toward relatively complete reporting, which the counts cannot rule out. This produces these revised reporting-rate knots:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

The case lower tail permits severe omission (84% at p05 reporting) while the upper tail permits 83% completeness. The death lower tail permits 73% omission, and its upper tail permits 94% completeness. These endpoints and quartiles are judgment calls, not estimates of named mechanisms. The one-percentage-point changes in lower endpoints are elicitation rounding choices, not evidence of improvement or deterioration. Both 90% widths become 0.670, compared with 0.570 previously. A 15-point median case/death difference is plausible but weakly identified; overlapping marginal intervals express that uncertainty. The task requires marginal distributions, not a joint case/death model or a CFR distribution.

To specify one proper distribution per metric, define a continuous, piecewise-linear quantile function Q(p). Interpolate between the five knots above, adding Q(0) = 0.050 for cases and 0.100 for deaths, and Q(1) = 1.000 for both. These outer support choices only complete the distribution; they do not alter any requested percentile. All probabilities are within (0,1]. No tail is truncated at a displayed interval bound.

At every 5-percentile step from p05 to p25, cases rise by (0.280 - 0.160)/4 = 0.030; from p25 to p50 by (0.430 - 0.280)/5 = 0.030; from p50 to p75 by (0.630 - 0.430)/5 = 0.040; and from p75 to p95 by (0.830 - 0.630)/4 = 0.050. Deaths rise by (0.430 - 0.270)/4 = 0.040, then (0.580 - 0.430)/5 = 0.030, then (0.780 - 0.580)/5 = 0.040, then (0.940 - 0.780)/4 = 0.040. These hand increments generate every reporting-rate value below.

## Complete quantile and transform audit

Let U = 1 - R and F = 1/R. Then Q_U(p) = 1 - Q_R(1-p), and Q_F(p) = 1/Q_R(1-p). CSV rate quantiles are exact to three decimal places before transformation; reciprocal factors are calculated from those rates and rounded to two decimals. The following table shows every subtraction and reciprocal by its reporting-rate percentile. Thus the R columns are read top-to-bottom for CSV columns lo90 through hi90, while the U and F columns are read bottom-to-top. The displayed p grid corresponds to CSV percentiles 5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95.

| R percentile | Case R | Case 1-R | Case 1/R, rounded | Death R | Death 1-R | Death 1/R, rounded |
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

Examples of the arithmetic and reversed bounds: case median U = 1 - 0.430 = 0.570 and F = 1/0.430 = 2.325581... -> 2.33; death median U = 1 - 0.580 = 0.420 and F = 1/0.580 = 1.724138... -> 1.72. Case F lo90 = 1/0.830 = 1.204819... -> 1.20, hi90 = 1/0.160 = 6.25. Death F lo90 = 1/0.940 = 1.063830... -> 1.06, hi90 = 1/0.270 = 3.703704... -> 3.70. For an interior check, case F lo30 uses R p65: 1/0.550 = 1.818182... -> 1.82; death U hi40 uses R p30: 1 - 0.460 = 0.540. Every other reciprocal is the same elementary division shown in the table, with no further fitted parameter.

The implied share never confirmed is therefore 57.0% for cases (central 90%: 17.0%-84.0%) and 42.0% for deaths (6.0%-73.0%). Those are marginal medians, not a claim that the true shares are directly observed.

## Context totals and the delay distinction

Applying only the permanent-omission correction to the current confirmed anchors gives:

- Cases: 8,067/0.430 = 806,700/43 = approximately 18,760.47; 90% factor-scaled range 8,067/0.830 = approximately 9,719.28 to 8,067/0.160 = 50,418.75.
- Deaths: 3,901/0.580 = 390,100/58 = approximately 6,725.86; range 3,901/0.940 = 4,150.00 to 3,901/0.270 = approximately 14,448.15.

These are context-only scaled anchors, not fully delay-adjusted true-event totals. The correct true total for each metric is E/R, where E is eventual confirmed reporting of events occurring through the anchor. The present anchor A can be smaller than E because some such confirmations arrive later. Writing E = A + B, the corresponding total is (A+B)/R, with B left entirely to the late-reporting task. No pending stock or newly reported increment is substituted for B here. Thus the CSV estimates R, 1-R, and 1/R without attributing temporary absence from the anchor to permanent omission.

## Manual self-check

The output is `forecasts/underreporting/2026-09-29.csv`, with six data rows: three quantities for cases and three for deaths, all DRC. No file with this date existed, so no version suffix was needed. The header is exactly the requested 24-column header: five labels and nineteen ordered quantiles, with no horizon or days_from_anchor columns. The dates and anchors come from the runtime contract and final authoritative series row.

I manually checked every CSV entry against the quantile table. All reporting-rate entries lie in (0,1], all underreporting-rate entries in [0,1), and all factors are at least 1. Each of the six rows satisfies lo90 <= lo80 <= lo70 <= lo60 <= lo50 <= lo40 <= lo30 <= lo20 <= lo10 <= median <= hi10 <= hi20 <= hi30 <= hi40 <= hi50 <= hi60 <= hi70 <= hi80 <= hi90. Every median and bound is the corresponding direct or reversed quantile transform; reciprocal discrepancies are no greater than two-decimal rounding. Rates use three decimals and factors two. All nineteen quantiles per row are traceable to the explicit knots, interpolation increments, and transform table. The case/death difference is a stated weak visibility prior, checked for fatality-ratio plausibility and qualified by absent direct evidence. All current-outbreak figures are traced to the files listed above; sensitivity assumptions and subjective quantiles are explicitly distinguished from observations.
