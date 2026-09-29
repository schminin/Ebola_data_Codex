# DRC reporting-delay / backfill nowcast, 29 September 2026

## Target and information boundary

Forecast date: **2026-09-29**. Shared information cutoff: **2026-09-29T08:48:40Z**, from the runtime contract. Country: DRC only. Current occurrence cohort: symptom onsets, or dates of death for the death metric, during **21–27 September 2026**, conditional on eventually being reported as confirmed. The latest Sunday is **2026-09-27**. The numerical anchor is **2026-09-26**, with **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths**. Both metrics are present on that date. The four following reporting weeks end **4, 11, 18 and 25 October**.

The output is `forecasts/future_underreporting/2026-09-29.csv`. No existing same-date output or reasoning file was found, so no version suffix is needed. All calculations and quantile entries were worked by hand; tools were used only to discover/read sources and write/read files. No calculation script, statistical fitting, simulation, network retrieval or Git operation was used.

Every fraction has the eventual confirmed-report cohort as denominator. Never-reported events are excluded. The +4 residual consists entirely of reports arriving after 25 October; it is not a permanent-undercount estimate or a bridge to one. The residual can be distributed over later finite reporting weeks without changing any requested value; its timing beyond +4 is not identified here.

## Sources inspected and admissibility

Repository paths below identify the evidence actually read. Only population-level epidemiological findings were retained. Mixed-content passages were not used for operational biological or clinical inference, and none of those details is reproduced here.

1. `data/processed/DRC_numerical_data_daily.csv`: reference national counts, including recent daily endpoints and July reconciliation-period endpoints. `data/processed/DRC_numerical_data_daily_metadata.json`: identifies the INSP series and latest values. Its top-level July `checked_at` is inconsistent with the September endpoints, so it is not used as the current publication cutoff. `data/processed/outdated_INSP_reports.csv`: records the superseded September 22 report filename, not a numerical revision triangle.
2. `data/spread-summaries/spread_summary.json`, national record at line 9: historical backlog clearance and WHO's July 26 retrospective reconciliation totals. `data/spread-summaries/run_output_2026-09-28.json` identifies the newest reporting days as September 25 and 26, published September 26 and 27 respectively. Thus the anchor information is admissible before the issue cutoff. Report-header publication dates and numerical-series dates are not interchangeable.
3. `data/context-summaries/context_summary.json`: selected surveillance-quality and access findings, especially lines 18750, 19552, 20767, 21474 and 22913. Although the newest named context run log is `context_run_2026-09-26.json`, the summary itself contains report histories through September 27. The log also says the two September 22 report versions have identical extracted text; their presence is not evidence of a new numerical backfill event.
4. `data/npi-summaries/npi_summary.json`: selected high-level reporting-capacity findings, including line 2233; report histories extend through September 27. Historical decentralization and backlog clearance support the possibility of faster catch-up, but the safe high-level evidence does not provide a current national delay distribution.
5. `data/pharma-summaries/pharma_summary.json` and `data/pharma-summaries/run_output_2026-09-28.json`: screened at the level of dated intervention status and coverage. The latest report days are September 25–26, published September 26–27. No usable occurrence-to-report delay distribution was identified in the selected material; no pharmaceutical-effect adjustment is applied.
6. `data/web_research/acceptance_summary.json`: the September 24 account of improved community access in North Kivu (around line 2196), and September 25 reporting of continuing stigma/hostility in Tshopo (around line 2250). These are qualitative accounts, not measured delay effects. `effectiveness_summary.json`, around line 2280, contrasts geographically mixed official assessments, including September 23 and 27 publications; a falling national report curve does not establish improved reporting or intervention effectiveness. `other_findings_summary.json`, around lines 1524 and 1696, records workforce disruption and a September 26 security incident reported September 28, with no quantified effect on reporting delay. `flexible_summary.json`, around lines 3176 and 3251, contains a September 8 nowcast-validation preprint and a September 15 subnational trend preprint: neither supplies the current occurrence-cohort delay distribution. Official-data staleness in a totals backtest is not onset-to-report delay. Entries accessed September 29 are used only where their underlying publication is explicitly September 28 or earlier; undated entries are excluded from the estimate.
7. `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`: the mobility inventory comprises static routing, historical relocation and older mobile-subscriber snapshots, plus partial border passenger means. They contain no September occurrence/report linkage. No mobility coefficient, cross-border count or delay duration is inferred from them; country scope remains DRC.
8. `reasoning/2026-09-22_future-underreporting.md` and DRC rows of `prior_forecasts/future_underreporting/2026-09-22.csv`: prior judgment and limited prospective comparison, described below. The prior's inclusion of another country and its language connecting the residual to permanent undercount are not carried forward.

