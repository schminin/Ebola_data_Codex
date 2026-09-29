# DRC turning-point forecast, 2026-09-29

This forecasts probabilities of changes in the curve of **new reported confirmed cases** and, separately, **new confirmed deaths**. It does not forecast future counts. All arithmetic below was done by hand; tools were used only to discover/read files and write/read the artifacts. The probabilities are structured expert judgments, not fitted-model estimates or empirically calibrated frequencies.

## Evidence, cutoff, and anchor

The runtime contract and `run-context.json` set forecast date **2026-09-29** and information cutoff **2026-09-29T08:48:40Z**. `bundle-metadata.json` gives the same availability time and identifies the bundle as counts-only. The following repository sources were actually read:

1. `data/processed/DRC_numerical_data_daily.csv`: the full available national series, ending **2026-09-26**. This is the sole reference for outbreak counts and all historical incidence arithmetic below.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: latest-value/source fields, fallback information, and source-conflict records. Latest-value fields confirm the September 26 endpoint. Its top-level July `checked_at` is stale relative to the observations, so it is not used as the issue date. The runtime frozen-bundle availability is the cutoff evidence; independent publication timestamps for every individual observation are unavailable.
3. `data/processed/outdated_INSP_reports.csv`: a supersession index, including replacement of the September 22 report file. It is evidence of source maintenance, not evidence that a particular count changed.
4. `reasoning/2026-09-22_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-22.csv`: the newest mounted prior reasoning and forecast, used for a limited retrospective comparison.
5. `run-context.json` and `bundle-metadata.json`: issue-time and scope provenance.

Directory discovery found no later DRC series or prior reasoning, and no epidemiological narrative summaries in this counts-only bundle. Source URLs in metadata were not fetched. No WHO weekly counts, other-country counts, or biological/clinical operational material enter this forecast. Only information in the frozen bundle is used.

Both metrics have values on the latest eligible date, so **anchor_date = 2026-09-26**, with **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. These cumulative totals identify the anchor only; regimes concern their increments. The anchor precedes forecast date by three days. Missing dates after September 26 are not zero-incidence days.

The first four Sundays strictly after September 29 are:

| Horizon | Horizon date | Days from anchor, by hand |
|---|---|---|
| +1 | 2026-10-04 | 4 remaining September days + 4 October days = 8 |
| +2 | 2026-10-11 | 4 + 11 = 15 |
| +3 | 2026-10-18 | 4 + 18 = 22 |
| +4 | 2026-10-25 | 4 + 25 = 29 |

These are point-in-time regime snapshots. An earlier transient change that reverses does not automatically remain a substantial change at a later endpoint.

## Reading new cases and deaths, with hand arithmetic

Use seven-day additions between matching Saturdays to reduce weekday noise. An interval ending on a Saturday includes reports after the preceding Saturday through that endpoint. No missing daily death value is imputed: cumulative differences across complete endpoints suffice.

| Interval endpoints | New reported cases: subtraction | New confirmed deaths: subtraction |
|---|---:|---:|
| Aug 15–Aug 22 | 5,514 - 4,945 = 569 | 2,642 - 2,325 = 317 |
| Aug 22–Aug 29 | 6,041 - 5,514 = 527 | 2,911 - 2,642 = 269 |
| Aug 29–Sep 5 | 6,604 - 6,041 = 563 | 3,175 - 2,911 = 264 |
| Sep 5–Sep 12 | 7,200 - 6,604 = 596 | 3,475 - 3,175 = 300 |
| Sep 12–Sep 19 | 7,672 - 7,200 = 472 | 3,699 - 3,475 = 224 |
| Sep 19–Sep 26 | 8,067 - 7,672 = 395 | 3,901 - 3,699 = 202 |

For weekly incidence W, descriptive log growth is `r = ln(W_latest / W_previous) / 7`. If r is negative, incidence halving time is `0.693 / |r|`. These are approximations to the behavior of reported additions, not estimates of biological transmission or extrapolated forecasts. Hand logarithms use `ln(1-x) = -x - x²/2 - x³/3 - ...`; reported precision is approximate.

**Cases.** Weekly ratios are `527/569 ≈ 0.926`, `563/527 ≈ 1.068`, `596/563 ≈ 1.059`, `472/596 ≈ 0.792`, and `395/472 ≈ 0.837`. The last two changes are `(472-596)/596 = -124/596 ≈ -20.8%` and `(395-472)/472 = -77/472 ≈ -16.3%`. Average daily additions in the last two complete weeks are `472/7 ≈ 67.4` and `395/7 ≈ 56.4`.

