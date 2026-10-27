# DRC permanent-underreporting nowcast, 27 October 2026

## Target and anchor

The pipeline runtime contract supplies forecast_date **2026-10-27** and the information cutoff **2026-10-27T00:39:54Z**. The latest eligible observation in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-24**, with **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. Both metrics use that anchor date. The metadata's explicit October 24 fallback agrees and identifies INSP SitRep 163. The spread summary independently records October 24 as the latest DRC confirmed-case date, with the corresponding INSP report published October 25. No later count is substituted from news.

The target is the fraction of all true DRC BDBV illnesses with symptom onset through October 24, or deaths occurring through October 24, that will EVER be reported as confirmed. Reporting rate R includes later confirmations. Underreporting U = 1−R means permanent non-confirmation, and factor F = 1/R. Pending reports are excluded from U; deaths occurring after the anchor are outside this death target. These are present-state cumulative marginal distributions, without horizons, future count forecasts, or spillover estimates.

The report-date aggregate does not identify an event-date denominator or eventual confirmations. The estimates below are a structured subjective elicitation, not a statistically identified reporting fraction or calibrated confidence interval. All arithmetic, interpolation, reciprocals and checks were performed by hand. Tools only listed, searched, selected/read existing text and wrote/reviewed literal results. No calculation script, internet access, or Git command was used.

## Evidence actually read and eligibility

Directory discovery selected the cumulative summaries updated October 26 and web-research summaries updated before the October 27 issue time, rather than the separately dated September run outputs. Publication dates govern eligibility. Separable population-health findings were used; operational biological or clinical passages were excluded from this analysis. The local summaries are the evidence available here; their linked external originals were not retrieved.

| Repository source | Selected evidence and publication/availability |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole reference for observed national counts, including October 18 and October 24; recoveries and pending suspects. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Explicit October 24 fallback and combined-series provenance. Its top-level July timestamp and upstream latest dates are stale relative to that fallback; the combined CSV governs. |
| `data/context-summaries/context_summary.json` | October 19–24 listed-contact follow-up, missing provincial data, alert/investigation gaps, community resistance, and the WHO community-death share for October 12–18. October 24 INSP observations have an October 25 report history. |
| `data/context-summaries/screened_reports.json` | WHO's file labelled October 19 was screened October 22, establishing pre-cutoff availability despite a null publication-date field; the October 24 INSP file was screened October 26. |
| `data/npi-summaries/npi_summary.json` | October 24 contact numerator/denominator, Ituri and North Kivu burial requests and completions. These are programme indicators, not complete true-event denominators. |
| `data/spread-summaries/spread_summary.json` | DRC latest confirmed-case date October 24 and October 25 source publication. No foreign-country counts enter this estimate. |
| `data/pharma-summaries/pharma_summary.json` | Only the high-level access finding that IMC contracted 27 facilities in Bunia, Nizi and Rwampara to provide free care, associated with October 20 activities published October 21. This does not measure a national completeness gain. |
| `data/web_research/acceptance_summary.json` | October 21 Bafwasende care refusal; October 25 reports of patients leaving care and poor cooperation, rumour-related hostility, and contrasting Katwa survivor testimonials; October 26 Wapinda abscondment report. No representative prevalence estimates. |
| `data/web_research/effectiveness_summary.json` | October 7 expected-contact gap; October 22 AP/Africa CDC finding that only 20% of confirmed cases were among known contacts and about 60% of deaths outside centres, with unspecified indicator cutoffs; October 24/25 Nia-Nia surveillance suspension. |
| `data/web_research/other_findings_summary.json` | October 25/26 reports of an October 24 Bafwasende attack; October 24 threatened work stoppages in Rwampara and Kasenyi; national news-count chronology disagreements. Threats are not assumed to have become stoppages. |
| `data/web_research/flexible_summary.json` | WHO IHR August 12 assessment published August 28; historical BDBV CFR benchmarks published June 11/July 9; CFR-measurement caution published July 30; early model disagreement synthesized June 17; historical underascertainment reanalysis September 16; joint-model evaluation and outbreak-size synthesis published October 16. The synthesis was newly accessed in this repository October 27 before issue time, with an October 10 data cutoff. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json` | Timing, definitions and coverage of static/pre-outbreak mobility and spring/June subscriber cohorts; July mirror snapshot. The README's September issue information is provenance, not this run's clock. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`; `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` | Read leading subscriber-presence rows and the passenger table. Neither provides an October DRC ascertainment denominator. |
| `reasoning/2026-10-20_underreporting.md`; `prior_forecasts/underreporting/2026-10-20.csv` | Mounted prior estimate, used as a prior judgment, not an independent measurement. |

