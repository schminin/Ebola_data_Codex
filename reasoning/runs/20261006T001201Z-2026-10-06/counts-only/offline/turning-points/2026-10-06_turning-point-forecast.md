# DRC turning-point forecast — 2026-10-06

This is a population-level forecast of the regime of **new reported confirmed cases** and, separately, **new confirmed deaths**, not future counts. Probabilities are structured expert judgments, not fitted or empirically calibrated estimates. All arithmetic was performed by hand; tools only discovered, read, and wrote files. No internet, computational scripts, calculators, or operational biological or clinical material were used.

## Sources, cutoff, and anchor

Repository discovery found one DRC national daily series and one mounted prior for this task. Sources actually read:

- `data/processed/DRC_numerical_data_daily.csv`: full national series, ending October 2; authoritative for every outbreak count used in the trend calculations below.
- `data/processed/DRC_numerical_data_daily_metadata.json`: latest-value fields, source precedence, and source-conflict records. The top-level July `checked_at` is stale and is not used as the information cutoff.
- `data/processed/outdated_INSP_reports.csv`: report-supersession index; used only to establish source maintenance and revision uncertainty.
- `reasoning/2026-09-29_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-29.csv`: newest available prior reasoning and probability artifact, used for comparison rather than copied as the present forecast.
- `run-context.json` and `bundle-metadata.json`: confirm forecast date **2026-10-06**, shared issue time **2026-10-06T14:39:38Z**, offline execution, and a counts-only bundle available at that cutoff.

There are no epidemiological narrative summaries in this bundle. Metadata URLs were not fetched. Only the frozen repository information available at the issue time is used; individual publication timestamps for all historical rows cannot be independently verified. No WHO weekly counts or other-country counts are mixed into the DRC series. Metadata disagreements are explicitly identified below and do not replace the authoritative series.

The latest eligible date with either metric is **2026-10-02**, with both metrics present: **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. These are the anchors, not incidence forecasts. The observation gap to issue date is `6 - 2 = 4` days; missing subsequent dates do not mean zero reports.

The first four Sundays strictly after Tuesday, October 6, are:

| Horizon | Horizon date | Days from October 2, by hand |
|---|---|---|
| +1 | 2026-10-11 | 11 - 2 = 9 |
| +2 | 2026-10-18 | 18 - 2 = 16 |
| +3 | 2026-10-25 | 25 - 2 = 23 |
| +4 | 2026-11-01 | (31 - 2) + 1 = 30 |

Each is a point-in-time endpoint comparison with the anchor trajectory, not an event having occurred at any time before that date.

## Recent incidence and hand arithmetic

Use matched Friday-to-Friday cumulative differences to obtain complete seven-day reported additions ending at the anchor. Each interval excludes its starting endpoint and includes its ending endpoint. Cumulative increases alone say nothing about acceleration; the differences are the relevant quantities.

| Interval endpoints | New cases | New deaths |
|---|---:|---:|
| Aug 28–Sep 4 | 6,522 - 5,945 = 577 | 3,134 - 2,862 = 272 |
| Sep 4–Sep 11 | 7,113 - 6,522 = 591 | 3,437 - 3,134 = 303 |
| Sep 11–Sep 18 | 7,614 - 7,113 = 501 | 3,676 - 3,437 = 239 |
| Sep 18–Sep 25 | 7,989 - 7,614 = 375 | 3,852 - 3,676 = 176 |
| Sep 25–Oct 2 | 8,442 - 7,989 = 453 | 4,080 - 3,852 = 228 |

For weekly additions W, descriptive daily log growth is `r = ln(W_latest/W_previous)/7`; doubling time when positive is `ln(2)/r`, with `ln(2) ≈ 0.693`. Negative growth gives a halving time `0.693/|r|`. These describe the reporting curve, not transmission parameters, and are not projected future counts.

