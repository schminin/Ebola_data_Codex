# DRC reporting-delay nowcast issued 6 October 2026

Forecast date: **2026-10-06**. Information cutoff: **2026-10-06T14:39:38Z**, from the supplied runtime contract. The cohort is symptom onsets, or dates of death for deaths, during **28 September–4 October 2026**, conditional on eventual reporting as confirmed. The latest Sunday is **2026-10-04**. Never-reported events are excluded. These are fractions of that occurrence cohort, not forecasts of future weekly case or death totals.

The reference series ends on **2026-10-02**, the common anchor date, with **8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths**. Neither cumulative anchor is a cohort denominator. The last two days of the target week are absent from the feed; their reports are unknown, not zero. This observation gap does not mechanically add 2/7 to the fraction unreported by Sunday. Horizon 0 ends 4 October; +1, +2, +3 and +4 end **11, 18, 25 October and 1 November**, respectively. The horizon week ending is also the corresponding horizon date.

## Repository evidence and eligibility

Only repository searches and reads were used. All forecast and intermediate arithmetic was done by hand; no computational scripts or calculator commands were used. Only population-level surveillance findings from mixed-content summaries enter this record. No operational biological or clinical material is used or reproduced.

- **`data/processed/DRC_numerical_data_daily.csv`** supplies every national count and increment below. The series has report-date cumulative totals, not linked occurrence and reporting dates or a revision triangle. The accompanying **`DRC_numerical_data_daily_metadata.json`** corroborates the 2 October endpoint. Its top-level July `checked_at` is stale relative to the endpoint; it is not the cutoff or a publication timestamp.
- **`data/context-summaries/context_summary.json`**, surveillance entry at line 3339: WHO describes **272 cases and 174 deaths** identified through retrospective reconciliation among **839 additional confirmed cases and 470 additional confirmed deaths** in the week to 26 July. The entry also describes July incomplete-epicurve warnings and the 22 July incorporation of harmonised provincial databases. These are historical observations, not a current-week incomplete-epicurve flag. The alert-entry entry at line 23084, with report history immediately above it, documents low DHIS2 alert entry and limited surveillance-team mobility through **26 September**, published **27 September**. This is a surveillance constraint, not a measured case-reporting denominator. The Nizi entry at lines 23981–23995 reports an insecurity-related suspension of response activities on **28 September**, published **29 September**, with no specified start date. The entry at lines 24094–24108, published **3 October**, says some deaths in the **2 October** Ituri table are still being assigned to health zones. Geographic reassignment is not necessarily additional national death reporting, so it does not justify adding deaths to the national anchor or inflating missingness numerically.
- **`data/spread-summaries/spread_summary.json`**, national narrative at line 9: the late-May surge was partly clearance of a result-reporting backlog; its daily counts disagree slightly with cumulative differences, as detailed below. Latest safe population-level entry at lines 18744–18768 identifies Alimbongo as newly affected in the report for **2 October**, published **3 October**, without an explicit first-onset date. This indicates heterogeneous surveillance coverage but supplies no occurrence-to-report lag. No foreign-country observations are used.
- **`data/npi-summaries/npi_summary.json`**, latest entries and histories: late-September contact-listing/community-engagement activity and early-October facility-status reports show continuing response activity, but provide no cohort-linked reporting times. The latest appended entry read concerns a **1 October** status report published **2 October**. No implementation content is used to estimate delay.
- **`data/pharma-summaries/pharma_summary.json`**, latest high-level programme-status entries and histories at lines 5875–5930: reports published through **3 October**, including a **2 October** staff-vaccination status finding. Such programme coverage does not measure confirmation speed and receives no quantitative weight in this delay nowcast. Unrelated clinical content is excluded.
- Directory discovery also found **`data/context-summaries/context_run_2026-09-26.json`**, **`data/spread-summaries/run_output_2026-09-28.json`** and **`data/pharma-summaries/run_output_2026-09-28.json`** as the newest dated run files. Their headers were read; the consolidated summaries and screened-report listings contain later October updates and therefore are the current evidence. Screening dates are not publication dates. All dated findings actually used were published by 3 October, before the shared cutoff.
- The mounted **`reasoning/2026-09-29_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-09-29.csv`** were read in full as a prior and checked against the current series. Older forecasts mentioned within that reasoning were not independently available and are not treated as verified evidence.

## Hand arithmetic: current reports, truncation, and prior comparison

