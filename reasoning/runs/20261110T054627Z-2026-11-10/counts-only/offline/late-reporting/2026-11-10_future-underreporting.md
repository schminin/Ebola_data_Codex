DRC reporting-delay nowcast, issued 2026-11-10

For the November 2–8 occurrence cohort, the median fraction unreported by November 8 is 0.240 for cases, with central 90% interval 0.096–0.564, and 0.300 for deaths, with interval 0.111–0.705. These are subjective scenario quantiles among events that will eventually be reported as confirmed. The counts-only evidence does not identify a reporting-delay distribution; the estimates are substantially prior-driven and the intervals are not empirically calibrated confidence intervals. Never-reported events are excluded.

The runtime contract, `run-context.json`, and `bundle-metadata.json` agree on forecast_date 2026-11-10 and information cutoff 2026-11-10T06:09:12Z. The bundle's available_at equals that cutoff. The latest Sunday on or before forecast_date is 2026-11-08. Cases are assigned by symptom onset during November 2–8 inclusive; deaths by date of death during the same dates. Country is DRC throughout.

The last reference row with either confirmed metric is 2026-11-07. Both metrics are present: anchor cases = 10,920 and anchor deaths = 5,323. Therefore anchor_date = 2026-11-07 for all rows. These cumulative anchors are not the occurrence-cohort denominators. The extract lacks closing Sunday November 8, even though issue time is November 10.

| Horizon | horizon_week_ending, also horizon_date | Interpretation |
| --- | --- | --- |
| 0 | 2026-11-08 | Fraction unreported by the cohort week's close |
| +1 | 2026-11-15 | Reports during November 9–15, or residual at its close |
| +2 | 2026-11-22 | Reports during November 16–22, or residual at its close |
| +3 | 2026-11-29 | Reports during November 23–29, or residual at its close |
| +4 | 2026-12-06 | Reports during November 30–December 6, or residual at its close |

The repository files actually read were:

- `data/processed/DRC_numerical_data_daily.csv`: full reference series through November 7; all observed counts used in arithmetic below come from it.
- `data/processed/DRC_numerical_data_daily_metadata.json`: targeted endpoint provenance and source conflicts, including October 30 and November 6. Alternative source figures below are explicitly labeled.
- `data/processed/outdated_INSP_reports.csv`: report supersessions without numerical revision amounts.
- `reasoning/2026-11-03_future-underreporting.md`: latest mounted prior reasoning, including its recorded earlier data coverage and scenario prior.
- `prior_forecasts/future_underreporting/2026-11-03.csv`: previous forecast for the October 26–November 1 cohort.
- `run-context.json` and `bundle-metadata.json`: runtime and frozen-data boundary.

Directory searches found only counts and metadata for the DRC input, with no occurrence/report linkage, onset curve, reporting triangle, or narrative surveillance summaries. Other-country data were not used. No internet, metadata URLs, or operational source material was accessed. All arithmetic, quantile derivation, and numerical validation were performed by hand; tools only discovered, read, and wrote files. No scripts or numerical code were used. No same-date output existed, so the unsuffixed filenames are appropriate.

Original publication timestamps are not comprehensively recorded. The metadata checked_at is July 17 despite later observations, so it cannot independently authenticate November publication times. I use the supplied frozen bundle's availability boundary and no information beyond it. The component series metadata ends November 6 at 10,878 cases and 5,302 deaths; the November 7 fallback supplies the combined reference anchors and agrees with them. This is an endpoint extension, not a disagreement in same-date totals. Independent verification of every original publication time is unavailable.

Latest reporting evidence and manual arithmetic

The newly observed November 1 endpoint is 10,532 cases and 5,126 deaths. The latest six calendar days with coverage add:

| Observation | Cases added | Deaths added |
| --- | ---: | ---: |
| November 2–3 together; November 2 row absent | 10,668 − 10,532 = 136 | 5,198 − 5,126 = 72 |
| November 4 | 10,741 − 10,668 = 73 | 5,230 − 5,198 = 32 |
| November 5 | 10,803 − 10,741 = 62 | 5,267 − 5,230 = 37 |
| November 6 | 10,878 − 10,803 = 75 | 5,302 − 5,267 = 35 |
| November 7 | 10,920 − 10,878 = 42 | 5,323 − 5,302 = 21 |

