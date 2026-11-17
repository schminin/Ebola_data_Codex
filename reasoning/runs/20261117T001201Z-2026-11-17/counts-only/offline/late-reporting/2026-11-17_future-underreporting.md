DRC reporting-delay nowcast issued 2026-11-17

For the November 9–15 occurrence cohort, the median fraction still unreported at the close of November 15 is 0.240 for cases (central 90% interval 0.096–0.564) and 0.300 for deaths (0.111–0.705). These are subjective uncertainty quantiles of population reporting fractions, conditional on eventual reporting as confirmed. The counts-only data do not identify the delay distribution. The numerical prior is retained after examining this issue's new observations; the intervals are not empirically calibrated confidence intervals.

Runtime, cohort, and sources

The pipeline contract and `run-context.json` give forecast_date 2026-11-17 and issue time 2026-11-17T00:37:04Z. `bundle-metadata.json` gives the same availability boundary and labels the input counts-only. Only the supplied frozen repository was used. The latest Sunday on or before forecast_date is November 15. Cases belong to the cohort by symptom onset on November 9–15 inclusive; deaths belong by date of death on those dates. Denominators include only events that will eventually be reported as confirmed, excluding never-reported events.

The reference series ends on November 14, with both confirmed metrics present: anchor_date = 2026-11-14, cases anchor = 11,376, deaths anchor = 5,568. These are cumulative reported totals, not occurrence-cohort denominators. The final Sunday is absent from the extract; the target is nevertheless completeness by November 15, not by November 14.

| Horizon | horizon_week_ending = horizon_date | Reporting period or endpoint |
| --- | --- | --- |
| 0 | 2026-11-15 | Unreported at the end of the November 9–15 cohort week |
| +1 | 2026-11-22 | Arrivals during November 16–22; residual at November 22 |
| +2 | 2026-11-29 | Arrivals during November 23–29; residual at November 29 |
| +3 | 2026-12-06 | Arrivals during November 30–December 6; residual at December 6 |
| +4 | 2026-12-13 | Arrivals during December 7–13; residual at December 13 |

Files actually read and used:

- `data/processed/DRC_numerical_data_daily.csv`: reference cumulative counts, including recent daily rows and Sunday endpoints. All observed counts used below come from this file, except explicitly labeled metadata alternatives.
- `data/processed/DRC_numerical_data_daily_metadata.json`: latest confirmed endpoints, source-conflict records, and provenance limitations.
- `data/processed/outdated_INSP_reports.csv`: supersession registry; no numerical revision amounts.
- `reasoning/2026-11-10_future-underreporting.md`: latest mounted prior reasoning and its earlier coverage and totals.
- `prior_forecasts/future_underreporting/2026-11-10.csv`: prior forecast targeting November 2–8, used for the explicit comparison below.
- `run-context.json` and `bundle-metadata.json`: date, cutoff, and frozen-bundle availability.

Directory searches found only processed counts and metadata for DRC, without an occurrence/report linkage, reporting triangle, or epidemiological narrative. Other-country data were not used. No internet or metadata URLs were accessed, and no operational biological or clinical material was used. Tools only located, read, and wrote files; all arithmetic, scenario construction, quantiles, and numerical checks were done by hand. No same-date forecast or reasoning file existed when output names were selected.

The metadata's checked_at remains July 17 despite November endpoints. It is not a trustworthy November publication timestamp. Both component endpoint records agree with the reference's November 14 totals. Original publication times are not comprehensively recorded; eligibility relies on the pipeline's frozen-bundle cutoff, and independent verification of every original publication time is unavailable. No observation later than the supplied cutoff is used.

Current increments and truncation evidence

The latest six covered days within the target week add the following amounts, calculated directly from adjacent reference rows:

| Date | Cases added | Deaths added |
| --- | ---: | ---: |
| November 9 | 11,042 − 10,990 = 52 | 5,387 − 5,354 = 33 |
| November 10 | 11,114 − 11,042 = 72 | 5,433 − 5,387 = 46 |
| November 11 | 11,197 − 11,114 = 83 | 5,471 − 5,433 = 38 |
| November 12 | 11,254 − 11,197 = 57 | 5,505 − 5,471 = 34 |
| November 13 | 11,316 − 11,254 = 62 | 5,532 − 5,505 = 27 |
| November 14 | 11,376 − 11,316 = 60 | 5,568 − 5,532 = 36 |

Case additions sum to 52+72+83+57+62+60 = 386 = 11,376−10,990. Death additions sum to 33+46+38+34+27+36 = 214 = 5,568−5,354. There is no isolated large release apparent in these daily additions, but steady reporting can still contain distributed retrospective reports. These are report-series increments, not same-day occurrence counts.