The latest weekly community-death observation used here is October 12–18, not an October 24 observation. News dated October 25/26 is eligible when it describes pre-anchor conditions, but reports without a clear event date receive qualitative weight only. Post-anchor outreach does not improve the October 24 denominator. Planned meetings or funding announcements are not delivered surveillance capacity.

There are explicit quality caveats. October 23 contact follow-up is 88.4% in the surveillance section/cover but 88.1% in key messages; I use the former with the NPI numerator/denominator and avoid interpreting the discrepancy as a real change. Nia-Nia's strike start is October 22 in Actualite.cd and October 23 in Radio Okapi; both precede the anchor, but the discrepancy remains unresolved. The other-findings summary warns that October 26 El País repeated older national figures while AP cited newer totals. Such differently dated national news counts do not replace or extend the reference series. The model synthesis's October 10 confirmed denominator, 8,978, agrees with the series. October 7–8 blank confirmed-count cells are missing observations, not zero cases/deaths.

## Signal-by-signal arithmetic and interpretation

### Scale information for cases

The older WHO IHR assessment put the true epidemic at three to four times surveillance size. Its reporting-rate analogue is `1/4 = 0.250` to `1/3 = 0.333333…`. This supported the prior case median 0.300, but it is an August model-based snapshot, not an observation of permanent non-confirmation.

A more recent, newly available local summary materially changes the balance. The WHO Ebola Outbreak Analytics CoP beta synthesis, refreshed October 16 using an October 10 cutoff, reports moderate confidence that under-detection persists at a roughly stable level. Its highlighted joint model gives 14,028–29,258 cumulative infections against the reference-series 8,978 confirmed cases. These are **modelled totals**, not alternative observed case counts. Hand division gives:

- `14,028/8,978`: `8,978×1.56 = 14,005.68`, remainder 22.32; hence about `1.5625`.
- `29,258/8,978`: `8,978×3.25 = 29,178.50`, remainder 79.50; hence about `3.2589`.
- Reversed reporting-rate analogues: `8,978/29,258 ≈ 0.306856`, because `29,258×0.307 = 8,982.206`; and `8,978/14,028 ≈ 0.640006`, because `14,028×0.640 = 8,977.920`.

Thus the approximate snapshot rate range is **0.307–0.640**, appreciably higher than the old scale guide. Its arithmetic midpoint is `(0.307+0.640)/2 = 0.4735`. A midpoint of bounds is not the source's reported median; I use it only as an explicit elicitation reference. The synthesis is not an official estimate, the ten analyses are not ten independent measurements, and the accompanying October 16 development manuscript says size uncertainty depends on poorly informed ascertainment and delay assumptions. “Infections” also need not match the symptomatic-case target exactly. Late confirmations mean permanent completeness may be higher than contemporaneous snapshot completeness; no backfill percentage is identifiable here.

I therefore give this reference **half weight** and the prior case centre **half weight**, a judgmental compromise rather than a Bayesian update: `0.5×0.300 + 0.5×0.4735 = 0.150+0.23675 = 0.38675`. I conservatively choose **0.380** as the elicited case median, a reduction of `0.38675−0.380 = 0.00675` reflecting persistent reach gaps and newly documented disruptions. These weights and the small adjustment are analyst judgments; they are not empirically estimated. The older institutional estimate is already represented in the prior and is not counted again as an independent likelihood. Early model disagreements and the historical reanalysis are cautions against narrow intervals or transplanting past-outbreak rates.

### Surveillance reach and suspected cases

The October 24 NPI count is **32,697 of 37,552 listed contacts followed**. By hand, `37,552×0.871 = 32,707.792`; subtracting `10.792/37,552 ≈ 0.0002874` gives `0.8707126`, or **87.1%**. The conditional gap is `37,552−32,697 = 4,855`, approximately **12.9%**, and the shortfall from the reported 95% benchmark is `95−87.1 = 7.9` percentage points. Compared with the prior's October 18 76.9%, the rounded increase is `87.1−76.9 = 10.2` points. This is a favourable sign, but province participation changed and alert data for Tshopo and Bas-Uele were unavailable October 24. It cannot be treated as a 10.2-point rise in true-event capture.