**Cases:** successive weekly ratios are `591/577 ≈ 1.024`, `501/591 ≈ 0.848`, `375/501 ≈ 0.749`, and `453/375 = 1.208`. The most recent changes are `-90/591 ≈ -15.2%`, `-126/501 ≈ -25.1%`, then `78/375 = +20.8%`. Latest daily averages are `375/7 ≈ 53.6` and `453/7 ≈ 64.7`.

For the latest log ratio, use `ln(1+x) = x - x²/2 + x³/3 - x⁴/4 + ...` with `x = 0.208`: `0.208 - 0.021632 + 0.003000 - 0.000468 + 0.000078 - 0.000014 ≈ 0.18896`. Thus `r ≈ 0.18896/7 ≈ 0.0270/day`, with descriptive doubling time `0.693/0.0270 ≈ 25.7 days`. For the preceding decline, `x = 126/501 ≈ 0.2515` and `ln(1-x) ≈ -(0.2515 + 0.03163 + 0.00530 + 0.00100 + 0.00020 + 0.00004) ≈ -0.2897`; `r ≈ -0.0414/day`, halving time `≈ 16.7 days`.

**Deaths:** successive ratios are `303/272 ≈ 1.114`, `239/303 ≈ 0.789`, `176/239 ≈ 0.736`, and `228/176 ≈ 1.295`. Recent changes are `-64/303 ≈ -21.1%`, `-63/239 ≈ -26.4%`, then `52/176 ≈ +29.5%`. Latest daily averages are `176/7 ≈ 25.1` and `228/7 ≈ 32.6`.

Here `x = 52/176 ≈ 0.29545`; the hand log expansion gives `0.29545 - 0.04365 + 0.00860 - 0.00191 + 0.00045 - 0.00011 + 0.00003 ≈ 0.25886`. Thus `r ≈ 0.25886/7 ≈ 0.0370/day`, doubling time `≈ 0.693/0.0370 ≈ 18.7 days`. Previously, `x = 63/239 ≈ 0.26360`; `ln(1-x) ≈ -(0.26360 + 0.03474 + 0.00611 + 0.00121 + 0.00025 + 0.00006 + ...) ≈ -0.3060`; `r ≈ -0.0437/day`, halving time `≈ 15.9 days`.

**Trajectory read:** both reported incidence curves show an early upward rebound after two declining weeks, with a larger full-week proportional rebound in deaths. This is evidence of acceleration relative to the preceding decline, but only one complete rebounding week is available. The latest levels are still below those two weekly steps earlier: cases `453/501 ≈ 0.904`, deaths `228/239 ≈ 0.954`. They also remain below the earlier September local weekly maximum: cases `453/591 ≈ 0.766`, deaths `228/303 ≈ 0.752`. The appropriate baseline is therefore a fragile rebound within a broader recent downturn, with a plausible soft inflection, rather than confidently sustained exponential growth or continuing decline.

No Rt proxy is estimated. The bundle does not supply a generation interval or reporting-delay distribution, and the short reversal makes a numerical proxy more assumption-dependent than informative. No generation-time assumption is required for the descriptive growth calculations.

## Reporting artifacts, interventions, and lag

The latest week includes a conspicuous September 26 report: cases `8,067 - 7,989 = 78`, deaths `3,901 - 3,852 = 49`. For deaths, that day is `49/228 ≈ 21.5%` of the latest week; the matched September 19 addition was `3,699 - 3,676 = 23`. Thus `49 - 23 = 26` of the `228 - 176 = 52` increase in weekly deaths, or `26/52 = 50%`, comes from this one matched day. It is a candidate reporting/backfill artifact, not a proven backlog release.

A matched six-day sensitivity comparison removes that day from each week, without altering the official forecast target. Cases September 26–October 2: `8,442 - 8,067 = 375`; September 19–25: `7,989 - 7,672 = 317`; ratio `375/317 ≈ 1.183`, or `58/317 ≈ +18.3%`. Deaths: `4,080 - 3,901 = 179` versus `3,852 - 3,699 = 153`; ratio `179/153 ≈ 1.170`, or `26/153 ≈ +17.0%`. The rebound survives this check in both metrics, while the stronger apparent death acceleration is sensitive to one report. These are historical comparisons, not future count forecasts.

