# DRC permanent-underreporting nowcast — 20 October 2026

## Target, cutoff and anchor

The runtime contract sets forecast_date to **2026-10-20** and the information cutoff to **2026-10-20T00:35:36Z**. The latest eligible row of `data/processed/DRC_numerical_data_daily.csv` is **2026-10-18**, with **9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths**. Both metrics therefore have anchor_date 2026-10-18. Output: `forecasts/underreporting/2026-10-20.csv`. No same-date output or reasoning file existed when checked; no version suffix was needed.

For cases, the target is true BDBV illness with symptom onset through the anchor; for deaths, true BDBV deaths occurring through the anchor. Reporting rate R is the fraction EVER reported as confirmed, including later confirmations. Underreporting U = 1−R and factor F = 1/R. Pending reports do not count as permanent omissions; deaths occurring after the anchor are outside this death target. This is a DRC present-state cumulative nowcast, with no horizons or spillover output.

The reference series is a report-date aggregate, not an event-date line list. It cannot identify eventual confirmation or the true-event denominator. These are structured subjective uncertainty distributions, not statistically identified reporting fractions. All calculations and numerical checks were done by hand. Shell and JSON tools were used only to discover/read sources and write/review the manually specified files; no code computed forecast values or intermediate quantities.

## Repository evidence and publication discipline

I listed the requested directories and selected the current cumulative summary files, which were updated October 20 before the issue time, rather than the older separately dated September run outputs. Source publication dates, rather than summary modification times, determine eligibility. I read separable population-level surveillance findings and source metadata; operational biological and clinical material was excluded from the reasoning and estimates. No internet was used.

| Repository file actually read | Evidence used and dating |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole reference for national counts; latest entry October 18; prior anchor October 10; recoveries and pending suspected-case stock. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | The explicit October 18 fallback has the same anchors and identifies INSP SitRep 157. Upstream latest values stop October 16; the top-level July check timestamp is stale. The combined series governs. |
| `data/context-summaries/context_summary.json` | October 13–18 contact follow-up, October 15 community-alert coverage, continuing access resistance, incomplete provincial reporting, and the latest available weekly community-death share. INSP histories place October 18 observations in a report published October 19. |
| `data/context-summaries/screened_reports.json` | The WHO report labelled October 4 was screened October 10. This establishes availability before this cutoff despite its null publication-date field. |
| `data/spread-summaries/spread_summary.json` | DRC's last confirmed-case date is October 18; its source history identifies the October 18 INSP report published October 19. Other-country records were not used to estimate DRC completeness. |
| `data/npi-summaries/npi_summary.json` | Listed-contact numerator/denominator on October 18, Ituri burial alerts/completions/failures, and North Kivu deferred burial work. Relevant source history extends through October 19. The entry containing the national contact count is labelled Ituri, but its text explicitly says seven reporting provinces; the context summary independently corroborates the national percentage. |
| `data/pharma-summaries/pharma_summary.json` | Only the high-level October 16 update, published October 17, that construction of the Buta centre continued. This is potential service capacity, not a measured change in reporting completeness. |
| `data/web_research/acceptance_summary.json` | Tchomia low facility use (published October 15, describing September and an October 11 meeting); Kisangani appeal against attacks (October 16); Bunia stigma accounts (October 19). No representative prevalence or quantified Ebola-specific care-avoidance effect. |
| `data/web_research/effectiveness_summary.json` | October 7 AP/Africa CDC expected-contact coverage of 23%, more than 70% of detected new cases outside known contacts, and at least 60% of deaths outside centres; October 8 Beni service-continuity claim. These are conditional surveillance indicators. |
| `data/web_research/other_findings_summary.json` | October 16 and 19 reports of accreditation restrictions, with 25 of 97 organisations documented as eligible in the earlier report. October 16 financing announcement supplies no verified service-coverage improvement. |
| `data/web_research/flexible_summary.json` | WHO IHR assessment August 12, published August 28, estimating epidemic size at three to four times surveillance size; July 9 review's historical BDBV CFR range 25–51%, corroborated by June 11 CDC range 25–50%; September 16 historical-outbreak reanalysis and July 30 CFR-heterogeneity preprint, used only as methodological cautions. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json` | Mobility timing, definitions, coverage and missingness. Manifest checked July 17. The README's September review/issue date is documentation provenance, not this run's clock. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`; `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` | Read leading subscriber-presence rows and the sparse passenger table. These have no October ascertainment denominator and produce no numerical adjustment. |
| `reasoning/2026-10-13_underreporting.md`; `prior_forecasts/underreporting/2026-10-13.csv` | Mounted prior, compared with newer evidence below. Its estimates are a prior judgment, not independent observations. |