Cases sum to 136 + 73 + 62 + 75 + 42 = 388 = 10,920 − 10,532. Deaths sum to 72 + 32 + 37 + 35 + 21 = 197 = 5,323 − 5,126. The two-day bridge averages 136/2 = 68 cases and 72/2 = 36 deaths per day, but neither day's individual addition is known. It must not be called a one-day backlog dump. November 8 is absent, not zero.

The comparable preceding six days, October 26–31, added 10,467 − 10,060 = 407 cases and 5,103 − 4,887 = 216 deaths. The latest six-day additions are lower by 407 − 388 = 19 cases, or 19/407 approximately 4.7%, and 216 − 197 = 19 deaths, or 19/216 approximately 8.8%. The lower final-day counts could reflect incidence, reporting variation, or truncation; they do not isolate reporting delay. There is no conspicuous isolated release in the observed latest increments, but distributed backfill is compatible with them.

| Complete reporting week ending | Cases added | Deaths added |
| --- | ---: | ---: |
| October 11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| October 18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| October 25 | 10,060 − 9,552 = 508 | 4,887 − 4,602 = 285 |
| November 1 | 10,532 − 10,060 = 472 | 5,126 − 4,887 = 239 |

The newly completed November 1 week adds its previously unseen Sunday: 10,532 − 10,467 = 65 cases and 5,126 − 5,103 = 23 deaths. Thus 407 + 65 = 472 and 216 + 23 = 239. Relative to the October 25 week, the reductions are 508 − 472 = 36 cases, 36/508 approximately 7.1%, and 285 − 239 = 46 deaths, 46/285 approximately 16.1%. These are reporting-week changes, not revisions to an onset or death-date cohort. In particular, they cannot be attributed uniquely to a falling backlog or to falling incidence.

For historical context only, July 22 added 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. The July 26 reporting week added 3,262 − 2,423 = 839 cases and 1,437 − 967 = 470 deaths. That one day's shares were 369/839 approximately 44.0% and 236/470 approximately 50.2%. This concentration supports allowing irregular reporting, but it is not a measured backlog size, gives no backlog age, and does not establish a November delay parameter.

Revision and prior-forecast comparison

The prior reasoning records a missing October 30 death field. The present reference now supplies 5,058. This resolves the two-day October 29–31 increment into 5,058 − 5,026 = 32 and 5,103 − 5,058 = 45; 32 + 45 = 77, matching the previous two-day total. The endpoints and hence weekly totals do not change. Current metadata explicitly retains the reference 5,058 against a parser alternative of 5,372; the disagreement is 5,372 − 5,058 = 314, a source conflict, not 314 late deaths. The old reasoning's alternative figure is not used as an observed count.

Other relevant conflicts are November 6 cases, reference 10,878 versus parser 10,879, and October 11 cases, reference 9,066 versus parser 9,065. All arithmetic uses the reference. The latest supersession registry entry concerns an October 1 report replaced on October 4; it provides no numerical revision amount. The prior reasoning's October 25 and October 31 totals agree with the present reference. A complete earlier numerical vintage is unavailable, so this limited comparison cannot rule out revisions elsewhere.

The mounted November 3 forecast targeted October 26–November 1 and had unreported medians 0.240 for cases and 0.300 for deaths. It expected incremental +1 fractions 0.110 and 0.120, leaving +1 residuals 0.130 and 0.180. That follow-up reporting week ends November 8, which remains absent. We observe 388 additional cases and 197 deaths through November 7 after the prior cohort's Sunday endpoint. Relative to its October 31 anchor, additions are 10,920 − 10,467 = 453 cases and 5,323 − 5,103 = 220 deaths; also 65 + 388 = 453 and 23 + 197 = 220.

These additions combine unknown occurrence cohorts. None can be assigned specifically to the prior cohort, so its actual fill-in, prediction error, and interval coverage cannot be measured. The prior forecast is neither validated nor refuted by these totals. The new October 30 field changes daily data availability but not the previously known two-day total.

