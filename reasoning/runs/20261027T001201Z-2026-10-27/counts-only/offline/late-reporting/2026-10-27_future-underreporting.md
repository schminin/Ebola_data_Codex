DRC reporting-delay / backfill nowcast, issued 2026-10-27

For the occurrence week October 19–25, the median fraction not reported by its closing Sunday is 0.240 for cases (central 90% interval 0.096–0.564) and 0.300 for deaths (0.111–0.705). These are subjective uncertainty distributions over population fractions conditional on eventual reporting as confirmed. The aggregate data cannot identify occurrence-to-report delays; these estimates are substantially prior-driven, and the intervals are not empirically calibrated confidence intervals. Never-reported events are outside every denominator and scenario.

Frame and sources

The runtime contract, corroborated by `run-context.json` and `bundle-metadata.json`, sets forecast_date to 2026-10-27 and the information cutoff to 2026-10-27T00:39:54Z. The latest Sunday on or before that date is 2026-10-25. Cases are assigned to the cohort by symptom onset during October 19–25; deaths by date of death during those dates. Each denominator is that cohort's eventual confirmed reports, not a cumulative outbreak total or a reporting-week increment.

The latest reference row containing either confirmed metric is October 24. Thus anchor_date = 2026-10-24, with case anchor 9,964 and death anchor 4,841. Both metrics are present on that date. The cohort includes Sunday October 25 even though the series stops on Saturday. The horizon dates and week endings are October 25 for 0, November 1 for +1, November 8 for +2, November 15 for +3, and November 22 for +4. All output rows refer to DRC.

Files actually read and used:

- `data/processed/DRC_numerical_data_daily.csv`: full reference series through October 24. This is the source of every surveillance count and difference below unless explicitly called an alternative metadata value.
- `data/processed/DRC_numerical_data_daily_metadata.json`: endpoint provenance, fallback records, and conflict records. Relevant sections were read directly; unrelated truncated portions were not used.
- `data/processed/outdated_INSP_reports.csv`: report supersession registry, without paired numerical revisions.
- `reasoning/2026-10-20_future-underreporting.md`: newest mounted prior reasoning, supplying the previous scenario prior and a limited record of earlier observed totals.
- `prior_forecasts/future_underreporting/2026-10-20.csv`: previous forecast for the October 12–18 occurrence cohort.
- `run-context.json` and `bundle-metadata.json`: frozen issue time and counts-only, offline setting.

Directory discovery found no mounted occurrence/report linkage, onset curve, reporting triangle, full historical vintages, or narrative epidemiological summaries. Metadata URLs and raw-file references were not retrieved. Only population surveillance material was used; no biological or clinical operational material was sought or used. All calculations and output values were worked out by hand. Tools only discovered/read files and wrote literal text; no computational script, calculator, or executable forecast validator was used.

The bundle's available_at equals the permitted cutoff. Individual original publication timestamps are not fully documented. In particular, metadata's top-level checked_at is July 17 despite its October records, so that timestamp does not prove row-level publication timing. I use the frozen bundle as the availability boundary and no information after it. The metadata's GitHub confirmed series ends October 21 at 9,765 cases and 4,727 deaths; the combined reference extends through October 24 using fallback records, with the latest metadata values agreeing with the reference anchors. No same-date output existed, so the unsuffixed filenames are used.

New evidence and arithmetic

The latest six observed reporting days have the following additions, calculated by successive subtraction:

| Report date | Cases | Deaths |
| --- | ---: | ---: |
| October 19 | 9,637 − 9,552 = 85 | 4,646 − 4,602 = 44 |
| October 20 | 9,704 − 9,637 = 67 | 4,687 − 4,646 = 41 |
| October 21 | 9,765 − 9,704 = 61 | 4,727 − 4,687 = 40 |
| October 22 | 9,816 − 9,765 = 51 | 4,757 − 4,727 = 30 |
| October 23 | 9,876 − 9,816 = 60 | 4,803 − 4,757 = 46 |
| October 24 | 9,964 − 9,876 = 88 | 4,841 − 4,803 = 38 |

