# DRC permanent underreporting nowcast, 13 October 2026

## Target, cutoff and anchor

The runtime contract fixes forecast_date at **2026-10-13** and the information cutoff at **2026-10-13T00:38:29Z**. The latest row with either required count in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-10**, with **8,978 cumulative confirmed cases and 4,336 cumulative confirmed deaths**. Both metrics use that anchor date and their respective values. The CSV is `forecasts/underreporting/2026-10-13.csv`. No same-date output existed, so no version suffix was needed.

For cases, the target population comprises true BDBV cases with symptom onset through the anchor; for deaths it comprises true BDBV deaths occurring through the anchor. Reporting rate r is the fraction of those events EVER reported as confirmed, including later reports. Underreporting is 1−r; its factor is 1/r. Pending reports and deaths that have not yet occurred are not permanent omissions. These are DRC marginal distributions, with no horizon, four-week projection or spillover component.

The series is a report-date aggregate, not an onset/death-date line list. Consequently, it cannot itself identify either the eventual numerator or the true denominator. The distributions below are structured subjective estimates, not fitted capture-recapture estimates or measured coverage. Counts only provide the anchor, a CFR consistency check and illustrative corrected totals.

## Evidence selection and provenance

I listed all requested directories and read the current cumulative summaries' relevant population-health passages and source histories. Their content is newer than the separately dated September run files. The four surveillance-summary files were last modified October 12; the web-research summaries were last modified October 13 before the shared issue time. Modification/access times alone are not publication dates: retained news/institutional findings have dated publications before the cutoff, with the WHO weekly-report qualification below. Text searches and JSON selection served only to read evidence. No program, script, calculator or executable forecast code computed any forecast value or intermediate quantity; all arithmetic below was done by hand.

Only separable epidemiological findings were used from mixed sources. No operational biological or clinical material is reproduced or used in the estimate. File paths in this table identify repository sources actually read, not external pages retrieved during this task.