I retain the prior numerical scenarios after reassessing the current evidence, rather than treating the earlier forecast as an observation. The comparable increments show modest declines, but there is no occurrence linkage or new identified delay driver to support changing or narrowing the delay prior. This decision assumes no demonstrated change in the delay regime; it is not evidence that delays stayed constant. Updated elements are the cohort and horizons, anchors, completed November 1 reporting week, latest six-day comparison, and resolution of the October 30 gap. The reasoning and evidence assessment are specific to this issue.

Truncation and judgment calls

The eventual occurrence-cohort total is right-truncated at this issue. The missing closing Sunday makes data coverage additionally incomplete; it does not imply one seventh of the cohort was unreported on Sunday. The target remains reporting by November 8, not inclusion in a November 7 extract. No explicit incomplete-epidemiological-week flag is supplied.

The files do not quantify current backlog magnitude or age, onset-to-report or death-to-report gaps, aggregate turnaround, testing volume or scale-up, or effects of insecure areas on delays. Those signals cannot be assessed here. Suspected or isolation counts are not used as proxies for the confirmed cohort's backlog. Scale-up could both accelerate reporting and reveal older events, but neither mechanism is measured. The data cannot empirically distinguish rapid one-to-two-week catch-up from a persistent three-to-four-plus-week tail.

The central judgment is 76% same-week reporting for cases and 70% for deaths. General epidemiological knowledge motivates allowing death attribution to be slower and more uncertain; this difference is not measured for the current outbreak. Most central delayed mass arrives in +1 and +2, while some arrives after +4. Low-delay scenarios allow prompt reporting; high-delay scenarios allow substantial persistent delay. The exact fractions, tail allocation, interval widths, and dependence are subjective choices inherited as a prior. Their qualitative motivation is missing cohort linkage and historical reporting concentration, not a fitted quantitative relationship between a dump and a delay fraction.

Joint scenario construction and derivation of every CSV fraction

Let U denote unreported_this_week; L1–L4 the incremental late_report_fraction values; R the fraction arriving after +4; and S1–S4 the still_unreported_fraction values. Define U = L1+L2+L3+L4+R, S1 = L2+L3+L4+R, S2 = L3+L4+R, S3 = L4+R, and S4 = R. Same-week reporting is 1−U. All mass in R eventually arrives; it excludes never-reported events.

Use a uniform uncertainty rank p on [0,1] with these scenario knots. Each knot is a whole population delay distribution, not an individual delay percentile.

| Metric | p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases | 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases | 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths | 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths | 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths | 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Between p=0 and 0.5 interpolate each component as x(p)=x(0)+2p[x(0.5)−x(0)]. Between 0.5 and 1 use x(p)=x(0.5)+(2p−1)[x(1)−x(0.5)]. This specifies a continuous joint distribution without simulation. The same p governs all components and both metrics, imposing perfect positive rank dependence among delayed fractions. Larger deficits accompany greater absolute late mass and a relatively heavier tail. For example, case L1/U decreases from 0.050/0.080=0.625 to 0.110/0.240 approximately 0.458 to 0.170/0.600 approximately 0.283 across the knots. This restrictive construction does not allow timing to vary independently at a fixed U. Cross-metric dependence has no effect on the requested marginal quantiles.

For a row with central value m, define a=(m−x(0))/10 and b=(x(1)−m)/10. Five percentile points correspond to one a or b step. Consequently, for central interval X=10,20,...,90, loX=m−(X/10)a and hiX=m+(X/10)b. In CSV order, the nineteen entries are m−9a, m−8a, ..., m−a, m, m+b, ..., m+9b. These correspond to percentiles 5,10,...,95, including lo10/hi10 at 45/55. The following hand-derived row parameters and the date table trace every CSV cell:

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

For example, case L2 has a=(0.060−0.010)/10=0.005 and b=(0.130−0.060)/10=0.007. Its lo50=0.060−5×0.005=0.035 and hi50=0.060+5×0.007=0.095. Summing delayed-component steps gives case U: a=0.006+0.005+0.002+0.001+0.002=0.016 and b=0.006+0.007+0.007+0.006+0.010=0.036. Death U similarly has a=0.007+0.005+0.004+0.002+0.003=0.021 and b=0.006+0.008+0.009+0.009+0.013=0.045. Residual steps follow by subtraction; death S2 has a=0.021−0.007−0.005=0.009 and b=0.045−0.006−0.008=0.031.