## Numerical evidence and hand arithmetic

All counts in this section come from the reference CSV. These are movements in cumulative reports, not incidence by occurrence week.

| Endpoint | Cumulative cases | Report increment | Cumulative deaths | Report increment |
|---|---:|---:|---:|---:|
| August 30 | 6,100 | baseline | 2,950 | baseline |
| September 6 | 6,686 | 6,686 - 6,100 = 586 | 3,226 | 3,226 - 2,950 = 276 |
| September 13 | 7,258 | 7,258 - 6,686 = 572 | 3,510 | 3,510 - 3,226 = 284 |
| September 20 | 7,733 | 7,733 - 7,258 = 475 | 3,732 | 3,732 - 3,510 = 222 |
| September 26 | 8,067 | 8,067 - 7,733 = 334, six days | 3,901 | 3,901 - 3,732 = 169, six days |

For September 21–26, daily case increments are `40, 47, 70, 56, 43, 78`; their sum is `87 + 70 + 56 + 43 + 78 = 334`. Daily death increments are `27, 20, 20, 34, 19, 49`; their sum is `47 + 20 + 34 + 19 + 49 = 169`. The last-day increases, `8,067 - 7,989 = 78` and `3,901 - 3,852 = 49`, are not identified as retrospective reports: a larger daily step alone does not establish a backlog dump.

A purely descriptive seven-day scaling gives `334 x 7 / 6 = 389.667` case reports and `169 x 7 / 6 = 197.167` death reports. Relative to the preceding full week, these are lower by approximately `(475 - 389.667)/475 = 18.0%` and `(222 - 197.167)/222 = 11.2%`. These calculations neither estimate current incidence nor determine the missing fraction: changing incidence, cohort mixing, reporting interruptions and reconciliation can all move the report curve.

The national spread summary's historical reconciliation example is corroborated by the series: July 19–26 cases `3,262 - 2,423 = 839`, deaths `1,437 - 967 = 470`. The summary attributes **272 cases and 174 deaths** to retrospective reconciliation. Thus `272/839 approximately 0.324` and `174/470 approximately 0.370`: roughly one-third of that historical week's report increase was reconciliation, with a larger share for deaths. This is a report-stream fraction from July, not the September occurrence cohort's missing fraction. It supports a material tail but is not plugged directly into the forecast. The separate historical allocation of 77 cases and 10 deaths to health zones is geographical reallocation and is not assumed to increase national counts.

There is a small historical source discrepancy: the spread summary describes 84 new confirmations on May 28 and 54 on May 29, whereas the reference series gives `210 - 125 = 85` and `263 - 210 = 53`. Both yield `85 + 53 = 138` across the two days. The historical backlog-clearance interpretation is retained, but all numerical increments use the series. No alternative current national totals replace the reference anchor.

## Truncation, delay shape and unresolved signals

The snapshot ends one reporting day before the cohort's Sunday endpoint. The September 26 report was published September 27. Absence of a September 27 row is missing information at this cutoff, not proof that every Sunday event was unreported, and it does not justify adding one-seventh to the missing fraction. The forecast target is reporting by September 27, not reporting by the issue time. Latest-week onset cohorts are intrinsically right-truncated because late-week events have little time to enter the reporting stream. No representative paired onset/death-to-first-publication data or occurrence-by-report-week revision triangle was found in the inspected inputs. No explicit current epi-week incompleteness flag was identified in the selected evidence; incompleteness of the series endpoint is observable, while cohort completeness is inferred.