The preceding comparable six days, November 2–7, added 10,920−10,532 = 388 cases and 5,323−5,126 = 197 deaths. The latest comparison is therefore 386−388 = −2 cases, a decrease of 2/388 approximately 0.5%, and 214−197 = 17 deaths, an increase of 17/197 approximately 8.6%. Cases are almost unchanged while deaths increased modestly. This pattern does not distinguish a change in occurrence incidence from a change in reporting delay or retrospective attribution.

November 2 has no row. The November 1–3 bridge is 10,668−10,532 = 136 cases and 5,198−5,126 = 72 deaths across two days; it is not evidence of a one-day backlog dump. November 15 is also absent, not zero. The last case increment, 60, lies within the other latest daily increments of 52–83; the last death increment, 36, lies within 27–46. Thus there is no terminal collapse in the observed six days that would independently justify increasing the delay fraction.

| Complete reporting week ending | Cases added | Deaths added |
| --- | ---: | ---: |
| October 18 | 9,552−9,066 = 486 | 4,602−4,381 = 221 |
| October 25 | 10,060−9,552 = 508 | 4,887−4,602 = 285 |
| November 1 | 10,532−10,060 = 472 | 5,126−4,887 = 239 |
| November 8 | 10,990−10,532 = 458 | 5,354−5,126 = 228 |

The newly visible November 8 Sunday contributes 10,990−10,920 = 70 cases and 5,354−5,323 = 31 deaths. Accordingly, the earlier six-day totals become 388+70 = 458 and 197+31 = 228. The completed November 8 week is lower than November 1 by 472−458 = 14 cases, 14/472 approximately 3.0%, and 239−228 = 11 deaths, 11/239 approximately 4.6%. These modest reporting-week changes cannot be interpreted as onset-cohort revisions.

The extract is incomplete for the latest reporting week, and the eventual occurrence cohort is right-truncated by the forecast cutoff. No explicit incomplete-epidemiological-week flag is supplied. Missing Sunday coverage does not establish that one seventh of the cohort was unreported on Sunday, nor justify assigning Sunday's unknown reports to late week +1. That observation gap remains uncertainty about the horizon-0 target.

Revision audit and prior-forecast comparison

The November 10 reasoning's reference endpoints for October 25, October 31, November 1, and November 7 match the current series. Its November 3–7 daily totals also match. The new November 8 endpoint completes coverage that was absent at the previous issue; it does not revise a known occurrence-week total. No complete earlier numerical vintage or occurrence-dated revision history is mounted, so this comparison cannot exclude revisions elsewhere or estimate a backfill triangle.

Metadata source conflicts remain: November 6 cases are 10,878 in the reference versus 10,879 in the parser alternative; October 11 cases are 9,066 versus 9,065. October 30 deaths are 5,058 in the reference versus 5,372 in the parser alternative, a difference of 5,372−5,058 = 314. The latter is a source disagreement, not 314 observed late deaths. All calculations use the reference series. The latest supersession registry entry concerns an October 1 report replaced on October 4 and supplies no revision magnitude. No later numerical revision signal is established by that registry.

The mounted November 10 forecast targeted November 2–8. Its median initially unreported fractions were 0.240 for cases and 0.300 for deaths; it assigned +1 late fractions of 0.110 and 0.120, leaving +1 residuals of 0.130 and 0.180 by November 15. The new extract covers only through November 14, so even that follow-up reporting week is incomplete. Since the prior cohort's November 8 endpoint, the series adds 386 cases and 214 deaths. Since the prior anchor November 7, it adds 11,376−10,920 = 456 cases and 5,568−5,323 = 245 deaths, also 70+386 = 456 and 31+214 = 245.

Those additions mix unknown occurrence cohorts. None is specifically identifiable as fill-in of November 2–8. Actual prior-cohort completeness, prediction errors, and interval coverage therefore cannot be calculated, and the totals neither validate nor refute the prior delay fractions. Learning from this update is limited to continued relatively regular aggregate reporting, a completed earlier reporting week, and no identified new delay driver. I retain the numerical delay scenarios after this comparison: changing them in response to the 17 additional deaths in the six-day comparison would impose an unsupported incidence-versus-delay attribution. Cohort dates, anchors, horizons, comparisons, and the evidence assessment are updated. Retention is a judgment of insufficient evidence for a change, not proof of a constant delay regime.

Delay assumptions and missing signals