| Source file | Retained evidence and dating |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole reference for national counts, recoveries and unresolved suspected-case stock; latest row October 10. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | October 10 fallback values and SitRep 149 attribution. Its top-level July check timestamp is stale relative to its contents; it does not supersede the series. |
| `data/context-summaries/context_summary.json` | Daily contact coverage, missing provincial submissions, community alerts, community-death share, refusal-related burial failures and access barriers. INSP source histories date the October 10 observations to publication October 11. |
| `data/context-summaries/screened_reports.json` | WHO report with nominal data cutoff October 4 was already screened October 10, establishing repository availability before this issue. Its exact publication date is not supplied. |
| `data/spread-summaries/spread_summary.json`; `data/spread-summaries/screened_reports.json` | Latest confirmed-case date October 10, SitRep 149 published October 11; continuing detection in new areas. Confirms the distinction between nominal observation dates and publication dates. |
| `data/npi-summaries/npi_summary.json` | October 6–10 contact-follow-up figures; Ituri burial completion/failure counts and North Kivu deferred burial work. Provincial source histories confirm October 11 publication for October 10 observations. |
| `data/pharma-summaries/pharma_summary.json` | Only the high-level Météo service-capacity expansion update for October 5, published October 6: work continued, with conflicting planned-room counts across updates. No measured ascertainment effect. |
| `data/web_research/acceptance_summary.json` | AP October 7 account of reluctance to report deaths; October 9 account of threats against responders in Biakato; October 8 service-continuity statement in Beni; October 11 report of noncooperation in Beni/Butembo. Distant social-media comments are not population prevalence estimates. |
| `data/web_research/effectiveness_summary.json` | AP October 7, citing Africa CDC: 23% of expected contacts traced, more than 70% of new cases outside known contacts, at least 60% of deaths outside treatment centres. September 3 expected-contact comparison; October 8 Beni service-continuity claim. |
| `data/web_research/other_findings_summary.json` | October 9 Biakato security account; October funding and humanitarian-pressure reports. Pledges do not establish delivered surveillance capacity, and service disruption is not quantified nationally. |
| `data/web_research/flexible_summary.json` | WHO IHR assessment on August 12, published August 28, estimating epidemic size at three to four times surveillance size; historical BDBV CFR range 25–51% from July 9 review, corroborated by June 11 CDC range 25–50%. New October scenario/funding entries do not measure permanent ascertainment. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json` | Mobility coverage, timing and missingness; mirror checked July 17. The README's older pipeline date is documentation provenance, not this run's clock. |
| `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`; `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260524__static.csv` | Read the sparse passenger table and leading cohort-share rows. Neither supplies a DRC case/death ascertainment denominator or current October change. |
| `reasoning/2026-10-06_underreporting.md`; `prior_forecasts/underreporting/2026-10-06.csv` | Mounted prior, reassessed below against current source evidence; not treated as independent epidemiological evidence. |

The WHO community-death entry has a null publication date for its October 4 report. I use the high-level weekly finding cautiously because the screened-report ledger records that public report by October 10; I do not equate October 4 with its publication date. Independently dated October 7 AP reporting corroborates the predominance of deaths outside treatment centres, although the definitions differ. No post-cutoff source enters the estimate.

Mobility data are contextual only. The README describes historical displacement ending before this outbreak, phone-derived relocations through April, cohort presence through June, and static road/passenger estimates. Missing destinations, suppressed cells and repeated cohort profiles prevent interpretation as exhaustive population movement. Geographic access heterogeneity supports wide uncertainty, but there is **zero numerical mobility adjustment** and no cross-border count enters this DRC nowcast.

The series has blank confirmed-count fields on October 7–8 while the spread summary describes newly confirmed cases on those dates. Those blanks are missing data, not zero incidence; secondary narratives do not fill them. The metadata's upstream latest values end October 9, but its explicit fallback and the series extend to October 10. No competing secondary count replaces the reference series. Inconsistent programme denominators and facility-capacity descriptions are treated as uncertainty, not additional cases or deaths.

## Signals and hand calculations

### Case ascertainment

**Scale prior.** The WHO August assessment's three-to-four-fold epidemic-size estimate corresponds to contemporaneous capture of `1/4 = 0.250` to `1/3 = 0.333333…`. This is the strongest available scale guide, but it is old and does not separate reporting delay from eventual non-confirmation. It supplies a soft central guide around 0.300, not a direct observation of the requested r. Allowing delayed confirmations to arrive is one reason the elicited upper reporting tail extends well above that guide.

**Contact identification versus follow-up.** The October 7 AP finding gives an expected-contact gap of `100−23 = 77%`, with more than 70% of new detected cases outside known contacts. The September 3 comparator was 19% of expected contacts traced; `23−19 = 4` percentage points suggests some improvement, but different dates and uncertain denominator construction prevent a calibrated trend estimate. Detected cases outside lists are still detected cases. Neither 77% nor 70% is a permanent case-underreporting fraction.

The context summary reports listed-contact follow-up of 82.0%, 80.0%, 83.5%, 83.1% and 81.0% on October 6–10. At the anchor the NPI counts give `15,672/19,346 ≈ 0.8101`: `19,346×0.81 = 15,670.26`, leaving 1.74, or approximately 0.00009 of the denominator. Thus the conditional gap is approximately `100−81 = 19%`, and the gap to the cited 95% benchmark is `95−81 = 14` percentage points. Crucially, Ituri did not supply updated contact data that day. The apparent national percentage therefore describes reporting provinces; it is neither complete national coverage nor comparable without qualification with the prior anchor's 73.1%. These observations strongly support incomplete reach, but receive no separate multiplicative penalty.

**Community alerts and programme reporting.** At October 10 North Kivu community actors reported 396 of 650 expected alerts. By hand, `396/650 = 198/325 ≈ 0.60923`; `650−396 = 254`, so the shortfall is `254/650 ≈ 0.39077`, about 39.1%. This is expected all-cause alert activity, not a denominator of true BDBV events. Ituri community-engagement reporting covered 11 of 28 zones: `11/28 ≈ 0.392857`, agreeing with the reported 39.3%; the corresponding gap is `17/28 ≈ 60.7%`. Programme-reporting gaps may include delayed paperwork. These support a substantial low-reporting tail, without interpreting them as measured omissions or multiplying them by contact coverage.

**Access, care seeking and trust.** AP's October 7 account of reluctance to report deaths and continued denial, the October 9 Biakato incident report, and October 11 noncooperation reporting reinforce barriers to both initial case detection and mortality reporting. Their population prevalence and national contributions are unknown. The October 8 Beni coordinator's statement that services continued despite closure rumours is a positive offset; Météo expansion is potential capacity rather than measured utilisation. Funding announcements supply no quantitative change in eventual capture. These overlapping signals support keeping a broad distribution, not adding incident-specific percentage penalties. Abscondment by someone already confirmed does not remove that person from the case numerator.

**Milder cases and suspects never confirmed.** Less conspicuous illness can leave fewer records than fatal illness; this general epidemiological consideration favours lower case than death capture. No representative mild-case fraction or final disposition of untested suspects is available. The series reports 945 suspected cases in isolation at October 10, against 846 at the prior anchor: `945−846 = 99`. This is a pending stock, potentially including non-BDBV illness and later confirmations, not 945 or 99 permanently missed true cases. It contributes no mechanical count correction. Missing suspected-series fields are not zeros.

### Death ascertainment

**Community-death share.** The context summary reports 61.3% of confirmed deaths in the community during September 14–20, 64.1% the following week, and 67.0% during September 28–October 4. Hand differences are `67.0−64.1 = 2.9` percentage points and `67.0−61.3 = 5.7` points. This reverses the improvement visible to the mounted prior. The independently dated October 7 AP account says at least 60% of deaths occurred outside treatment centres. These categories are not interchangeable, and all deaths in the WHO confirmed-death share are already captured. The signal is dependence on community detection and continuing access barriers, not a direct 67% omission estimate.

**Burial failures and deferred work.** The NPI summary reports Ituri refusal-related failures of 32 of 99 burial alerts on October 8, 26 of 91 on October 9, and 23 of 108 on October 10. Hand divisions give `32/99 ≈ 32.3%`, `26/91 = 2/7 ≈ 28.6%`, and `23/108 ≈ 21.3%`. These corroborate a pathway to missed death confirmation. They have conditional, all-cause alert denominators, may include carried-over work, and do not identify true BDBV deaths that will never be confirmed. The ratios must not be summed over days or applied as national death-underreporting rates.

At October 10, Ituri completed `70/108 = 35/54 ≈ 64.8%` of alerted burials. The remainder is `108−70 = 38`, whereas explicitly refusal-related failures number 23: the 38-event completion gap cannot all be labelled resistance or permanent omission. North Kivu completed `53/101 ≈ 52.5%`, with `101−53 = 48` explicitly deferred to the next day. Those 48 receive **no permanent-omission penalty**. Compared with the prior's favourable conditional completion evidence, these new records increase concern but also demonstrate why same-day noncompletion cannot identify eventual nonreporting.

**Why deaths have higher reporting than cases.** Fatal events often leave family, community or facility records even when earlier illness escaped surveillance. This supports a reporting median of 0.380 for deaths versus 0.300 for cases, a judgmental difference of `0.380−0.300 = 0.080`. The high observed fatality ratio is consistent with that ordering. Community reluctance, refusal-related failures and incomplete alerts keep death capture far below one and very uncertain. The eight-point difference is elicited, not measured. These are separate marginal distributions, not a claim that every possible joint state has higher death capture.

### CFR and timing sensitivity

From the reference series, `8,978×0.48 = 4,309.44`; the remainder is `4,336−4,309.44 = 26.56`. Therefore `4,336/8,978 = 0.48 + 26.56/8,978 ≈ 0.482958`, or **48.30% crude confirmed CFR**. This lies near the upper end of the historical 25–51% range in the flexible summary, compatible with missing less-severe cases. Historical CFRs also have selection and outcome-completeness limitations; a high CFR cannot identify absolute ascertainment.

For comparable, outcome-complete cohorts, approximately `observed CFR = true CFR × r_deaths/r_cases`. The selected median ratio is `0.300/0.380 = 15/19 ≈ 0.789474`, implying `0.482958×15/19 ≈ 0.3813`, or a plausible 38.1% true CFR as a consistency check. For an explicitly hypothetical 10% maturation increase, `0.482958×1.10 ≈ 0.531254`, and `0.531254×15/19 ≈ 0.4194`. Both are consistent with the broad historical comparator. The 10% is an analyst-selected sensitivity, not an estimated delay correction or an extra death count.

Cases by onset and deaths by death date are not an outcome-complete cohort. Some recent cases will die later, and later case/death reports can shift the ratio in either direction. The series residual is `8,978−4,336−2,356 recovered = 2,286`; this is not a linked active-case cohort, so no future deaths are assigned to it. The CFR is used only to check relative plausibility of the case/death medians, with zero automatic underreporting penalty for unobserved future outcomes or delayed reports.

## Evidence combination and comparison with the mounted prior

The combination is structured elicitation, with one distribution per metric. The WHO scale guide gives the approximate case centre; incomplete expected-contact identification, alert gaps and access barriers support substantial omission. Eventual backfill, successful responses to known alerts and imperfect alignment of the WHO estimate with this target allow much higher reporting in the upper tail. These are correlated indicators of surveillance access, not independent quantities to add or multiply. Deaths share those barriers, with greater fatal-event visibility offset by community and burial-related losses. No true-event enumeration or linked final-disposition dataset supports a formal likelihood or tighter intervals.

The October 6 prior used October 2 anchors of 8,442 cases and 4,080 deaths, agreeing with the current reference series. The new totals add `8,978−8,442 = 536` case reports and `4,336−4,080 = 256` death reports. Relative to current reported totals, `536/8,978 ≈ 5.97%` and `256/4,336 ≈ 5.90%`: hand checks are `8,978×0.06 = 538.68` and `4,336×0.059 = 255.824`. Most cumulative reports therefore precede the new interval, although true-event weights cannot be recovered from report increments.

The prior crude CFR is `4,080/8,442 ≈ 0.483298`: `8,442×0.48 = 4,052.16`, leaving 27.84. The new ratio differs by approximately `(0.482958−0.483298)×100 = −0.034` percentage points. It is essentially stable. These later confirmations do not validate or falsify the prior permanent-underreporting factors: the true denominator and event dates of later reports remain unknown. No forecast scoring or empirical interval-coverage claim is possible.

New evidence has changed the assessment in specific ways: expected-contact coverage has a newer 23% estimate; the community-death share has reversed its earlier decline; refusal-related failures are now quantified on recent days; and the latest consolidated contact indicator excludes Ituri. Conversely, North Kivu's incomplete burial work is explicitly deferred, and Beni service continuity is reported. The mortality evidence is less reassuring than the prior narrative, but does not establish a national cumulative change in eventual reporting. The daily indicators overlap and most do not distinguish permanent omission from delay.

I therefore **retain the prior marginal quantiles after reassessment**, rather than infer a numerical shift or narrow uncertainty from conditional programme metrics. This is a deliberate judgment of insufficient evidence for a resolvable cumulative change, not proof of stable ascertainment. The anchor, CFR, implied totals, current signals and their interpretation have been updated. The older WHO estimate is counted once, not as a fresh independent observation each week.

The elicited reporting-rate knots at `[p05,p25,p50,p75,p95]` are:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---|---|---|---|---|
| Cases | 0.140 | 0.220 | 0.300 | 0.400 | 0.600 |
| Deaths | 0.180 | 0.280 | 0.380 | 0.500 | 0.740 |

Every knot is a probability judgment. For cases, 0.300 reflects the soft institutional scale guide; 0.220 and 0.140 allow more extensive inaccessible or never-recognised illness; 0.400 and 0.600 allow better eventual capture than contemporaneous surveillance. For deaths, the 0.380 centre and 0.280/0.180 lower knots balance greater visibility against community refusal and missing alerts; 0.500/0.740 admit substantially better eventual mortality enumeration. Sparse direct evidence on permanent omissions requires these broad tails. The decimal precision is a CSV requirement, not precision supported by observations.

## Fully specified distributions and manual quantile transforms

Let Q(p) be the increasing, piecewise-linear reporting-rate quantile function through the five knots. Complete the support with case `Q(0)=0.080`, `Q(1)=0.800`, and death `Q(0)=0.100`, `Q(1)=0.950`. These are additional judgmental endpoints, not evidence-based hard limits; they ensure a fully specified distribution on (0,1] and do not alter requested percentiles. For endpoints a,b enclosing p, use `Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Hand-calculated increments per five percentile points are:

