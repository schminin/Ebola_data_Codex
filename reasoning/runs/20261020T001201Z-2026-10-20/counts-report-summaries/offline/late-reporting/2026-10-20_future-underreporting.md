# DRC reporting-delay nowcast: 20 October 2026

The estimated fraction missing at occurrence-week close is **0.570 for cases (central 90% interval 0.300–0.840)** and **0.670 for deaths (0.400–0.940)**, conditional on eventual reporting as confirmed. These are judgmental reporting-delay distributions, not empirically identified completeness estimates. The new evidence does not justify changing the mounted prior's fractions; the cohort, anchor, evidence assessment and contextual count scales are updated here.

## Frame and information cutoff

- Forecast date: **2026-10-20**, from the pipeline runtime contract.
- Frozen issue time: **2026-10-20T00:35:36Z**, also from that contract. No internet or later information is used.
- Country: **DRC** only.
- Latest Sunday/current week ending: **2026-10-18**. The cohort is symptom onsets during **12–18 October** for cases and deaths occurring during those dates for deaths, restricted to events eventually reported as confirmed.
- Anchor date: **2026-10-18**, the final date in the reference CSV with either confirmed metric. Both metrics are present: **9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths**. These totals are not cohort denominators.
- Horizon 0 ends **18 October**; +1, +2, +3 and +4 end **25 October, 1 November, 8 November and 15 November**, respectively. Each horizon week ending equals the corresponding horizon date.

All calculations and CSV fractions were constructed and checked by hand. Tools only located, searched, read and wrote files. No scripts or computational tools calculated forecast values or intermediate quantities. Source use is confined to population-level surveillance and programme-status findings. Mixed-content passages outside that scope are excluded from the analysis and are not reproduced here.

## Evidence actually read and eligibility

Directory discovery found the consolidated summary JSON files to contain updates later than the separately named September runs. The consolidated context, spread, NPI and pharma histories contain publications through **19 October**, before the cutoff. Searches for later October, November and December publication dates in these files returned none. Publication/report-history dates govern eligibility, not a file's name alone. Entries with unknown publication timing do not supply forecast updates.

1. **`data/processed/DRC_numerical_data_daily.csv`**: read the national series and re-read the final September/October rows. This is the reference for every national count and difference below. It ends on 18 October, with every daily confirmed-case/death cumulative value present during the target week. Missing confirmed values on 7–8 October remain blank; they are not zeros. There is no onset/death-date by report-date table or revision triangle in this file.
2. **`data/processed/DRC_numerical_data_daily_metadata.json`**: read the component endpoints and `insp_fallback` block. Component files end on 16 October, but the combined-series fallback identifies INSP report **157**, `2026-10-18_INSP_report.pdf`, and confirms the **9,552/4,602** endpoint. The July `checked_at` field is stale and is not used as the cutoff. Current qualitative report histories associate that 18 October report with publication on **19 October**. This reconciles the component/combined endpoint difference.
3. **`data/processed/outdated_INSP_reports.csv`**: read the document replacement log. Its most recent entry records replacement on **4 October** of an **1 October** report. It supplies no numerical before/after values and cannot identify occurrence-cohort revisions.
4. **`data/context-summaries/context_summary.json`**, safe surveillance sentence at **line 3344**: WHO's historical account for the week to **26 July** reports **839 additional confirmed cases and 470 confirmed deaths**, including **272 cases and 174 deaths** identified through retrospective reconciliation. It explicitly warns that these need not have occurred during that reporting period and marks the latest curve segment incomplete. This is historical batch-reporting evidence; its incompleteness warning is not transferred as an observed October flag.
5. The same context file, **lines 25473–25506**, reports missing South Ubangi alert and contact-follow-up returns for **12 October**, published **13 October**, and absent alert data but resumed contact-follow-up returns for **17 October**, published **18 October**. The entry ending at **line 26296** describes the continuing staffing disruption at PK12 Isiro in Viadana: the 12 October status was published 13 October, and the 18 October strike update was published 19 October. **Lines 27037–27052** document refused access to response teams in Isiro on **16 October**, published **17 October**. These support heterogeneous surveillance delays, but none measures the fraction of confirmed events missing nationally. The two PK12 updates describe a continuing disruption, not two independent shocks.
6. **`data/spread-summaries/spread_summary.json`**, safe historical national sentence at **line 9**, attributes part of the late-May reporting increase to backlog clearance; its daily-count disagreement is reconciled below. **Lines 20601–20640** describe Nord Ubangi/Wapinda as newly affected in the **16 October** daily report, published **17 October**, but note a conflicting **16 September** introduction date in the highlights. The introduction date is unresolved. The dated notification period is not an onset date, and this discrepancy is not interpreted as a measured month-long reporting delay. Local counts in that description are not added to the reference national series.
7. **`data/npi-summaries/npi_summary.json`**, publication histories and high-level programme-status entries around **lines 19756–19789**, and **`data/pharma-summaries/pharma_summary.json`**, final high-level programme-status entry around **lines 6647–6663**, include **18 October** activities published **19 October**. The safe portions reviewed provide no cohort-linked reporting delay or measured national change in confirmation throughput. They receive no numerical delay adjustment; programme coverage is not case-report completeness. Other content in these files is outside the analysis.
8. **`reasoning/2026-10-13_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-10-13.csv`** were read as the mounted prior. Older sources discussed inside that reasoning but not independently read here are not treated as newly verified outbreak evidence.

