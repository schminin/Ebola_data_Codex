# DRC turning-point forecast, 2026-09-29

This forecast assigns probabilities to changes in the curve of new reported confirmed cases and, separately, new confirmed deaths. It does not forecast future counts. Calculations and probability allocations below were done by hand; tools were used only to discover, select, read, and write repository content. No internet, executable calculation, or simulation was used. Only population-level surveillance and high-level response findings were retained.

The runtime contract sets forecast_date to **2026-09-29** and the information cutoff to **2026-09-29T08:48:40Z**. The national series ends on **2026-09-26**, with **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths**. Both metrics therefore have that anchor date. Missing 27–29 September observations are not zero incidence. Country is DRC throughout; no other-country or spillover probabilities are included in this artifact.

The first four Sundays strictly after the forecast date are 4, 11, 18, and 25 October. From 26 September to 30 September is 4 days; adding 4 October days gives 8 days. Subsequent endpoints add 7 days: **8, 15, 22, 29 days from anchor**. These are separate endpoint assessments, not probabilities of an event having happened at any earlier time.

## Evidence actually read and cutoff discipline

Directory listings identified the following latest available files and selected safe entries. Source reports mentioned inside these summaries were not separately retrieved; citations below refer to the summary files actually read.

| ID | Repository file | Evidence used |
| --- | --- | --- |
| S1 | `data/processed/DRC_numerical_data_daily.csv` | Reference national series, including the header, recent cumulative confirmed cases/deaths, missing death observation, and recovered column needed to audit the prior. All national case/death calculations below use S1. |
| S2 | `data/processed/DRC_numerical_data_daily_metadata.json` | Selected visible provenance: both confirmed series end on 26 September at 8,067 and 3,901; INSP report 135 is associated with that date. The metadata's top-level checked_at is stale (17 July) and is not treated as the issue time. |
| S3 | `data/context-summaries/context_summary.json` | Latest entries through 26 September, with INSP publication histories through 27 September: delayed alerts, low alert entry, incomplete community-engagement reporting, response acceptance and resource constraints. |
| S4 | `data/spread-summaries/spread_summary.json` | Current DRC/province status through 26 September; Dungu and Bulu recent geographic activity. DRC entry's historical statements are distinguished from its latest date. |
| S5 | `data/npi-summaries/npi_summary.json` | Selected population-level contact-follow-up and community-engagement findings through 26 September, published by 27 September. |
| S6 | `data/pharma-summaries/pharma_summary.json` | Selected vaccination uptake/status findings through 26 September, published by 27 September. These are activity reports, not demonstrated outbreak-wide effectiveness. |
| S7 | `data/pharma-summaries/run_output_2026-09-28.json` | Screening issue time 28 September 06:34:04Z; identifies the 25 and 26 September INSP reports as published on 26 and 27 September, respectively. |
| S8 | `reasoning/2026-09-22_turning-point-forecast.md` | Previous framing, calculations, and probability rationale; treated as a fallible prior. |
| S9 | `prior_forecasts/turning_points/2026-09-22.csv` | Previous DRC probability vectors and horizon dates. |

The summary files were updated on 28 September, before this run's cutoff; their latest dated INSP findings used here were published by 27 September. Older dated run files were not substituted for the updated summaries. Some WHO histories have no publication date: no such finding is needed to establish a new current observation. A historical WHO statement in S4 gives 7,733 cases as of 20 September, matching S1 on that date; it is not a 26 September total or a daily increment. There is no same-date national-count disagreement in the selected evidence. The absence of an independently stated WHO publication date limits its use to this consistency note. All trend arithmetic remains on the national daily series.

## Hand calculation of new-report dynamics

Use cumulative differences over complete seven-day intervals: W(t) = C(t) minus C(t−7), separately for each metric. A daily cumulative increase is a new reported addition, not necessarily an infection or death occurring that day. Weekly windows reduce daily noise without removing reporting effects from the target.

| Interval (exclusive start, inclusive end) | New confirmed cases | New confirmed deaths |
| --- | ---: | ---: |
| 29 August–5 September | 6,604 − 6,041 = **563** | 3,175 − 2,911 = **264** |
| 5–12 September | 7,200 − 6,604 = **596** | 3,475 − 3,175 = **300** |
| 12–19 September | 7,672 − 7,200 = **472** | 3,699 − 3,475 = **224** |
| 19–26 September | 8,067 − 7,672 = **395** | 3,901 − 3,699 = **202** |