| Segment | Cases | Deaths |
|---|---|---|
| p05 to p25 | `(0.220−0.140)/4 = 0.020` | `(0.280−0.180)/4 = 0.025` |
| p25 to p50 | `(0.300−0.220)/5 = 0.016` | `(0.380−0.280)/5 = 0.020` |
| p50 to p75 | `(0.400−0.300)/5 = 0.020` | `(0.500−0.380)/5 = 0.024` |
| p75 to p95 | `(0.600−0.400)/4 = 0.050` | `(0.740−0.500)/4 = 0.060` |

Thus, for example, case p40 is `0.220+3×0.016=0.268`; death p70 is `0.380+4×0.024=0.476`. The following full table shows all additions and resulting complements/reciprocals needed for the CSV. Each factor is obtained by hand as `1000/k` when its reporting rate is `k/1000`. Rates have three decimals; factors use decimal half-up rounding to two decimals. Examples: `1000/236=4.237288…→4.24`; `1000/404=2.475248…→2.48`; `1000/320=3.125→3.13`.

| p | Case Q(p) | 1−Q(p) | 1/Q(p), rounded | Death Q(p) | 1−Q(p) | 1/Q(p), rounded |
|---|---|---|---|---|---|---|
| 05 | 0.140 | 0.860 | 7.14 | 0.180 | 0.820 | 5.56 |
| 10 | 0.160 | 0.840 | 6.25 | 0.205 | 0.795 | 4.88 |
| 15 | 0.180 | 0.820 | 5.56 | 0.230 | 0.770 | 4.35 |
| 20 | 0.200 | 0.800 | 5.00 | 0.255 | 0.745 | 3.92 |
| 25 | 0.220 | 0.780 | 4.55 | 0.280 | 0.720 | 3.57 |
| 30 | 0.236 | 0.764 | 4.24 | 0.300 | 0.700 | 3.33 |
| 35 | 0.252 | 0.748 | 3.97 | 0.320 | 0.680 | 3.13 |
| 40 | 0.268 | 0.732 | 3.73 | 0.340 | 0.660 | 2.94 |
| 45 | 0.284 | 0.716 | 3.52 | 0.360 | 0.640 | 2.78 |
| 50 | 0.300 | 0.700 | 3.33 | 0.380 | 0.620 | 2.63 |
| 55 | 0.320 | 0.680 | 3.13 | 0.404 | 0.596 | 2.48 |
| 60 | 0.340 | 0.660 | 2.94 | 0.428 | 0.572 | 2.34 |
| 65 | 0.360 | 0.640 | 2.78 | 0.452 | 0.548 | 2.21 |
| 70 | 0.380 | 0.620 | 2.63 | 0.476 | 0.524 | 2.10 |
| 75 | 0.400 | 0.600 | 2.50 | 0.500 | 0.500 | 2.00 |
| 80 | 0.450 | 0.550 | 2.22 | 0.560 | 0.440 | 1.79 |
| 85 | 0.500 | 0.500 | 2.00 | 0.620 | 0.380 | 1.61 |
| 90 | 0.550 | 0.450 | 1.82 | 0.680 | 0.320 | 1.47 |
| 95 | 0.600 | 0.400 | 1.67 | 0.740 | 0.260 | 1.35 |

