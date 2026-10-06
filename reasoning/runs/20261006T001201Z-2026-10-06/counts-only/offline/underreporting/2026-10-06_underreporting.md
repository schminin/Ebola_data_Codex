# DRC permanent underreporting nowcast — 2026-10-06

The median estimated shares never reported as confirmed are 0.570 for cases and 0.420 for deaths. Their central 90% uncertainty intervals are [0.170, 0.840] and [0.060, 0.730]. These are subjective population-level ascertainment distributions with limited identification from counts, not measured omission fractions or fitted confidence intervals.

The target is eventual confirmed reporting of all true DRC BDBV cases with symptom onset through the anchor, and all true DRC BDBV deaths occurring through the anchor. Future reports of those past events count as reported. Deaths that have not yet occurred are outside the death target. This is a present-state nowcast with no future horizons; reporting delay is left to the separate late-reporting task.

## Evidence, cutoff, and anchor

Files actually read for this assessment:

- `run-context.json`: forecast date 2026-10-06, shared issue time 2026-10-06T14:39:38Z, offline counts-only setting.
- `bundle-metadata.json`: frozen bundle available at the same shared issue time.
- `data/processed/DRC_numerical_data_daily.csv`: authoritative reference for all surveillance counts and count arithmetic below. Its newest row is October 2, 2026: 8,442 cumulative confirmed cases, 4,080 cumulative confirmed deaths, 2,213 reported recoveries, and 846 suspected cases in isolation. Therefore anchor_date is 2026-10-02, with case anchor 8,442 and death anchor 4,080. There is no later row for either metric before the cutoff.
- `data/processed/DRC_numerical_data_daily_metadata.json`: opening source descriptions and ending reconciliation records, used for provenance and disagreement assessment, not to replace the series. Its top-level checked_at remains July 17 despite later entries; that field cannot establish the current publication time.
- `data/processed/outdated_INSP_reports.csv`: source supersession records, including replacement on October 4 of an October 1 report.
- `reasoning/2026-09-29_underreporting.md` and `prior_forecasts/underreporting/2026-09-29.csv`: the newest mounted prior for this task. They inform the prior distribution and comparison, not independent outbreak observations.

Directory discovery found processed numerical files and their metadata, with no mounted narrative epidemiological reports or ascertainment study. No external URLs were opened, no other-country evidence was used, and no operational biological or clinical material was used. All included surveillance dates and relevant supersession dates precede the cutoff. Original publication timestamps are not independently available for every row; eligibility relies on the frozen bundle's availability contract, not filesystem mounting times.

All calculations were performed by hand. Tools only listed/read files and wrote/read literal output text; no scripts or executable code computed values, intermediate quantities, or numerical checks.

## Reassessment of the available signals

### Confirmed CFR and timing

At the new anchor, apparent confirmed CFR is 4,080 / 8,442 = approximately 0.483298, or 48.330%. For a hand division check, 8,442 x 0.4833 = 4,080.0186, so the ratio is slightly below 0.4833. At the prior September 26 anchor, the current reference series still gives 3,901 / 8,067 = approximately 0.483575, or 48.358%. The change is approximately 48.330 - 48.358 = -0.028 percentage points. This is essentially stable and gives no clear reason to move permanent completeness.

An elevated observed CFR relative to the true underlying CFR would support preferential capture of severe cases and greater omission of milder illness. However, there is no expected population BDBV CFR benchmark in the permitted files. As an explicit sensitivity exercise, assumed eventual true CFRs of 30%, 40%, and 50% imply reporting-rate ratios R_cases/R_deaths of about 0.621, 0.828, and 1.035 if outcomes are mature and relative timeliness is equal. The hand calculations are 0.30 x 8,442 / 4,080 = 2,532.6 / 4,080 = 0.620735; 0.40 x 8,442 / 4,080 = 3,376.8 / 4,080 = 0.827647; and 0.50 x 8,442 / 4,080 = 4,221 / 4,080 = 1.034559. These are assumptions used to demonstrate sensitivity, not published outbreak-specific expectations or a likelihood for estimating completeness.

Outcome timing further weakens this signal. The reported residual is 8,442 - 4,080 - 2,213 = 2,149, and 2,149 / 8,442 is approximately 25.46%. This is an unresolved aggregate reporting residual, not an observed number destined to die, and not missing deaths. Neither outcomes nor onset/death dates are linked at the individual level in this repository. Deaths occurring after the anchor must not be included in this death nowcast, and late confirmations of already occurred events must not be classified as permanent omissions.