The latest weekly community-death observation available in the selected context finding remains September 28–October 4; I do not label it an October 18 measurement. Its source was already screened October 10, so inclusion is consistent with the cutoff. All dated news used was published by October 19. No evidence published after the cutoff enters the estimate.

The reference series contains blank confirmed-count fields on October 7–8. These are missing observations, not zero incidence; secondary descriptions do not replace those blanks. Source metadata are internally dated inconsistently, but the explicit October 18 fallback agrees with the reference series. No secondary national count supersedes the series. The context summary flags a contradictory October 13 narrative about whether contact follow-up rose or fell; its numbers and the surveillance section show an increase. October 15 follow-up is 79.2% in surveillance and 79.3% in key messages. These are reasons to avoid excessive precision in coverage inference.

Mobility material describes pre-outbreak displacement, phone-derived relocations through April, cohort presence through June, and static road/passenger estimates. Subscriber presence is not a population count; suppression, missing zones and repeated cohort profiles limit interpretation. These data support geographic heterogeneity as context but cannot quantify current permanent underreporting. The mobility adjustment is **zero**; border passenger figures are not used in a DRC ascertainment denominator.

## Signals, arithmetic and interpretation

### Case ascertainment

**Institutional scale guide.** The August WHO estimate of true epidemic size at three to four times surveillance size corresponds to contemporaneous reporting fractions `1/4 = 0.250` to `1/3 = 0.333333…`. This supports a soft case centre near 0.300. It is old, partly model-derived, and does not separate eventual non-confirmation from backfill. It is not a direct observation of this target, and is counted only once. The reporting upper tail extends substantially above it to allow eventual confirmation and improved reach.

**Expected contacts versus follow-up of listed contacts.** AP's October 7 assessment implies `100−23 = 77%` of expected contacts had not been traced, while more than 70% of new detected cases were outside known contact lists. Detected cases outside lists are already detected, so neither percentage equals permanent underreporting.

At October 18 the NPI summary gives `25,164/32,744` contacts followed. Hand division: `32,744×0.769 = 25,180.136`; subtracting the excess `16.136/32,744 ≈ 0.000493` gives `0.768507`, or **76.9% rounded**. The unfollowed count is `32,744−25,164 = 7,580`, a conditional gap of approximately **23.1%**. The gap to the reported 95% benchmark is `95−76.9 = 18.1` percentage points. The context series gives 81.8%, 78.0%, 79.2%, 79.1%, 80.0%, and 76.9% for October 13–18; the last-day change is `76.9−80.0 = −3.1` points. Seven provinces are described as reporting at the new anchor; the prior anchor's 81.0% excluded updated Ituri data. Therefore the apparent `76.9−81.0 = −4.1` point difference is not a clean like-for-like national deterioration estimate. The net signal is persistent incomplete reach, with no mechanical percentage penalty on R.

**Alerts and investigation gaps.** North Kivu community actors reported 86.3% of expected alerts on October 14 and 40.5% on October 15: a fall of `86.3−40.5 = 45.8` percentage points and an October 15 shortfall of `100−40.5 = 59.5%`. These are programme expectations for alerts, not counts of true Ebola illness. On October 16, 99.1% of reported alerts were verified and 96.8% of validated suspected cases investigated across five reporting provinces: conditional gaps `100−99.1 = 0.9%` and `100−96.8 = 3.2%`. Strong processing of known alerts is a positive offset, while missing alerts and incomplete geographic reporting remain possible. South Ubangi's alert data were still unavailable October 17. Delayed paperwork and later investigations can close gaps; these percentages are not multiplied together or applied to confirmed totals.