The CSV header order `lo90,lo80,…,lo10,median,hi10,…,hi90` means percentiles `5,10,…,45,50,55,…,95`. Read Q downwards for reporting-rate rows. Read the complement and reciprocal columns **upwards** for their CSV rows, because both transforms are decreasing:

`Q_under(p)=1−Q_reporting(1−p)` and `Q_factor(p)=1/Q_reporting(1−p)`.

For example, case underreporting lo90 is `1−0.600=0.400` and hi90 is `1−0.140=0.860`; death factor lo90 is `1/0.740=1.351351…→1.35`, and hi90 is `1/0.180=5.555556…→5.56`. At the median, cases give `1−0.300=0.700` and `1/0.300=3.333333…→3.33`; deaths give `1−0.380=0.620` and `1/0.380=2.631579…→2.63`. This mapping and the full table trace every CSV bound to the same underlying distribution for its metric.

## Implied corrected totals, conditional on late reporting

Let A be the reported anchor and B be later confirmations attributable to events through the anchor. Subject to unresolved revisions and event-date alignment, `r=(A+B)/T`, so `T=(A+B)/r`. This task does not estimate B. The following A/r values set B=0 solely to illustrate scale; they are not complete delay-adjusted true totals. Additional B adds B/r, and future deaths after the anchor never belong to this death target.