Identification remains a different problem from following already listed contacts. AP's October 22 report says only **20% of confirmed cases** were among known contacts, so `100−20 = 80%` were outside those lists. October 7 reporting said only 23% of expected contacts had been traced, implying a conditional expected-contact gap `100−23 = 77%`. Neither is a missed-case fraction: the cases in the first denominator are already confirmed, and expected contacts are not true cases. These signals keep the lower reporting tail broad, without multiplying conditional percentages together.

On October 23, North Kivu had **626 unverified alerts among 2,074**, including carryovers. `2,074×0.30 = 622.2`; the residual `3.8/2,074 ≈ 0.001832` makes the unverified share **30.18%**. Across five reporting provinces, alert verification was 84.2% and investigation of validated suspects 81.8%, conditional gaps `100−84.2 = 15.8%` and `100−81.8 = 18.2%`. October 24 investigation coverage was 88.4% across four reporting provinces: `100−88.4 = 11.6%` not yet investigated. These measure incomplete or delayed processing, not permanent loss. Carryovers may be resolved; their direct count correction here is **zero**.

Ituri community-engagement reporting completeness on October 24 was ten of 28 zones: `10/28 = 5/14 ≈ 0.357143`, or **35.7%**, leaving `18/28 ≈ 64.3%` without those programme reports. This is not general case-surveillance completeness. It reinforces uncertainty about unobserved communities, rather than imposing a 64.3% case omission rate.

The series has **1,008 suspected cases in isolation** at the anchor versus 937 on October 18: `1,008−937 = 71`. The true BDBV fraction and final confirmation outcomes are unknown. These are pending suspects, not 1,008 true cases permanently missed. No linked final disposition identifies suspected cases never tested or never confirmed. Missing suspected-case/death fields are not zeros; the direct adjustment for pending stocks is **zero**.

### Access, acceptance, service continuity and mobility

The context summary describes persistent resistance across affected areas, household investigation barriers, and a centre suspension after an incident. Acceptance reporting adds Bafwasende care refusal and poor cooperation; the other-findings summary documents the October 24 attack. Nia-Nia surveillance and engagement were suspended by October 22 or 23. These increase the plausibility of permanent omission, particularly less conspicuous illness, but their national cumulative effect is unmeasured. Their role is a small conservative centre adjustment and substantial lower-tail uncertainty, not an invented numerical service-loss coefficient.

Free-care contracting and Katwa testimonials provide favourable but local offsets. Testimonials do not establish a population-wide change in behaviour; contracting does not establish delivered national coverage. Threatened Rwampara/Kasenyi stoppages are not assumed to have occurred. An absconding patient already confirmed remains in the numerator. No evidence permits a representative mild-case fraction, a national abscondment-to-non-confirmation probability, or a separate numerical contribution for distrust, care avoidance or insecurity. These mechanisms overlap and are not added as independent penalties.

The mobility description covers historical displacement, phone-derived relocations through April, cohort presence through June, and static road/passenger information. Subscriber presence is not population movement counts; missing zones, suppression and repeated cohort profiles preclude naive national extrapolation. The data support heterogeneous access as context but supply no current ascertainment denominator. The **numerical mobility adjustment is zero**. Other-country passenger observations are not used as DRC case/death evidence.

### Death ascertainment and burial-response gaps

WHO's latest available weekly finding is **61.1% of confirmed deaths in the community during October 12–18**, down from 67.4% the preceding week: `67.4−61.1 = 6.3` percentage points. The prior had used 67.0% for September 28–October 4; the nonadjacent difference is `67.0−61.1 = 5.9` points. This supplies a favourable reach signal, while a majority of reported deaths still occur outside designated care. AP's October 22 statement of about 60% outside centres is consistent in broad direction but has an unspecified cutoff and is not an independent national denominator.

These deaths are **already confirmed**. A 61.1% community share is not a 61.1% death-underreporting rate. Definitions of “community” and “outside centres” may differ. The high share instead indicates reliance on community death recognition, where access and burial resistance can leave additional events unconfirmed.