The available files do not measure current backlog magnitude or age, report-date versus onset-date gaps, death-date attribution gaps, aggregate turnaround, testing volume or scale-up, or delay effects of insecure areas. They do not identify a recent release as a backlog dump. Suspected and isolation totals are not confirmed-cohort backlog denominators and are not used to set the fractions. Testing scale-up can both speed catch-up and reveal older events in general, but neither effect is measured here. The data cannot determine whether delays concentrate in one to two weeks or persist for three to four or more weeks.

The central assumption is 76% same-week reporting for cases and 70% for deaths, with most of the missing reports arriving in the next two weeks. General population-surveillance knowledge motivates slower and more uncertain retrospective death attribution; this metric difference is not estimated from the current outbreak counts. Broad low- and high-delay scenarios preserve substantial uncertainty, including a persistent tail after four weeks. The exact central fractions, endpoints, allocation across weeks, interpolation, and dependence are all explicit subjective judgments inherited as a prior and reassessed against the new evidence. There is no fitted mapping from daily additions to delay fractions.

Joint scenarios and hand derivation of all CSV values

Write U for unreported_this_week, L1 through L4 for incremental late_report_fraction, R for reports arriving after +4, and S1 through S4 for still_unreported_fraction. On every scenario:

U = L1+L2+L3+L4+R;
S1 = L2+L3+L4+R;
S2 = L3+L4+R;
S3 = L4+R;
S4 = R.

Same-week reporting is 1−U. Every event in R eventually appears; no mass represents never-reported events. Let uncertainty rank p be uniform on [0,1]. The following three knots per metric specify whole population delay distributions:

| Metric | p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases | 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases | 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths | 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths | 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths | 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Between p=0 and 0.5, interpolate each component as x(p)=x(0)+2p[x(0.5)−x(0)]. Between p=0.5 and 1, use x(p)=x(0.5)+(2p−1)[x(1)−x(0.5)]. This is an analytic joint distribution specified by coherent scenarios; no simulation or numerical code is used. The same rank drives all delayed components and both metrics, assuming perfect positive rank dependence. Greater missing mass accompanies greater absolute late fractions and a heavier relative tail. This restrictive dependence omits independent uncertainty about timing at a fixed U. Cross-metric dependence does not affect the requested marginal quantiles.

For each row let m=x(0.5), a=[m−x(0)]/10, and b=[x(1)−m]/10. For central interval X=10,20,...,90:

loX = m−(X/10)a; hiX = m+(X/10)b.

Thus CSV order is m−9a, m−8a, ..., m−a, m, m+b, ..., m+9b, representing percentiles 5,10,...,95. The table below supplies every row's manual arithmetic inputs; together with the date table it reconstructs every CSV cell.

| Metric | Quantity | Horizon | m | a | b |
| --- | --- | --- | ---: | ---: | ---: |
| cases | unreported_this_week | 0 | 0.240 | 0.016 | 0.036 |
| cases | late_report_fraction | +1 | 0.110 | 0.006 | 0.006 |
| cases | late_report_fraction | +2 | 0.060 | 0.005 | 0.007 |
| cases | late_report_fraction | +3 | 0.030 | 0.002 | 0.007 |
| cases | late_report_fraction | +4 | 0.015 | 0.001 | 0.006 |
| cases | still_unreported_fraction | +1 | 0.130 | 0.010 | 0.030 |
| cases | still_unreported_fraction | +2 | 0.070 | 0.005 | 0.023 |
| cases | still_unreported_fraction | +3 | 0.040 | 0.003 | 0.016 |
| cases | still_unreported_fraction | +4 | 0.025 | 0.002 | 0.010 |
| deaths | unreported_this_week | 0 | 0.300 | 0.021 | 0.045 |
| deaths | late_report_fraction | +1 | 0.120 | 0.007 | 0.006 |
| deaths | late_report_fraction | +2 | 0.080 | 0.005 | 0.008 |
| deaths | late_report_fraction | +3 | 0.045 | 0.004 | 0.009 |
| deaths | late_report_fraction | +4 | 0.025 | 0.002 | 0.009 |
| deaths | still_unreported_fraction | +1 | 0.180 | 0.014 | 0.039 |
| deaths | still_unreported_fraction | +2 | 0.100 | 0.009 | 0.031 |
| deaths | still_unreported_fraction | +3 | 0.055 | 0.005 | 0.022 |
| deaths | still_unreported_fraction | +4 | 0.030 | 0.003 | 0.013 |

For example, case L2 has a=(0.060−0.010)/10=0.005 and b=(0.130−0.060)/10=0.007. Its lo50 is 0.060−5×0.005=0.035 and hi50 is 0.060+5×0.007=0.095. Case U steps sum to a=0.006+0.005+0.002+0.001+0.002=0.016 and b=0.006+0.007+0.007+0.006+0.010=0.036. Death U steps are a=0.007+0.005+0.004+0.002+0.003=0.021 and b=0.006+0.008+0.009+0.009+0.013=0.045. Residual steps are differences: death S2 has a=0.021−0.007−0.005=0.009 and b=0.045−0.006−0.008=0.031. The other residual rows follow the same component sums shown in their definitions.