Recent context is mixed. Tshopo point-of-entry/control reporting rose from **8/18 = 44.4% on September 21** to **18/18 = 100% on September 24**, while another reporting channel remained absent. Haut-Uele had only **3 of 7 affected zones** regularly submitting IPC reports on September 25. Bas-Uele's September 20 surveillance reporting was constrained by communication and road access. These are channel-specific indicators, not confirmed-case ascertainment fractions; none is numerically substituted for cohort completeness. The September 25 context finding that insecurity disrupted death ascertainment supports retaining a longer death tail. The qualitative September 24 improvement in North Kivu access supports a modestly faster case profile, but concurrent hostility and security incidents prevent a strong acceleration assumption.

Historical high-level reports of expanded reporting capacity and backlog clearance favor substantial +1/+2 catch-up. Persistent weak data integration and uneven access favor +3/+4 and later reports. Expansion can both accelerate reporting and expose older events; its causal effect cannot be separated from incidence using these totals. The inspected safe evidence does **not** establish a current national backlog count, a measured current turnaround distribution, a representative onset-to-report gap, a September backlog-dump fraction, or quantified prior-week occurrence-cohort revisions. No such quantities are invented. The uncertainty intervals below are elicited scenario intervals, not fitted or empirically calibrated confidence intervals.

## Prior forecast comparison

The prior targeted September 14–20, anchored September 19 at 7,672 cases and 3,699 deaths. Its quoted September 13 and 19 endpoints match the current series, so there is no demonstrated revision of those particular historical endpoints. The newly visible Sunday adds `7,733 - 7,672 = 61` cases and `3,732 - 3,699 = 33` deaths. Consequently the prior's partial-week report increments of 414 and 189 become `414 + 61 = 475` and `189 + 33 = 222`. Its simple six-day scalings were 483 and 220.5; the completed report-week increments differ by `475 - 483 = -8` and `222 - 220.5 = +1.5`. That is a check of endpoint scaling only.

After September 20, the series adds another 334 cases and 169 deaths through September 26, but none can be assigned to the September 14–20 occurrence cohort from these data. The prior +1 week also ends September 27, beyond the anchor. Therefore the prior median +1 late fractions of 0.265 cases and 0.250 deaths cannot be scored, and its delay calibration cannot be claimed successful or unsuccessful.

The new case median missing fraction is 0.580 versus the prior 0.605, a judgmental reduction of `0.605 - 0.580 = 0.025`, supported weakly by improved access and channel recovery, not by treating all newly reported cases as prior-cohort fill-in. Deaths move from 0.690 to 0.680, a smaller `0.010` reduction, with a +4 residual of 0.100 versus 0.095 because death ascertainment remains disrupted. Wider headline 90% intervals, compared with prior case [0.460, 0.770] and death [0.530, 0.855], acknowledge the lack of identifiable cohort-level validation. This run also supplies an explicit coherent joint distribution and all nine requested central interval widths; the prior supplied only 50% and 90% intervals.

## Coherent hand-constructed scenarios

Let `L1,...,L4` be incremental late fractions, `R` the fraction arriving after week +4, `U = L1+L2+L3+L4+R`, and `Sk` the residual after week k. Choose a reporting-friction rank `z` uniformly distributed on **[-10,10]**. This is a transparent elicitation device, not a fitted variable. Construct the endpoints and median below and interpolate linearly; equivalently the 21 equally spaced rank knots `-10,-9,...,0,...,9,10` are coherent scenarios with uniform probability along the connecting segments, not equal point masses. No simulation is necessary.

| Metric/scenario | Reported by week 0 | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cases, z=-10 | 0.670 | 0.180 | 0.090 | 0.040 | 0.020 | 0.000 | 0.330 |
| Cases, z=0 | 0.420 | 0.260 | 0.140 | 0.080 | 0.040 | 0.060 | 0.580 |
| Cases, z=10 | 0.170 | 0.340 | 0.190 | 0.120 | 0.060 | 0.120 | 0.830 |
| Deaths, z=-10 | 0.570 | 0.190 | 0.130 | 0.080 | 0.030 | 0.000 | 0.430 |
| Deaths, z=0 | 0.320 | 0.240 | 0.170 | 0.110 | 0.060 | 0.100 | 0.680 |
| Deaths, z=10 | 0.070 | 0.290 | 0.210 | 0.140 | 0.090 | 0.200 | 0.930 |

