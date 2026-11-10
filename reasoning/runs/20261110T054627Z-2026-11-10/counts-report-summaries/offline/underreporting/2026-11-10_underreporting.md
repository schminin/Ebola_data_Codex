# DRC permanent-underreporting nowcast, 10 November 2026

Median estimated permanent underreporting is **79.0% of cases** (central 90% interval **50.0–94.0%**) and **71.0% of deaths** (**34.0–91.0%**). Corresponding factors are **4.76 (2.00–16.67)** and **3.45 (1.52–11.11)**. These are judgmental, prior-dependent uncertainty distributions, not measured omission rates. The available observations do not identify absolute reporting completeness.

The runtime contract fixes forecast_date = **2026-11-10** and information cutoff = **2026-11-10T06:09:12Z**. The reference series ends on **2026-11-07**, with **10,920 cumulative confirmed cases** and **5,323 cumulative confirmed deaths**; both metric anchors are therefore dated 7 November. Country is DRC only. The target is eventual confirmed reporting among all true BDBV cases with symptom onset, or deaths with date of death, through that anchor. Later reports of eligible events belong in the reporting numerator; deaths occurring after the anchor do not belong in the death target. There are no forecast horizons.

All forecast and intermediate arithmetic below was done by hand. Tools were used for discovery, selective source reading, and writing static text, not numerical computation. Only population surveillance, reporting quality and high-level access findings were used. Mixed-content passages outside that scope were excluded from the analysis and output.

## Sources actually read and cutoff

Directory listings identified the consolidated context, spread, NPI and pharma summaries as the newest artifacts, modified on 9 November. The dated September run outputs are older. File modification times identify versions; publication/report histories and screening dates establish information availability. INSP's latest retained observation is for 7 November, published 8 November and screened 9 November. The WHO report covering 26 October–1 November has a 1 November date in the community-death record and was screened 9 November. Both precede the cutoff. No internet or source after the cutoff was used.