Cases: 85 + 67 + 61 + 51 + 60 + 88 = 412 = 9,964 − 9,552. Deaths: 44 + 41 + 40 + 30 + 46 + 38 = 239 = 4,841 − 4,602. October 25 is unavailable, not a zero. These are six-day publication increments, not the target occurrence cohort's reports.

For an equal-duration comparison, October 12–17 added 9,455 − 9,066 = 389 cases and 4,561 − 4,381 = 180 deaths. The new six-day increments increase by 412 − 389 = 23 cases, with 23/389 approximately 5.9%, and 239 − 180 = 59 deaths, with 59/180 approximately 32.8%. Death additions have increased appreciably. This could reflect changing occurrence incidence, attribution of older deaths, or reporting timing; there is no cohort linkage to distinguish them. The largest observed day accounts for 88/412 approximately 21.4% of case additions and 46/239 approximately 19.2% of death additions. No single day dominates these six days, although a distributed backlog release cannot be excluded.

Recent complete Sunday-to-Sunday increments provide context:

| Week ending | Cases | Deaths |
| --- | ---: | ---: |
| September 27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| October 4 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| October 11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| October 18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

The incomplete October 25 week must not be compared with these as though it covered seven reporting days. Nor can its report additions be divided by assumed same-week completeness to estimate its eventual occurrence cohort: those additions contain unknown contributions from other cohorts.

Historical concentration is visible on July 22: 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. The week ending July 26 added 3,262 − 2,423 = 839 cases and 1,437 − 967 = 470 deaths. Hence that day's shares were 369/839 approximately 44.0% and 236/470 approximately 50.2%. This supports allowing reporting irregularity, but does not establish the size or age of an actual backlog, and cannot identify an October delay distribution.

October 7 and 8 still have blank confirmed fields. October 9's difference from October 6 is 8,914 − 8,728 = 186 cases and 4,315 − 4,205 = 110 deaths across three days. Averages are 186/3 = 62 and 110/3 approximately 36.7 per day. Treating those three-day increments as a one-day catch-up would exaggerate the reporting signal.

Source disagreements and revision limits

The latest metadata conflict affecting confirmed counts is October 11: parser cases 9,065 versus retained reference 9,066. All calculations use 9,066. Metadata also supplies alternative case/death values 4/2 for October 7–8 where the reference is blank, and 4/2 conflicts for October 1, 4, 5, and 6 where the larger reference cumulative values are retained. Those alternatives are not substituted or interpreted as a backlog. Earlier conflicts include August 8 alternative totals 4,209/1,916 versus retained 4,294/1,960 and August 25 alternative deaths 2,755 versus retained 2,744. These are source conflicts rather than observed occurrence-week revisions.

The supersession registry's newest entry replaces an October 1 report on October 4 at 14:35:43.819021 UTC; it gives no numerical change. The prior reasoning's cited October 12–18 confirmed totals, including its October 18 anchor 9,552/4,602, agree with the current reference. Thus no revision is visible in that limited comparison. No full earlier CSV vintage is mounted, so a comprehensive revision audit is unavailable.

Prior forecast comparison and this week's decision

The October 20 forecast targeted October 12–18, anchored on October 18. It predicted U medians of 0.240/0.300 for cases/deaths, +1 late fractions 0.110/0.120, and +1 residual fractions 0.130/0.180. Its first follow-up week ends October 25, but the current series only observes that reporting week through October 24. The observed increases since its anchor are 412 cases and 239 deaths, calculated above.

Those increases cannot be apportioned to the prior occurrence cohort, the new cohort, or earlier events. Even a complete October 25 cumulative total would not identify this allocation. Therefore the earlier cohort's actual fill-in, forecast error, and interval coverage remain unobservable; the new totals neither validate nor refute the prior fractions. In particular, the death increase is not evidence that 239 deaths from the prior cohort arrived late.

I retain the numerical scenario distribution after reassessing the new evidence. The retained prior is a weakly identified modeling judgment, not an empirical fit or a copy of the prior narrative. Changed items are the cohort and horizon dates, anchor, six-day reporting evidence, death-growth assessment, and explicit loss of closing-Sunday coverage. There is no defensible measured update to delay parameters. I do not narrow intervals, and I do not mechanically add one seventh to U because a report-date endpoint is missing: the estimand is reporting by Sunday, not visibility in this extract by Saturday. The absent endpoint reduces what can be assessed rather than measuring extra biological-event-to-report delay. The already broad prior supports large deficits; retaining it assumes no identified regime change during this week.