The October 1 metadata conflict is particularly relevant to source uncertainty: retained GitHub cumulative cases/deaths are **8,376/4,042**, whereas parser fields contain **4/2**. The processed series uses 8,376/4,042. The small parser fields are incompatible with the surrounding cumulative series, so they are not interpreted as incidence or substituted into the counts; their origin cannot be established from this bundle. The supersession index records replacement of an October 1 report file on October 4, before the cutoff. That demonstrates source maintenance, not a quantified correction to the national series.

Historical metadata disagreements likewise remain separate: August 8 GitHub 4,209 cases/1,916 deaths versus parser-preferred 4,294/1,960; August 25 GitHub deaths 2,755 versus parser-preferred 2,744. The processed series retains the latter values in each instance. No WHO weekly comparison is available. No count is averaged across conflicting sources.

Reporting noise is likely to contribute to the daily pattern; backlog clearance, changing ascertainment, reporting expansion, and death backfill remain possible explanations for a regime change. Right-edge incompleteness and the four-day observation gap could also hide a continuing rise or an emerging fall. None has a measured correction in this bundle. Because the target is **reported** incidence, these processes count toward plateau, decline, or reacceleration if their net effect remains at the endpoint; they are not discounted merely because they may be administrative. A transient burst that returns to the anchor level is plateau, not a permanently counted reacceleration.

There is no repository evidence establishing the timing, coverage, or impact of pharmaceutical or other interventions within this forecast window. I assign no specific intervention-effect probability adjustment. The earlier decline could be compatible with effective control, while the rebound could be compatible with persistent transmission or interrupted control; neither interpretation is established by counts alone. No biological or clinical implementation details are inferred.

As general epidemiological judgment, deaths may reflect earlier changes in cases with a delay of roughly one to several weeks. A **1–3 week qualitative sensitivity range** is used only to allow delayed continuation or reversal of the death trend, not as an outbreak-estimated lag or a convolution model. The synchronized reporting rebound does not identify a biological lag. Death probabilities are elicited from their own series; neither a fatality fraction nor a fixed probability ceiling relative to cases is imposed. Lag and backfill uncertainty lower confidence in an immediate clear death downturn, while leaving such a downturn plausible over later horizons.

## Endpoint definitions and probability construction

The existing rebound is part of the anchor trajectory; it is not counted again as a future reacceleration. Classification refers to endpoint trailing weekly incidence and its recent slope, with net comparison to the anchor:

- **continued_trend (C):** the present noisy upward rebound persists without a substantial change in its growth regime. Ordinary continuation of positive growth is not itself a new reacceleration.
- **plateau (P):** the endpoint is approximately back at the anchor incidence level or has levelled off relative to it, including paths that first rise or fall and then return. Near-zero net return takes precedence over an interim peak or surge.
- **peak_decline (D):** the rebound gives way to a clear peak and sustained decline, producing a materially downward endpoint shift relative to the current trajectory and incidence level. The already observed September decline alone does not satisfy a future event.
- **reacceleration (R):** a substantial upward shift beyond persistence of the current rebound, with markedly stronger growth or sustained renewed expansion; an isolated past report spike is insufficient unless its effect persists in the endpoint regime.

Apply the near-zero-return plateau rule first, then distinguish sustained downward breaks from substantial upward breaks; residual persistence/no substantial break is C. These are mutually exclusive judgmental labels for the net endpoint regime, not four descriptions of the same path. The prompt supplies no numerical threshold for “substantial,” and this counts-only bundle cannot calibrate one; borderline classifications are a major uncertainty. No cumulative-ever event rule is used.

Allocate 100 probability points across C/P/D/R for each metric and horizon. Exact point choices below are elicited judgments anchored in the weekly reversal, longer-window decline, reporting sensitivity, and horizon uncertainty. They are not arithmetic deductions from the growth ratios. Divide each allocation by 100 to obtain the CSV probabilities; the aggregate is `(P+D+R)/100`, also `1-C/100`. This table traces every probability and shows all eight coherence checks by hand.