| File and locator | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv`, especially 31 October–7 November | Authoritative national counts, recoveries and suspected stock; current and prior anchors. |
| `data/processed/DRC_numerical_data_daily_metadata.json`, component records and `insp_fallback` | Components end on 6 November; fallback adds 7 November from report 177. The July `checked_at` field is stale, not the issue time. |
| `data/context-summaries/context_summary.json`, line 4699 | Follow-up through 7 November, geographic reporting exclusions, insecurity, strikes and assaults. |
| Same context file, lines 19740–19784 | WHO community-death share, report history and recent comparison. |
| Same context file, line 22756 | Historical incomplete contact listing; latest safe aggregate alert-verification and investigation findings. |
| Same context file, lines 21151, 22323, 27460, 28989, 29689 and 30936 | Weak death-alert notification; refusal of hospitalization by an already-confirmed patient; missing provincial data; suspension of response activity; nursing strike. |
| `data/npi-summaries/npi_summary.json`, lines 747, 9016, 23423, 23460 and 23705 | Provincial contact-follow-up numerators and denominators on 7 November. |
| Same NPI file, line 19490 | North Kivu weekly burial completion, including 407 of 510 requests during 26 October–1 November. Only aggregate completion and reporting findings used. |
| `data/spread-summaries/spread_summary.json`, national DRC record, line 9 and report history | Latest notification date 7 November, publication 8 November; no newly affected health zone reported that day; individual onset dates unavailable. |
| `data/pharma-summaries/pharma_summary.json`, line 5954 and final report-history fields | High-level Bafwasende facility-fire finding reported for 30 October, published 31 October; latest artifact contains histories through 8 November. No clinical implementation content used. |
| `data/context-summaries/screened_reports.json`, lines 1640–1667 | WHO and latest INSP records screened on 9 November. |
| `reasoning/2026-11-03_underreporting.md`; `prior_forecasts/underreporting/2026-11-03.csv` | Previous assumptions, complete quantile grid and anchor. References within the prior were not treated as independently read sources. |

All national case/death counts use the processed CSV. Metadata's 10,878 cases and 5,302 deaths are 6 November component values, not competing same-date totals; its combined fallback agrees with the 7 November reference anchor. No retained qualitative finding supplies a conflicting same-date national total. Process denominators below are contacts, alerts or burial requests, not additional national BDBV cases/deaths. The latest contact narrative flags an unresolved previous-day editorial comparison; I use its stated current-day table rate and verify it from provincial totals. Provincial nonreporting and changing reporting scope limit time comparisons.

## Anchor arithmetic and what changed since the prior

Apparent confirmed CFR:

`10,920 × 0.4875 = 5,323.5`;
`5,323/10,920 = 0.4875 − 0.5/10,920 ≈ 0.4874542 = 48.7454%`.

The prior's 31 October anchor remains 10,467 cases and 5,103 deaths in the current CSV. Its CFR can be checked as `10,467 × 0.4875 = 5,102.6625`, so `5,103/10,467 ≈ 0.4875322 = 48.7532%`. The CFR change is `48.7454 − 48.7532 = −0.0078` percentage points, effectively stable for this inference.

Reported increments are `10,920 − 10,467 = 453` cases and `5,323 − 5,103 = 220` deaths. For scale, `453/10,920 ≈ 0.04148`, since `10,920 × 0.04 = 436.8` and the remainder is `16.2/10,920 ≈ 0.00148`. Thus new case reports constitute about 4.15% of the current cumulative reports. This is not the true-event weight for the new period: reports can be delayed and hidden events have no observed denominator. It only cautions against allowing one week of process deterioration to dominate an outbreak-to-date nowcast.

The current series reports 2,940 recoveries and 1,010 suspected cases in isolation. The outcome residual is `10,920 − 5,323 − 2,940 = 2,657`; `10,920 × 0.2433 = 2,656.836`, giving `2,657/10,920 ≈ 24.3315%`. This residual includes incomplete outcome recording, not necessarily ongoing illness, future deaths or omitted deaths. The suspected stock is unresolved and is not assigned to permanent underreporting.

The prior reporting medians were 0.220 for cases and 0.300 for deaths. New observations show sharply weaker latest contact follow-up, explicit response suspension in Bafwasende and weak death-alert notification, alongside complete investigation of validated suspects on 6 November and substantial burial completion. I lower each reporting median by **0.010 absolute**: cases `0.220 − 0.010 = 0.210`; deaths `0.300 − 0.010 = 0.290`. Quartile and outer reporting knots remain unchanged. This small central adjustment is an elicited judgment about persistence risk, not a fitted effect size or the conversion of daily gaps into permanent losses. Stable CFR and the mixed process evidence argue against a larger revision; unchanged structural uncertainty argues against narrowing the outer intervals.

There is no observed true-event denominator against which to score the prior's completeness forecast. The 453/220 report increments are not underreporting forecast errors, and the prior did not forecast those increments. What was observed supports a modest worsening judgment, not validation of the prior's absolute rates. Prior historical counts were confirmed, while the previously uncertain extent of Bafwasende disruption is now explicitly described as response suspension. The prior therefore informs, but does not substitute for, the new assessment.

## Triangulation of ascertainment signals

**CFR, severity selection and outcome timing.** A 48.75% apparent CFR is compatible with missed milder cases, but is also compatible with high true mortality under access barriers. No representative all-case CFR is measured in the retained evidence. Use 30%, 40% and 50% eventual true CFR as sensitivity assumptions, not outbreak observations. In aligned mature cohorts with eventual reports, `observed CFR ≈ true CFR × r_death/r_case`. At the selected death-reporting median 0.290:

- `r_case ≈ 0.30 × 0.290 / 0.487454 = 0.087/0.487454 ≈ 0.178`.
- `r_case ≈ 0.40 × 0.290 / 0.487454 = 0.116/0.487454 ≈ 0.238`.
- `r_case ≈ 0.50 × 0.290 / 0.487454 = 0.145/0.487454 ≈ 0.297`.

The case median 0.210 falls within that sensitivity range. At both medians the anchor-scaled death/case ratio is `0.4874542 × 0.210/0.290 ≈ 0.352984`, or 35.30%. A hypothetical 10% maturation uplift gives `0.352984 × 1.10 ≈ 0.388282`, or 38.83%. This last calculation is only a sensitivity check on interpretation, not an estimate of future deaths or an addition to the anchor death total. Recent cases may not yet have outcomes; deaths already occurring may be reported later; differential case/death reporting delay can change the apparent CFR in either direction. Aggregate notification dates cannot align these cohorts. Net: severity selection supports lower case than death reporting, but CFR does not identify the absolute rates or justify reading delayed outcomes as omissions.

**Contact listing and follow-up.** The latest five provincial pairs are 8,630/10,416 (Ituri), 11,931/19,138 (North Kivu), 1,821/2,250 (Haut-Uele), 628/1,275 (Tshopo), and 266/267 (Bas-Uele). By hand:

`8,630 + 11,931 + 1,821 + 628 + 266 = 23,276` followed;
`10,416 + 19,138 + 2,250 + 1,275 + 267 = 33,346` listed;
`33,346 × 0.698 = 23,275.408`, leaving `0.592/33,346 ≈ 0.0000178`;
follow-up is therefore approximately **69.8018%**, consistent with the stated 69.8%.

The daily gap is `33,346 − 23,276 = 10,070`, approximately 30.20%. Compared with the prior-anchor reported 86.6%, the headline follow-up decline is `86.6 − 69.8 = 16.8` percentage points. Follow-up was already 82.6% on 5 November and 75.4% on 6 November, so the last-day decline is not the only adverse observation. Tshopo's stated 49.3% implies a 50.7% daily gap; North Kivu's 62.3% implies 37.7%. South Ubangi remained unreported and Bafwasende was excluded for insecurity, so this is not complete national coverage.

Older August evidence in the context summary describes about eight contacts listed per case versus an expected 40–60: `8/60 = 13.3%`, `8/40 = 20.0%`; its assessment was actual tracing coverage of 12–18%. This historical warning supports uncertainty about never-listed chains; it is not a current reporting-rate measurement. Many missed daily visits can be recovered, and unlisted cases can be detected elsewhere. Net: the latest roughly 30% daily gap and unseen-chain evidence favor lower completeness, but do not imply 30% permanent case loss. This signal is a main reason for the small downward central revision; no multiplicative conversion is applied.

**Alerts, suspected cases and never-tested illness.** On 6 November, 92.3% of notified alerts were verified, leaving `100 − 92.3 = 7.7%`; the surveillance narrative reports investigation of all validated suspected patients, giving a reported investigation gap of zero in that selected group. The earlier 30 October investigation rate was 78.7%, a `100 − 78.7 = 21.3%` gap. The newer complete processing among validated suspects is favorable evidence, offsetting some of the adverse follow-up evidence, but does not cover unnotified illness or demonstrate eventual confirmation of every true case. Weak Tshopo notification, especially death alerts, was explicitly identified on 6 November. Missing North Ubangi alert-table data that day further limits visibility.

There is no representative measure of suspects who are never tested, their true BDBV prevalence, the final status of all suspects, or mild-case recognition. The 1,010 unresolved suspects in the reference series cannot be counted as true infections never reported. Net: incomplete upstream notification supports omission scenarios; successful downstream investigation supports better-capture scenarios. The numerical permanent-loss contribution is unidentified, so no direct factor is inferred from these percentages.

**Community deaths and burials.** WHO reports that **64.9%** of confirmed deaths occurred in the community during 26 October–1 November, versus 64.3% in the preceding week: `64.9 − 64.3 = 0.6` percentage points. Relative to the 61.1% observation used in the prior for 12–18 October, the difference is `64.9 − 61.1 = 3.8` points, but those are different weekly windows. Predominant community mortality indicates persistent access gaps and potential for missed fatalities; because these deaths are confirmed, it also demonstrates meaningful capture outside facilities. It is not a 64.9% omission rate.

North Kivu completed 407 of 510 requested burials during 26 October–1 November. `510 × 0.798 = 406.98`, so `407/510 ≈ 0.798039 = 79.8039%`. The arithmetic residual is `510 − 407 = 103`, or `103/510 ≈ 20.1961%`. These are burial requests, not a representative set of BDBV deaths; requests can carry over, and failure to complete a burial in the reporting window is not equivalent to failure ever to confirm a death. Safe-burial completion is also not a direct measure of unsafe-burial prevalence among all deaths. Net: substantial completion tempers the omission judgment, while the residual, weak death-alert notification and community mortality retain a broad death-reporting lower tail. No final national unsafe-burial or missed-death share is identifiable.

**Care seeking, distrust, abscondment, access and harmonization.** The context summary now explicitly states that Bafwasende response activity remained suspended for insecurity, while strikes and assaults disrupted Tshopo follow-up. Bas-Uele's province-wide nursing-provider strike was described as paralysing healthcare delivery on 5 November. These reinforce barriers to recognition, notification and outcome ascertainment. The pharma summary's older facility-fire finding alone had not established a service-interruption effect; the newer context supplies stronger high-level access evidence without establishing a national loss percentage.

On 6 November the context summary describes a confirmed patient refusing hospitalization for 12 days. This signals acceptance/access problems but cannot itself be an omitted case: the person was already confirmed. Abscondment can disrupt outcome reporting without erasing prior confirmation. No representative care-seeking, distrust or mild-presentation omission rate is available. Missing provincial tables and count harmonization can lead to recoverable late entry rather than permanent loss. Continuing notifications and no newly affected health zone on 7 November do not prove that hidden transmission has ended. Net: access barriers favor lower reporting, especially for less conspicuous illness, but their magnitude is not separately estimable. They overlap with the contact and community-death evidence and are not added as independent loss fractions.

## Distribution construction and explicit judgments

This is an elicited update of the mounted prior, with no fitted likelihood. Absolute completeness cannot be recovered from the observed CFR or process indicators alone. I retain the prior's broad severe-omission and better-capture scenarios, while moving its central scenario slightly toward poorer ascertainment in response to the newer disruptions. The exact one-percentage-point median revision is judgmental: the evidence establishes direction and plausible persistence, not a numerical mapping. Zero revision or a larger revision would also be compatible with these weakly identifying data. Maintaining the outer knots avoids pretending that the new evidence measures the unseen denominator.

| Reporting percentile | Cases | Deaths | Basis of judgment |
|---:|---:|---:|---|
| 5 | 0.060 | 0.090 | Prior severe cumulative omission scenario, retained because unlisted chains and inaccessible populations remain unmeasured. |
| 25 | 0.100 | 0.170 | Prior substantial-loss scenario, retained; process completion among known events does not eliminate upstream loss. |
| 50 | 0.210 | 0.290 | Prior medians minus 0.010, reflecting worsening follow-up, response suspension and weak death notification; offset by functioning investigation and burial reporting. |
| 75 | 0.340 | 0.460 | Prior better-capture scenario, including subsequent confirmations; retained given successful processing of many reported events. |
| 95 | 0.500 | 0.660 | Prior optimistic cumulative scenario, retained because there is no independent denominator audit to relocate it. |

Cases receive lower reporting than deaths because less severe illness is more easily missed and fatal events tend to be more conspicuous; confirmed community deaths show that some fatal events outside care are captured. At the medians the assumed reporting advantage for deaths is `0.290 − 0.210 = 0.080`, eight percentage points, unchanged from the prior. That magnitude is an assumption, not an observed contrast. Community deaths can still remain entirely unseen, so death uncertainty remains large. These are separate marginal distributions; no joint independence assumption or joint CFR simulation is supplied.

For each metric define a continuous, piecewise-linear reporting quantile function through the five knots, with endpoints p00/p100 of 0.020/0.900 for cases and 0.030/0.980 for deaths. Endpoints are retained prior assumptions, keep the entire support in (0,1], and do not affect the displayed quantiles. For p between knots a and b:

`Q_r(p) = Q_r(a) + (p−a)/(b−a) × [Q_r(b)−Q_r(a)]`.

Manual increments per five percentile points:

| Segment | Cases | Deaths |
|---|---|---|
| p5–p25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| p25–p50 | `(0.210−0.100)/5 = 0.022` | `(0.290−0.170)/5 = 0.024` |
| p50–p75 | `(0.340−0.210)/5 = 0.026` | `(0.460−0.290)/5 = 0.034` |
| p75–p95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example case p40 is `0.100 + 3 × 0.022 = 0.166`; death p65 is `0.290 + 3 × 0.034 = 0.392`. Interpolation tapers the central revision to zero at the unchanged quartiles; it does not shift the severe or optimistic tails.

## Complete hand-calculation ledger and transforms

Let underreporting U = 1−r and factor F = 1/r. Both are decreasing transforms, so `Q_U(p) = 1−Q_r(100−p)` and `Q_F(p) = 1/Q_r(100−p)`. Medians map directly and interval endpoints reverse. All rates below are exact to three decimals. Reciprocal division uses the exact rate and rounds only the final factor to two decimals.

Read the r columns downward for reporting rows; read the complement and reciprocal columns upward for the corresponding underreporting rows. This ledger accounts for every CSV quantile.

| p | Case r | 1−r | 1/r | Death r | 1−r | 1/r |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.060 | 0.940 | 16.67 | 0.090 | 0.910 | 11.11 |
| 10 | 0.070 | 0.930 | 14.29 | 0.110 | 0.890 | 9.09 |
| 15 | 0.080 | 0.920 | 12.50 | 0.130 | 0.870 | 7.69 |
| 20 | 0.090 | 0.910 | 11.11 | 0.150 | 0.850 | 6.67 |
| 25 | 0.100 | 0.900 | 10.00 | 0.170 | 0.830 | 5.88 |
| 30 | 0.122 | 0.878 | 8.20 | 0.194 | 0.806 | 5.15 |
| 35 | 0.144 | 0.856 | 6.94 | 0.218 | 0.782 | 4.59 |
| 40 | 0.166 | 0.834 | 6.02 | 0.242 | 0.758 | 4.13 |
| 45 | 0.188 | 0.812 | 5.32 | 0.266 | 0.734 | 3.76 |
| 50 | 0.210 | 0.790 | 4.76 | 0.290 | 0.710 | 3.45 |
| 55 | 0.236 | 0.764 | 4.24 | 0.324 | 0.676 | 3.09 |
| 60 | 0.262 | 0.738 | 3.82 | 0.358 | 0.642 | 2.79 |
| 65 | 0.288 | 0.712 | 3.47 | 0.392 | 0.608 | 2.55 |
| 70 | 0.314 | 0.686 | 3.18 | 0.426 | 0.574 | 2.35 |
| 75 | 0.340 | 0.660 | 2.94 | 0.460 | 0.540 | 2.17 |
| 80 | 0.380 | 0.620 | 2.63 | 0.510 | 0.490 | 1.96 |
| 85 | 0.420 | 0.580 | 2.38 | 0.560 | 0.440 | 1.79 |
| 90 | 0.460 | 0.540 | 2.17 | 0.610 | 0.390 | 1.64 |
| 95 | 0.500 | 0.500 | 2.00 | 0.660 | 0.340 | 1.52 |

For transparency, the changed reciprocal entries follow these hand divisions:

- Cases: `1000/122 = 8.1967… → 8.20`; `1000/144 = 6.9444… → 6.94`; `1000/166 = 6.0241… → 6.02`; `1000/188 = 5.3191… → 5.32`; `1000/210 = 4.7619… → 4.76`; `1000/236 = 4.2373… → 4.24`; `1000/262 = 3.8168… → 3.82`; `1000/288 = 3.4722… → 3.47`; `1000/314 = 3.1847… → 3.18`.
- Deaths: `1000/194 = 5.1546… → 5.15`; `1000/218 = 4.5872… → 4.59`; `1000/242 = 4.1322… → 4.13`; `1000/266 = 3.7594… → 3.76`; `1000/290 = 3.4483… → 3.45`; `1000/324 = 3.0864… → 3.09`; `1000/358 = 2.7933… → 2.79`; `1000/392 = 2.5510… → 2.55`; `1000/426 = 2.3474… → 2.35`.

Every other reciprocal uses the same division rule; e.g. `1/0.060 = 100/6 = 16.666… → 16.67`, `1/0.660 = 100/66 = 1.51515… → 1.52`. Complements use ordinary subtraction, e.g. `1−0.122 = 0.878` and `1−0.426 = 0.574`.

CSV columns lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 correspond to p05, p10, p15, p20, p25, p30, p35, p40, p45, p50, p55, p60, p65, p70, p75, p80, p85, p90, p95.

Thus case median U is `1−0.210 = 0.790`, with 90% bounds `[1−0.500, 1−0.060] = [0.500, 0.940]`; median F is `1/0.210 → 4.76`, with bounds `[1/0.500, 1/0.060] → [2.00, 16.67]`. Death median U is `1−0.290 = 0.710`, with bounds `[1−0.660, 1−0.090] = [0.340, 0.910]`; median F is `1/0.290 → 3.45`, with bounds `[1/0.660, 1/0.090] → [1.52, 11.11]`.

## Conditional corrected totals for context only

Use exact reporting rates, not rounded factors:

- Cases: `10,920/0.210 = 1,092,000/21 = 52,000`; illustrative 90% endpoints `10,920/0.500 = 21,840` and `10,920/0.060 = 182,000`.
- Deaths: `5,323/0.290 = 532,300/29 ≈ 18,355.17`; endpoints `5,323/0.660 = 532,300/66 ≈ 8,065.15` and `5,323/0.090 = 532,300/9 ≈ 59,144.44`.

These are anchor-scaled illustrations conditional on no further eligible reports, not fully corrected event-date nowcasts. If A is already reported eligible events and L is their subsequent eligible confirmations, the true total is `(A+L)/r`, not `A/r`. L is left to the late-reporting task. Aggregate report-date counts cannot exactly align all onset and death dates. No pending suspect, deferred burial, missed daily visit or death occurring after the anchor is classified as a permanently omitted event here.

## Manual self-check and limitations

No 10 November output existed when paths were inspected, so the new files use unsuffixed names: `forecasts/underreporting/2026-11-10.csv` and `reasoning/2026-11-10_underreporting.md`.

- Six data rows: two metrics crossed with the three requested quantities. All rows use 2026-11-10, 2026-11-07 and DRC. The header is exactly the requested five identifier fields plus nineteen quantile fields, with no horizon columns.
- Every reporting entry is in (0,1]: cases 0.060–0.500 and deaths 0.090–0.660. Every underreporting entry is in [0,1): cases 0.500–0.940 and deaths 0.340–0.910. Every factor is at least one: cases 2.00–16.67 and deaths 1.52–11.11. The full-distribution endpoints also respect these domains.
- All interpolation increments are positive. Reporting rows are increasing; reversing the complements and reciprocals makes those rows increasing too. Every row satisfies `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`.
- Every CSV position was manually matched to the ledger. Every median and bound uses the same metric-specific distribution: complement transforms are exact at three decimals; reciprocal transforms agree within two-decimal rounding. Rates use three decimal places and factors two.
- Dates and anchors trace to the runtime contract and reference series. All output quantiles trace to explicit judgmental knots, interpolation and the ledger. All retained current-outbreak observations trace to files read in this run; assumed CFRs and reporting parameters are clearly labeled assumptions.
- Case/death differences follow severity selection and fatal-event recognition, tempered by unobserved community mortality. The absolute reporting levels, the eight-point median difference and the one-point update are not empirically identified.

The dominant uncertainties are the unknown true-event denominator, never-listed or unnotified illness, final outcomes outside surveillance, geographic exclusions, changing process denominators and separation of permanent loss from eventual late capture. The estimates remain strongly prior-dependent. This is a present-state nowcast of events never confirmed, distinct from reporting delay and from a four-week forecast of counts, regime or spillover.