**Care seeking, access and acceptance.** New reports describe community resistance in Oicha and Wamba, blocked access to alerts in Isiro, and threats against response teams in Bafwasende. Tchomia reports low facility use without establishing Ebola-specific causes; Bunia accounts identify stigma without measuring its prevalence. These favour continued missed illness, especially less conspicuous cases, but do not quantify a nationwide missed-case fraction. An appeal for cooperation does not demonstrate improved cooperation. Beni's earlier service-continuity claim and Buta construction are partial positive offsets, without measured eventual-capture gains. Abscondment by someone already confirmed does not remove that case from the numerator. No representative mild-case fraction or national abscondment-to-never-confirmed probability is available.

**Organisational restrictions.** Newly available October 16/19 reporting says 25 of 97 organisations had supplied the required documentation for accreditation, with field activity subject to accreditation. Arithmetic: `97−25 = 72`, and `25/97 ≈ 0.257732`, leaving `72/97 ≈ 0.742268`. These are organisational shares, not shares of services, patients or missed events. The effect on delivered surveillance is unmeasured and the restrictions are recent relative to this cumulative target. I use this as additional uncertainty toward poorer capture, not as a 74.2% surveillance reduction. Financing commitments do not establish an offsetting delivered increase in coverage.

**Suspects never confirmed.** The series records 937 suspected cases in isolation at the anchor, compared with 945 at the prior anchor: `937−945 = −8`. This is a pending stock containing an unknown fraction of true BDBV cases and possible later confirmations. It is not 937 permanently missed cases, and the small stock decline does not establish improved ascertainment. No linked final disposition of untested suspects is available. Missing suspected-case/death fields are not zeros. The direct count correction for pending suspects is zero.

### Death ascertainment

**Community-death share.** The latest available WHO summary reports that 67.0% of confirmed deaths in September 28–October 4 occurred in the community, versus 64.1% the previous week and 61.3% during September 14–20. Differences are `67.0−64.1 = 2.9` and `67.0−61.3 = 5.7` percentage points. All deaths in that confirmed-death denominator are already captured. The October 7 AP finding of at least 60% outside centres supports persistent dependence on community ascertainment, but uses a different definition. Neither quantity measures the fraction of deaths never confirmed; no more recent comparable weekly share was located in the selected finding.

**Burial-response failures.** On October 18 Ituri recorded 44 completed safe burials from 76 alerts, with 21 failed interventions. Hand arithmetic: `44/76 = 11/19 ≈ 57.9%`; `21/76 ≈ 27.6%`; the remaining `76−44−21 = 11` alerts cannot be classified as permanent omissions from these data. On October 16 the corresponding failure fraction was `31/99 ≈ 31.3%`, with `9/99 ≈ 9.1%` deferred; on October 17 it was `9/89 ≈ 10.1%`. Daily variation and carried-over work preclude treating this as a national probability of never-confirmed death. Failures and resistance indicate a plausible path to missed deaths, but the data do not measure the fraction that is both a true BDBV death and never subsequently confirmed. Unsafe-burial prevalence among all true deaths cannot be estimated.

**Explicit deferral is not permanent omission.** North Kivu's October 18 account gives 55 new alerts plus 47 carried over: `55+47 = 102`. Of these, 62 burials were completed and 40 deferred: `62+40 = 102`, with `40/102 ≈ 39.2%` pending. This backlog receives **zero permanent-underreporting count correction**. Earlier deferrals attributed to families not being ready strengthen the need to separate delay from failure of eventual ascertainment. Bas-Uele's low community-death alerting and broader resistance still support substantial uncertainty about deaths that never enter surveillance.

**Why death reporting exceeds case reporting at the median.** Fatal events are generally more conspicuous than milder illness; death alerts create another opportunity for recognition. The selected median reporting rates are 0.380 for deaths and 0.300 for cases, a judgmental difference of `0.380−0.300 = 0.080`. Community resistance and incomplete death alerts prevent a presumption of near-complete death ascertainment. This difference is supported by event visibility and the CFR plausibility check below, not measured directly. The two estimates are separate marginal distributions; their intervals overlap, and they do not impose an ordering on every possible joint realisation.

### CFR and delayed outcomes