On October 24, Ituri completed **56 of 78 requested safe burials**, including carryovers. `56/78 = 28/39 ≈ 0.717949`, or 71.8%; `78−56 = 22`, and `22/78 = 11/39 ≈ 28.2%` were not completed. Resistance was reported in Bambu, Mangala, Fataki and Mandima. North Kivu completed **53 of 61**: `61−53 = 8`, and `8/61 ≈ 13.1%` were not completed. The context also explicitly describes some burials postponed until the following day. These are conditional programme gaps that may include later completions, non-Ebola deaths and already confirmed deaths. They cannot be converted into a national permanently missed-death count, nor does failure of the programme prove a particular subsequent burial practice. The national fraction of true Ebola deaths receiving unsafe burials remains unmeasured.

Deaths are generally more conspicuous than mild illness and generate additional recognition opportunities; therefore eventual death reporting is plausibly higher than case reporting. However, community dependence and resistance rule out assuming near-complete mortality capture. I preserve approximately the prior's relative reporting advantage: prior `R_death/R_case = 0.380/0.300 = 19/15 ≈ 1.266667`; applying that to the updated case centre gives `0.380×19/15 = 7.22/15 ≈ 0.481333`. I elicit a death median **0.480**, supported by the improved weekly community share but tempered by burial and surveillance gaps. This is a relative-visibility judgment, not a claim that the case model independently estimates deaths. The median difference is `0.480−0.380 = 0.100`. Separate marginal uncertainty distributions allow substantial overlap; no full joint model is fitted.

### CFR, outcomes and late reports

The reference-series apparent confirmed CFR is `4,841/9,964`. Since `9,964×0.48 = 4,782.72`, the remainder is `58.28`; `58.28/9,964 ≈ 0.00584906`. Thus CFR is **0.48584906**, or **48.58%**. The historical BDBV benchmark in the permitted review is 25–51%, corroborated approximately by the CDC's 25–50% range. A high apparent CFR is compatible with preferential detection of severe illness, but the range is broad and historical reported CFRs also suffer selection and incomplete outcomes. It does not identify absolute reporting rates.

For a comparable, outcome-complete cohort, approximately `observed CFR = true CFR × R_death/R_case`. At the elicited medians, `R_case/R_death = 0.380/0.480 = 19/24`. The illustrative true-CFR check is `0.48584906×19/24`: `0.48584906×19 ≈ 9.23113214`, divided by 24 gives **0.3846305**, or **38.46%**. If the observed ratio were 10% higher after outcome maturation, the corresponding check would be `0.3846305×1.10 = 0.42309355`, or **42.31%**. Both fit the broad historical benchmark. The 10% is an analyst-selected sensitivity, not an estimated delay correction or future-death count.

Recent cases can die after the anchor; such deaths are not missed deaths at the anchor. Later case/death reports can move the ratio in either direction. The reference residual `9,964−4,841−2,670 recovered = 2,453` is not a linked outcome cohort and is not assigned a fatality probability. No delayed outcome or pending report is mechanically counted as permanent underreporting.

## Comparison with the mounted prior and elicitation of intervals

The prior used October 18 anchors of 9,552 cases and 4,602 deaths, both matching the current series. Subsequent report increments are `9,964−9,552 = 412` cases and `4,841−4,602 = 239` deaths. As shares of current reported totals, `412/9,964 ≈ 4.13%` and `239/4,841 ≈ 4.94%`; for hand checks, `9,964×0.04 = 398.56` and `4,841×0.05 = 242.05`. These increments mix new events, backfill and possible harmonization, not observed permanent omissions. The prior CFR was `0.48 + 17.04/9,552 ≈ 0.481784`; its change is `(0.485849−0.481784)×100 ≈ 0.4065` percentage points. There is no completed true-event denominator with which to validate or score the prior rate intervals.

The main revision is from newly available evidence about a lower modelled cumulative burden, not an assertion of rapid national improvement since October 18. The new synthesis predates the prior's issue date but was newly accessed in this mounted evidence and was not used in the prior reasoning. Improved listed-contact follow-up and a lower community-death share reinforce that revision. New access failures, incomplete alert data and the model's delay/ascertainment limitations prevent adopting the newer snapshot interval as the permanent-reporting interval.

I combine overlapping signals by structured elicitation, using the centre calculations above, rather than adding or multiplying percentages with incompatible denominators. The updated reporting-rate knots are:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases, prior | 0.120 | 0.220 | 0.300 | 0.400 | 0.600 |
| Cases, current | 0.140 | 0.280 | 0.380 | 0.500 | 0.700 |
| Deaths, prior | 0.160 | 0.280 | 0.380 | 0.500 | 0.740 |
| Deaths, current | 0.180 | 0.360 | 0.480 | 0.620 | 0.820 |