What the data do and do not say about delays

The latest occurrence cohort is subject to right-truncation, but its magnitude is unmeasured. There is no explicit incomplete-epidemiological-week flag; incomplete report-date coverage is inferred directly from the missing Sunday. Onset-to-report and death-to-report gaps, aggregate turnaround, current quantified reporting backlog, testing-volume changes or scale-up, and geographical or insecurity-specific delay effects are unavailable. Suspected-event and isolation counts are not treated as eventual confirmed-cohort backlogs. Scale-up could accelerate new reports while also exposing older events, but the permitted evidence cannot assess that confounding.

The central assumptions are 76% same-week reporting for cases and 70% for deaths, with most initially missing reports arriving in +1 and +2 and a smaller tail beyond +4. The modestly larger and slower death deficit reflects the general epidemiological possibility of retrospective attribution; it is not an outbreak-measured difference. Exact fractions, endpoint widths, tail shape, and the dependence below are judgment calls inherited as a prior. Historical concentration and missing linkage justify broad uncertainty qualitatively, not their exact numerical values. Fast scenarios allow prompt reporting, while slow scenarios allow substantially incomplete weeks and persistent later reporting. No specific operational mechanism is asserted for either scenario.

Joint scenario construction

Let U denote the fraction unreported at the end of the occurrence week; L1–L4 the incremental fractions arriving in weeks +1 through +4; R the fraction arriving after +4; and Sk the fraction still unreported at the end of week +k. Define U = L1 + L2 + L3 + L4 + R, and Sk = U minus the sum of L1 through Lk. The same-week fraction is 1 − U. R consists entirely of eventual reports; never-reported events have no mass here.

The scenario knots are:

| Metric / uncertainty rank p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases / 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases / 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases / 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths / 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths / 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths / 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Take p uniformly distributed on [0,1] and interpolate each component linearly between neighboring knots. For p ≤ 0.5, x(p) = x(0) + 2p[x(0.5) − x(0)]; above 0.5, x(p) = x(0.5) + (2p − 1)[x(1) − x(0.5)]. This defines uncertainty over population delay distributions, not the delay rank of a person. Use one common p for all delayed components and both metrics: perfect positive rank dependence. A larger initial deficit accompanies larger absolute late fractions and a relatively longer tail. For example case L1/U is 0.050/0.080 = 0.625 at the low knot, 0.110/0.240 approximately 0.458 centrally, and 0.170/0.600 approximately 0.283 at the high knot. This restrictive assumption excludes timing reallocations at fixed U; it is not an inferred correlation. Cross-metric dependence does not affect the requested marginal quantiles.

Manual derivation of all CSV entries

For each output row let m be its central knot, a = [m − x(0)]/10, and b = [x(1) − m]/10. These are changes per five percentile points. At central interval width X = 10,20,...,90, loX = m − (X/10)a and hiX = m + (X/10)b. Thus the CSV columns are m−9a, m−8a, ..., m−a, m, m+b, ..., m+9b, corresponding to probabilities 0.05, 0.10, ..., 0.95. This table and formula determine every numeric CSV cell without rounding ambiguity:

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

For example, case L2 has a = (0.060−0.010)/10 = 0.005 and b = (0.130−0.060)/10 = 0.007. Its lo50 = 0.060−5×0.005 = 0.035 and hi50 = 0.060+5×0.007 = 0.095. Case U steps are 0.006+0.005+0.002+0.001+0.002 = 0.016 and 0.006+0.007+0.007+0.006+0.010 = 0.036. Death U steps are 0.007+0.005+0.004+0.002+0.003 = 0.021 and 0.006+0.008+0.009+0.009+0.013 = 0.045. Removing successive L steps gives each S step: death S2 has a = 0.021−0.007−0.005 = 0.009 and b = 0.045−0.006−0.008 = 0.031. Case U lo90/hi90 are 0.240−0.144 = 0.096 and 0.240+0.324 = 0.564; death U limits are 0.300−0.189 = 0.111 and 0.300+0.405 = 0.705.