For cases, the successive weekly ratios are 596/563 ≈ 1.059, 472/596 ≈ 0.792, and 395/472 ≈ 0.837. Thus weekly incidence first increased about 5.9%, then decreased 20.8%, then decreased **16.3%**. The last three weekly daily averages are 596/7 ≈ 85.1, 472/7 ≈ 67.4, and 395/7 ≈ **56.4**. Cases are already declining in reported incidence, with the pace of decline easing in the latest week. Calling positive additions “continued case growth” would confuse incidence with cumulative totals.

For deaths, ratios are 300/264 ≈ 1.136, 224/300 ≈ 0.747, and 202/224 ≈ 0.902. Weekly death additions first increased about 13.6%, then decreased 25.3%, then decreased **9.8%**. Corresponding recent daily averages are 300/7 ≈ 42.9, 224/7 = 32.0, and 202/7 ≈ **28.9**. Death incidence is also declining, with a stronger easing of the downward slope than cases. The blank 16 September death value is not replaced by zero; the complete weekly endpoint differences avoid inventing that day's value.

For a local exponential description of weekly incidence, use r = ln(W_latest/W_previous)/7. These are reporting-curve rates, not growth rates of cumulative totals. Hand approximation uses ln(1−x) ≈ −(x + x²/2 + x³/3 + x⁴/4):

- Cases: x = (472−395)/472 = 77/472 ≈ 0.16314. The sum is approximately 0.16314 + 0.01331 + 0.00145 + 0.00018 = 0.17808 (higher terms add about 0.00003). Therefore r ≈ −0.1781/7 = **−0.0254/day**. Conditional incidence halving time ≈ 0.693/0.0254 = **27.3 days**.
- Deaths: x = (224−202)/224 = 22/224 ≈ 0.09821. The sum is approximately 0.09821 + 0.00482 + 0.00032 + 0.00002 = 0.10337. Therefore r ≈ −0.1034/7 = **−0.0148/day**. Conditional incidence halving time ≈ 0.693/0.0148 = **46.8 days**.

These rounded halving times describe persistence of the latest slope; they are not forecasts that the slope will persist. There is no positive doubling time for these negative incidence-growth rates. No Rt proxy is supplied: reporting delays and the absence of a justified generation-time estimate in the selected evidence would add unnecessary assumptions.

The latest-week daily case additions are 61 + 40 + 47 + 70 + 56 + 43 + 78 = 395. Death additions are 33 + 27 + 20 + 20 + 34 + 19 + 49 = 202. In particular, 26 September adds 8,067−7,989 = **78 cases** and 3,901−3,852 = **49 deaths**, compared with 7,989−7,946 = **43 cases** and 3,852−3,833 = **19 deaths** on 25 September. One daily rise does not establish sustained re-acceleration, but it warrants probability for a rebound or reporting catch-up.

## What changed relative to the mounted forecast

Only the old +1 horizon, **27 September**, has passed. The national reference series stops on 26 September, so that horizon cannot yet be scored honestly. Its last available near-endpoint window shows 395 cases against the old anchor week's 472: 395/472−1 ≈ **−16.3%**. Deaths show 202 against 224: 202/224−1 ≈ **−9.8%**. This is provisional evidence of continued falling additions and no established renewed growth; no final outcome label or calibration score is asserted for 27 September. The other prior endpoints, 4, 11, and 18 October, remain future dates.

The prior assigned +1 substantial-change probabilities of 0.40 for cases and 0.27 for deaths, with continued-trend probabilities 0.60 and 0.73. Its death calculations mistakenly used recovered counts: S1 labels 1,548 on 5 September, 1,712 on 12 September, and 1,879 on 19 September as recovered cases. Actual confirmed deaths were 3,175, 3,475, and 3,699. Its stated death steadiness therefore has no valid foundation. It also computed growth and an Rt-style proxy from cumulative counts; those do not measure incidence growth. Both errors are corrected here.

Learning from the additional week: the case decline persisted, the correct death series already declined, and both latest slopes eased toward flatness. The new forecast resets the baseline to decline for both metrics, keeps substantial continuation mass, and allows more plateau/rebound uncertainty in deaths. It does not impose the prior's unnecessary rule that death-change probability must be below case-change probability. The numerical ordering here is a judgment outcome, not a constraint. The prior's extra country rows are outside this task's DRC-only scope.

## Reporting uncertainty and intervention interpretation

**Evidence for persistence or deeper decline:** S1 shows two successive declining weekly windows for both metrics. S5 describes continuing contact follow-up and community engagement through 26 September, and S3 records improved stated cooperation in Bulu on 24 September. These support some continuing population-level response benefit within the forecast window. They do not establish a causal effect size or guarantee an accelerated decline.