Headline 90% limits are 0.240−9×0.016=0.096 and 0.240+9×0.036=0.564 for cases; 0.300−9×0.021=0.111 and 0.300+9×0.045=0.705 for deaths. All displayed fractions are exact thousandths under this construction, with no rounding correction.

Backfill speed and implied count context

Median case missing mass is 0.110+0.060+0.030+0.015+0.025=0.240. Residuals are 0.240−0.110=0.130, 0.130−0.060=0.070, 0.070−0.030=0.040, and 0.040−0.015=0.025. Median death missing mass is 0.120+0.080+0.045+0.025+0.030=0.300. Its residuals are 0.300−0.120=0.180, 0.180−0.080=0.100, 0.100−0.045=0.055, and 0.055−0.025=0.030.

At the central scenario, two weeks recover (0.110+0.060)/0.240=0.170/0.240 approximately 70.8% of initially missing case reports and (0.120+0.080)/0.300=0.200/0.300 approximately 66.7% of initially missing death reports. Four weeks recover 0.215/0.240 approximately 89.6% and 0.270/0.300=90.0%, respectively. These are ratios on the central scenario, not separately computed quantiles of ratios. The fractions of the entire cohort still missing after +4 are 0.025 for cases (90% interval 0.007–0.115) and 0.030 for deaths (0.003–0.147).

Let Nc and Nd denote the unknown eventual case and death cohort sizes. Implied initially missing counts are 0.240Nc and 0.300Nd. Incremental late counts in +1,+2,+3,+4 are (0.110Nc, 0.060Nc, 0.030Nc, 0.015Nc) and (0.120Nd, 0.080Nd, 0.045Nd, 0.025Nd). Counts after +4 are 0.025Nc and 0.030Nd. The reference lacks those cohort denominators, so actual late counts cannot be identified. For transparent scale context, the following uses hypothetical cohorts of 1,000 eventual reports each:

| Metric, per hypothetical 1,000 eventual reports | Same-week | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

These are hand multiplications, such as 1,000×0.015=15. Missing-count 90% intervals on that illustrative scale are 96–564 cases and 111–705 deaths. These are not estimates of the outbreak cohort sizes. Neither cumulative anchors nor the 386 and 214 mixed-cohort additions are substituted for Nc or Nd.

Manual self-check

There are one U, four L, and four S rows per metric, hence 9+9=18 data rows. The header is the requested eight identifiers plus nineteen quantiles, 27 columns in total. All dates match the horizon table, country is DRC, and fractions have three decimal places. The output was reviewed against the row-step table by hand.

At the case endpoint scenarios, delayed fractions sum to 0.050+0.010+0.010+0.005+0.005=0.080 and 0.170+0.130+0.100+0.075+0.125=0.600. Death endpoint sums are 0.050+0.030+0.005+0.005+0.000=0.090 and 0.180+0.160+0.135+0.115+0.160=0.750. Central sums are shown above. Same-week mass completes each sum to one, and linear interpolation preserves these identities at every p. Nonnegative components ensure all fractions lie in [0,1]. Positive a and b ensure ascending quantile order within every row.

At the 5th percentile, case missing mass is 0.056+0.015+0.012+0.006+0.007=0.096 and death mass is 0.057+0.035+0.009+0.007+0.003=0.111. At the 95th percentile these sums are 0.164+0.123+0.093+0.069+0.115=0.564 and 0.174+0.152+0.126+0.106+0.147=0.705. Upper residuals descend from 0.400 to 0.277 to 0.184 to 0.115 for cases, and 0.531 to 0.379 to 0.253 to 0.147 for deaths. Generally U−S1=L1 and Sk−S(k+1)=L(k+1) are nonnegative for every p. This proves that every residual quantile is no larger than U and decreases with horizon. Quantile sums hold exactly here, including the medians, because of the imposed common monotone rank; quantiles do not add in general.

The principal uncertainties are absent occurrence linkage and denominators, missing closing-Sunday coverage, unmeasured delay drivers, limited revision and publication provenance, and the restrictive dependence assumption. This is a reporting-delay/backfill nowcast for the most recent occurrence cohort among eventually confirmed reports. It is not a four-week count forecast and does not estimate never-reported cases or deaths.

Outputs: `forecasts/future_underreporting/2026-11-17.csv` and `reasoning/2026-11-17_future-underreporting.md`.