To make the distinction explicit, let A_m be the current confirmed anchor, E_m eventual confirmations of events through the anchor, T_m true events through it, R_m = E_m/T_m, and a_m = A_m/E_m. Then A_m = a_m R_m T_m. If T_deaths/T_cases = q times an eventual onset-cohort fatality proportion pi, the aggregate identity is:

`A_deaths/A_cases = (a_deaths/a_cases) x (R_deaths/R_cases) x q x pi`.

Neither relative reporting timeliness nor q is identified. At the selected medians, assuming equal timeliness only for illustration, the implied to-date true death/case ratio is 0.483298 x 0.430/0.580 = approximately 0.358307. An illustrative q of 0.9 gives pi approximately 0.358307/0.9 = 0.398119. Thus the median differential is compatible with a range of outcome assumptions without turning delayed outcomes into underreporting. No numerical a or q is estimated or included in the CSV.

Net contribution: weak support for considering milder-case omission, conditional on an unknown true CFR; zero numerical update to either reporting-rate distribution from the new CFR. Its absolute magnitude cannot be recovered from these counts.

### Community deaths and unsafe burials

No community-death fraction, burial measure, or denominator is provided. The latest nonempty suspected-death entry in the series is 91 on July 11, when confirmed deaths were 702: 91 / 702 = approximately 0.129630, or 12.963%. This is stale and is not a community-death share. Suspected deaths may include other causes or later confirmations; the ratio is not an omission probability.

If true deaths outside surveillance never receive confirmation, they reduce death reporting completeness. The permitted evidence does not establish the frequency of this mechanism or any local unsafe-burial pattern. Direct numerical contribution is zero; substantial uncertainty about missed deaths remains in the lower reporting-rate tail. Zero contribution means unmeasured, not absent.

### Contact follow-up, suspected cases, and pending reports

There are no DRC contact-follow-up completion rates, unlinked-case proportions, or cohorts showing which suspected cases never became confirmed. Contact gaps could reduce eventual case ascertainment, but their existence and magnitude cannot be quantified here; no loss percentage is assigned.

The current isolation stock relative to cumulative confirmed cases is 846 / 8,442 = approximately 0.100213, or 10.021%. At the prior anchor it was 773 / 8,067 = approximately 9.582%. The increase is about 10.021 - 9.582 = 0.439 percentage points. This compares a stock with a cumulative count and cannot establish either worsening ascertainment or permanent loss. Pending cases are not automatically true BDBV cases and may eventually be reported.

The latest nonempty suspected-case and investigation entries in the reference series are on August 5: 282 suspected cases and 14,673 under investigation alongside 4,053 confirmed cases. Their ratios are 282 / 4,053 = approximately 0.069578, or 6.958%, and 14,673 / 4,053 = approximately 3.620281. These categories are not demonstrated to be mutually exclusive cohorts; the purported cumulative suspected series also decreases at times. Neither ratio can be added to the true-case denominator or interpreted as the fraction never confirmed. The metadata's subsidiary August 4 endpoints are older than these reference-series entries and are not used in this arithmetic.

Net contribution: no direct percentage-point adjustment from suspected or pending categories. Absent follow-up and final classification data prevent stronger inference and support wide uncertainty.

### Care-seeking and access barriers

The mounted DRC evidence does not quantify mild presentation, care-seeking, distrust, abscondments, insecurity, or access gaps. These are possible mechanisms, not documented local findings in this assessment. General surveillance knowledge supplies a weak prior that nonfatal or less-severe illness is less visible than fatal illness. It supports a lower median case reporting rate, while deaths outside observed pathways can also be missed entirely.

The retained median differential is 0.580 - 0.430 = 0.150, or 15 percentage points. This is a judgment inherited from the explicitly reassessed prior, not a measured local effect or the sum of mechanism-specific losses. Its magnitude remains poorly identified. The broad overlapping marginal intervals do not establish that death completeness necessarily exceeds case completeness in reality; no joint distribution is specified.

### Reporting increments and harmonization

Since the prior September 26 anchor, the series has added 8,442 - 8,067 = 375 confirmed cases and 4,080 - 3,901 = 179 confirmed deaths. Relative increases are 375 / 8,067 approximately 4.65% and 179 / 3,901 approximately 4.59%. The increment ratio is 179 / 375 approximately 47.73%; it is not a cohort CFR. These increments mix events and possible late reports with no event-date allocation, and cannot score a permanent-omission estimate.