Median accounting, speed, and implied counts

Cases: 0.110+0.060+0.030+0.015+0.025 = 0.240. Successive residuals are 0.240−0.110 = 0.130; 0.130−0.060 = 0.070; 0.070−0.030 = 0.040; 0.040−0.015 = 0.025.

Deaths: 0.120+0.080+0.045+0.025+0.030 = 0.300. Residuals are 0.300−0.120 = 0.180; 0.180−0.080 = 0.100; 0.100−0.045 = 0.055; 0.055−0.025 = 0.030.

On the central path, initially missing reports arriving within two weeks are (0.110+0.060)/0.240 = 0.170/0.240 approximately 70.8% for cases and (0.120+0.080)/0.300 = 0.200/0.300 approximately 66.7% for deaths. Within four weeks the shares are 0.215/0.240 approximately 89.6% and 0.270/0.300 = 90.0%. These describe the central path, not marginal quantiles of ratios. The whole-cohort shares arriving after +4 are 0.025 for cases (90% interval 0.007–0.115) and 0.030 for deaths (0.003–0.147).

Let Nc and Nd denote unknown eventual reported cohort sizes. Implied missing counts are 0.240Nc and 0.300Nd; late case counts in +1 through +4 are 0.110Nc, 0.060Nc, 0.030Nc, 0.015Nc, followed by 0.025Nc after +4. Death counterparts are 0.120Nd, 0.080Nd, 0.045Nd, 0.025Nd, followed by 0.030Nd. Absolute cohort counts cannot be identified here without a separate occurrence-incidence assumption. For numerical context only, multiplying every central fraction by a hypothetical 1,000 eventual reports gives:

| Metric per 1,000 eventual reports | Same-week | Missing at 0 | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

For example 1,000×0.110 = 110; the missing count intervals on that scale are 96–564 and 111–705. These normalized counts are not estimated outbreak cohort sizes. Neither multiplying by cumulative anchors nor treating the six-day additions as same-cohort reports would give valid absolute late counts.

Manual self-check

The output contains two groups of nine data rows: one U, four L, and four S, giving 18 rows. The requested header has eight labels and nineteen quantiles, giving 27 columns; it is reproduced exactly. Dates and horizons follow the frame above. Fractions are printed to three places and are exact thousandths under this construction.

At the endpoint knots, case delayed sums are 0.050+0.010+0.010+0.005+0.005 = 0.080 and 0.170+0.130+0.100+0.075+0.125 = 0.600; death sums are 0.050+0.030+0.005+0.005+0.000 = 0.090 and 0.180+0.160+0.135+0.115+0.160 = 0.750. Adding same-week mass yields one, and interpolation preserves this on every path. All components are nonnegative; U is at most 0.750, so fractions lie in [0,1]. Positive a and b give the required ascending quantiles.

At p=0.05, the case delayed sum is 0.056+0.015+0.012+0.006+0.007 = 0.096 and the death sum is 0.057+0.035+0.009+0.007+0.003 = 0.111. At p=0.95, they are 0.164+0.123+0.093+0.069+0.115 = 0.564 and 0.174+0.152+0.126+0.106+0.147 = 0.705. The upper 95th-percentile residual sequences are 0.400, 0.277, 0.184, 0.115 for cases and 0.531, 0.379, 0.253, 0.147 for deaths. More generally U−S1=L1 and Sk−S(k+1)=L(k+1) are nonnegative at every p, proving residual monotonicity and S≤U at every quantile. All delayed components increase with the common p, so their marginal quantiles select the same joint path. Quantile sums therefore agree exactly here, including medians; this is a consequence of the imposed dependence, not a general quantile identity.

The principal limitations are absent occurrence linkage and denominators, missing Sunday coverage, unmeasured reporting-delay drivers, incomplete vintage and publication provenance, and restrictive scenario dependence. This is a reporting-delay/backfill nowcast for the latest occurrence week among eventual confirmed reports; it is not a four-week count forecast and excludes never-reported cases and deaths.

Outputs: `forecasts/future_underreporting/2026-10-27.csv` and `reasoning/2026-10-27_future-underreporting.md`.