For the latest ratio, `x = 77/472 ≈ 0.1631`; `ln(0.8369) ≈ -(0.1631 + 0.0133 + 0.00145 + 0.00018 + ...) ≈ -0.1781`. Thus `r ≈ -0.1781/7 = -0.0254/day`, and halving time `≈ 0.693/0.0254 ≈ 27.3 days`. The preceding ratio gives `ln(472/596) ≈ -0.2333`, `r ≈ -0.0333/day`, and halving time `≈ 20.8 days`. Across two weekly steps, `395/596 ≈ 0.663`, `ln(395/596) ≈ -0.4114`, so `r ≈ -0.4114/14 = -0.0294/day` and halving time `≈ 23.6 days`. There is no positive incidence doubling time for this declining segment.

Read: **new reported cases are declining after a recent local weekly maximum, but the decline has become less steep**. The increase in the ratio from 0.792 to 0.837 is mild deceleration of the decline, not yet marked reacceleration. The older 569-to-527 decline followed by renewed increases warns against assuming that every two-week downturn will persist indefinitely.

**Deaths.** Weekly ratios are `269/317 ≈ 0.849`, `264/269 ≈ 0.981`, `300/264 ≈ 1.136`, `224/300 ≈ 0.747`, and `202/224 ≈ 0.902`. The latest two changes are `-76/300 ≈ -25.3%` and `-22/224 ≈ -9.8%`; daily averages are `224/7 = 32.0` and `202/7 ≈ 28.9`.

For the latest ratio, `x = 22/224 ≈ 0.09821`; `ln(0.90179) ≈ -(0.09821 + 0.00482 + 0.000316 + 0.000023 + ...) ≈ -0.1034`. Thus `r ≈ -0.1034/7 = -0.0148/day`, and halving time `≈ 0.693/0.0148 ≈ 46.9 days` using the less-rounded growth rate. Previously, `ln(224/300) ≈ -0.2921`, giving `r ≈ -0.0417/day` and halving time `≈ 16.6 days`. Across two weekly steps, `202/300 ≈ 0.673`, `ln(202/300) ≈ -0.3955`, `r ≈ -0.3955/14 = -0.0283/day`, and halving time `≈ 24.5 days`. Again there is no positive incidence doubling time.

Read: **new reported deaths are declining, with appreciably greater recent flattening than cases**. That raises plateau probability and weakens the immediate case for a newly stronger downturn. Deaths are assessed from their own increments; a case fatality fraction is not used to manufacture a death trajectory.

No Rt proxy is reported. Reporting-date incidence, unknown delay distributions, and no measured generation interval in this bundle would make a numerical proxy unnecessarily assumption-dependent. In particular, a ratio of cumulative totals is not Rt.

## Reporting effects and other forces

The September 16 death field is missing. September 15–17 cumulative deaths give `3,639 - 3,577 = 62` across the gap; the September 12–19 weekly difference remains usable. Missingness nevertheless signals reporting uncertainty.

The final daily additions rebound: September 26 cases are `8,067 - 7,989 = 78`, versus September 25 `7,989 - 7,946 = 43`; deaths are `3,901 - 3,852 = 49`, versus `3,852 - 3,833 = 19`. The final death report contributes `49/202 ≈ 24.3%` of that week's additions. This could reflect ordinary variability, a real change, or delayed reporting/backfill; the bundle does not identify the cause. It supports a material plateau/reacceleration tail rather than mechanically extending the lower weekly totals.

A matched six-day sensitivity check shows the rebound's influence without replacing the official weekly series. September 19–25 cases are `7,989 - 7,672 = 317`; September 12–18 cases are `7,614 - 7,200 = 414`; `317/414 ≈ 0.766`. Corresponding deaths are `3,852 - 3,699 = 153` and `3,676 - 3,475 = 201`; `153/201 ≈ 0.761`. Both were falling before the final-day rebound. The softer latest full-week decline is therefore partly sensitive to a single daily report, especially for deaths.

The metadata documents historical source disagreement: on August 8 GitHub cases/deaths were 4,209/1,916 versus parser-preferred 4,294/1,960; on August 25 GitHub deaths were 2,755 versus parser-preferred 2,744. The processed series uses 4,294/1,960 and 2,744 respectively; those remain the reference. The supersession index also shows a replacement September 22 report filename, without numerical evidence of a revision. These support source/revision uncertainty, not a quantified correction to September counts. There is no WHO-versus-daily comparison available to make.

Possible reporting backlog clearance, changing ascertainment, and delayed death reporting can themselves produce forecast events because the target is reported incidence. A transient dump that has washed out by a horizon does not count as an enduring upward endpoint change. Conversely, persistent reporting expansion or catch-up can qualify even without an underlying transmission increase. No delay, reporting-volume, or completeness series supports an estimated correction; the three-day observation gap also leaves the issue-date trajectory uncertain.