## Reporting flow, right truncation and revisions: hand arithmetic

The reference series gives the following daily differences. These count reports from mixed occurrence cohorts, not cases with onset or deaths occurring on the report date.

| Reporting date | Confirmed-case difference | Confirmed-death difference |
|---|---:|---:|
| 12 October | 9,144 − 9,066 = 78 | 4,410 − 4,381 = 29 |
| 13 October | 9,212 − 9,144 = 68 | 4,441 − 4,410 = 31 |
| 14 October | 9,277 − 9,212 = 65 | 4,478 − 4,441 = 37 |
| 15 October | 9,348 − 9,277 = 71 | 4,510 − 4,478 = 32 |
| 16 October | 9,415 − 9,348 = 67 | 4,536 − 4,510 = 26 |
| 17 October | 9,455 − 9,415 = 40 | 4,561 − 4,536 = 25 |
| 18 October | 9,552 − 9,455 = 97 | 4,602 − 4,561 = 41 |

Hand sums: **78 + 68 + 65 + 71 + 67 + 40 + 97 = 486 cases** and **29 + 31 + 37 + 32 + 26 + 25 + 41 = 221 deaths**. The endpoint checks are **9,552 − 9,066 = 486** and **4,602 − 4,381 = 221**.

Comparable complete reporting weeks:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 27 September | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| 4 October | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 11 October | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 18 October | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

The latest week differs from the preceding one by **486 − 463 = +23 cases** and **221 − 233 = −12 deaths**. Against the week to 4 October, differences are **486 − 487 = −1** and **221 − 224 = −3**. These modest flow changes do not distinguish incidence changes, ordinary reporting, or reconciliation. The 18 October increments are larger than the previous day's, but no reviewed eligible source identifies them as a backlog dump; no portion is mechanically labelled backlog.

The target week now has a reported Sunday endpoint. This removes the prior run's missing-calendar-endpoint problem, not the inherent truncation of an onset/death cohort observed at its own week close. Events near Sunday have had less time to enter surveillance. The series contains no direct October occurrence-week completeness measurement, no usable current incomplete-curve flag, no linked onset-to-report or death-to-report intervals, and no quantified current backlog age distribution. The permitted evidence reviewed also cannot quantify current turnaround or testing scale-up. An increase in reporting capacity could both accelerate recent reporting and reveal older events, so reporting-flow stability is not proof of unchanged delays.

Historical reconciliation scale: on 22 July the reference series rises by **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. The complete week to 26 July gives **3,262 − 2,423 = 839 cases** and **1,437 − 967 = 470 deaths**, agreeing with WHO's weekly totals. The explicitly identified retrospective proportions are **272/839 ≈ 0.324** (839 × 0.324 = 271.836) and **174/470 ≈ 0.370** (470 × 0.370 = 173.900). The whole daily jump is not classified as backlog. These historical proportions demonstrate substantial reconciliation, somewhat more pronounced for deaths, but cannot estimate October cohort missingness directly.

Source disagreement: the late-May spread narrative gives **84 and 54** new cases on 28–29 May, whereas the reference series gives **210 − 125 = 85** and **263 − 210 = 53**. Both sum to **138**. The series governs the counts; only the safe qualitative backlog interpretation is retained. The Wapinda date disagreement is also left unresolved, rather than converted into an event/report lag.

## What the mounted forecast can and cannot be checked against