The new October 1 reconciliation record lists alternative parser values of 4 cases and 2 deaths against the retained cumulative reference values of 8,376 and 4,042. It also lists recovery/isolation alternatives of 2,213/846 versus the retained 2,182/869. The metadata explicitly retains the reference source. These are source/extraction disagreements, not measured reductions in cumulative counts or missed-event totals; their cause cannot be established from the metadata alone. The supersession file records replacement of the October 1 report on October 4, before the cutoff, but gives no validated revision magnitude.

Earlier reconciliation records also show August 8 alternatives of 4,209 cases and 1,916 deaths versus the retained 4,294 and 1,960, August 25 alternative deaths of 2,755 versus the retained 2,744, and August 2 investigation alternatives of 14,466 versus the retained 14,050. These alternatives are described only to disclose disagreements; every count calculation uses the reference CSV.

Net contribution: continuing reporting confirms a functioning reporting stream, while discrepancies add measurement uncertainty. Neither identifies a signed change in permanent completeness. No correction or late report is counted as permanently missed.

## Combining signals and comparing the mounted prior

The September 29 prior had September 26 anchors of 8,067 cases and 3,901 deaths; both still agree with the current reference series. Its case/death median reporting rates were 0.430/0.580, with central 90% intervals [0.160, 0.830]/[0.270, 0.940]. The new counts preserve essentially the same apparent CFR. The higher isolation-to-case ratio and newly documented reconciliation conflict are insufficient to determine permanent omissions, and no true-event denominator has appeared. The 375 additional case reports and 179 death reports cannot validate or falsify the prior rates or establish calibration.

I therefore retain the prior marginal distributions after reassessment. What changes is the anchor, the count-based diagnostics, contextual totals, and the accounting of the October report conflict. There is no evidence-based numerical shift or narrowing of the completeness distribution. Inventing a small update from elapsed time or larger cumulative counts would imply ascertainment information the repository does not contain.

The combination is expert elicitation, not a weighted average of proxy ratios. Each newly assessed signal receives zero numerical update because it does not identify permanent loss; this does not assert that the corresponding mechanism has zero real effect. The weak visibility prior supplies the median case/death difference. Missing direct ascertainment measures, unknown true CFR, outcome timing, and harmonization uncertainty supply the wide tails. In particular, the selected medians are prior-dominated: these files cannot uniquely distinguish them from other plausible centres within the intervals.

The elicited reporting-rate knots are:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

Every knot is a judgment rather than a count-derived estimate. The case endpoints permit both severe omission and relatively high completeness; death endpoints allow substantial unobserved mortality while admitting near-complete capture. Each 90% reporting-rate interval has width 0.670: 0.830 - 0.160 and 0.940 - 0.270. The upper halves are wider than the lower halves around the medians, admitting substantially better ascertainment than the central prior. No precision gain is assigned merely because cumulative counts grew.

Define one continuous distribution per metric by a piecewise-linear quantile function Q_R(p), interpolating these knots and adding endpoints Q_cases(0) = 0.050, Q_deaths(0) = 0.100, and Q_cases(1) = Q_deaths(1) = 1.000. The support endpoints are additional judgment calls that complete the distributions; they do not alter any requested percentile. They enforce strictly positive reporting rates and permit completeness up to 1.

Hand interpolation at five-percentile steps gives:

- Cases, p05 to p25: (0.280 - 0.160)/4 = 0.030 per step; p25 to p50: (0.430 - 0.280)/5 = 0.030; p50 to p75: (0.630 - 0.430)/5 = 0.040; p75 to p95: (0.830 - 0.630)/4 = 0.050.
- Deaths, p05 to p25: (0.430 - 0.270)/4 = 0.040; p25 to p50: (0.580 - 0.430)/5 = 0.030; p50 to p75: (0.780 - 0.580)/5 = 0.040; p75 to p95: (0.940 - 0.780)/4 = 0.040.

## All quantiles and hand transforms

Set U = 1 - R and F = 1/R. Both decrease with R, so Q_U(p) = 1 - Q_R(1-p) and Q_F(p) = 1/Q_R(1-p). Medians map directly; interval endpoints swap. Transform the exact elicited/interpolated rates, then round rates to three decimals and factors to two.

