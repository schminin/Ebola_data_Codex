# DRC turning-point forecast — 6 October 2026

This is a subjective population-level forecast of changes in new reported confirmed cases and, separately, new confirmed deaths. No future case or death totals are forecast. All arithmetic and probability allocations were performed by hand. Tools were used to discover, select, read and write repository files, without executable calculations, simulation or internet access. Only high-level surveillance and response findings are used; mixed-source biological or clinical implementation material is excluded from this reasoning.

## Dates and reference series

The runtime contract fixes forecast_date at **2026-10-06** and the shared information cutoff at **2026-10-06T14:39:38Z**. The reference national series, S1 below, ends on **2026-10-02**, with **8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths**. Both anchors are observed on that date. The four-day gap to the forecast date is missing information, not zero additions.

The first four Sundays strictly after 6 October are 11, 18 and 25 October and 1 November. Day arithmetic from 2 October is 11−2 = 9, 18−2 = 16, 25−2 = 23, and (31−2)+1 = 30. These are separate endpoint comparisons with the anchor trajectory. They do not mean that a change has happened at any time by the horizon.

| Horizon | horizon_date | days_from_anchor |
| --- | --- | ---: |
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

Country is DRC in every row. No other country's dynamics or spillover probabilities are added to this artifact.

## Repository evidence actually read

Directory discovery found the updated main summaries, with filesystem modification dates of 5 October, alongside older September run summaries. The main summaries supply the latest evidence. Publication dates in their report histories, rather than filesystem dates alone, establish eligibility. The latest selected findings describe 2 October and were published by 3 October, before the cutoff. Source PDFs named in those histories were not separately retrieved.

| ID | File actually read | Selected evidence and provenance |
| --- | --- | --- |
| S1 | `data/processed/DRC_numerical_data_daily.csv` | Header and national cumulative series through 2 October. Sole source for all case/death counts and differences below. |
| S2 | `data/processed/DRC_numerical_data_daily_metadata.json` | Both confirmed-series latest dates/values agree with S1. Its top-level checked_at remains 17 July and cannot represent this run's information cutoff. |
| S3 | `data/context-summaries/context_summary.json` | Nizi response suspension from insecurity, reported 29 September about 28 September; Ituri incomplete geographic assignment of confirmed deaths and Bas-Uele vaccination funding constraints for 2 October, published by 3 October. Also reduced routine-service use and community acceptance concerns. |
| S4 | `data/spread-summaries/spread_summary.json` | DRC and province status/date fields and recent report histories. Ituri, North Kivu, Haut-Uélé and Tshopo have latest confirmed-case dates of 2 October; Bas-Uélé and Sud Ubangi remain labelled active with earlier latest case dates. Latest selected INSP report history is 3 October. |
| S5 | `data/npi-summaries/npi_summary.json` | Selected population-level contact-follow-up and community-engagement reporting through 2 October; relevant histories include INSP publication on 3 October. |
| S6 | `data/pharma-summaries/pharma_summary.json` | Selected vaccination uptake/status through 2 October, published by 3 October. The summary documents activity, without an established outbreak-wide effectiveness estimate in the selected evidence. |
| S7 | `data/context-summaries/screened_reports.json` | Screening records extend through 5 October and include the latest INSP and Africa CDC reports; screening date is distinguished from publication date. |
| S8 | `reasoning/2026-09-29_turning-point-forecast.md` | Most recent mounted reasoning for this task; prior interpretation and hand allocations, not ground truth. |
| S9 | `prior_forecasts/turning_points/2026-09-29.csv` | Prior endpoint probabilities and dates. |

Older 28 September spread/pharma run files were also inspected for provenance but do not replace the current summaries. No secondary-source national count is substituted for S1, and no WHO weekly total is mixed into daily differences. The selected current status fields do not provide a conflicting same-date national total. The metadata timestamp anomaly and the prior reasoning's claim of a blank 16 September death observation are data-quality discrepancies: the current S1 has 3,605 confirmed deaths on 16 September. I use the current reference as supplied and do not infer when that cell was filled.

## Hand calculation of incidence dynamics

For each metric separately, W(t) = cumulative(t) − cumulative(t−7). This measures seven days of new reported additions, which can include delayed reports. It does not measure growth of cumulative totals or assign reports to infection/death occurrence dates. Anchoring on Friday 2 October gives comparable Friday-to-Friday windows; both endpoint values are observed throughout.

| Interval, exclusive start and inclusive end | New confirmed cases | New confirmed deaths |
| --- | ---: | ---: |
| 4–11 September | 7,113−6,522 = **591** | 3,437−3,134 = **303** |
| 11–18 September | 7,614−7,113 = **501** | 3,676−3,437 = **239** |
| 18–25 September | 7,989−7,614 = **375** | 3,852−3,676 = **176** |
| 25 September–2 October | 8,442−7,989 = **453** | 4,080−3,852 = **228** |