No current narrative evidence establishes the coverage, timing, or impact of pharmaceutical or nonpharmaceutical interventions. I assign **no specific intervention-driven probability increment**. Continuing control effects are compatible with the observed decline but cannot be established from it; interrupted control or unobserved transmission are generic upward possibilities, not documented current events. No intervention efficacy, availability, regimen, or clinical claim is inferred from the counts.

As general epidemiological judgment, deaths can respond to changes in cases with a lag on the order of one to several weeks, and reporting delays can alter that relationship. I allow roughly **1–3 weeks as a qualitative sensitivity range**, not an outbreak-estimated lag. The synchronous weekly downturn in these reported series does not demonstrate that lag. This consideration modestly lowers immediate death peak-decline probability; it does not impose an inequality between death and case change probabilities. The larger final-day death rebound separately warrants upward reporting uncertainty.

## Endpoint regimes and judgment method

The categories overlap linguistically when a decline is already underway. To preserve the requested meaning of **change from now**, ordinary persistence of the anchor's moderate, noisy decline is `continued_trend`. The existing local peak is not counted again as a future event. `peak_decline` requires a material strengthening into a clearer sustained downturn relative to the anchor trajectory, or a renewed peak followed by such a downturn. This convention is necessary to distinguish an unchanged declining regime from a new downward turning point.

`plateau` means net incidence approximately at the anchor level at the endpoint, including excursions that return there; `reacceleration` means a substantial net upward shift in the reported trajectory; `continued_trend` covers persistence without a substantial regime break. Classification uses the endpoint's trailing weekly additions and recent slope, not cumulative totals or the maximum excursion along the path. Near-zero net return is assigned to plateau before considering an interim peak or surge. An isolated fluctuation with no substantial net regime shift stays continued trend. Among substantial non-plateau changes, upward and downward endpoint shifts receive reacceleration and peak-decline respectively. There is no supplied numerical threshold for “substantial”; these remain judgmental regime labels, with borderline trajectories contributing uncertainty rather than an invented statistical precision.

I allocate 100 probability points among C = continued trend, P = plateau, D = peak-decline, R = reacceleration separately for each metric and horizon. The observed ratios inform the allocation but do not uniquely determine it. The starting allocations and transfers below are **explicit judgment calls**, not counts of simulated paths or fitted coefficients. Each probability equals its allocated points divided by 100. `any_substantial_change = (P + D + R)/100 = 1 - C/100`.

| Metric / horizon | C | P | D | R | Manual aggregate and complement |
|---|---:|---:|---:|---:|---|
| cases +1 | 46 | 27 | 17 | 10 | (27+17+10)/100 = 0.54; 0.46+0.54 = 1.00 |
| cases +2 | 40 | 27 | 21 | 12 | (27+21+12)/100 = 0.60; 0.40+0.60 = 1.00 |
| cases +3 | 35 | 26 | 24 | 15 | (26+24+15)/100 = 0.65; 0.35+0.65 = 1.00 |
| cases +4 | 34 | 24 | 25 | 17 | (24+25+17)/100 = 0.66; 0.34+0.66 = 1.00 |
| deaths +1 | 49 | 29 | 12 | 10 | (29+12+10)/100 = 0.51; 0.49+0.51 = 1.00 |
| deaths +2 | 43 | 28 | 17 | 12 | (28+17+12)/100 = 0.57; 0.43+0.57 = 1.00 |
| deaths +3 | 37 | 27 | 21 | 15 | (27+21+15)/100 = 0.63; 0.37+0.63 = 1.00 |
| deaths +4 | 35 | 25 | 22 | 18 | (25+22+18)/100 = 0.65; 0.35+0.65 = 1.00 |

Every CSV probability is either one of these four point allocations divided by 100 or the displayed aggregate. Exact allocation rationale and hand updates follow.