The 13 October forecast covered onsets/deaths during **5–11 October**, anchored on **10 October** at **8,978 cases and 4,336 deaths**. Those anchor values match the current reference series. The missing Sunday is now available: **9,066 − 8,978 = 88 cases** and **4,381 − 4,336 = 45 deaths**. Adding these to the prior reasoning's six-day reporting flows gives **375 + 88 = 463** and **188 + 45 = 233**. Its illustrative full-week scales of **438/219** were therefore **463 − 438 = 25 cases** and **233 − 219 = 14 deaths** below the completed notification flows. That checks an illustrative scale, not cohort completeness.

The prior cohort's +1 reporting week has now closed. Its forecast assigned median fractions **0.245 cases/0.230 deaths** to that week, leaving **0.325/0.440** still unreported. The observed **486/221** reports during 12–18 October are not linked to the earlier occurrence cohort, so they cannot be compared with those fractions or treated as its backfill. There is no numerical historical vintage beyond the prior reasoning's selected values and no occurrence-week revision triangle. At the quoted earlier anchors there is no detected change, but that does not establish absence of other revisions. Coverage or bias of the prior delay intervals remains unscorable.

After this reassessment I retain the prior missingness and timing coefficients. The rationale is that the completed reporting flow remains similar to adjacent weeks, ongoing reporting/access problems still support a tail, and no measured change in confirmation speed or retrospective-attribution time is available. Removing a feed endpoint gap does not justify an arbitrary reduction in occurrence-week missingness. Conversely, counting each repeated access problem as a new national delay penalty would create unsupported drift. What changes is the dated cohort, complete-week anchor, evidence and illustrative count scale. Unchanged fractions represent an explicit prior-based judgment, not empirical validation.

## Chosen delay distribution and judgment calls

For cases, the central scenario reports **0.430** by week close and subsequently reports **0.245, 0.140, 0.075, 0.040**, with **0.070** arriving after four weeks. For deaths, the corresponding fractions are **0.330**, then **0.230, 0.175, 0.115, 0.065**, with **0.085** after four weeks. Every component is a fraction of the full eventual confirmed occurrence cohort, never of the outstanding backlog alone.

The precise numbers are elicited assumptions retained after review, not ratios estimated from the notification series. General surveillance knowledge and historical reconciliation justify allowing substantial missingness at occurrence-week close, while continued daily reporting supports placing much of the catch-up in the first two weeks. Current reporting gaps/access constraints and historical batch reporting support a nonzero later tail. Death attribution is given greater initial missingness and slower catch-up than case confirmation, based on the historical retrospective death signal and general reporting knowledge; the exact difference is not identified by current data. The lower and upper scenarios allow both faster reporting and substantial persistent delay. The interval widths are deliberately broad because the key event/report linkage is absent.

Define L1–L4 as the fractions first arriving in weeks +1 through +4, and T as the fraction arriving after +4. All of T eventually reports. Set:

**U = L1 + L2 + L3 + L4 + T**, and on-time fraction = **1 − U**.

**S1 = L2 + L3 + L4 + T; S2 = L3 + L4 + T; S3 = L4 + T; S4 = T.**

U is `unreported_this_week`; Lk is `late_report_fraction`; Sk is `still_unreported_fraction`. These definitions give both required conservation identities on every scenario.

A uniformly weighted scenario rank **p ∈ [0,1]** defines **z = (p − 0.50)/0.05 ∈ [−10,10]**. For each primitive use **m + a z** below the median (z ≤ 0), and **m + b z** above it (z ≥ 0). The hand-selected coefficient table fully specifies the distribution:

| Metric | Primitive | m | a | b |
|---|---|---:|---:|---:|
| Cases | L1 | 0.245 | 0.010 | 0.004 |
| Cases | L2 | 0.140 | 0.006 | 0.005 |
| Cases | L3 | 0.075 | 0.005 | 0.006 |
| Cases | L4 | 0.040 | 0.004 | 0.006 |
| Cases | T | 0.070 | 0.005 | 0.009 |
| Deaths | L1 | 0.230 | 0.010 | 0.003 |
| Deaths | L2 | 0.175 | 0.006 | 0.004 |
| Deaths | L3 | 0.115 | 0.005 | 0.006 |
| Deaths | L4 | 0.065 | 0.004 | 0.006 |
| Deaths | T | 0.085 | 0.005 | 0.011 |