| Metric | Median A/r | Central-90% A/r scale interval |
|---|---|---|
| Cases | `8,978/0.300 = 89,780/3 = 29,926.667` | `8,978/0.600 = 89,780/6 = 14,963.333` to `8,978/0.140 = 897,800/14 = 64,128.571` |
| Deaths | `4,336/0.380 = 433,600/38 = 11,410.526` | `4,336/0.740 = 433,600/74 = 5,859.459` to `4,336/0.180 = 433,600/18 = 24,088.889` |

Hand checks: `3×29,926=89,778`, remainder 2; `6×14,963=89,778`, remainder 2; `14×64,128=897,792`, remainder 8. For deaths, `38×11,410=433,580`, remainder 20; `74×5,859=433,566`, remainder 34; `18×24,088=433,584`, remainder 16. These yield the displayed fractional parts by division. Only rates and factors, not totals, appear in the CSV.

## Manual self-check and limits

I manually checked the written CSV against the full calculation table. There are six data rows: two DRC metrics times three quantities. The exact requested 24-column header is used, with no horizon or days-from-anchor field. All rows have forecast_date 2026-10-13 and anchor_date 2026-10-10.

All reported reporting-rate bounds are between 0.140 and 0.740 and satisfy (0,1]; underreporting bounds are between 0.260 and 0.860 and satisfy [0,1); factors are between 1.35 and 7.14 and satisfy ≥1. The completed distribution supports satisfy these domains too. Every row obeys `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. For both metrics, every median and every bound is the corresponding complement or reciprocal with reversed percentile order, within rounding. The table, elicited knots and interpolation rule account for every CSV value. Case/death differences follow the distinct visibility and community-ascertainment mechanisms above. Every current-outbreak input figure is traceable to a listed repository file actually read, and national case/death anchors and comparisons use only the reference series.

The median permanently unreported shares are **70% for cases** (90% interval **40–86%**) and **62% for deaths** (**26–82%**). Corresponding factors are **3.33** (**1.67–7.14**) and **2.63** (**1.35–5.56**). These are broad subjective uncertainty intervals, not empirically calibrated coverage guarantees. Main uncertainties are the old institutional estimate's mismatch with eventual reporting, missing true-event denominators and final suspect dispositions, geographically incomplete programme data, overlapping conditional indicators, and outcome/report timing. The estimate describes present cumulative permanent omission and remains separate from the late-reporting task.