All knots and probability levels are judgmental. Case p25–p75 moves to 0.280–0.500, bracketing the compromise centre; p05 rises only 0.020 because inaccessible/unrecognised illness could still be extensive. Case p95 rises 0.100 to permit better eventual capture than the model's snapshot, including later confirmations. Death p25–p75 moves to 0.360–0.620 with greater event visibility; death p05 likewise rises only 0.020 and p95 rises 0.080, leaving substantial uncertainty about unseen community deaths. These broad ranges deliberately extend beyond the model's snapshot rate range. No data support calibrated national percentage effects for individual access indicators. Required decimal precision should not be read as evidence precision.

Median factors move from **3.33 to 2.63** for cases and **2.63 to 2.08** for deaths. Median permanently unreported shares move from **70% to 62%** and **62% to 52%**, respectively. This is an evidence-driven revision of beliefs about cumulative ascertainment, not a measured eight- or ten-point improvement in a week.

## Full quantile construction and every CSV transform

Define one increasing piecewise-linear quantile function Q_R(p) per metric through the five current knots. Complete the support with cases `Q(0)=0.080`, `Q(1)=0.900`; deaths `Q(0)=0.100`, `Q(1)=0.980`. These endpoints are explicit judgmental support conventions, not empirical bounds; they do not change the requested percentiles. For adjacent knots a and b, `Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Hand increments for each five-percentile step:

| Percentile segment | Cases | Deaths |
|---|---|---|
| 05–25 | `(0.280−0.140)/4 = 0.035` | `(0.360−0.180)/4 = 0.045` |
| 25–50 | `(0.380−0.280)/5 = 0.020` | `(0.480−0.360)/5 = 0.024` |
| 50–75 | `(0.500−0.380)/5 = 0.024` | `(0.620−0.480)/5 = 0.028` |
| 75–95 | `(0.700−0.500)/4 = 0.050` | `(0.820−0.620)/4 = 0.050` |

Examples: case p20 is `0.140+3×0.035=0.245`; death p40 is `0.360+3×0.024=0.432`; death p70 is `0.480+4×0.028=0.592`. Each reciprocal below is hand division of 1 by Q, equivalently 1000 by the displayed integer thousandths; ordinary nearest rounding is used, including `1000/320 = 3.125 → 3.13`.

| p | Case Q | 1−Q | 1/Q calculation | Death Q | 1−Q | 1/Q calculation |
|---:|---:|---:|---|---:|---:|---|
| 05 | 0.140 | 0.860 | `1000/140 → 7.14` | 0.180 | 0.820 | `1000/180 → 5.56` |
| 10 | 0.175 | 0.825 | `1000/175 → 5.71` | 0.225 | 0.775 | `1000/225 → 4.44` |
| 15 | 0.210 | 0.790 | `1000/210 → 4.76` | 0.270 | 0.730 | `1000/270 → 3.70` |
| 20 | 0.245 | 0.755 | `1000/245 → 4.08` | 0.315 | 0.685 | `1000/315 → 3.17` |
| 25 | 0.280 | 0.720 | `1000/280 → 3.57` | 0.360 | 0.640 | `1000/360 → 2.78` |
| 30 | 0.300 | 0.700 | `1000/300 → 3.33` | 0.384 | 0.616 | `1000/384 → 2.60` |
| 35 | 0.320 | 0.680 | `1000/320 → 3.13` | 0.408 | 0.592 | `1000/408 → 2.45` |
| 40 | 0.340 | 0.660 | `1000/340 → 2.94` | 0.432 | 0.568 | `1000/432 → 2.31` |
| 45 | 0.360 | 0.640 | `1000/360 → 2.78` | 0.456 | 0.544 | `1000/456 → 2.19` |
| 50 | 0.380 | 0.620 | `1000/380 → 2.63` | 0.480 | 0.520 | `1000/480 → 2.08` |
| 55 | 0.404 | 0.596 | `1000/404 → 2.48` | 0.508 | 0.492 | `1000/508 → 1.97` |
| 60 | 0.428 | 0.572 | `1000/428 → 2.34` | 0.536 | 0.464 | `1000/536 → 1.87` |
| 65 | 0.452 | 0.548 | `1000/452 → 2.21` | 0.564 | 0.436 | `1000/564 → 1.77` |
| 70 | 0.476 | 0.524 | `1000/476 → 2.10` | 0.592 | 0.408 | `1000/592 → 1.69` |
| 75 | 0.500 | 0.500 | `1000/500 → 2.00` | 0.620 | 0.380 | `1000/620 → 1.61` |
| 80 | 0.550 | 0.450 | `1000/550 → 1.82` | 0.670 | 0.330 | `1000/670 → 1.49` |
| 85 | 0.600 | 0.400 | `1000/600 → 1.67` | 0.720 | 0.280 | `1000/720 → 1.39` |
| 90 | 0.650 | 0.350 | `1000/650 → 1.54` | 0.770 | 0.230 | `1000/770 → 1.30` |
| 95 | 0.700 | 0.300 | `1000/700 → 1.43` | 0.820 | 0.180 | `1000/820 → 1.22` |

CSV columns `lo90,lo80,…,lo10,median,hi10,…,hi90` are p05,p10,…,p45,p50,p55,…,p95. Reporting-rate rows read Q down this table. Underreporting-rate and factor rows read their columns **up** the table, since `Q_U(p)=1−Q_R(1−p)` and `Q_F(p)=1/Q_R(1−p)`. Thus every interval reverses its endpoints. For example, case U lo90 is `1−0.700=0.300` and hi90 is `1−0.140=0.860`; death F lo70 is `1/0.720≈1.39`, while hi70 is `1/0.270≈3.70`. Case median U/F are `1−0.380=0.620` and `1/0.380≈2.63`; death medians are `1−0.480=0.520` and `1/0.480≈2.08`. This table traces every numerical CSV entry to its elicited knots and transformations.

## Illustrative corrected totals, conditional on later reports

Let A be the reported anchor and B later confirmations attributable to events through the anchor. Ignoring unresolved revisions/event-date misalignment, `R=(A+B)/T`, hence `T=(A+B)/R`. This task does not estimate B. The following A/R values set B=0 only to show scale; they are not full delay-adjusted estimates. Late confirmations would add B/R. Deaths after the anchor never enter this death target.

| Metric | Illustrative median A/R | Illustrative central 90% A/R |
|---|---|---|
| Cases | `9,964/0.380 = 996,400/38 ≈ 26,221.05` | `9,964/0.700 = 99,640/7 ≈ 14,234.29` to `9,964/0.140 = 996,400/14 ≈ 71,171.43` |
| Deaths | `4,841/0.480 = 484,100/48 ≈ 10,085.42` | `4,841/0.820 = 484,100/82 ≈ 5,903.66` to `4,841/0.180 = 484,100/18 ≈ 26,894.44` |

Hand division checks: `38×26,221=996,398`, remainder 2; `7×14,234=99,638`, remainder 2; `14×71,171=996,394`, remainder 6. For deaths, `48×10,085=484,080`, remainder 20; `82×5,903=484,046`, remainder 54; `18×26,894=484,092`, remainder 8. The remainders divided by their denominators give the displayed fractional parts. These are separate marginal intervals, not paired case/death scenarios.

## Manual self-check

Output is `forecasts/underreporting/2026-10-27.csv`; reasoning is `reasoning/2026-10-27_underreporting.md`. Discovery found no same-date output, so no version suffix was needed. The CSV has six data rows, exactly two metrics times three quantities, and the exact requested 24-column header. Every row is labelled 2026-10-27, 2026-10-24, DRC; there are no horizon or days-from-anchor columns. Rates have three decimal places and factors two.

Manual inspection against the full table confirms every displayed R lies in (0,1] (0.140–0.820), every U in [0,1) (0.180–0.860), and every F is at least one (1.22–7.14). Completed distribution supports also satisfy the domains. Each of the six rows is ordered `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. Every U/F median and bound is the complement/reciprocal of its corresponding reversed R percentile, within rounding. Case/death differences are justified by event visibility, community mortality gaps and the CFR plausibility check. Every current-outbreak input figure used above traces to a listed repository file actually read; observed national counts come from the reference series, and modelled totals are explicitly labelled.

The resulting median permanently unreported shares are **62% of cases (90% interval 30–86%)** and **52% of deaths (18–82%)**. Factors are **2.63 (1.43–7.14)** and **2.08 (1.22–5.56)**. Dominant uncertainties are the model's snapshot/eventual-reporting mismatch, absent event-date/final-disposition data, changing and incomplete programme denominators, and unmeasured effects of access failures. This present-state nowcast is separate from reporting delay and from forecasts of future counts, regimes or spillover.