| Metric / horizon | C points | P points | D points | R points | Aggregate and complement |
|---|---:|---:|---:|---:|---|
| cases +1 | 38 | 29 | 17 | 16 | (29+17+16)/100 = 0.62; 0.38+0.62 = 1.00 |
| cases +2 | 32 | 30 | 22 | 16 | (30+22+16)/100 = 0.68; 0.32+0.68 = 1.00 |
| cases +3 | 29 | 28 | 26 | 17 | (28+26+17)/100 = 0.71; 0.29+0.71 = 1.00 |
| cases +4 | 26 | 27 | 29 | 18 | (27+29+18)/100 = 0.74; 0.26+0.74 = 1.00 |
| deaths +1 | 37 | 31 | 15 | 17 | (31+15+17)/100 = 0.63; 0.37+0.63 = 1.00 |
| deaths +2 | 33 | 30 | 21 | 16 | (30+21+16)/100 = 0.67; 0.33+0.67 = 1.00 |
| deaths +3 | 30 | 28 | 26 | 16 | (28+26+16)/100 = 0.70; 0.30+0.70 = 1.00 |
| deaths +4 | 27 | 26 | 29 | 18 | (26+29+18)/100 = 0.73; 0.27+0.73 = 1.00 |

The base allocations and all horizon adjustments are explicit judgment calls:

1. **Cases +1:** `38+29+17+16=100`. C=38 is individually most likely because the rebound persists in the matched six-day comparison. P=29 reflects the short signal, reversals in the recent weekly sequence, and uncertainty about reporting completeness. D=17 gives slightly more weight to reversal downward than R=16 gives to a further acceleration: the broader decline favors the former, whereas the latest positive slope and possible reporting expansion support the latter. Neither direction has decisive evidence.
2. **Cases +2:** from +1, transfer six C points, one to P and five to D: `38-6=32`, `29+1=30`, `17+5=22`, R remains 16. More time permits the short rebound to settle or reverse, and the earlier downturn supplies more support for a downward break than for accelerating growth. This is not an assumed intervention effect.
3. **Cases +3:** transfer three C points and two P points, four to D and one to R: `32-3=29`, `30-2=28`, `22+4=26`, `16+1=17`. Longer persistence of exactly the current rebound is less certain; both directional outcomes gain, with greater weight downward because the latest weekly incidence remains below the earlier local maximum.
4. **Cases +4:** transfer three C points and one P point, three to D and one to R: `29-3=26`, `28-1=27`, `26+3=29`, `17+1=18`. A clear renewed decline becomes narrowly modal, but no regime approaches majority probability. The upward tail remains material because a single rebound week does not establish durable control.
5. **Deaths +1:** `37+31+15+17=100`. C=37 credits the metric's own positive weekly and six-day ratios. P=31 is higher than for cases because the full-week surge is particularly sensitive to one report, making a return toward the current level plausible. D=15 is restrained by the immediate rebound and lag uncertainty. R=17 retains an upward tail for continued backfill or stronger reported growth; no backlog is asserted as fact.
6. **Deaths +2:** transfer four C points, one P point, and one R point to D: `37-4=33`, `31-1=30`, `15+6=21`, `17-1=16`. A transient reporting surge is less likely to remain a marked upward regime at this endpoint; the earlier decline and possible lagged effects give more scope for a sustained downturn. The small decline in R demonstrates that components are not treated as cumulative events.
7. **Deaths +3:** transfer three C and two P points to D: `33-3=30`, `30-2=28`, `21+5=26`, R remains 16. The broader downward evidence has time to reappear in deaths, although reporting uncertainty preserves considerable persistence and plateau probability.
8. **Deaths +4:** transfer three C and two P points, three to D and two to R: `30-3=27`, `28-2=26`, `26+3=29`, `16+2=18`. The wider horizon permits both a clearer decline and renewed upward reporting/transmission dynamics. The same D allocation as cases is a judgment at this endpoint, not a fitted lag relationship.