Judgment calls: the median same-week reporting proportions are 0.420 for cases and 0.320 for deaths, reflecting finite week-end observation time, mixed reporting access and retrospective attribution. These exact numbers are not identifiable from the data. Most delayed reports arrive in the first two further weeks, consistent with catch-up capacity, while deaths allocate more to later attribution. The optimistic endpoint permits no after-four-week tail; the pessimistic endpoint permits 0.120 cases and 0.200 deaths after four weeks. These endpoints deliberately span substantially different reporting performance in the absence of a measured delay histogram. The uniform rank is chosen for transparent hand calculation, not because evidence establishes a uniform epidemiological distribution.

All late components increase with the same friction rank: positive dependence within each metric is assumed. Poorer reporting leaves more of the cohort outstanding and increases the later share of that backlog. This comonotone construction excludes independent shifts between individual lag bins and can understate uncertainty in a particular week's late arrivals even while the overall missing-fraction interval is broad. It is an explicit simplifying assumption, not observed dependence. Separate independent ranks may be used for cases and deaths; no cross-metric correlation is needed for the requested marginal forecasts or identities.

Each CSV row is `Q(p) = b + a z(p)`, where `z(p)=20p-10` and the following table specifies **every** row:

| Metric | Quantity | Horizon | b (median) | a (per rank step) |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | 0.580 | 0.025 |
| cases | late_report_fraction | +1 | 0.260 | 0.008 |
| cases | late_report_fraction | +2 | 0.140 | 0.005 |
| cases | late_report_fraction | +3 | 0.080 | 0.004 |
| cases | late_report_fraction | +4 | 0.040 | 0.002 |
| cases | still_unreported_fraction | +1 | 0.320 | 0.017 |
| cases | still_unreported_fraction | +2 | 0.180 | 0.012 |
| cases | still_unreported_fraction | +3 | 0.100 | 0.008 |
| cases | still_unreported_fraction | +4 | 0.060 | 0.006 |
| deaths | unreported_this_week | 0 | 0.680 | 0.025 |
| deaths | late_report_fraction | +1 | 0.240 | 0.005 |
| deaths | late_report_fraction | +2 | 0.170 | 0.004 |
| deaths | late_report_fraction | +3 | 0.110 | 0.003 |
| deaths | late_report_fraction | +4 | 0.060 | 0.003 |
| deaths | still_unreported_fraction | +1 | 0.440 | 0.020 |
| deaths | still_unreported_fraction | +2 | 0.270 | 0.016 |
| deaths | still_unreported_fraction | +3 | 0.160 | 0.013 |
| deaths | still_unreported_fraction | +4 | 0.100 | 0.010 |

Column mapping, in the exact CSV order:

| Column | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p | .05 | .10 | .15 | .20 | .25 | .30 | .35 | .40 | .45 | .50 | .55 | .60 | .65 | .70 | .75 | .80 | .85 | .90 | .95 |
| z | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

Thus each row starts at `b - 9a` and increases by `a` nineteen entries through `b + 9a`, all exactly representable to three decimal places. Examples: case U lo90 `0.580 - 9 x 0.025 = 0.355`, hi90 `0.580 + 0.225 = 0.805`; death U lo90 `0.680 - 0.225 = 0.455`, hi90 `0.680 + 0.225 = 0.905`. Case S2 lo70 `0.180 - 7 x 0.012 = 0.096`; death L3 hi40 `0.110 + 4 x 0.003 = 0.122`. This table and mapping determine every one of the 342 numerical fraction cells without an unstated interpolation convention.

Hand coherence derivation for all scenarios:

- Cases, constants: `0.260 + 0.140 + 0.080 + 0.040 + 0.060 = 0.580`; slopes: `0.008 + 0.005 + 0.004 + 0.002 + 0.006 = 0.025`. Successive subtraction yields S1 `(0.580-0.260) + (0.025-0.008)z = 0.320+0.017z`; S2 `0.180+0.012z`; S3 `0.100+0.008z`; S4 `0.060+0.006z`.
- Deaths, constants: `0.240 + 0.170 + 0.110 + 0.060 + 0.100 = 0.680`; slopes: `0.005 + 0.004 + 0.003 + 0.003 + 0.010 = 0.025`. Successive subtraction gives S1 `0.440+0.020z`; S2 `0.270+0.016z`; S3 `0.160+0.013z`; S4 `0.100+0.010z`.
- Optimistic case path: `0.180+0.090+0.040+0.020+0 = 0.330`; pessimistic case path: `0.340+0.190+0.120+0.060+0.120 = 0.830`. Optimistic death path: `0.190+0.130+0.080+0.030+0 = 0.430`; pessimistic death path: `0.290+0.210+0.140+0.090+0.200 = 0.930`.