Cases: 501/591 ≈ 0.848, then 375/501 ≈ 0.749, then 453/375 = 1.208. Thus incidence fell about 15.2%, fell 25.1%, then **rose 20.8%**. Latest daily averages are 375/7 ≈ 53.6 and 453/7 ≈ **64.7**.

Deaths: 239/303 ≈ 0.789, then 176/239 ≈ 0.736, then 228/176 ≈ 1.295. Thus incidence fell about 21.1%, fell 26.4%, then **rose 29.5%**. Latest daily averages are 176/7 ≈ 25.1 and 228/7 ≈ **32.6**.

The latest weekly growth rates changed by 20.8−(−25.1) = **45.9 percentage points** for cases and 29.5−(−26.4) = **55.9 points** for deaths. This is evidence of a rebound in reported incidence. It does not establish a stable accelerating epidemic: there is only one rising non-overlapping week after two falling weeks.

The wider view remains below the earlier level. Cases in the latest two weeks total 375+453 = 828, versus 591+501 = 1,092 in the preceding two: 828/1,092 ≈ 0.758, or **24.2% lower**. Deaths total 176+228 = 404 versus 303+239 = 542: 404/542 ≈ 0.745, or **25.5% lower**. These calculations support appreciable probability of a temporary rebound followed by levelling or renewed decline.

For a local exponential description of new-report incidence, r = ln(W_latest/W_previous)/7. Hand logarithms use ln(q) = 2[y+y³/3+y⁵/5+…], where y=(q−1)/(q+1).

- Cases: y=(453−375)/(453+375)=78/828=13/138 ≈ 0.094203. ln(q) ≈ 2(0.094203+0.000279+0.0000015) ≈ 0.18897. Hence r ≈ 0.18897/7 = **0.0270/day**, and conditional incidence doubling time ≈ 0.693/0.0270 = **25.7 days**.
- Deaths: y=(228−176)/(228+176)=52/404=13/101 ≈ 0.128713. ln(q) ≈ 2(0.128713+0.000711+0.0000071+0.0000001) ≈ 0.25886. Hence r ≈ 0.25886/7 = **0.0370/day**, and conditional incidence doubling time ≈ 0.693/0.0370 = **18.7 days**.

These are descriptions conditional on a short slope persisting, not count forecasts. The latest positive rates have no positive halving time. No Rt proxy is calculated: report-date instability and lack of an estimated generation-time distribution would add assumptions without resolving the turning-point uncertainty.

Daily additions in the latest week provide a further check:

- Cases, 26 September through 2 October: 78+49+55+53+76+76+66 = **453**. The last three additions are 8,300−8,224=76, 8,376−8,300=76 and 8,442−8,376=66. The rise is not confined to 26 September.
- Deaths: 49+23+30+28+36+24+38 = **228**. The large first addition is 3,901−3,852=49, followed by variable reporting. Evidence for smoothly accelerating deaths is weaker than the weekly ratio alone implies.

The working anchor trajectory is therefore a **provisional upward rebound for each metric**, with lower confidence for deaths. The already-observed rebound is part of the baseline; it is not itself counted as a future substantial change.

## Comparison with the mounted prior

The prior anchored on 26 September at 8,067 cases and 3,901 deaths, with anchor weekly additions of 395 and 202, and interpreted both series as easing declines. Its +1 endpoint, **4 October**, has passed. The available series stops two days before that endpoint, so a final regime label or proper scoring-rule assessment cannot be justified. Prior endpoints 11, 18 and 25 October remain in the future at this issue time.

The observed near-endpoint evidence differs from the prior's central declining trajectory. At 2 October, weekly additions compared with the prior anchor week are 453−395=58 extra cases, 58/395≈**14.7% higher**; and 228−202=26 extra deaths, 26/202≈**12.9% higher**. These near-anchor levels remain within the prior's approximate 15% level guide, while their local slopes have reversed. They provisionally support a plateau/soft inflection or upward alternative more than continued decline, without settling the missing 4 October outcome. This comparison uses shifted seven-day windows and is descriptive, not a formal retrospective score.

The prior allocated +1 continued/plateau/peak-decline/reacceleration probabilities of **0.52/0.25/0.12/0.11** for cases and **0.55/0.25/0.08/0.12** for deaths; its aggregate change probabilities were 0.48 and 0.45. Learning from the newly observed rise, this forecast resets the baseline to rebound, retains more levelling uncertainty and allows a meaningful further upward alternative. It also avoids treating one rising week as a well-established growth regime. New +1 continuation is 0.43 for cases and 0.40 for deaths, compared with prior +1 0.52 and 0.55; the changes are judgmental responses to fragile trend evidence, not estimated calibration corrections. The baseline and calendar horizons have changed, so these values are not probabilities of identical events. No resolved outcome or larger calibration sample is available.

