# DRC underreporting nowcast — 3 November 2026

Estimated median permanent underreporting is **78.0% of cases** (central 90% interval 50.0–94.0%) and **70.0% of deaths** (34.0–91.0%). Factors are **4.55 (2.00–16.67)** and **3.33 (1.52–11.11)**, respectively. These are elicited uncertainty distributions, strongly dependent on the mounted prior. Absolute completeness remains unidentifiable from the available surveillance evidence; the numerical medians are judgments, not measured omission rates.

The runtime contract sets forecast_date to **2026-11-03**, with information cutoff **2026-11-03T00:50:55Z**. The authoritative series ends on **2026-10-31**, reporting **10,467 confirmed cases and 5,103 confirmed deaths**. Both anchors therefore have that date. The target is eventual confirmed reporting among all true DRC BDBV cases with symptom onset, or deaths with date of death, through the anchor. Late confirmations belong in the reporting numerator. Deaths after the anchor are outside the death target even if the associated case began earlier. There are no forecast horizons.

All arithmetic was performed by hand. Tools only discovered, searched, read and wrote files; no forecasting or intermediate arithmetic was executed as code. Source use was restricted to population surveillance, reporting quality and high-level access findings. Operational biological and clinical material was excluded from the analysis and output.

## Evidence actually read and cutoff discipline

Directory listings identified the consolidated summaries as newest: context, spread, NPI and pharma summaries were modified on 3 November before the shared issue time; the September run outputs were older. Modification times identify file versions, not publication dates. The latest retained INSP observations concern 31 October, published 1 November; the corresponding report was screened on 2 November. The WHO community-death observation comes from the 19 October report, screened on 22 October, establishing pre-cutoff availability despite its null publication-date field. No later information was used.