The five available report dates in the target week, 28 September–2 October, give:

| Metric | Daily increments | Five-day total |
|---|---|---|
| Cases | 55, 53, 76, 76, 66 | 55 + 53 + 76 + 76 + 66 = **326** = 8,442 − 8,116 |
| Deaths | 30, 28, 36, 24, 38 | 30 + 28 + 36 + 24 + 38 = **156** = 4,080 − 3,924 |

The matched five report dates, 21–25 September, give **256 cases** = 7,989 − 7,733 and **120 deaths** = 3,852 − 3,732. Ratios are 326/256 = 1 + 70/256 ≈ **1.273**, and 156/120 = **1.300**. Reports increased on a matched-day basis. This cannot distinguish incidence growth from faster clearance or reporting older events. The largest daily increments are 76/326 ≈ **0.233** of cases and 38/156 ≈ **0.244** of deaths; none is identified by the read evidence as a current backlog dump.

The now-complete report-date week 21–27 September contains **383 cases** = 8,116 − 7,733 and **192 deaths** = 3,924 − 3,732. The preceding week contains **475 cases** = 7,733 − 7,258 and **222 deaths** = 3,732 − 3,510. These are notification flows, not occurrence-cohort counts.

The mounted prior anchored on 26 September at 8,067 cases and 3,901 deaths; these values remain unchanged. Its observed six-day increments, 334 and 169, become **334 + 49 = 383** and **169 + 23 = 192** when the newly available 27 September row is included: 8,116 − 8,067 = 49; 3,924 − 3,901 = 23. Against its rounded seven-day illustrative scales of 390 and 197, these totals are **7 cases and 5 deaths lower**. This checks only a rough notification-flow scale. The 326/156 reports subsequently visible through 2 October cannot be assigned to the prior occurrence cohort, and its +1 endpoint of 4 October is still missing. Its missing fractions and late-report quantiles therefore cannot be scored.

One explicit correction to the prior reasoning: it described a missing 16 September death cell. The current series contains **3,605** on that date, between 3,577 and 3,639, giving increments **28** and **34**. With no mounted old numerical vintage, I cannot establish whether this was a subsequently filled cell or an earlier reading error. It is not evidence of 28 newly backfilled deaths.

Historical reconciliation provides stronger evidence that late reporting can matter, but not its present magnitude. On 22 July the reference series adds **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. Across 20–26 July it adds **3,262 − 2,423 = 839 cases** and **1,437 − 967 = 470 deaths**. The WHO summary's specifically identified reconciliation contributions are **272/839 ≈ 0.324** and **174/470 ≈ 0.370** of those weekly increments. I do not label the entire daily jump as backlog, nor equate these shares with the fraction missing from any occurrence week. The reconciliation findings do not supply the age distribution of the events.

For 28–29 May, cumulative case differences are **210 − 125 = 85** and **263 − 210 = 53**, whereas the spread narrative says **84 and 54** daily new confirmations. Both pairs sum to **138**. The processed series governs counts; the narrative is used only for the interpretation that backlog clearance contributed. The July weekly totals in the context summary agree with the processed series.

## Inference and judgment calls

There is no usable current occurrence/report linkage, occurrence-week revision triangle, quantified current backlog, current turnaround distribution, or measured current testing-scale-up rate in the permitted passages read. Historical incomplete-curve warnings do not establish how incomplete this particular week is. Feed staleness also differs from biological-event-to-report delay. Testing expansion could both shorten reporting times and uncover older events, but neither contribution can be quantified here.

I retain headline medians **U = 0.570 for cases and 0.670 for deaths**, and their broad prior central 90% ranges, after re-evaluating the new notification flows and qualitative evidence. Nothing in the new data identifies a national change in week-close completeness. These are elicited judgments, not estimates fitted from a delay sample. Cases have substantial catch-up in weeks +1 and +2; deaths have more mass in later weeks because retrospective death attribution can take longer. Historical reconciliation supports that distinction, but does not determine its numerical size. Access constraints may also lead to never-reporting; only their possible delay among eventual reports belongs here.

Relative to the mounted prior I move **0.010 of each eventual cohort from week +1 to after week +4**, holding U fixed. Thus case L1 changes **0.255 → 0.245**, and tail **0.060 → 0.070**; death L1 changes **0.240 → 0.230**, and tail **0.075 → 0.085**. This small tail tilt is a sensitivity judgment prompted by the newly documented Nizi suspension alongside earlier data-entry constraints. There is no measured national effect size; one percentage point is a deliberately modest elicited adjustment, not a conversion of local disruption into national case counts. The new geographic death-allocation note is treated only as evidence of ongoing reconciliation, not national undercounting. Uncertainty widths remain broad because cohort-level calibration remains impossible, not because prior coverage was validated.