Headline intervals are case 0.240−9×0.016=0.096 to 0.240+9×0.036=0.564 and death 0.300−9×0.021=0.111 to 0.300+9×0.045=0.705. Every CSV fraction is an exact thousandth from the table; there is no hidden numerical fitting or rounding adjustment.

Median backfill and contextual counts

For cases, 0.110+0.060+0.030+0.015+0.025=0.240. Subtracting successive late increments gives residuals 0.240−0.110=0.130, 0.130−0.060=0.070, 0.070−0.030=0.040, and 0.040−0.015=0.025. For deaths, 0.120+0.080+0.045+0.025+0.030=0.300, with residuals 0.180, 0.100, 0.055, and 0.030 obtained by the same successive subtraction.

On the central scenario, two weeks recover (0.110+0.060)/0.240=0.170/0.240 approximately 70.8% of initially missing case reports and (0.120+0.080)/0.300=0.200/0.300 approximately 66.7% of initially missing death reports. By four weeks the corresponding fractions are (0.240−0.025)/0.240=0.215/0.240 approximately 89.6% and (0.300−0.030)/0.300=0.270/0.300=90.0%. These are central-scenario ratios, not independently estimated ratio quantiles. After +4, 0.025 of the whole case cohort remains (90% interval 0.007–0.115) and 0.030 of the death cohort remains (0.003–0.147).

Let Nc and Nd be the unknown eventual confirmed-report cohort sizes. Initially missing counts are 0.240Nc and 0.300Nd. Case reports arriving in +1 through +4 are 0.110Nc, 0.060Nc, 0.030Nc, and 0.015Nc; after +4 they are 0.025Nc. Death reports are 0.120Nd, 0.080Nd, 0.045Nd, and 0.025Nd, then 0.030Nd. Since actual cohort denominators are unavailable, the following count context is normalized and hypothetical, not an estimate of outbreak cohort size:

| Per hypothetical 1,000 eventual reports | Same-week | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

These are hand multiplications by 1,000, for example 1,000×0.015=15. Missing-count 90% intervals on this hypothetical scale are 96–564 cases and 111–705 deaths. Multiplying by cumulative anchors or treating 388 and 197 mixed-cohort additions as the latest occurrence totals would give unsupported actual counts, so neither is done.

Manual validation

The CSV has nine rows per metric: one U, four L, and four S; 9+9=18 rows. Its header is exactly the requested eight identifiers and nineteen quantiles, or 27 columns. All dates follow the horizon table and all fractions have three decimal places.

At case endpoint scenarios, delayed components sum to 0.050+0.010+0.010+0.005+0.005=0.080 and 0.170+0.130+0.100+0.075+0.125=0.600. For deaths they sum to 0.050+0.030+0.005+0.005+0.000=0.090 and 0.180+0.160+0.135+0.115+0.160=0.750. Adding same-week reporting gives one. The central sums were shown above. Linear interpolation preserves all identities on every scenario, with nonnegative components and U at most 0.750 ensuring every requested fraction lies in [0,1]. Positive row steps ensure the required ascending quantile order.

At the 5th percentile, case delayed mass sums to 0.056+0.015+0.012+0.006+0.007=0.096; death mass to 0.057+0.035+0.009+0.007+0.003=0.111. At the 95th percentile the sums are 0.164+0.123+0.093+0.069+0.115=0.564 and 0.174+0.152+0.126+0.106+0.147=0.705. Case upper residuals descend 0.400, 0.277, 0.184, 0.115; death upper residuals descend 0.531, 0.379, 0.253, 0.147. More generally, at every rank p, U−S1=L1 and Sk−S(k+1)=L(k+1) are nonnegative. This proves residual monotonicity and S≤U at every reported quantile. Quantile identities hold exactly here, including medians, because the components share a monotone uncertainty rank; marginal quantiles do not add in general.

The principal limitations are missing occurrence linkage and cohort denominators, absent closing-Sunday coverage, unmeasured delay drivers, incomplete publication/revision provenance, and restrictive scenario dependence. This is a reporting-delay/backfill nowcast for the latest occurrence week among eventual confirmed reports, not a four-week count forecast or an estimate of never-reported events.

Outputs: `forecasts/future_underreporting/2026-11-10.csv` and `reasoning/2026-11-10_future-underreporting.md`.