## Confounders, response effects and lag

**For continued rebound or additional upward change:** S4 shows geographically distributed ongoing DRC activity. S3 reports insecurity-related response suspension in Nizi and funding constraints in Bas-Uele, plus acceptance and health-system difficulties. These can sustain transmission and uneven reporting. S1's several elevated case additions support an upward signal beyond one daily spike, but cannot separate increased transmission from changed ascertainment.

**For plateau or renewed decline:** the latest two-week burdens remain below the preceding two weeks for both metrics. S5 documents ongoing contact follow-up and community engagement through 2 October. These support the possibility of population-level response benefits during the forecast window, with no defensible numerical intervention effect size. A rebound caused partly by catch-up reporting could also fade rapidly.

**Reporting artifacts remain inside the target:** S5 reports contact-follow-up coverage of **80.6% on 30 September and 73.1% on 2 October**, and Ituri community-engagement reporting from **nine of 28 health zones** on 2 October. Those are quoted activity measures, not confirmed-case ascertainment fractions. I do not reconcile inconsistent narrative subtotals into a national estimate, inflate case totals, or equate engagement reporting with surveillance completeness. The four-day observation gap and uneven coverage make right-edge incompleteness and subsequent catch-up plausible. Expanded ascertainment could cause reported reacceleration, while interrupted reporting could cause reported decline; neither is removed from the event definition. No safe selected evidence quantifies a current testing-scale-up contribution.

S3 explicitly reports that some Ituri deaths in the 2 October table are still unallocated to health zones. This establishes incomplete geographic attribution, **not** omission from national deaths or proven future national backfill. It nevertheless cautions against interpreting daily death changes as a clean occurrence-date curve. Death backfill and date reconciliation are plausible uncertainties, not established explanations for the rebound. Missing data after 2 October are not imputed as zero.

**Pharmaceutical evidence:** S6 records vaccination continuing in Buta and Aketi on 2 October, while S3 records unavailable vaccination funds in Bas-Uele. Activity and resource constraints can coexist; neither establishes population-wide protection. Other staff vaccination entries do not always identify the vaccine, and unrelated routine-vaccination findings are not treated as Ebola effectiveness evidence. I assign no distinct quantified vaccine- or treatment-driven turning point. The selected evidence supports response activity, not a demonstrated imminent national change in transmission or mortality due to pharmaceuticals.

**Case-to-death lag:** general epidemiology supports a lag from infection to death, but aggregate confirmation and death reporting can distort the apparent lag between these two national series. A broad one-to-three-week lag is a qualitative uncertainty assumption, not estimated from these data or used to shift case probabilities mechanically. Both series rebound in the same weekly window, providing little support for a fixed lag. Deaths have their own trend calculation and retain more plateau/backfill uncertainty; later death decline becomes more plausible if the broader case decline resumes. No clinical implementation detail is needed for this reasoning.

## Regime interpretation and elicitation method

Each endpoint is compared with the current rebound in **new reports**, using weekly incidence level and local slope. The mutually exclusive categories use the following judgment convention:

- **continued_trend:** the current modest upward rebound persists at broadly comparable pace, without a substantial new change. Positive cumulative additions alone do not qualify.
- **plateau:** weekly new-report incidence levels off near its anchor level, including a transient excursion followed by return near that level at the endpoint. Such net returns are assigned here before considering their earlier paths.
- **peak_decline:** the rebound peaks and is followed by sustained declining weekly additions, producing a materially lower endpoint than the anchor level. A single low report or a path returning near the anchor is insufficient.
- **reacceleration:** a material further upward change from the current rebound, with elevated incidence at the endpoint. Continued rebound alone is not a second reacceleration.

As in the prior, about a 15% difference in weekly incidence level and a 10-percentage-point change in weekly growth are materiality guides, not fitted thresholds or exact future adjudication rules. An endpoint near the anchor after an excursion is plateau. Among other endpoints, a substantial upward departure from the baseline is reacceleration, and a sustained materially lower post-peak endpoint is peak_decline; remaining comparable trajectories are continued_trend. Paths that have already returned near the anchor are never permanently counted as directional changes merely because of an earlier peak or dip. This convention resolves overlap; noisy borderline cases remain a source of elicitation uncertainty.

Probabilities are direct expert allocations of **100 probability points per metric and horizon**, not fitted-model likelihoods. Each of the four exclusive probabilities is the assigned integer divided by 100. Each aggregate is the sum of plateau, peak_decline and reacceleration. The table gives every numerical judgment; no hidden numerical intervention adjustment, prior multiplier or simulated count trajectory is used. Two decimals are the requested format, not evidence of one-percentage-point precision.