| Repository file and locator | Evidence retained |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv`, especially 24–31 October rows | All national case/death counts, recoveries and suspected stock; anchor selection and comparison. |
| `data/processed/DRC_numerical_data_daily_metadata.json`, initial component records and `insp_fallback` | Component series reach 29 October; combined fallback identifies 31 October, report 170. The July `checked_at` timestamp is stale and is not the issue time. |
| `data/context-summaries/context_summary.json`, line 4649 | Contact follow-up through 31 October; strike and assaults disrupting Tshopo follow-up. |
| Same context file, lines 19600–19624 | WHO community-death share for 12–18 October and its report history. |
| Same context file, line 22490 | Historical contact-listing weakness; investigation coverage through 30 October. |
| Same context file, lines 8353, 17955, 18855, 20951, 26921 and 29041 | Refusals, departures from care, incomplete reporting and missing provincial alert data. |
| Same context file, Bafwasende record around lines 30330–30360 | A building at the care centre was burned; publication history includes 31 October and 1 November; date and extent of service interruption unspecified. |
| `data/npi-summaries/npi_summary.json`, line 747 | 31 October contact follow-up numerator and denominator. |
| Same NPI file, lines 1680 and 18992 | Ituri burial completion and North Kivu burial reporting inconsistencies. Only population-level completion figures were retained. |
| `data/spread-summaries/spread_summary.json`, national DRC record | 31 October notifications, publication on 1 November, no newly affected health zone reported that day; individual onset dates unavailable. |
| `data/pharma-summaries/pharma_summary.json`, lines 6570–6584; safe passage at line 5852 | Fear-related low service use at Mayogo/Isiro on 12 October, published 13 October; Bafwasende fire reported for 30 October, published 31 October. No clinical implementation content was used. |
| `data/context-summaries/screened_reports.json`, records for 19 October WHO and 31 October INSP | Screening dates 22 October and 2 November, respectively. |
| `reasoning/2026-10-27_underreporting.md` and `prior_forecasts/underreporting/2026-10-27.csv` | Mounted prior, its assumptions, anchor and all quantiles. References inside that prior were not presumed independently read. |

National counts always use the processed CSV. Metadata's component totals of 10,351 cases and 5,026 deaths refer to 29 October and are older than the combined anchor; they are not conflicting same-date totals. The qualitative extracts used here supply no alternate same-date national totals that replace the reference series. Contact and burial figures are process denominators, not additional national BDBV cases or deaths. Missing confirmed fields on 7–8 October and the blank death field on 30 October mean missing reports, not zero incidence. The latest row supplies both anchors without imputation.

## Anchor calculations and comparison with the prior

Manual apparent confirmed CFR:

`10,467 × 0.4875 = 5,102.6625`;
`5,103 − 5,102.6625 = 0.3375`;
`5,103 / 10,467 = 0.4875 + 0.3375/10,467 ≈ 0.487532 = 48.7532%`.

The anchor also has 2,824 reported recoveries and 980 suspected cases in isolation. The incomplete-outcome residual is `10,467 − 5,103 − 2,824 = 2,540`. Its fraction is approximately `2,540/10,467 = 0.242667`, or 24.27%: `10,467 × 0.242 = 2,533.014`, leaving `6.986/10,467 ≈ 0.000667`. This residual includes incomplete outcome reporting; it is not a count of impending or omitted deaths. The suspected stock has unknown final status and is not treated as permanent underreporting.

The mounted prior anchored on 24 October at 9,964 cases and 4,841 deaths. Those historical counts remain unchanged in the current series. New reported increments are `10,467 − 9,964 = 503` cases and `5,103 − 4,841 = 262` deaths. The earlier CFR was `4,841/9,964 ≈ 48.5849%`, giving an increase of `48.7532 − 48.5849 = 0.1683` percentage points. This is small relative to uncertainty in cohort maturation, reporting timing and true fatality.

The prior reporting medians were 0.220 for cases and 0.300 for deaths, with 90% intervals 0.060–0.500 and 0.090–0.660. New evidence shows similar contact follow-up, slightly better Ituri burial completion, weaker latest alert-investigation coverage and continued access disruptions. These are changing daily process snapshots, not matched measures of eventual ascertainment. There is still no independent true-event denominator or final loss audit. The prior cannot be scored against observed completeness, and the 503/262 report increments are not forecast errors for this task: they mix newer events with possible late reports.

After reassessment, I retain the prior's quantiles. What changes is the anchor, evidence and conditional totals; what does not change is the elicited distribution of eventual reporting. This is a deliberate zero numerical update under weak identification, not a claim of empirical validation. The cumulative target includes early events, so recent process improvements or deterioration have diluted relevance to cumulative completeness.

## Signals, direction and magnitude

**CFR and milder illness.** The apparent 48.75% CFR is compatible with missed milder cases, but also with high true mortality under access constraints. There is no representative all-case fatality estimate in the retained sources. Use 30%, 40% and 50% eventual true CFRs as explicit sensitivity assumptions, not observations. For aligned mature cohorts with eventual reporting, `apparent CFR ≈ true CFR × r_death/r_case`. Holding death reporting at 0.300 gives:

- `r_case ≈ 0.30 × 0.300 / 0.487532 = 0.090/0.487532 ≈ 0.185`.
- `r_case ≈ 0.40 × 0.300 / 0.487532 = 0.120/0.487532 ≈ 0.246`.
- `r_case ≈ 0.50 × 0.300 / 0.487532 = 0.150/0.487532 ≈ 0.308`.

The case median 0.220 lies within this illustrative range. At both medians, the anchor-scaled death/case ratio is `0.487532 × 0.220/0.300 ≈ 0.357524`, or 35.75%. An assumed 10% maturation increase would give `0.357524 × 1.10 ≈ 0.393276`, or 39.33%. This is only a sensitivity illustration: future deaths are not added to deaths through the anchor. Differential late reporting could change the observed CFR in either direction. Incomplete outcomes and the absence of aligned onset/death cohorts prevent a direct CFR correction. Net judgment: supports lower case reporting than death reporting, but provides no absolute reporting-rate estimate and no numerical update from the small CFR change.

**Contact gaps.** On 31 October, 31,621 of 36,517 listed contacts were followed across six reporting provinces. The gap is `36,517 − 31,621 = 4,896`; `36,517 × 0.134 = 4,893.278`, leaving `2.722/36,517 ≈ 0.0000745`, so the gap is 13.4075% and follow-up 86.5925%, consistent with 86.6% reported. Against 87.1% on 24 October, the headline change is `86.6 − 87.1 = −0.5` percentage points. Coverage differs across reporting geographies. Tshopo's latest follow-up was 73.0%, with strike and assaults identified as disruptions; Kalunguta was 61.9%, leaving a daily gap of `100 − 61.9 = 38.1%`.

The historical August assessment reported about eight listed contacts per confirmed case against an expected 40–60: `8/60 = 13.3%`, `8/40 = 20.0%`. The source assessed actual tracing coverage at 12–18%. This older finding warns that good follow-up among listed contacts can coexist with large upstream omissions. It is not a contemporary reporting-rate estimate. The roughly 13% latest daily gap and uncertain never-listed population keep substantial omission scenarios plausible. Missed visits may later be recovered. No contact percentage is directly converted to permanent case loss; the exact magnitude is unidentified.

**Suspected illness, alerts and never-tested cases.** On 30 October all notified alerts were verified across six reporting provinces, but 78.7% of validated suspected patients were investigated. The investigation gap is `100 − 78.7 = 21.3%`. The prior snapshot on 24 October was 88.4% across four provinces, gap `100 − 88.4 = 11.6%`, a headline worsening of `21.3 − 11.6 = 9.7` points. This series is volatile: coverage was 98.4% on 28 October and 99.0% on 29 October. It is inappropriate to equate the latest gap with permanent omission or a sustained trend.

North Kivu community-alert notification on 31 October reached 78.5% of the expected level, a `100 − 78.5 = 21.5%` shortfall; the expected denominator is not a true-case count. Case-management data completeness there was 71%, leaving 29% incomplete, also not 29% missing confirmed cases. South Ubangi lacked alert-table indicators on 31 October, and North Ubangi did not report alert data for 30 October. These indicate incomplete visibility, not measured infection prevalence. The 980 pending suspects in the reference series cannot be classified as true cases never confirmed. There is no representative never-tested denominator, final disposition of all suspects, or measured prevalence/detection rate of mild illness. Net direction is toward possible underascertainment, with some evidence of functioning investigation; no direct multiplier or point update is justified.

**Community deaths and burial gaps.** The latest retained WHO weekly share remains 61.1% of confirmed deaths occurring in the community during 12–18 October, down from 67.4% in the preceding week: `67.4 − 61.1 = 6.3` points. This is the same evidence available to the prior, not a new improvement this week. A majority occurring outside care indicates access problems, while the word confirmed demonstrates that many community deaths do enter reporting. This share is not a missed-death proportion.

On 31 October Ituri completed 66 burials following 91 alerts, including ten carried over: `66/91 ≈ 0.725275`, or 72.53%; `91 − 66 = 25`, and `25/91 ≈ 27.47%`. The summary separately reports 12 deferred, so the 25-event arithmetic residual is not a final lost-event count. The prior snapshot was `56/78 = 28/39 ≈ 71.79%`; apparent completion rose only `72.53 − 71.79 ≈ 0.74` points using rounded percentages (about 0.73 points before rounding). In North Kivu, 58 burials following 79 alerts are reported alongside 48 deferred without reconciliation; no completion-loss calculation is inferred from those inconsistent totals.

Burial alerts are not confirmed BDBV deaths, deferral is delay, and burial completion does not determine eventual confirmed status. The evidence permits concern about missed fatalities and access resistance, but does not estimate representative unsafe-burial prevalence or final confirmed reporting among all community deaths. Net judgment: retain wide death uncertainty; do not apply the Ituri process gap as a national death-underreporting rate.

**Care seeking, insecurity and count harmonization.** The pharma summary's Mayogo/Isiro assessment documents fear-related low service use. Newer context documents refusal of transfer for three of four validated live alerts in Ituri on 30 October: `3/4 = 75%` refused in this very small selected group, which cannot be extrapolated nationally. Departures from care in Mabalako on 31 October have unspecified confirmation status. A departure by someone already confirmed would not create a missed case, though outcome capture could suffer. The Bafwasende fire and Tshopo follow-up disruptions support access-related omission scenarios; the fire's service effect is not quantified. Tshopo case-management data were not entering the routine system on 31 October, which may represent recoverable reporting incompleteness.

The spread summary reports continuing notifications and no newly affected health zone on 31 October. This supplies no independent evidence that hidden transmission or geographic gaps have ended. Administrative harmonization, absent data and subsequent identification can all generate delayed entry rather than permanent loss. Net direction of access barriers is toward lower completeness, especially for less conspicuous illness, but their national magnitude is unavailable. These overlapping mechanisms are considered jointly, not multiplied or added as independent losses. The newest pharma material supplies high-level access evidence, not a quantitative ascertainment correction.

## Combining evidence into one reporting distribution per metric

The estimator is a reassessed elicited prior, without a fitted likelihood. Absolute reporting levels rest on judgment because none of the signals identifies the true denominator. CFR constrains plausible relative case/death reporting; upstream listing and access failures retain substantial omission scenarios; observed confirmations, follow-up and burial completion retain better-capture scenarios. Mixed new evidence provides no defensible quantitative likelihood update, so every knot remains unchanged. There are no hidden signal weights, process-gap multipliers or extra adjustments for pending reports.

| Reporting percentile | Cases | Deaths | Judgment behind the knot |
|---:|---:|---:|---|
| 5 | 0.060 | 0.090 | Severe cumulative omissions in unseen chains and poorly accessible communities. |
| 25 | 0.100 | 0.170 | Large upstream losses despite functioning surveillance for some events. |
| 50 | 0.220 | 0.300 | Substantial omission; relative ordering compatible with CFR sensitivity and fatal-event recognition. |
| 75 | 0.340 | 0.460 | Better eventual capture through later follow-up and successful reporting. |
| 95 | 0.500 | 0.660 | Optimistic cumulative capture, including late confirmations, while allowing residual omissions. |

These exact values are inherited assumptions, not estimates calibrated from contact or burial percentages. Other defensible priors could yield substantially different medians. The intervals represent structural ignorance as well as sampling uncertainty, so functioning recent surveillance does not justify narrow intervals for cumulative completeness.

Cases are assigned lower reporting because milder illness can evade recognition and care seeking; fatalities are generally more conspicuous, and the confirmed community-death evidence demonstrates some fatal-event capture. The assumed median reporting advantage is `0.300 − 0.220 = 0.080`, or eight percentage points. Its magnitude is unmeasured. Fatalities can also remain entirely outside surveillance, giving deaths a wide lower reporting tail. These are separate marginal distributions, not independent components of a joint model; independently sampling them to infer CFR would be unjustified.

## Hand construction and complete value ledger

Define one continuous piecewise-linear reporting-rate quantile function per metric through the five knots above, with support endpoints p00/p100 of 0.020/0.900 for cases and 0.030/0.980 for deaths. Those prior-derived endpoints keep the entire distributions in (0,1] and do not affect displayed quantiles. For percentile p between knots a and b:

`Q_r(p) = Q_r(a) + (p−a)/(b−a) × [Q_r(b)−Q_r(a)]`.

The manual increments per five-percentile step are:

| Percentile segment | Cases | Deaths |
|---|---|---|
| 5–25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| 25–50 | `(0.220−0.100)/5 = 0.024` | `(0.300−0.170)/5 = 0.026` |
| 50–75 | `(0.340−0.220)/5 = 0.024` | `(0.460−0.300)/5 = 0.032` |
| 75–95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example case p40 is `0.100 + 3×0.024 = 0.172`; death p65 is `0.300 + 3×0.032 = 0.396`. Define underreporting U = 1−r and factor F = 1/r. Both decrease with r, so `Q_U(p) = 1−Q_r(100−p)` and `Q_F(p) = 1/Q_r(100−p)`. Median maps to median; each interval reverses endpoints.

The following ledger specifies every output value. Read reporting columns downward, and the complement and reciprocal columns upward, to obtain the corresponding CSV rows. Reporting and complement rates are exact at three decimals. Reciprocals are calculated from those exact rates, then rounded once to two decimals.

| p | Case r | 1−r | 1/r | Death r | 1−r | 1/r |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.060 | 0.940 | 16.67 | 0.090 | 0.910 | 11.11 |
| 10 | 0.070 | 0.930 | 14.29 | 0.110 | 0.890 | 9.09 |
| 15 | 0.080 | 0.920 | 12.50 | 0.130 | 0.870 | 7.69 |
| 20 | 0.090 | 0.910 | 11.11 | 0.150 | 0.850 | 6.67 |
| 25 | 0.100 | 0.900 | 10.00 | 0.170 | 0.830 | 5.88 |
| 30 | 0.124 | 0.876 | 8.06 | 0.196 | 0.804 | 5.10 |
| 35 | 0.148 | 0.852 | 6.76 | 0.222 | 0.778 | 4.50 |
| 40 | 0.172 | 0.828 | 5.81 | 0.248 | 0.752 | 4.03 |
| 45 | 0.196 | 0.804 | 5.10 | 0.274 | 0.726 | 3.65 |
| 50 | 0.220 | 0.780 | 4.55 | 0.300 | 0.700 | 3.33 |
| 55 | 0.244 | 0.756 | 4.10 | 0.332 | 0.668 | 3.01 |
| 60 | 0.268 | 0.732 | 3.73 | 0.364 | 0.636 | 2.75 |
| 65 | 0.292 | 0.708 | 3.42 | 0.396 | 0.604 | 2.53 |
| 70 | 0.316 | 0.684 | 3.16 | 0.428 | 0.572 | 2.34 |
| 75 | 0.340 | 0.660 | 2.94 | 0.460 | 0.540 | 2.17 |
| 80 | 0.380 | 0.620 | 2.63 | 0.510 | 0.490 | 1.96 |
| 85 | 0.420 | 0.580 | 2.38 | 0.560 | 0.440 | 1.79 |
| 90 | 0.460 | 0.540 | 2.17 | 0.610 | 0.390 | 1.64 |
| 95 | 0.500 | 0.500 | 2.00 | 0.660 | 0.340 | 1.52 |

Hand-division examples: `1/0.124 = 1000/124 = 8.064516… → 8.06`; `1/0.148 = 1000/148 = 6.756756… → 6.76`; `1/0.222 = 1000/222 = 4.504504… → 4.50`; `1/0.364 = 1000/364 = 2.747252… → 2.75`. All other reciprocal cells use the same long-division rule.

Columns lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 correspond to p05, p10, p15, p20, p25, p30, p35, p40, p45, p50, p55, p60, p65, p70, p75, p80, p85, p90, p95.

Thus cases have median U `1−0.220 = 0.780` and median F `1/0.220 = 4.54545… → 4.55`; 90% bounds are U `[1−0.500,1−0.060] = [0.500,0.940]` and F `[1/0.500,1/0.060] → [2.00,16.67]`. Deaths have median U `1−0.300 = 0.700` and F `1/0.300 = 3.33333… → 3.33`; 90% bounds are U `[1−0.660,1−0.090] = [0.340,0.910]` and F `[1/0.660,1/0.090] → [1.52,11.11]`.

## Conditional corrected totals for context

Using exact reporting rates, not rounded factors:

- Cases: `10,467/0.220 = 1,046,700/22 ≈ 47,577.27`; illustrative 90% endpoints `10,467/0.500 = 20,934` and `10,467/0.060 = 174,450`.
- Deaths: `5,103/0.300 = 17,010`; illustrative endpoints `5,103/0.660 = 510,300/66 ≈ 7,731.82` and `5,103/0.090 = 56,700`.

These are anchor-scaled illustrations conditional on no further eligible reports, not fully estimated onset/death-date totals. If A is currently reported eligible events and L is subsequent confirmation of events through the anchor, the true total is `(A+L)/r`, not `A/r`. L is reserved for the late-reporting task. Aggregate report dates do not fully identify onset and death dates. No pending suspect, daily contact gap, burial deferral or future death is assigned to permanent omission here.

## Manual self-check and limitations

No existing 3 November output was found, so the files use unsuffixed names: `forecasts/underreporting/2026-11-03.csv` and `reasoning/2026-11-03_underreporting.md`.

- Six data rows: cases/deaths crossed with reporting_rate, underreporting_rate and underreporting_factor. Country is DRC throughout. The header matches the requested five identifier fields and nineteen quantile fields exactly; no horizon columns.
- Reporting values are within (0,1]: cases 0.060–0.500, deaths 0.090–0.660. Underreporting values are within [0,1): cases 0.500–0.940, deaths 0.340–0.910. Factors are at least one: cases 2.00–16.67, deaths 1.52–11.11. Full-distribution supports also satisfy these domains.
- Positive interpolation increments make reporting quantiles ordered. Reversal of each decreasing transform makes the other rows ordered: `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`.
- Every position was manually matched to the ledger. Complements are exact to three decimals; factors agree with exact reciprocal transforms within final two-decimal rounding. Each metric has one distribution and two coherent transforms, including all medians and bounds.
- Dates and identifiers trace to the runtime contract and series. Every numerical output quantile traces to the elicited knots, interpolation and ledger. Every retained outbreak observation traces to a file actually read; assumed CFRs and distribution parameters are explicitly labeled judgments.
- Case/death differences are justified by severity selection, fatal-event recognition and confirmed community deaths, with separate uncertainty about unobserved fatalities. No claim of validation against unobserved truth is made.

Dominant uncertainties are the missing true-event denominator, unknown final status outside surveillance, mild-illness recognition, geographic heterogeneity, unaligned outcomes, changing process denominators and the boundary between delay and permanent loss. This is a present-state nowcast of eventual nonreporting, separate from reporting delay and from any four-week forecast of counts, regime or spillover.