**Evidence for levelling or renewed growth:** S4 lists ongoing reporting in Ituri, North Kivu, Haut-Uélé and Bas-Uélé on 26 September, recent activity in Bulu on 22 September, and newly affected Dungu on 18 September. S3 describes community resistance, low acceptance of vaccination in Tshopo on 22 September, delayed alert response in North Kivu, and low alert entry in parts of Ituri on 25 September. Resource constraints can affect both control and the timing of reports. These findings preserve upward probability even while national weekly additions decline.

**Surveillance confounding:** S5 reports national contact-follow-up coverage of 77.8% on 25 September and 74.7% on 26 September. These are quoted reported percentages, not recalculated measures of case ascertainment; provincial subtotals in the narrative are not a reliable national reconciliation. S3's Ituri community-engagement reporting coverage of 32.1% on 24 September measures activity reporting, not completeness of confirmed-case reporting. Such gaps increase uncertainty but do not justify numerically inflating national counts. The three-day observation gap, missing earlier death datum, and final-day rise make delayed reporting, right-edge incompleteness, and death backfill plausible. They do not prove a specific backlog. Restored reporting or expanded ascertainment could itself create plateau or re-acceleration in this reported-series target; reduced reporting could create a sharper reported decline. Those paths remain inside the probabilities rather than being removed as “artifacts.” No current testing-scale-up effect is quantitatively established by the selected safe evidence.

**Pharmaceutical effects:** S6 documents continued vaccination activity and Tshopo coverage rising from a reported 39.5% on 25 September to 42.3% on 26 September among the stated target group. This supports the presence of response activity, not a demonstrated protective effect against this outbreak or coverage of the whole population. No numerical vaccine-effectiveness, treatment-effectiveness, or mortality-reduction assumption is added. There is insufficient safe outcome evidence to assign a distinct pharmaceutical-driven turning point during the next four Sundays.

**Case/death lag:** General epidemiological knowledge supports deaths lagging infections and sometimes reported cases, but aggregate reporting/backfill can blur or reverse an apparent report-date lag. A broad one-to-three-week lag is a qualitative uncertainty assumption, not estimated from these data. The recent case and death weekly maxima occur in the same observed window, so no fixed lag is fitted or used to shift the death series. Death probabilities come from death additions; lag uncertainty mainly tempers near-term confidence in a further downward turn and widens later rebound possibilities.

## Regime convention and hand allocation of probabilities

The current trajectory is an already established, easing decline. This creates overlap between “continued decline” and “peak then decline” unless a convention is stated. Here **continued_trend includes persistence of the existing decline at a comparable pace**. A historical peak before the anchor is not itself a new turning point. **peak_decline requires a material further downward change**, supported by sustained declining weekly additions rather than a single low daily report. It can mean renewed steepening of the present descent or a subsequent peak followed by a materially lower endpoint. **plateau** means levelling near the anchor incidence or a rise/fall path returning near that level at the endpoint. **reacceleration** means a material upward change from the anchor trajectory, supported by an elevated/rising reported-incidence endpoint; a transient rebound that returns near the anchor level belongs to plateau.

Endpoint comparisons consider both the incidence level and the local weekly slope. For judgment, about a 10-percentage-point change in the weekly growth rate or a 15% incidence-level difference is a useful materiality guide, not an estimated biological threshold. Persistence of the current negative rate alone is never relabelled a new peak_decline merely because incidence becomes lower with time. A near-return endpoint is assigned plateau before considering its earlier path; among the remaining paths, material upward and downward changes are assigned reacceleration and peak_decline respectively, and the residual is continued_trend. This convention makes the four judgment categories mutually exclusive and exhaustive, with no double counting of already-observed decline. Exact future adjudication will remain sensitive to reporting noise and materiality judgment.

These are subjective, evidence-conditioned forecasts, not calibrated output of a fitted model. For each endpoint independently, allocate 100 probability points to continuation, plateau, further peak/decline, and re-acceleration. The integer allocations below are the complete numerical method: each regime probability is its allocation divided by 100; the aggregate is the sum of the three change allocations divided by 100. The allocations express judgment rather than pretending the available evidence determines precise statistical likelihoods. Reporting two decimals is a formatting requirement, not a claim of one-percentage-point accuracy.