| Metric/horizon | Continued | Plateau | Peak/decline | Reacceleration | Basis for the hand allocation |
| --- | ---: | ---: | ---: | ---: | --- |
| Cases +1 | 43 | 29 | 13 | 15 | S1's rebound across several daily additions makes persistence the largest category. Its short duration, broader decline and possible reporting catch-up make plateau the largest alternative. There is limited time for a sustained lower post-peak endpoint; S3/S4 preserve further upward risk. |
| Cases +2 | 36 | 28 | 20 | 16 | More time for the rebound to fade or S5-supported response benefits to appear moves 7 points from continuation and 1 from plateau into 7 additional decline points and 1 upward point. Persistent activity and reporting uncertainty prevent strong confidence in decline. |
| Cases +3 | 32 | 26 | 26 | 16 | The wider declining history supplies a credible later descent: relative to +2, 4 continuation and 2 plateau points move to decline. Upward risk remains 16 because ongoing geographic activity is balanced by response activity, without evidence that it must increase with horizon. |
| Cases +4 | 31 | 24 | 29 | 16 | Further time modestly favors a lower post-peak endpoint: 1 continuation and 2 plateau points move to decline. Continuation remains narrowly the largest category; no assumed pharmaceutical effect drives the shift. |
| Deaths +1 | 40 | 32 | 12 | 16 | The weekly rise supports persistence, but daily variability and attribution/backfill uncertainty make it less secure than cases. Plateau gets 32 points because some of the rise may fade; lag uncertainty and little elapsed evidence keep near-term sustained decline at 12. |
| Deaths +2 | 35 | 30 | 18 | 17 | A later return to decline becomes more plausible: relative to +1, 5 continuation and 2 plateau points fund 6 decline and 1 upward points. The upward point reflects death-report reconciliation or earlier transmission appearing later, not a copied case forecast. |
| Deaths +3 | 32 | 27 | 23 | 18 | Relative to +2, 3 continuation and 3 plateau points move into 5 decline and 1 upward points. Lag uncertainty and persistent DRC activity retain the larger upward alternative, while a sustained downward endpoint has more time to become evident. |
| Deaths +4 | 30 | 25 | 27 | 18 | Relative to +3, 2 continuation and 2 plateau points move to decline. The broader declining history favors some later reversal, while reporting and lag uncertainty keep continuation largest and upward risk unchanged. |

These are endpoint beliefs, not a hazard model. Aggregate change happens to increase in this elicitation; no monotonicity constraint was imposed. Plateau decreases and upward mass can remain constant as the endpoint changes. A resolved early excursion contributes to plateau at a later near-return endpoint, not automatically to that endpoint's directional-change probability.

## Manual arithmetic audit and artifact mapping

| Metric/horizon | any_substantial_change = plateau + peak_decline + reacceleration | continued_trend + aggregate |
| --- | --- | --- |
| Cases +1 | 0.29+0.13+0.15 = **0.57** | 0.43+0.57 = **1.00** |
| Cases +2 | 0.28+0.20+0.16 = **0.64** | 0.36+0.64 = **1.00** |
| Cases +3 | 0.26+0.26+0.16 = **0.68** | 0.32+0.68 = **1.00** |
| Cases +4 | 0.24+0.29+0.16 = **0.69** | 0.31+0.69 = **1.00** |
| Deaths +1 | 0.32+0.12+0.16 = **0.60** | 0.40+0.60 = **1.00** |
| Deaths +2 | 0.30+0.18+0.17 = **0.65** | 0.35+0.65 = **1.00** |
| Deaths +3 | 0.27+0.23+0.18 = **0.68** | 0.32+0.68 = **1.00** |
| Deaths +4 | 0.25+0.27+0.18 = **0.70** | 0.30+0.70 = **1.00** |

The CSV is `forecasts/turning_points/2026-10-06.csv`; reasoning is `reasoning/2026-10-06_turning-point-forecast.md`. Discovery found no same-date outputs, so no rerun suffix was needed. Header: `forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability`.

There are four blocks of five events for cases and four for deaths: 4×5 + 4×5 = **40 data rows**, plus one header. All probabilities are between 0 and 1 with two decimals. The four exclusive probabilities sum to one in each block; any_substantial_change is a derived aggregate, not a fifth exclusive category. Date, country and metric fields map directly to the framing above. The allocation table and audit map every probability to its hand calculation. Checks are manual, without computational validation.

Leading indicators for the next update are complete weekly additions after the observation gap closes; whether the latest rebound persists across successive weeks; national revisions distinguished from geographic death reassignment; geographic breadth of new DRC confirmations; and changes in reporting, contact-follow-up completeness and response access. The main uncertainties are the short rebound, unstable reporting dates, right-edge gaps, unmeasured ascertainment changes, uncertain case/death lag and lack of causal intervention effect estimates. Continued rebound is the largest single regime at each endpoint, but the combined alternatives are more likely at every endpoint for both metrics.