The crude confirmed CFR is `4,602/9,552`. By hand, `9,552×0.48 = 4,584.96`, leaving `4,602−4,584.96 = 17.04`. Thus `CFR = 0.48 + 17.04/9,552 ≈ 0.481784`, or **48.18%**. This is near the upper end of the historical 25–51% BDBV benchmark, compatible with preferential capture of severe illness. Historical reported CFRs also have selection and outcome-completeness limitations. The historical reanalysis in the flexible summary does not justify importing a past outbreak's reporting fraction into DRC.

For comparable outcome-complete cohorts, approximately `observed CFR = true CFR × R_deaths/R_cases`. The median reporting ratio is `0.300/0.380 = 15/19 ≈ 0.789474`; the implied true CFR check is `0.481784×15/19 ≈ 0.38036`, or **38.04%**. An analyst-selected 10% increase in the observed ratio for outcome maturation gives `0.481784×1.10 ≈ 0.529962`, and `0.529962×15/19 ≈ 0.41839`, or **41.84%**. Both are compatible with the broad historical benchmark. The 10% is only a sensitivity scenario, not an estimated reporting-delay correction or a count of future deaths.

Cases by onset and deaths by death date are not a completed outcome cohort. Recent cases may die after the anchor, while later case and death reports can move the observed ratio either way. The reference-series residual is `9,552−4,602−2,550 recovered = 2,400`; it is not a linked cohort to which a future-death probability can be assigned. No automatic underreporting penalty is applied for unobserved future outcomes or pending reports. The CFR constrains relative plausibility, not absolute reporting completeness.

## Combining evidence and updating the prior

I use structured elicitation, not an additive score or a fitted likelihood. The WHO scale assessment supplies a soft case centre; contact-identification gaps, incomplete alerts and access barriers support substantial missed illness. Death-event visibility permits a higher death centre, while community-death dependence and failed burial responses prevent high confidence in mortality capture. Eventual backfill, successful handling of known alerts and uncertain transferability of the August assessment allow substantially better reporting in the upper tails. The signals overlap and have incompatible conditional denominators, so none is multiplied as if independent. There is no direct permanent-omission enumeration that would justify narrow intervals.

The mounted October 13 prior used October 10 anchors of 8,978 cases and 4,336 deaths, which match the current series. New reports add `9,552−8,978 = 574` cases and `4,602−4,336 = 266` deaths. Relative to current reports, `574/9,552 ≈ 6.01%` (since `9,552×0.06 = 573.12`) and `266/4,602 ≈ 5.78%` (since `4,602×0.058 = 266.916`). These increments mix new events and later reports; they are not true-event weights. Most cumulative reports precede this new interval, limiting the case for a large cumulative median change from recent local indicators alone.

Prior CFR: `4,336/8,978 = 0.48 + (4,336−4,309.44)/8,978 ≈ 0.482958`, or 48.30%. Current minus prior is `(0.481784−0.482958)×100 ≈ −0.1174` percentage points. This remains essentially stable. The observed reports cannot score or validate the prior reporting-rate distribution: the true denominator and event dates of later confirmations remain unknown. There is no empirical coverage or accuracy claim.

New evidence includes formal accreditation restrictions, continued access failures, poorer last-day listed-contact follow-up, and low/volatile community-alert activity. Offsetting evidence includes high investigation of known alerts, explicitly deferred work, and some functioning services. The weekly community-death share used by the prior has not been replaced by a newer comparable observation. I therefore **retain both medians and the 25th, 75th and 95th reporting-rate percentiles**, but **lower each 5th percentile by 0.020**: cases `0.140−0.020 = 0.120`, deaths `0.180−0.020 = 0.160`. This modest one-sided broadening is an explicit uncertainty judgment about unmeasured reach and service continuity, not a measured two-point national decline. It also recognises that the main scale assessment is aging. No new evidence establishes a precise cumulative change in the centres.

The reporting-rate knots are:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases | 0.120 | 0.220 | 0.300 | 0.400 | 0.600 |
| Deaths | 0.160 | 0.280 | 0.380 | 0.500 | 0.740 |