| Metric / horizon | Continued | Plateau | Peak/decline | Re-acceleration | Evidence and judgment behind this allocation |
| --- | ---: | ---: | ---: | ---: | --- |
| Cases +1 | 52 | 25 | 12 | 11 | S1's two declining windows make continuation just more likely than all alternatives combined. Easing of the decline gives plateau the largest alternative; S3/S5 reporting gaps and the final-day rise retain upward mass. A further sustained downward turn has little time to establish itself. |
| Cases +2 | 46 | 25 | 17 | 12 | More time for S5-supported control and the existing decline to produce a further downward change moves 5 points into peak/decline. Continued geographic activity and reporting catch-up add 1 point upward; plateau remains equally plausible. |
| Cases +3 | 43 | 23 | 21 | 13 | A sustained additional descent becomes more plausible across multiple weekly observations. Some transient plateau paths will instead be declining or rising at this endpoint, reducing plateau mass. S3/S4 keep a growing upward alternative. |
| Cases +4 | 42 | 22 | 22 | 14 | Evidence for response and evidence for persistent geographic activity counterbalance over the longest lead. Uncertainty adds a little to both directional alternatives, without extrapolating the decline as certain. |
| Deaths +1 | 55 | 25 | 8 | 12 | The corrected death series is falling; a weaker latest decline and the final-day addition favor plateau/rebound over a new steep descent. Lag and backfill uncertainty reduce confidence in an immediate further peak/decline. |
| Deaths +2 | 48 | 26 | 13 | 13 | A later downward effect consistent with continuing case decline becomes more plausible, while the strongly easing death slope still supports a plateau. Reporting catch-up preserves upward probability. |
| Deaths +3 | 44 | 24 | 17 | 15 | Additional time allows a further sustained descent, but also allows earlier transmission/reporting changes to reach the death curve. The distribution spreads toward both directions rather than mechanically copying cases. |
| Deaths +4 | 43 | 23 | 18 | 16 | The lag assumption supplies little precision this far out. Continued decline remains the largest single category; geographic persistence and backfill maintain a slightly larger rebound component than for cases. |

The horizon-to-horizon descriptions explain changes in endpoint beliefs, not transitions in a survival model. No monotonicity was imposed. Aggregate change happens to rise in this elicitation, while plateau mass falls at later endpoints. A temporary turn that reverses before a horizon does not permanently add to its aggregate probability.

## Arithmetic audit and output mapping

In the table below, the order inside the sum is plateau + peak_decline + reacceleration. Each component is the preceding allocation divided by 100, and continued_trend is the complementary allocation. Thus every probability in the CSV has an explicit origin.

| Metric / horizon | any_substantial_change, by hand | Complement check |
| --- | --- | --- |
| Cases +1 | 0.25 + 0.12 + 0.11 = **0.48** | 0.52 + 0.48 = 1.00 |
| Cases +2 | 0.25 + 0.17 + 0.12 = **0.54** | 0.46 + 0.54 = 1.00 |
| Cases +3 | 0.23 + 0.21 + 0.13 = **0.57** | 0.43 + 0.57 = 1.00 |
| Cases +4 | 0.22 + 0.22 + 0.14 = **0.58** | 0.42 + 0.58 = 1.00 |
| Deaths +1 | 0.25 + 0.08 + 0.12 = **0.45** | 0.55 + 0.45 = 1.00 |
| Deaths +2 | 0.26 + 0.13 + 0.13 = **0.52** | 0.48 + 0.52 = 1.00 |
| Deaths +3 | 0.24 + 0.17 + 0.15 = **0.56** | 0.44 + 0.56 = 1.00 |
| Deaths +4 | 0.23 + 0.18 + 0.16 = **0.57** | 0.43 + 0.57 = 1.00 |

The literal output is `forecasts/turning_points/2026-09-29.csv`. Discovery found no same-date output or reasoning file, so no rerun suffix was needed. Its exact header is `forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability`. There are four five-event blocks for cases and four for deaths: 4 × 5 + 4 × 5 = **40 data rows**. All entries lie in [0,1], use two decimal places, and contain only DRC. The five rows per block include four exclusive regimes and one aggregate, so the aggregate must not be added to the four regimes as if it were a fifth exclusive event. Dates and day offsets map to the four Sundays calculated above.

Leading indicators for the next update are complete weekly additions after the observation gap closes, persistence or reversal of the final-day rise, evidence of reconciled backlog or death backfill, contact-follow-up/reporting completeness, and continued or newly affected DRC locations. Principal uncertainties are reported-date timing, changing ascertainment, uneven geographic reporting, the short observed declining segment, and the absence of demonstrated intervention effect sizes. Continued decline is the largest single regime at every endpoint for both metrics, while the combined alternatives exceed it from +2 onward.