- **Cases +1:** C=46 is the largest individual allocation because two declining weeks favor persistence. P=27 reflects slowing decline, possible return toward the current level, and reporting uncertainty. D=17 credits a real downturn that could strengthen, but the recent ratio has moved toward one. R=10 retains an upward tail for the final-day rebound, ascertainment changes, and reversal of a short downturn. The base arithmetic is `46+27+17+10=100`.
- **Cases +2:** transfer six points out of C: four to D and two to R. Thus `46-6=40`, P stays 27, `17+4=21`, `10+2=12`. An additional week can distinguish sustained strengthening of decline from a rebound; evidence favors the downward destination, while plateau remains a substantial alternative.
- **Cases +3:** transfer five C points and one P point: three to D and three to R. Thus `40-5=35`, `27-1=26`, `21+3=24`, `12+3=15`. Confidence that the same modest decline remains unchanged falls; more time also permits renewed reported growth. No new intervention effect is assumed.
- **Cases +4:** transfer one C point and two P points: one to D and two to R. Thus `35-1=34`, `26-2=24`, `24+1=25`, `15+2=17`. The additional downside increment is small because sustained decline is already partly represented by C and because the current slope is flattening; longer-run reversal gains somewhat more weight.
- **Deaths +1:** C=49 remains modal because the metric's own two-week downturn supports persistence. P=29 exceeds the case allocation because the weekly ratio is nearer one and the final-day rebound is stronger. D=12 is lower because immediate renewed strengthening is less evident and a lag can defer a downward break. R=10 allows death backfill/reporting recovery. The base arithmetic is `49+29+12+10=100`.
- **Deaths +2:** transfer six C points and one P point: five to D and two to R. Thus `49-6=43`, `29-1=28`, `12+5=17`, `10+2=12`. A lagged deepening of the downturn becomes more plausible, balanced against the reported rebound.
- **Deaths +3:** transfer six C points and one P point: four to D and three to R. Thus `43-6=37`, `28-1=27`, `17+4=21`, `12+3=15`. The longer horizon supports clearer downward separation, but unresolved reporting and transmission uncertainty spread probability upward too.
- **Deaths +4:** transfer two C points and two P points: one to D and three to R. Thus `37-2=35`, `27-2=25`, `21+1=22`, `15+3=18`. A diminishing incremental downward signal and possible delayed report accumulation increase the upper tail. The death reacceleration tail can exceed cases here despite lower overall change probability.

The transfers describe how judgments vary with horizon; they are not transition probabilities and do not make events absorbing. Aggregate change probabilities happen to rise in this forecast because persistence becomes less certain, not because monotonicity was imposed. A changed future evidence base could produce a nonmonotone sequence. Two decimal places are an output convention, not a claim to percentage-point accuracy.

## Comparison with the mounted prior

Only the prior **+1, September 27** horizon has passed by this issue date. Its DRC probabilities were cases C/P/D/R = 0.64/0.16/0.11/0.09 (change 0.36), and deaths 0.71/0.12/0.10/0.07 (change 0.29). The latest observation is September 26, one day short of that Sunday. Therefore the endpoint cannot be definitively classified or scored; the remaining prior horizons have not passed and are not evaluated as outcomes.

The provisional evidence since the prior September 19 anchor is nevertheless informative: the next complete Saturday-to-Saturday week added 395 cases and 202 deaths, versus 472 and 224 previously, decreases of 16.3% and 9.8% as calculated above. This supports continued decline in new reports and gives no weekly evidence of marked reacceleration. It does not prove a new substantial break from an already declining anchor.

The prior narrative described positive growth and computed doubling times and an Rt proxy from **cumulative** ratios. Cumulative increases cannot establish growth in new cases or deaths. I replace that calculation with weekly-incidence ratios and halving times, remove the cumulative Rt proxy, and explicitly identify the current declining regime. I also remove the prior's imposed death-change probability ceiling and its other-country rows, because the present task is DRC only. The correction to event interpretation and the newly observed flattening of decline justify re-eliciting the probabilities rather than copying the prior or treating its most likely label as a validated success. A single incompletely observed horizon provides no defensible numerical calibration estimate.

## Leading indicators, limitations, and manual self-check

The most informative next observations are complete weekly additions, whether the final-day rebound persists across multiple reports, revisions to the recent cumulative endpoints, and whether death additions flatten independently of cases. A stable return toward the current weekly level would favor plateau; a sustained upward shift would favor reacceleration; a markedly stronger sustained downturn would favor peak-decline. Moderate continued declines would support continued trend. Reporting completeness and delay information, if subsequently available, could alter all of these reported-regime probabilities.

The main limitations are a short and noisy recent decline, a three-day anchor gap, unmeasured reporting delays and ascertainment changes, no intervention-impact evidence, and qualitative boundaries between regime labels. Apparent downturns and rebounds may contain reporting artifacts; no specific September backlog is confirmed. The forecast gives population-level reported-series probabilities, not operational recommendations.

Manual verification of the written CSV: two metric blocks, each containing four horizon blocks of five events, gives `2 × 4 × 5 = 40` data rows. All rows have country DRC, the shared forecast and anchor dates, the four Sunday dates and lead days above, and the exact requested header. Four-regime sums in the table equal 100 points; all eight aggregate sums and complements are shown explicitly. Probabilities lie between 0.10 and 0.66 and are rendered to two decimals. The aggregate is not a fifth mutually exclusive regime. The tables and allocation updates trace all 40 probability values; historical outbreak figures trace to the processed series or explicitly identified metadata disagreements. No future case/death counts were computed, and no computational scripts or calculators were used.