Every knot is judgmental. Case p50 reflects the soft institutional scale guide, lower knots allow extensive inaccessible/unrecognised illness, and upper knots allow better eventual capture than contemporaneous reporting. Death knots reflect greater visibility offset by missed community events. There is no empirical calibration of these probability levels. Required decimal precision is not observational precision.

## Full distributions and hand-calculated transforms

Define increasing piecewise-linear quantile functions Q(p) through the five knots. Complete their supports with case `Q(0)=0.080`, `Q(1)=0.800`, and death `Q(0)=0.100`, `Q(1)=0.950`. These endpoint choices retain the prior's support conventions; they are judgmental, not empirically established limits, and do not change any requested bound. On a segment from percentile a to b, `Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Each five-percentile step is calculated by hand:

| Segment | Case step | Death step |
|---|---|---|
| p05–p25 | `(0.220−0.120)/4 = 0.025` | `(0.280−0.160)/4 = 0.030` |
| p25–p50 | `(0.300−0.220)/5 = 0.016` | `(0.380−0.280)/5 = 0.020` |
| p50–p75 | `(0.400−0.300)/5 = 0.020` | `(0.500−0.380)/5 = 0.024` |
| p75–p95 | `(0.600−0.400)/4 = 0.050` | `(0.740−0.500)/4 = 0.060` |

For example, case p20 is `0.120+3×0.025=0.195`; case p40 is `0.220+3×0.016=0.268`; death p70 is `0.380+4×0.024=0.476`. The following table records every reporting quantile and its hand-computed complement and reciprocal. Fractions show the division before rounding; factors use ordinary rounding to two places, including `1/0.320=3.125→3.13`.

| p | Case Q | 1−case Q | 1/case Q | Death Q | 1−death Q | 1/death Q |
|---:|---:|---:|---|---:|---:|---|
| 05 | 0.120 | 0.880 | `1000/120 → 8.33` | 0.160 | 0.840 | `1000/160 → 6.25` |
| 10 | 0.145 | 0.855 | `1000/145 → 6.90` | 0.190 | 0.810 | `1000/190 → 5.26` |
| 15 | 0.170 | 0.830 | `1000/170 → 5.88` | 0.220 | 0.780 | `1000/220 → 4.55` |
| 20 | 0.195 | 0.805 | `1000/195 → 5.13` | 0.250 | 0.750 | `1000/250 → 4.00` |
| 25 | 0.220 | 0.780 | `1000/220 → 4.55` | 0.280 | 0.720 | `1000/280 → 3.57` |
| 30 | 0.236 | 0.764 | `1000/236 → 4.24` | 0.300 | 0.700 | `1000/300 → 3.33` |
| 35 | 0.252 | 0.748 | `1000/252 → 3.97` | 0.320 | 0.680 | `1000/320 → 3.13` |
| 40 | 0.268 | 0.732 | `1000/268 → 3.73` | 0.340 | 0.660 | `1000/340 → 2.94` |
| 45 | 0.284 | 0.716 | `1000/284 → 3.52` | 0.360 | 0.640 | `1000/360 → 2.78` |
| 50 | 0.300 | 0.700 | `1000/300 → 3.33` | 0.380 | 0.620 | `1000/380 → 2.63` |
| 55 | 0.320 | 0.680 | `1000/320 → 3.13` | 0.404 | 0.596 | `1000/404 → 2.48` |
| 60 | 0.340 | 0.660 | `1000/340 → 2.94` | 0.428 | 0.572 | `1000/428 → 2.34` |
| 65 | 0.360 | 0.640 | `1000/360 → 2.78` | 0.452 | 0.548 | `1000/452 → 2.21` |
| 70 | 0.380 | 0.620 | `1000/380 → 2.63` | 0.476 | 0.524 | `1000/476 → 2.10` |
| 75 | 0.400 | 0.600 | `1000/400 → 2.50` | 0.500 | 0.500 | `1000/500 → 2.00` |
| 80 | 0.450 | 0.550 | `1000/450 → 2.22` | 0.560 | 0.440 | `1000/560 → 1.79` |
| 85 | 0.500 | 0.500 | `1000/500 → 2.00` | 0.620 | 0.380 | `1000/620 → 1.61` |
| 90 | 0.550 | 0.450 | `1000/550 → 1.82` | 0.680 | 0.320 | `1000/680 → 1.47` |
| 95 | 0.600 | 0.400 | `1000/600 → 1.67` | 0.740 | 0.260 | `1000/740 → 1.35` |