Within a metric, all components share the same scenario rank: perfect positive rank dependence. Higher ranks have more missing reports and a greater share of the missing pool in later weeks. The on-time component decreases accordingly. For a joint model of both metrics, independent case and death ranks can be assumed; cross-metric dependence is unidentifiable and immaterial to these marginal outputs. The uniform rank, piecewise-linear interpolation and slopes are judgment calls. Larger upper slopes for later arrivals encode persistent-delay uncertainty. This construction does not capture every possible trade-off between arrival weeks at fixed U; its intervals are judgmental and not empirically calibrated.

Adding coefficients by hand gives the other rows:

| Metric | Derived row | m | a | b |
|---|---|---:|---:|---:|
| Cases | U | 0.570 | 0.030 | 0.030 |
| Cases | S1 | 0.325 | 0.020 | 0.026 |
| Cases | S2 | 0.185 | 0.014 | 0.021 |
| Cases | S3 | 0.110 | 0.009 | 0.015 |
| Cases | S4 | 0.070 | 0.005 | 0.009 |
| Deaths | U | 0.670 | 0.030 | 0.030 |
| Deaths | S1 | 0.440 | 0.020 | 0.027 |
| Deaths | S2 | 0.265 | 0.014 | 0.023 |
| Deaths | S3 | 0.150 | 0.009 | 0.017 |
| Deaths | S4 | 0.085 | 0.005 | 0.011 |

For example, case U has **m = 0.245 + 0.140 + 0.075 + 0.040 + 0.070 = 0.570**, **a = 0.010 + 0.006 + 0.005 + 0.004 + 0.005 = 0.030**, and **b = 0.004 + 0.005 + 0.006 + 0.006 + 0.009 = 0.030**. Death S2 has **m = 0.115 + 0.065 + 0.085 = 0.265**, **a = 0.005 + 0.004 + 0.005 = 0.014**, **b = 0.006 + 0.006 + 0.011 = 0.023**. Every derived row is a suffix sum of the primitive table, so no separately chosen remaining-fraction distribution is introduced.

## Traceability of all CSV quantiles

| Columns in CSV order | Percentiles | z values |
|---|---|---|
| lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10 | 5, 10, 15, 20, 25, 30, 35, 40, 45 | −9, −8, −7, −6, −5, −4, −3, −2, −1 |
| median | 50 | 0 |
| hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 | 55, 60, 65, 70, 75, 80, 85, 90, 95 | 1, 2, 3, 4, 5, 6, 7, 8, 9 |

For any row with coefficients (m,a,b), its nineteen entries are **m−9a, m−8a, …, m−a, m, m+b, …, m+9b**. Equivalently, **loX = m − (X/10)a** and **hiX = m + (X/10)b** for X = 10,20,…,90. This recipe and the coefficient tables trace every CSV cell, including all intermediate intervals. On this grid every fraction is already an exact multiple of 0.001; no numerical rounding is required.

Hand examples: case L1 lo90 = **0.245 − 9 × 0.010 = 0.155**; case S2 hi50 = **0.185 + 5 × 0.021 = 0.290**; death S1 hi90 = **0.440 + 9 × 0.027 = 0.683**; death U lo90 = **0.670 − 9 × 0.030 = 0.400**. Case U's lower endpoints step from **0.300** to **0.540** by **0.030**, its median is **0.570**, and upper endpoints step from **0.600** to **0.840** by **0.030**.

Representative complete scenarios:

| Metric / p | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 0.05 | 0.300 | 0.155 | 0.086 | 0.030 | 0.004 | 0.025 |
| Cases / 0.50 | 0.570 | 0.245 | 0.140 | 0.075 | 0.040 | 0.070 |
| Cases / 0.95 | 0.840 | 0.281 | 0.185 | 0.129 | 0.094 | 0.151 |
| Deaths / 0.05 | 0.400 | 0.140 | 0.121 | 0.070 | 0.029 | 0.040 |
| Deaths / 0.50 | 0.670 | 0.230 | 0.175 | 0.115 | 0.065 | 0.085 |
| Deaths / 0.95 | 0.940 | 0.257 | 0.211 | 0.169 | 0.119 | 0.184 |

Median subtraction verifies the remaining fractions: cases **0.570 − 0.245 = 0.325; 0.325 − 0.140 = 0.185; 0.185 − 0.075 = 0.110; 0.110 − 0.040 = 0.070**. Deaths **0.670 − 0.230 = 0.440; 0.440 − 0.175 = 0.265; 0.265 − 0.115 = 0.150; 0.150 − 0.065 = 0.085**. Thus median conservation is exact. Quantiles do not generally add, but under this explicitly shared increasing rank they do; conservation holds at all displayed ranks as well as all underlying scenarios.

