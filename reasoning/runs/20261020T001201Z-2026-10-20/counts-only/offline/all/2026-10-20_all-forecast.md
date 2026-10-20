# DRC combined forecast, issued 2026-10-20

## Scope, evidence, and common frame

This is a non-actionable, population-level forecast. I used only high-level surveillance counts and epidemiological summaries in the repository; I did not use or reproduce operational biological or clinical material. I did all forecast arithmetic, scenario construction, quantile expansion, and checks by hand. Shell tools were used only to list and read repository files and to write the literal deliverables.

The evidence read and reused across all five deliverables was:

- `data/processed/DRC_numerical_data_daily.csv`, the reference series for `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.
- `data/processed/DRC_numerical_data_daily_metadata.json`, for provenance and the latest fallback metadata. It records a latest fallback date of 2026-10-18 with 9,552 confirmed cases and 4,602 confirmed deaths. The combined CSV is the count reference when metadata and series presentation differ.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, for the May–July 2026 Uganda outbreak precedent.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, read as a supplementary numerical snapshot, not used to replace the Uganda case series.
- `reasoning/2026-10-13_all-forecast.md` and all five files under `prior_forecasts/all/` dated 2026-10-13, used as prior judgments and for comparison, not as new surveillance evidence.
- `data/processed/outdated_INSP_reports.csv`, read as an archive index only; it adds no current count to the reference series.

The DRC series has a latest row with either target metric on **2026-10-18**. The anchor is therefore:

| Field | Value |
|---|---|
| `forecast_date` | 2026-10-20 |
| information cutoff | 2026-10-20T00:35:36Z |
| `anchor_date` | 2026-10-18 |
| case anchor | 9,552 confirmed cases |
| death anchor | 4,602 confirmed deaths |
| `current_week_ending` | 2026-10-18 |
| +1 | 2026-10-25; 7 days from anchor |
| +2 | 2026-11-01; 14 days from anchor |
| +3 | 2026-11-08; 21 days from anchor |
| +4 | 2026-11-15; 28 days from anchor |

The first four Sundays strictly after 2026-10-20 are 2026-10-25, 2026-11-01, 2026-11-08, and 2026-11-15. The late-report cohort is the seven days ending 2026-10-18, with positive late-report horizons ending on those same four Sundays. All five CSVs use `country=DRC`; only spillover uses the other countries.

The stipulated land-border neighbours are **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. `ANY_NEIGHBOUR` is the union over those nine countries.

## Evidence update and current dynamics

The reference series gives the following matched seven-day report increments:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 2026-10-04 | 8,603−8,116 = 487 | 4,148−3,924 = 224 |
| 2026-10-11 | 9,066−8,603 = 463 | 4,381−4,148 = 233 |
| 2026-10-18 | 9,552−9,066 = 486 | 4,602−4,381 = 221 |

Thus the current reported weekly level is 486 cases and 221 deaths. Case-week ratios are 463/487 ≈ **0.951** and 486/463 ≈ **1.050**: a shallow easing followed by a modest rebound. Death-week ratios are 233/224 ≈ **1.040** and 221/233 ≈ **0.949**: a rise followed by a modest easing. The daily values in the last week are not treated as onset incidence: cases rose by 68, 65, 71, 67, 40, and 97 on October 12–18 after the October 11 value, while deaths rose by 29, 31, 37, 32, 26, 25, and 41; this is a report-time pattern with possible backlog and truncation effects.

These ratios are only an Rt-like directional proxy for reported counts. A true Rt, onset curve, or delay-adjusted growth rate is not identifiable from the mounted files. No repository evidence supports a separately quantified new pharmaceutical or other intervention effect during this four-week window. Existing control, access, testing, and reporting effects are left inside the observed trajectory and forecast uncertainty; no effect is assumed to be absent.

## Comparison with the 2026-10-13 prior

The prior reasoning and CSVs were mounted and read. Their anchor was 2026-10-10: 8,978 cases and 4,336 deaths. Their +1 median for 2026-10-18 was 500 new cases and 255 new deaths, giving median cumulative values 9,478 and 4,591. The observed bridge to the new anchor is 9,552−8,978 = **574 cases** and 4,602−4,336 = **266 deaths**, or 74 and 11 above those prior medians. The new central case path is therefore lifted to approximately the latest 486-case week, while broad upper and lower paths are retained; the death central path remains close to the prior level because 221 is close to the prior 222-case weekly death baseline. No post-prior neighbour observation exists in the repository. Uganda remains frozen at the latest mounted series end of 2026-07-28.

## Numbers: one joint reported-count distribution

I use five paired paths with probabilities A=.21, B=.20, C=.18, D=.20, E=.21; these sum to 1.00. They represent, respectively, faster easing, moderate easing, central near-stability, renewed growth/catch-up, and sustained growth. The paths forecast reported confirmed counts, not true infections or deaths. Ascertainment is assumed stable in level over the window; uncertainty about its level is handled separately in the underreporting artifact.

The path-level new counts are:

| Path / weight | Cases +1,+2,+3,+4 | Deaths +1,+2,+3,+4 |
|---|---|---|
| A / .21 | 400, 300, 220, 150 | 190, 140, 90, 60 |
| B / .20 | 450, 400, 330, 280 | 220, 210, 190, 170 |
| C / .18 | 500, 480, 470, 460 | 240, 235, 230, 225 |
| D / .20 | 600, 620, 550, 500 | 270, 280, 260, 240 |
| E / .21 | 800, 850, 900, 1,000 | 350, 400, 450, 520 |

For every path, cumulative counts are anchor plus the running sum of that same path's new counts. The resulting cumulative paths are:

| Path | Cases cumulative +1,+2,+3,+4 | Deaths cumulative +1,+2,+3,+4 |
|---|---|---|
| A | 9,952; 10,252; 10,472; 10,622 | 4,792; 4,932; 5,022; 5,082 |
| B | 10,002; 10,402; 10,732; 11,012 | 4,822; 5,032; 5,222; 5,392 |
| C | 10,052; 10,532; 11,002; 11,462 | 4,842; 5,077; 5,307; 5,532 |
| D | 10,152; 10,772; 11,322; 11,822 | 4,872; 5,152; 5,412; 5,652 |
| E | 10,352; 11,202; 12,102; 13,102 | 4,952; 5,352; 5,802; 6,322 |

For example, case path C is 9,552+500=10,052 at +1, then 10,052+480=10,532, then +470=11,002, then +460=11,462. Death path D is 4,602+270=4,872, then +280=5,152, then +260=5,412, then +240=5,652. This is the joint construction used to prevent incompatible marginal addition.

For each ordered five-atom quantity, the requested percentile columns are the path values repeated **4,4,3,4,4** times: A at p=.05,.10,.15,.20; B at .25,.30,.35,.40; C at .45,.50,.55; D at .60,.65,.70,.75; E at .80,.85,.90,.95. All path values remain in the same order for this issue. This hand expansion produces every interval cell in `numbers/2026-10-20.csv`. In particular, every +1 cumulative cell is exactly 9,552 or 4,602 plus the corresponding +1 new cell. At later horizons, the cumulative cells come from the joint cumulative paths, not from adding independently selected marginal quantiles.

The 90% new-count widths (hi90−lo90) are cases **400, 550, 680, 850** across +1 to +4 and deaths **160, 260, 360, 460**. The corresponding cumulative widths are cases **400, 950, 1,630, 2,480** and deaths **160, 420, 780, 1,240**. The widening is the accumulation of persistent path divergence, not a claim that a seven-day observation becomes intrinsically less precise. All counts are non-negative integers; every cumulative path and every cumulative quantile is non-decreasing and at least its anchor.

## Turning points: classification from the same paths

Turning points are classified on each path's endpoint new-report count, separately for cases and deaths. They never use cumulative counts. The current cases baseline is 486. I use case thresholds: peak/decline <.75×486 = **364.5**; continued trend from 364.5 through below .95×486 = **461.7**; plateau from 461.7 through 1.05×486 = **510.3**; reacceleration above 510.3. These are transparent elicited bands around the current reported regime, not fitted change-point parameters.

The case classifications by path and horizon are:

| Horizon | A | B | C | D | E |
|---|---|---|---|---|---|
| +1 | continued | continued | plateau | reacceleration | reacceleration |
| +2 | peak_decline | continued | plateau | reacceleration | reacceleration |
| +3 | peak_decline | peak_decline | plateau | reacceleration | reacceleration |
| +4 | peak_decline | peak_decline | continued | plateau | reacceleration |

The current deaths baseline is 221. I use death thresholds: peak/decline below .95×221 = **209.95**; plateau from 209.95 through 1.02×221 = **225.42**; continued trend above 225.42 through 1.20×221 = **265.2**; reacceleration above 265.2. The slightly asymmetric plateau band reflects the current near-flat death report level and avoids labeling small positive movement both as persistence and reacceleration.

The death classifications are:

| Horizon | A | B | C | D | E |
|---|---|---|---|---|---|
| +1 | peak_decline | plateau | continued | reacceleration | reacceleration |
| +2 | peak_decline | plateau | continued | reacceleration | reacceleration |
| +3 | peak_decline | peak_decline | continued | continued | reacceleration |
| +4 | peak_decline | peak_decline | plateau | continued | reacceleration |

Summing the same path weights yields the CSV probabilities:

| Metric | Horizon | continued | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .41 | .18 | .00 | .41 | .59 |
| cases | +2 | .20 | .18 | .21 | .41 | .80 |
| cases | +3 | .00 | .18 | .41 | .41 | 1.00 |
| cases | +4 | .18 | .20 | .41 | .21 | .82 |
| deaths | +1 | .18 | .20 | .21 | .41 | .82 |
| deaths | +2 | .18 | .20 | .21 | .41 | .82 |
| deaths | +3 | .38 | .00 | .41 | .21 | .62 |
| deaths | +4 | .20 | .18 | .41 | .21 | .82 |

For example, case +1 continued is A+B=.21+.20=.41, reacceleration is D+E=.20+.21=.41, and any change is .18+.41=.59. Death +3 continued is C+D=.18+.20=.38 and peak decline is A+B=.41. Every row satisfies continued + any = 1 and any = plateau + peak_decline + reacceleration. The non-monotonic probabilities are intentional: these are endpoint regime probabilities, not cumulative event probabilities.

## Present underreporting nowcast

The estimand is eventual confirmed reports divided by true onset cases or true deaths through the anchor. Reports that are still pending are not underreporting; they are handled in the late-report artifact. The observed cumulative death/case ratio is 4,602/9,552 ≈ **0.4818**. This is not a resolved-cohort CFR and cannot by itself identify reporting completeness because recent deaths may be pending and case and death ascertainment can differ.

The repository does not provide an expected-CFR denominator, a current community-death share, a contact-follow-up denominator, a suspected-never-tested cohort, or a current access/care-seeking measure. I therefore use one broad elicited reporting-rate distribution, retaining the prior because the new evidence changes the anchor but does not add an independent completeness denominator:

| Rank / weight | Case reporting rate | Death reporting rate |
|---|---:|---:|
| A / .21 | .300 | .450 |
| B / .20 | .460 | .600 |
| C / .18 | .580 | .700 |
| D / .20 | .690 | .800 |
| E / .21 | .840 | .900 |

The case underreporting-rate atoms are 1−r = **.700, .540, .420, .310, .160** when ordered increasingly; the death atoms are **.550, .400, .300, .200, .100**. The factor atoms, ordered increasingly, are cases 1/.84≈**1.19**, 1/.69≈**1.45**, 1/.58≈**1.72**, 1/.46≈**2.17**, 1/.30≈**3.33**; deaths 1/.90≈**1.11**, 1/.80=**1.25**, 1/.70≈**1.43**, 1/.60≈**1.67**, 1/.45≈**2.22**. Applying the same 4,4,3,4,4 quantile expansion, then rounding rates to three decimals and factors to two, gives all six rows in `underreporting/2026-10-20.csv`.

The bound transforms are coherent: for example, case reporting-rate hi90=.840 maps to underreporting-rate lo90=1−.840=.160, and factor lo90=1/.840≈1.19. The same mapping is used at every requested percentile. Deaths have higher central eventual reporting (.700 versus .580) as a visibility judgment, not as an observed true denominator. Numbers are not multiplied by these factors; they remain forecasts of reported confirmed counts.

## Late reporting: a separate recoverable-delay partition

The cohort is the seven days ending 2026-10-18. Its observed report-time additions, 486 cases and 221 deaths, are not treated as its onset/death-date cohort sizes because the repository has no onset-linked or death-date-linked reporting triangle. The missing report fraction at the cohort week end is therefore elicited, not measured. Extraction gaps and old metadata conflicts do not identify a delay distribution; fast lab catch-up, a dragged backlog, right truncation, and metric-specific delay differences cannot be separately assessed.

Each delay path gives U=`unreported_this_week`, L1–L4=incremental late-report fractions in the four future weeks, and S1–S4=remaining unreported fractions after each week. These satisfy U=L1+L2+L3+L4+S4 and S1=U−L1, S2=S1−L2, S3=S2−L3, S4=S3−L4 on every path.

| Path | Case U; L1,L2,L3,L4; S1,S2,S3,S4 | Death U; L1,L2,L3,L4; S1,S2,S3,S4 |
|---|---|---|
| A | .180; .120,.035,.015,.005; .060,.025,.010,.005 | .120; .080,.025,.010,.003; .040,.015,.005,.002 |
| B | .300; .180,.065,.030,.015; .120,.055,.025,.010 | .220; .130,.050,.020,.008; .090,.040,.020,.012 |
| C | .450; .260,.105,.045,.020; .190,.085,.040,.020 | .380; .220,.090,.040,.010; .160,.070,.030,.020 |
| D | .600; .320,.150,.070,.030; .280,.130,.060,.030 | .500; .270,.120,.060,.025; .230,.110,.050,.025 |
| E | .750; .350,.220,.120,.040; .400,.180,.060,.030 | .680; .300,.200,.100,.050; .380,.180,.080,.030 |

For example, case C has .450=.260+.105+.045+.020+.020 and residuals .190, .085, .040, .020. Death C has .380=.220+.090+.040+.010+.020 and residuals .160, .070, .030, .020. Applying the same path weights and 4,4,3,4,4 quantile expansion gives the 18 CSV rows. Each still-unreported row is non-increasing over +1 to +4 at every displayed percentile and is no larger than the corresponding week-0 U row.

To reconcile delay with permanent underreporting, use the central ascertainment atoms r=.580 for cases and r=.700 for deaths and the central C residuals. The implied share of the cohort's true events reported by each time is r(1−S):

| Metric | At week end | By +1 | By +2 | By +3 | By +4 | Eventually |
|---|---:|---:|---:|---:|---:|---:|
| cases | .580×(1−.450)=.3190 | .580×(1−.190)=.4698 | .580×(1−.085)=.5307 | .580×(1−.040)=.5568 | .580×(1−.020)=.5684 | .580 |
| deaths | .700×(1−.380)=.4340 | .700×(1−.160)=.5880 | .700×(1−.070)=.6510 | .700×(1−.030)=.6790 | .700×(1−.020)=.6860 | .700 |

The week-end value uses U, while +1 uses S1 after the first future late-report week. The permanent missing share remains 1−r, while recoverable missingness is rS; the two categories do not overlap. These products are scenario illustrations, not quantiles of a product distribution, and are plausible because they rise toward but never exceed eventual ascertainment.

All late reports arriving in +1 through +4 are included in the reported-count paths in Numbers. The delay table does not add reports on top of Numbers; it describes one compatible partition of the same report flow. A recent report dip or spike is therefore not read as a direct onset-rate change.

## Spillover to DRC neighbours

The Uganda case CSV records **20 cumulative confirmed cases** by 2026-07-28, with additions including 6 on 2026-06-02 and 1 on 2026-06-21, and no further additions in the mounted rows through July 28. The metadata independently records the same latest cumulative total. This is precedent for importation and local transmission in this outbreak, not evidence of current October absence or current preparedness. No current border-specific DRC incidence, movement volume, hotspot proximity, or neighbour preparedness series is mounted. Accordingly Uganda receives the highest marginal risk as an evidence-informed precedent, while the relative ordering of South Sudan/Rwanda/Burundi, CAR/Republic of the Congo/Tanzania, and Angola/Zambia is a weak proximity/connectivity judgment. Those unassessed drivers could materially change the ordering.

`imported_case` means at least one new officially confirmed BDBV case of any origin reported in the neighbour after the cutoff and by the horizon. `local_transmission` is the subset requiring at least one confirmed case acquired within that country. Prior cases do not themselves satisfy a new-window event. The DRC source pressure is linked to the same five national paths through conditional multipliers A=.80, B=.90, C=1.00, D=1.10, E=1.20. Their weighted mean is .21×.80 + .20×.90 + .18×1.00 + .20×1.10 + .21×1.20 = .168+.180+.180+.220+.252 = **1.000**, so the displayed marginals remain the path-weighted marginal risks.

For dependence across destinations, I use a 50:50 mixture of a nested common-shock construction and a disjoint-destination construction. The common-shock component gives union probability max_i p_i; the disjoint component gives the sum when feasible. At +4, the imported marginal sum is:

`.024+.060+.048+.040+.080+.100+.040+.300+.032 = .724`,

and the local sum is:

`.008+.020+.015+.012+.028+.035+.014+.110+.010 = .252`.

The resulting union probabilities are (.724+.300)/2 = **.512** for imported cases and (.252+.110)/2 = **.181** for local transmission. At +1, the analogous sums are .186 and .043, with maxima .080 and .020, producing (.186+.080)/2=.133 and (.043+.020)/2=.0315, displayed as .032. At +2 the sums/maxima are imported .372/.160 and local .104/.050, producing .266 and .077; at +3 they are imported .548/.230 and local .174/.080, producing .389 and .127. Thus every `ANY_NEIGHBOUR` value lies between the largest marginal and the sum, and local transmission is no greater than imported risk. The probabilities are cumulative across horizons and are not independent-country products.

The current DRC trajectory enters each border risk only through this common source-pressure draw and the weak connectivity judgments. Because no active DRC border hotspot map is available, I do not claim that any particular border is currently active. The spillover probabilities are unchanged in scale from the prior because the new evidence changes the national anchor but supplies no new neighbour observation or border-specific signal.

## Cross-deliverable coherence and self-check

1. **Numbers and turning points:** both are generated from the same five paired count paths and weights. Regime probabilities sum path weights after classifying endpoint new reports; no cumulative series or median-only classification is used.
2. **Numbers and underreporting:** Numbers are reported confirmed counts. Stable ascertainment is assumed over the forecast window, so no underreporting multiplier is applied to future reported counts. Cases and deaths retain separate reporting-rate distributions, consistent with their separate reported trajectories and outcome timing.
3. **Late reporting and underreporting:** permanent non-reporting is 1−r; recoverable delay is rS. The partition is explicit on every scenario, and the central implied reported shares remain below eventual reporting.
4. **Late reporting and Numbers:** the same report-arrival uncertainty is already inside the count paths. No late report is double-counted, and the recent dip/spike pattern is not reinterpreted as a direct onset curve.
5. **Spillover and the rest:** all spillover rows use the same anchor, horizon dates, and national path pressure as the DRC forecast. The dependence assumption is stated and satisfies the required union bounds.

Manual structural checks: the Numbers file has 16 data rows (2 metrics × 2 types × 4 horizons); Turning points has 40 (2 × 5 × 4); Spread has 80 (10 destinations including `ANY_NEIGHBOUR` × 2 events × 4 horizons); Underreporting has 6; Future underreporting has 18. Requested headers are used exactly. Numbers intervals are ordered by the five-atom expansion, cumulative values are non-decreasing and at least their anchors, and +1 cumulative values equal anchor plus +1 new values at every quantile. Turning-point identities hold in every metric/horizon. Spillover is non-decreasing, local≤imported, and the aggregate is bounded by the largest marginal and the marginal sum. Underreporting bounds are the monotone complement/reciprocal transforms of one rate distribution. Late-reporting residuals decrease over time and satisfy the scenario identities; quantile identities need not hold exactly after marginal quantiling, as specified.

## Output paths and summary

- `forecasts/all/numbers/2026-10-20.csv`
- `forecasts/all/turning_points/2026-10-20.csv`
- `forecasts/all/spread/2026-10-20.csv`
- `forecasts/all/underreporting/2026-10-20.csv`
- `forecasts/all/future_underreporting/2026-10-20.csv`

The forecast anchors DRC at 9,552 confirmed cases and 4,602 confirmed deaths on 2026-10-18. Reported cases are near a modest rebound after a shallow weekly easing, while reported deaths have eased from a recent rise; the count paths preserve substantial upper-tail uncertainty. Spillover is highest for Uganda because the repository documents 20 cases in its May–July outbreak series, but current border-specific drivers are unobserved. Central permanent reporting rates are 0.580 for cases and 0.700 for deaths, with broad uncertainty, and recent-cohort backfill is partitioned separately from permanent underreporting. The five CSVs are mutually coherent because the counts and turning points share one joint distribution, late reports are included once in reported counts, and spillover uses the same national source-pressure scenarios.