The CSV columns `lo90,lo80,…,lo10,median,hi10,…,hi90` represent p05,p10,…,p45,p50,p55,…,p95. Read Q down the table for reporting-rate rows. Read each complement and reciprocal column UP the table for underreporting rows: `Q_U(p)=1−Q_R(1−p)` and `Q_F(p)=1/Q_R(1−p)`. This reverses the endpoints of every central interval, not just the 90% interval.

Examples: case underreporting lo90 is `1−0.600=0.400`, hi90 is `1−0.120=0.880`; case factor hi80 is `1/0.145=200/29≈6.89655→6.90`. Death factor lo90 is `1/0.740≈1.35135→1.35`, hi90 is `1/0.160=6.25`. Medians are case `1−0.300=0.700`, `1/0.300≈3.33`, and death `1−0.380=0.620`, `1/0.380≈2.63`. Thus every CSV value is traceable to the knots, interpolation and displayed arithmetic.

## Corrected-total scale, conditional on later reporting

Let A be the reported anchor and B the later confirmations attributable to events through the anchor. Subject to unresolved count revisions and event-date alignment, `R=(A+B)/T`, so `T=(A+B)/R`. This task does not estimate B. The following A/R calculations set B=0 only to illustrate scale; they are **not complete delay-adjusted totals**. Additional late confirmations add B/R. Deaths occurring after the anchor never enter this death target.

| Metric | Median illustrative A/R | Central-90% illustrative A/R interval |
|---|---|---|
| Cases | `9,552/0.300 = 95,520/3 = 31,840` | `9,552/0.600 = 95,520/6 = 15,920` to `9,552/0.120 = 955,200/12 = 79,600` |
| Deaths | `4,602/0.380 = 460,200/38 ≈ 12,110.526` | `4,602/0.740 = 460,200/74 ≈ 6,218.919` to `4,602/0.160 = 460,200/16 = 28,762.5` |

Hand checks: `3×31,840=95,520`; `6×15,920=95,520`; `12×79,600=955,200`; `38×12,110=460,180`, remainder 20; `74×6,218=460,132`, remainder 68; `16×28,762=460,192`, remainder 8. The death fractional parts are respectively `20/38`, `68/74`, and `8/16`. Counts appear only here for context, not in CSV rows.

## Manual self-check and remaining uncertainty

The written CSV was manually checked against the full table. It has exactly six data rows, two metrics times three quantities, with the exact requested 24-column header and no horizon/days-from-anchor columns. All dates/country labels are 2026-10-20, 2026-10-18 and DRC. Rates have three decimal places and factors two.

Every displayed reporting rate is in (0,1], from 0.120 to 0.740; every underreporting rate is in [0,1), from 0.260 to 0.880; every factor is at least one, from 1.35 to 8.33. The completed distributions also satisfy the required domains. All six rows obey `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. Every bound and median of U and F is the complement or reciprocal of the corresponding reversed R percentile within rounding. The table accounts for all values, and the distinct case/death mechanisms justify their different distributions. Every current-outbreak input figure used in this reasoning traces to a repository file read above; national counts use the reference series.

Median permanently unreported shares are **70% of cases (90% interval 40–88%)** and **62% of deaths (26–84%)**. Factors are **3.33 (1.67–8.33)** and **2.63 (1.35–6.25)**. Compared with the mounted prior, median factors are unchanged, while upper 90% factor bounds widen from 7.14 to 8.33 for cases and 5.56 to 6.25 for deaths.

The main uncertainties are the old scale assessment's mismatch with eventual confirmation; absent true-event denominators and final suspect dispositions; conditional, geographically incomplete and overlapping programme indicators; unmeasured consequences of new organisational restrictions; and event/report/outcome timing. These are broad subjective intervals, not calibrated confidence limits. This present-state estimate of permanent non-confirmation remains separate from the late-reporting task and from any forecast of future counts.