The median fraction of the initially missing pool recovered by +2 is **(0.245 + 0.140)/0.570 = 0.385/0.570 ≈ 67.5%** for cases and **(0.230 + 0.175)/0.670 = 0.405/0.670 ≈ 60.4%** for deaths. By +4 it is **0.500/0.570 ≈ 87.7%** and **0.585/0.670 ≈ 87.3%**. Shares of the full eventual cohorts still absent after +4 are **0.070 cases** and **0.085 deaths**, not never-reported events.

## Implied late counts for context only

The absolute onset/death cohort sizes are not identified. For a conditional illustration only, assume approximately stationary local occurrence and reporting so a complete week's notifications approximate an eventual occurrence cohort. Using the latest **486 case reports and 221 death reports** gives the following scale. It is neither a count forecast nor a measured cohort denominator. The mixed notification counts are not divided by the on-time fraction, and the cumulative anchors are never multiplied by U.

| Median component | If eventual cases = 486 | If eventual deaths = 221 |
|---|---:|---:|
| Missing at week close | 486 × 0.570 = 277.020 | 221 × 0.670 = 148.070 |
| Late +1 | 486 × 0.245 = 119.070 | 221 × 0.230 = 50.830 |
| Late +2 | 486 × 0.140 = 68.040 | 221 × 0.175 = 38.675 |
| Late +3 | 486 × 0.075 = 36.450 | 221 × 0.115 = 25.415 |
| Late +4 | 486 × 0.040 = 19.440 | 221 × 0.065 = 14.365 |
| After +4 | 486 × 0.070 = 34.020 | 221 × 0.085 = 18.785 |

Hand checks: **119.070 + 68.040 + 36.450 + 19.440 + 34.020 = 277.020**; **50.830 + 38.675 + 25.415 + 14.365 + 18.785 = 148.070**. For example, the first multiplication is **486 × (0.500 + 0.070) = 243.000 + 34.020 = 277.020**. The +2 death multiplication is **221 × (0.100 + 0.075) = 22.100 + 16.575 = 38.675**. Changing the illustrative cohort size scales all counts proportionally, leaving the delivered fractions unchanged.

## Manual self-check and limitations

The output has **18 data rows**, consisting of nine per metric: one U at 0, four L rows at +1…+4, and four S rows at +1…+4. The header matches the requested eight label fields and nineteen ordered quantile fields. Dates, signs, labels and three-decimal fractions were reviewed manually. No existing 20 October deliverable or reasoning file was found, so no rerun suffix is needed.

Across the full scenario support z ∈ [−10,10], case U ranges from **0.570 − 10 × 0.030 = 0.270** to **0.570 + 10 × 0.030 = 0.870**; death U ranges from **0.370 to 0.970**. All primitives are nonnegative: the smallest extreme is case L4 at **0.040 − 10 × 0.004 = 0.000**. Every output fraction is therefore in [0,1], including the on-time complement. Positive slopes guarantee **lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90**. Since S values are suffix sums of nonnegative primitives, **U ≥ S1 ≥ S2 ≥ S3 ≥ S4** on every scenario and at every reported quantile. For instance, case 5th percentiles are **0.300 ≥ 0.145 ≥ 0.059 ≥ 0.029 ≥ 0.025**, while death 95th percentiles are **0.940 ≥ 0.683 ≥ 0.472 ≥ 0.303 ≥ 0.184**. These algebraic properties, the explicit coefficients and the manual row review check conservation and ordering without running code.

The main uncertainty is absent occurrence/report linkage. Aggregate daily flow cannot identify current truncation or distinguish older reconciliation from new occurrence. Current backlog size/age, turnaround, scale-up effects and the prior cohort's realized backfill are not measured in the eligible evidence used. Historical delay evidence may transfer imperfectly to October; geography and access are heterogeneous; the assumed dependence restricts possible timing substitutions. Broad intervals express these judgmental uncertainties, without claiming validated coverage. Reporting gaps that lead to never-reporting and geographic reallocations that leave the national total unchanged do not enter the late-report fractions.

Deliverable: **`forecasts/future_underreporting/2026-10-20.csv`**. This is a reporting-delay/backfill nowcast for the most recent occurrence week among eventual confirmed reports, not a four-week incidence forecast or an estimate of never-reported cases/deaths.