These transfers explain marginal horizon judgments; they are not transition probabilities or a simulation of paths. Aggregate probabilities happen to increase as confidence in persistence falls, but monotonicity was not imposed. A change can appear and reverse between horizons. Two decimal places are a formatting requirement, not percentage-point certainty.

## Comparison with the mounted prior

Only the September 29 forecast's **+1 endpoint, October 4**, has passed by this issue time. Its probabilities were cases C/P/D/R = **0.46/0.27/0.17/0.10**, aggregate **0.54**; deaths **0.49/0.29/0.12/0.10**, aggregate **0.51**. The latest series ends October 2, two days before that endpoint, so it cannot yet be definitively classified or scored. The prior's October 11, 18, and 25 horizons have not passed. No retrospective success rate or numerical calibration correction is justified.

Partial follow-up is informative: from the prior September 26 anchor to October 2, reported additions were cases `8,442-8,067=375` and deaths `4,080-3,901=179` over six days. Their matched preceding six-day totals, 317 and 153, and increases of 18.3% and 17.0% are calculated above. This weakens the prior's modal forecast of continuing decline and supports its previously smaller flattening/upward alternatives provisionally; it does not prove which event applied on October 4.

The main update is therefore to **reset the reference trajectory to an early rebound**, rather than continue the prior declining baseline. The current forecast uses the latest complete Friday weeks instead of the prior Saturday weeks, because Friday is now the latest observed endpoint; matched six-day comparisons guard against confusing this window change with a new signal. I retain the prior's warning about a large death report but now have evidence that the rebound extends beyond it. Near-term upward and plateau uncertainty receives more weight, and a fresh peak-decline becomes a future reversal of the rebound rather than simply a strengthening of an existing decline.

For shared October 11 specifically, the prior +2 allocations were cases C/P/D/R = 40/27/21/12 and deaths 43/28/17/12 points. The current +1 allocations differ by cases `-2/+2/-4/+4` points and deaths `-6/+3/-2/+5` points, each difference summing to zero. These are descriptive changes between re-elicited forecasts with different anchors, not performance-based transfers. The numerical rise in reported incidence is the reason to change the baseline; an upward reversal relative to the old anchor is not counted again as future reacceleration relative to the new one.

The prior reasoning described the September 16 death field as missing; the current authoritative series reports **3,605** on that date. This is a discrepancy between the prior account and the current file, not proof of a particular revision mechanism. I do not carry forward the missing-value claim. It does not affect the complete weekly endpoint differences used here. No unmounted older prior is evaluated secondhand.

## Leading indicators, limitations, and manual self-check

The most informative subsequent evidence would be complete weekly additions and successive weekly ratios, whether the rebound survives further matched-window checks, revisions around the October 1 source conflict, and whether death additions rise independently of cases. Continued positive growth at a similar regime supports C; a return to approximately the anchor level supports P; a peak followed by sustained lower additions supports D; and a further substantial upward growth shift supports R. Reporting completeness, delay, and intervention-impact summaries could change these judgments if later made available.

Main uncertainties are the single rebound week, the four-day gap to issue time, unmeasured reporting/backfill processes, source conflicts, possible case-to-death lag, no measured intervention effects, and qualitative substantial-change thresholds. Daily reporting artifacts are plausible and likely contribute noise, but the repository does not establish that they explain the weekly reversal. Results concern reported population-level dynamics only.

Manual artifact check: two metrics times four horizons times five event rows gives `2 × 4 × 5 = 40` data rows. Each metric has four five-row blocks, with identical date/lead-day mappings from the calendar table. The CSV header matches the requested nine columns exactly; country is DRC throughout; probabilities have two decimal places and range from 0.15 to 0.74. The eight aggregate sums and complements are displayed above, all equal exactly at the printed precision. C/P/D/R sum to 100 points at every endpoint; the aggregate is not a fifth mutually exclusive regime. Each CSV value maps directly to the allocation table or its displayed sum. No future counts were estimated, and all numerical outbreak evidence comes from the files identified above. Files were read back for a manual check; no verification code or computational arithmetic was run.