The identities hold exactly at every interpolated rank. Quantiles ordinarily do not add, but they do here because every component is increasing in the same rank within each metric. This is a consequence of the stated dependence, not an assumption that independently estimated quantiles can be summed.

## Median interpretation and count context

Case median U is **0.580**, central 90% **[0.355, 0.805]**. Median incremental fractions at +1 through +4 are **0.260, 0.140, 0.080, 0.040**; residuals are **0.320, 0.180, 0.100, 0.060**. Of initially delayed cases, `(0.260+0.140)/0.580 = 0.400/0.580 approximately 69.0%` arrive within two weeks; `0.520/0.580 approximately 89.7%` arrive within four.

Death median U is **0.680**, central 90% **[0.455, 0.905]**. Incremental fractions are **0.240, 0.170, 0.110, 0.060**; residuals are **0.440, 0.270, 0.160, 0.100**. Of initially delayed deaths, `0.410/0.680 approximately 60.3%` arrive within two weeks; `0.580/0.680 approximately 85.3%` within four. After four weeks, 6% of the eventual case cohort and 10% of the eventual death cohort remain to be reported.

Actual cohort sizes are not identifiable from report-date totals. For eventual cohort sizes C and D, the implied median late counts are `(0.260C, 0.140C, 0.080C, 0.040C)` and `(0.240D, 0.170D, 0.110D, 0.060D)`, with after-four-week counts `0.060C` and `0.100D`. For a concrete scale illustration only, suppose the eventual cohort sizes equal the rounded seven-day report-flow scales above: **C=390, D=197**. This hypothetical equality assumes away the changing-incidence and cohort-mixture problem and is not an estimated cohort size.

| Illustrative metric | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| Cases, C=390 | 390 x .580 = 226.20 | 390 x .260 = 101.40 | 390 x .140 = 54.60 | 390 x .080 = 31.20 | 390 x .040 = 15.60 | 390 x .060 = 23.40 |
| Deaths, D=197 | 197 x .680 = 133.96 | 197 x .240 = 47.28 | 197 x .170 = 33.49 | 197 x .110 = 21.67 | 197 x .060 = 11.82 | 197 x .100 = 19.70 |

Checks: `101.40+54.60+31.20+15.60+23.40 = 226.20`; `47.28+33.49+21.67+11.82+19.70 = 133.96`. These are fractional expected count illustrations, not predicted realized integers or a four-week count forecast. In particular, dividing the entire current report increment by the same-week reporting proportion would wrongly treat reports from several cohorts as on-time reports from this cohort, so that calculation is not used.

## Manual self-check and limitations

The CSV has the exact requested header and 18 data rows: nine per metric, with one U row and four each for incremental late reports and cumulative residuals. All dates follow the fixed runtime contract and Sunday horizon schedule. Each row has nineteen fractions at p=.05 through .95, formatted to three decimals. All row slopes are positive, proving ascending interval bounds. Endpoint scenarios show all bin masses and same-week reported proportions in [0,1]; convex interpolation preserves these bounds. Because every Lk is nonnegative, each residual path decreases with k and stays below U. The same property holds at every reported quantile under the shared-rank construction. The median and all scenario identities balance exactly.

The dominant limitation is non-identifiability of the occurrence-cohort delay distribution from a single cumulative report-date series. The scenario endpoints, uniform rank and bin dependence are expert judgments; neither the quoted channel completeness nor the July reconciliation share measures current cohort completeness. Current quantitative turnaround, backfill-vintage information and September mobility-linked reporting lags remain unavailable from the selected safe evidence. Changes in transmission, access and reporting capacity are confounded. These limitations warrant broad missing-fraction intervals and cautious interpretation of individual late-week quantiles. Nothing in this deliverable estimates never-reported cases or deaths.