## Joint delay scenarios and complete quantile recipe

Define L1–L4 as the fractions first reported during weeks +1 through +4, and T as the fraction first reported after +4. All T eventually reports. Let:

- U = L1 + L2 + L3 + L4 + T; on-time reporting = 1 − U.
- S1 = L2 + L3 + L4 + T; S2 = L3 + L4 + T; S3 = L4 + T; S4 = T.

U maps to `unreported_this_week`, Lk to `late_report_fraction`, and Sk to `still_unreported_fraction`. For each metric take a uniform scenario rank p on [0,1], and set **z = (p − 0.50)/0.05**. Each primitive is **m + a z for z ≤ 0**, and **m + b z for z ≥ 0**. These piecewise-linear scenarios are fully specified by the following manually chosen coefficients:

| Metric | Component | m | a | b |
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

The slopes retain broad uncertainty about total missingness, with upper-side uncertainty concentrated increasingly in later reporting. Their exact values are not measured; they encode plausible fast catch-up and persistent-delay scenarios. The prior supplied an elicitation starting point, not validated parameter estimates. The central allocations, tail adjustment, slopes, uniform scenario weights and piecewise-linear form are all explicit judgment calls.

All primitives within a metric share p, so they are perfectly positively rank-dependent. On-time reporting is negatively rank-dependent. A high rank means more total missingness and a larger share of that missingness in the late tail. Independent ranks may be used across cases and deaths; cross-metric dependence is unidentified and unnecessary for the requested marginal quantiles. This construction does not include every possible timing substitution at a fixed U and may understate uncertainty in a particular arrival week. It is a transparent scenario distribution, not a fitted posterior or empirically calibrated interval system.

Adding the primitive coefficients gives every remaining CSV row:

| Metric | Quantity | m | a | b |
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

For example, case U has m = 0.245 + 0.140 + 0.075 + 0.040 + 0.070 = **0.570**, a = 0.010 + 0.006 + 0.005 + 0.004 + 0.005 = **0.030**, and b = 0.004 + 0.005 + 0.006 + 0.006 + 0.009 = **0.030**. Death S2 has m = 0.115 + 0.065 + 0.085 = **0.265**, a = 0.005 + 0.004 + 0.005 = **0.014**, and b = 0.006 + 0.006 + 0.011 = **0.023**.

The exact CSV column mapping is:

| Columns, in order | Percentiles | z values |
|---|---|---|
| lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10 | 5, 10, 15, 20, 25, 30, 35, 40, 45 | −9, −8, −7, −6, −5, −4, −3, −2, −1 |
| median | 50 | 0 |
| hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 | 55, 60, 65, 70, 75, 80, 85, 90, 95 | 1, 2, 3, 4, 5, 6, 7, 8, 9 |

Each numeric cell is obtained by direct substitution into its row's coefficient formula; this specifies all 342 fraction cells. For example: case L1 lo90 = 0.245 − 9 × 0.010 = **0.155**; case S2 hi50 = 0.185 + 5 × 0.021 = **0.290**; death S1 hi90 = 0.440 + 9 × 0.027 = **0.683**; death U lo90 = 0.670 − 9 × 0.030 = **0.400**. Positive slopes make these actual marginal quantiles of the stated joint distribution. Quantiles generally do not add, but they do here because all components share the same increasing rank.

Representative paths, with each row summing exactly to U:

| Metric / p | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 0.05 | 0.300 | 0.155 | 0.086 | 0.030 | 0.004 | 0.025 |
| Cases / 0.50 | 0.570 | 0.245 | 0.140 | 0.075 | 0.040 | 0.070 |
| Cases / 0.95 | 0.840 | 0.281 | 0.185 | 0.129 | 0.094 | 0.151 |
| Deaths / 0.05 | 0.400 | 0.140 | 0.121 | 0.070 | 0.029 | 0.040 |
| Deaths / 0.50 | 0.670 | 0.230 | 0.175 | 0.115 | 0.065 | 0.085 |
| Deaths / 0.95 | 0.940 | 0.257 | 0.211 | 0.169 | 0.119 | 0.184 |