The table lists each hand subtraction and reciprocal result at each reporting-rate percentile. The R columns run from CSV lo90 through hi90 top to bottom; U and F must be read bottom to top for their CSV rows. Thus every CSV numerical entry is fixed by the knots, the interpolation increments, and these transforms.

| R percentile | Case R | Case 1-R | Case 1/R rounded | Death R | Death 1-R | Death 1/R rounded |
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

CSV column mapping is lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95.

Examples that expose the rounding and reversal:

- Case median: U = 1 - 0.430 = 0.570; F = 1/0.430 = 100/43 = 2.325581... -> 2.33.
- Death median: U = 1 - 0.580 = 0.420; F = 1/0.580 = 50/29 = 1.724138... -> 1.72.
- Case factor lo90 = 1/0.830 = 1.204819... -> 1.20; hi90 = 1/0.160 = 6.25. Case underreporting lo90 = 1 - 0.830 = 0.170; hi90 = 1 - 0.160 = 0.840.
- Death factor lo90 = 1/0.940 = 1.063830... -> 1.06; hi90 = 1/0.270 = 3.703704... -> 3.70. Death underreporting lo90 = 0.060; hi90 = 0.730.
- Interior examples: case factor lo40 = 1/0.590 = 1.694915... -> 1.69; death factor hi40 = 1/0.460 = 2.173913... -> 2.17; death underreporting hi40 = 1 - 0.460 = 0.540.

## Implied totals for context, with delay kept separate

Scaling the reported anchors by permanent-omission factors alone gives the following illustrative totals, using unrounded rates rather than rounded factors:

- Cases, median: 8,442/0.430 = 844,200/43 = 19,632.56 approximately. Central 90% scaled range: 8,442/0.830 = 844,200/83 = 10,171.08 approximately, to 8,442/0.160 = 844,200/16 = 52,762.50.
- Deaths, median: 4,080/0.580 = 408,000/58 = 7,034.48 approximately. Central 90% scaled range: 4,080/0.940 = 408,000/94 = 4,340.43 approximately, to 4,080/0.270 = 408,000/27 = 15,111.11 approximately.

These are context-only scaled anchors, not complete true-event total nowcasts. If B_m denotes additional eventual confirmations of events through the anchor that are absent from the reported anchor, E_m = A_m + B_m and the correct total is T_m = (A_m+B_m)/R_m. B_m is neither estimated here nor substituted with an isolation stock or recent report increment. The interpretation also presumes the reported cumulative series represents events through its stated date; individual event dates cannot be audited here. The CSV contains only the eventual reporting rate and its transforms, so temporary reporting absence is not counted as permanent loss.

## Manual self-check

Output paths are `forecasts/underreporting/2026-10-06.csv` and `reasoning/2026-10-06_underreporting.md`. Neither date-specific file existed at discovery, so no rerun suffix was required.

The CSV has six data rows: cases and deaths each have reporting_rate, underreporting_rate, and underreporting_factor. The header matches the requested 24 columns exactly: five labels and nineteen quantiles, with no horizon or days_from_anchor. All rows use forecast_date 2026-10-06, anchor_date 2026-10-02, and country DRC.

Manual comparison against the complete table confirms all reporting-rate values are in (0,1], all underreporting-rate values in [0,1), and all factors at least 1. Every row obeys lo90 <= lo80 <= lo70 <= lo60 <= lo50 <= lo40 <= lo30 <= lo20 <= lo10 <= median <= hi10 <= hi20 <= hi30 <= hi40 <= hi50 <= hi60 <= hi70 <= hi80 <= hi90. Each median and bound comes from the same metric-specific distribution under subtraction or reciprocal with reversal, within the stated rounding. The reported rate ranges are 0.160–0.830 for cases and 0.270–0.940 for deaths; transformed underreporting ranges are 0.170–0.840 and 0.060–0.730, and factor ranges 1.20–6.25 and 1.06–3.70.

The case/death difference is explicitly a weak visibility prior, constrained only loosely by the stable fatality ratio and qualified by absent direct mechanism data. Every CSV value is traceable to the elicited knots and hand transforms; every current-outbreak observation is from a repository file actually read. Alternative metadata values are identified as disagreements, all count arithmetic uses the reference series, and illustrative assumptions are distinguished from evidence. Main uncertainties are the unobserved true-event denominators, unknown expected fatality, outcome and reporting timing, missing community/contact/final-classification/access indicators, and source harmonization.