Median case subtraction: **0.570 − 0.245 = 0.325; − 0.140 = 0.185; − 0.075 = 0.110; − 0.040 = 0.070**. Median death subtraction: **0.670 − 0.230 = 0.440; − 0.175 = 0.265; − 0.115 = 0.150; − 0.065 = 0.085**. Thus all identities hold exactly at the medians and on every scenario.

By +2, late arrivals total **0.245 + 0.140 = 0.385** of the case cohort and **0.230 + 0.175 = 0.405** of the death cohort. These recover **0.385/0.570 ≈ 67.5%** and **0.405/0.670 ≈ 60.4%** of initially missing reports. By +4, recovery is **(0.570 − 0.070)/0.570 ≈ 87.7%** for cases and **(0.670 − 0.085)/0.670 ≈ 87.3%** for deaths. Shares **0.070 and 0.085** of the respective eventual cohorts arrive after four weeks, not never.

## Implied counts: conditional context only

Absolute eventual occurrence-cohort sizes cannot be inferred from these report-date totals. For a conditional scale illustration, suppose short-run occurrence incidence and reporting are approximately stationary, so seven days of report flow approximate one eventual occurrence cohort. The matched-day increase makes this assumption particularly uncertain. The five-day flows scaled to seven days are **326 × 7/5 = 2,282/5 = 456.4 cases**, rounded to **456**, and **156 × 7/5 = 1,092/5 = 218.4 deaths**, rounded to **218**. These are assumed cohort sizes for illustration, not observed on-time counts or an estimated four-week count forecast. Mixed report totals are not divided by 1 − U, and cumulative anchors are not multiplied by the delay fractions.

| Median quantity | Cases if eventual cohort = 456 | Deaths if eventual cohort = 218 |
|---|---:|---:|
| Missing at close | 456 × 0.570 = 259.920 | 218 × 0.670 = 146.060 |
| Late +1 | 456 × 0.245 = 111.720 | 218 × 0.230 = 50.140 |
| Late +2 | 456 × 0.140 = 63.840 | 218 × 0.175 = 38.150 |
| Late +3 | 456 × 0.075 = 34.200 | 218 × 0.115 = 25.070 |
| Late +4 | 456 × 0.040 = 18.240 | 218 × 0.065 = 14.170 |
| After +4 | 456 × 0.070 = 31.920 | 218 × 0.085 = 18.530 |

Case check: 111.720 + 63.840 + 34.200 + 18.240 + 31.920 = **259.920**. Death check: 50.140 + 38.150 + 25.070 + 14.170 + 18.530 = **146.060**. Other eventual cohort sizes scale these counts proportionately without changing the CSV fractions.

## Manual self-check

The output has **18 data rows**: nine per metric, comprising U at 0, L1–L4, and S1–S4. The requested header has eight label/date fields followed by nineteen quantile fields. Every fraction is written to three decimals; no rounding is needed on this coefficient grid. Dates, country, metrics, quantity labels and signed horizons follow the requested schema. No pre-existing output for 6 October was found, so no version suffix is needed.

Across the entire scenario support z in [−10,10], case U ranges **0.270–0.870**, and death U **0.370–0.970**. The smallest primitive is case L4 at z = −10: **0.040 − 10 × 0.004 = 0**. All other primitives remain nonnegative, so 1 − U and every output fraction lie in [0,1]. Positive slopes ensure lo90 ≤ lo80 ≤ ... ≤ median ≤ ... ≤ hi90. Every S is a suffix sum of the same nonnegative primitives, proving U ≥ S1 ≥ S2 ≥ S3 ≥ S4 on every scenario and at every quantile. Endpoint examples are case lower quantiles **0.300 ≥ 0.145 ≥ 0.059 ≥ 0.029 ≥ 0.025** and death upper quantiles **0.940 ≥ 0.683 ≥ 0.472 ≥ 0.303 ≥ 0.184**. Identities hold exactly under the assumed dependence, including U = L1 + L2 + L3 + L4 + S4.

Principal limits are absent cohort linkage and revision vintages, the two missing closing report dates, unidentified current backlog and turnaround, confounding by incidence and surveillance changes, uncertain applicability of historical reconciliation, and restrictive rank dependence. The intervals express judgmental uncertainty and have no demonstrated coverage. Geographic reassignment and permanently unreported events are not counted as national late reports.

Deliverable: `forecasts/future_underreporting/2026-10-06.csv`.
