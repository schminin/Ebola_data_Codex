# DRC permanent-underreporting nowcast, 3 November 2026

## Target, clock and anchor

The runtime contract sets forecast_date to **2026-11-03** and the information cutoff to **2026-11-03T00:50:55Z**. The latest eligible row in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-31**, containing **10,467 cumulative confirmed cases and 5,103 cumulative confirmed deaths**. Both metrics therefore have anchor_date 2026-10-31. The spread summary dates publication of that INSP report to November 1, and the screening log records its availability by November 2. No later national count is substituted.

For cases, the target denominator is all true DRC BDBV illnesses with symptom onset through the anchor; for deaths it is all true BDBV deaths occurring through the anchor. Reporting rate R is the fraction EVER reported as confirmed, including later reports. Permanent underreporting U=1−R and factor F=1/R exclude reporting delay. Deaths occurring after the anchor are outside this death target. The CSV contains marginal distributions of rates and factors, without horizons or forecasts of future counts, regime or spillover.

These aggregate data do not identify event dates, ultimate confirmation status or the true denominator. This is a structured subjective uncertainty distribution, not an empirically identified completeness estimate or a calibrated confidence interval. All numerical calculations, quantiles, reciprocals and checks below were done by hand. Tools were used only to discover, search, select/read source text and write/review literal results. No calculation code, internet or Git was used. Only separable population-health findings enter the analysis; no operational biological or clinical material is retained here.

## Sources actually read and evidence cutoff

Directory listings selected the cumulative summary files updated November 3 before the shared issue time, rather than the older September run-output files. Dates in the underlying report/source histories govern eligibility. November 3 access dates do not imply November 3 publication: the relevant new sources were published by November 2. External linked originals were not retrieved.

| Repository file | Population-health evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole reference for reported national case/death counts, recoveries and pending suspected-case stocks; October 10, 24, 29–31 observations. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Explicit October 31 INSP SitRep 170 fallback agrees with the CSV. Upstream component latest dates stop at October 29 and the top-level checked timestamp is stale; the combined CSV governs. |
| `data/context-summaries/context_summary.json` | October 27–31 contact follow-up, incomplete provincial reports, access barriers, strikes, unconfirmed suspected discharges in Bas-Uele, and October 29 harmonization. Latest dated weekly community-death share remains October 12–18. October 31 INSP observations have November 1 publication histories. |
| `data/context-summaries/screened_reports.json` | October 31 INSP report screened November 2; November 1 Africa CDC report present in the frozen pre-issue summary. |
| `data/npi-summaries/npi_summary.json` | October 31 national listed-contact numerator/denominator; Ituri and North Kivu burial alerts and completions; community outreach. |
| `data/spread-summaries/spread_summary.json` | National DRC entry: last confirmed-case date October 31; report publication November 1. |
| `data/pharma-summaries/pharma_summary.json` | High-level free-care access only: IMC contracting of 27 facilities in Bunia, Nizi and Rwampara associated with October 20 reporting; October 30 monitoring of free provision in Tshopo, published October 31. These do not measure national ascertainment gains. |
| `data/web_research/acceptance_summary.json` | October 29 burial-resistance accounts, October 31 Bafwasende attack accounts, local supportive testimony from Nia-Nia published November 1, and incident-manager comments published November 2. No representative acceptance prevalence. |
| `data/web_research/effectiveness_summary.json` | AP October 22: 20% of confirmed cases among known contacts, about 60% of deaths outside centres; unspecified indicator cutoff. October 31 investigation documents earlier strikes and interrupted reporting. November 2 resource promises have no demonstrated attainment. |
| `data/web_research/other_findings_summary.json` | October 31 reporting on unpaid-worker disruption and unreconciled timing/damage accounts for the Bafwasende attack; November 2 account of the October 28–30 response review. Local mortality accounts use differing time windows and do not replace the national series. |
| `data/web_research/flexible_summary.json` | October 16 outbreak-size synthesis with October 10 cutoff; October 16 joint-model uncertainty caution; August WHO scale assessment; historical BDBV CFR benchmark and July CFR-measurement caution; October 10 conditional scenario and October 31 weekly forecast. The latter forecasts eventual confirmed incidence, not permanent completeness. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json` | Inventory, dates, units, missingness and July mirror snapshot. The README's September runtime information is historical provenance, not this run's clock. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md`; `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`; `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` | Read the cohort definitions, leading subscriber-presence rows and passenger table; none supplies current DRC completeness. |
| `reasoning/2026-10-27_underreporting.md`; `prior_forecasts/underreporting/2026-10-27.csv` | Mounted prior for this exact task, assessed below rather than treated as an independent observation. |

No source dated after the issue time is used. Post-anchor publication is allowed for pre-anchor events. November 2 comments on resources or strategy do not establish delivered improvements by October 31. The community-death share is explicitly older than the anchor. Summary programme counts below are not alternative national outbreak counts.

## Signals, hand arithmetic and their interpretation

### Scale evidence and case reporting

The October 16 WHO Analytics Community of Practice beta synthesis says under-detection persists at a roughly stable level. Its highlighted joint model estimates **14,028–29,258 cumulative infections** at 90% credible coverage against **8,978 confirmed cases** at October 10. The reference series independently has 8,978 on that date. These are modelled infection totals, not observed case counts or a directly estimated permanent-reporting distribution.

Hand arithmetic gives reporting-rate analogues of `8,978/29,258 ≈ 0.306856` and `8,978/14,028 ≈ 0.640006`: `29,258×0.307=8,982.206`, while `14,028×0.640=8,977.920`. Their scale-factor analogues are approximately 3.26 and 1.56. This supports broad central case reporting in the vicinity of 0.3–0.6, with substantial uncertainty. Its snapshot counts can exclude late reports, and “infections” may not equal symptomatic illnesses. The accompanying model-development summary explicitly says ascertainment and delay assumptions are poorly informed. Ten analyses are not ten independent observations, and the beta synthesis is not an official estimate.

The older WHO August assessment put epidemic size at three to four times surveillance size: `1/4=0.250`, `1/3≈0.333333`. It supports a substantial low-reporting possibility, but is older, may include delay, and is already represented in the prior. I do not count it again as a new likelihood.

The prior centre was a compromise between an older 0.300 case-reporting centre and the newer model-range midpoint: `(0.307+0.640)/2=0.4735`; `0.5×0.300+0.5×0.4735=0.38675`, rounded conservatively to 0.380 for access gaps. That midpoint is an analyst reference, not a model median. Having re-read the scale evidence and newer surveillance evidence, I retain **0.380** as the case median. Repeating that blend with the prior would double-count the same synthesis and is not done.

The October 10 Epistorm conditional scenario projected 10,465 reported cases and 15,225 symptomatic cases by October 31. The observed reference total is only `10,467−10,465=2` above the reported-case projection. This agreement verifies only the reported-count component, not the unobserved symptomatic denominator. Its implied snapshot rate is `10,465/15,225≈0.687356`: `15,225×0.687=10,459.575`, remainder 5.425. It supports retaining a generous high-reporting tail near 0.700, rather than interpreting all published models as supporting very low completeness. It is a conditional forecast and cannot establish that 68.7% is permanent completeness. The October 31 weekly forecast has an eventual-confirmed target and supplies no true-case denominator, so receives zero numerical weight here.

### Contacts, alerts and suspected cases

On October 31, the NPI summary reports **31,621 of 36,517 listed contacts followed**, across six reporting provinces. By hand, `36,517×0.866=31,623.722`; subtract `2.722/36,517≈0.00007454` to obtain `0.86592546`, or **86.6%**. The conditional gap is `36,517−31,621=4,896`, approximately **13.4%**. The gap from the stated programme benchmark is `95.0−86.6=8.4` percentage points. Against the prior's October 24 rounded 87.1%, the change is `86.6−87.1=−0.5` points: no material improvement is established, particularly with changing participation and denominators.

Identification remains separate from following listed people. AP's October 22 finding that 20% of confirmed cases were among known contacts implies `100−20=80%` outside those lists. All those cases were nevertheless confirmed. Thus neither 13.4% nor 80% is a permanently missed-case fraction, and their product is not a valid correction. Together they favour substantial omission risk, especially among less conspicuous illness, but do not set a numerical national rate.

The context summary records all notified alerts verified on October 30 across six reporting provinces, but only **78.7% of validated suspected patients investigated**: `100−78.7=21.3%` outstanding. October 28 and 29 investigation coverage had been 98.4% and 99.0%. This variability is evidence against assuming complete reach, not a measured 21.3% permanent loss. On October 31 South Ubangi alert indicators were unavailable, North Kivu case-management data completeness was 71%, and Tshopo case-management data were not entered into the routine system. These programme denominators do not equal the true national case denominator.

The October 28–29 Bas-Uele entries additionally record suspected patients leaving care without confirmation. I use only that high-level outcome: there is no count, true-case fraction or linked ultimate disposition establishing how many remained unconfirmed forever. The fraction of suspected cases never tested cannot be estimated from these sources. This evidence strengthens the low-reporting tail without an invented count adjustment.

The reference series contains **980 suspected cases in isolation** on October 31, versus **1,008** at the prior anchor: `980−1,008=−28`. These are pending suspects of unknown true status. Direct permanent-underreporting adjustment for that stock is **zero**. Missing suspected-case and suspected-death fields are not zeros.

### Death recognition, community deaths and burials

The latest dated weekly community share located in the summaries remains **61.1% of confirmed deaths during October 12–18**, down from **67.4%** in the preceding week: `67.4−61.1=6.3` percentage points. It was already available to the prior. AP's roughly 60% outside-centres finding agrees in broad direction, with an unspecified cutoff. Neither provides a new October 31 measurement.

These community deaths are already confirmed, so their share is not the missed-death fraction. It does show that mortality capture relies heavily on community recognition, where distrust and access barriers can leave other deaths unseen. The Bas-Uele context entries describe low community-death alert reporting, reinforcing this concern without a national denominator.

For October 31, Ituri completed **66 safe burials following 91 alerts**, including ten carried over. `66/91≈0.725275`, or 72.5%; `91−66=25`, and `25/91≈0.274725`, or **27.5%**, were not completed in that reporting window. The same summary explicitly says **12 were deferred to the following day**. North Kivu completed **58 following 79 alerts**: `79−58=21`, and `21/79≈0.265823`, or **26.6%**, not completed in the window. Ituri's prior conditional gap was 28.2%, broadly similar; North Kivu's was 13.1%, lower than the new day's gap. Changing carryovers and alert composition preclude interpreting those comparisons as permanent-loss trends.

The alerts may include non-Ebola deaths and already confirmed deaths; later completion is possible. No subtraction of deferred burials from a “permanently missed” count is justified, because no such count is identified. Local accounts of burial refusal and a funeral without recommended precautions establish that unsafe-burial concerns persist, but the national share of true Ebola deaths with unsafe burials is unmeasured. Direct conversion of burial gaps to missed deaths is **zero**; their role is qualitative uncertainty about recognition outside care.

Deaths are more conspicuous than mild illness and have additional recognition opportunities. I retain a higher median death-reporting rate, **0.480**, than the case median 0.380. The advantage is `0.480−0.380=0.100`; their ratio is `0.480/0.380=24/19≈1.263158`. This is a judgment about relative event visibility, checked against CFR below, not an independent death-model estimate. Persistent community dependence prevents assuming near-complete death reporting. Substantial overlap between the separate marginal distributions reflects uncertainty in both metrics.

### Access, acceptance, harmonization and mobility

New context entries describe a Tshopo strike disrupting surveillance and contact follow-up on October 27, a Kasenyi strike preventing its October 30 report, threats against response workers, transport barriers and continuing departures from care. The October 31 news investigation adds evidence of earlier reporting interruptions in Haut-Uele and Ituri and outreach-team stoppage in Beni. These are relevant to the cumulative denominator, including events before the new anchor week. Local favourable testimony and free-care access provide offsets, but neither measures national completeness. A person already confirmed who leaves care is not a newly missed case.

Reports disagree on the timing, damage and operational status of the Bafwasende centre involved in the October 31 attack accounts. I use only the common evidence of hostility and disruption risk, not an assumed duration of lost services. Threatened stoppages are not treated as completed stoppages; promises at the response review are not delivered surveillance gains. Mild presentation, distrust, abscondment and access barriers plausibly favour missed cases, but their national prevalences and permanent-loss probabilities are unmeasured. They overlap, so I do not stack separate numerical penalties.

The context summary attributes upward death revisions to an October 29 reconciliation affecting **97% of Ituri health zones**. That is coverage of a harmonization exercise, not 97% mortality completeness, and no revision amount is supplied. Later capture supports separating delay/reconciliation from permanent omission; it cannot be used to score the prior or infer newly occurring deaths. The CSV's October 30 death cell is blank, so no one-day death increment is inferred. Metadata upstream values of 10,351 cases and 5,026 deaths are dated October 29 and match that CSV row; the explicit October 31 fallback supplies the later anchor. This is a date/provenance difference, not a reason to replace the series. Local news mortality accounts with inconsistent windows are not merged into it.

Mobility evidence is static or historical: relocations through April, subscriber cohorts through June, historical displacement and modelled roads. Subscriber days are not population counts; repeated cohort profiles, missing zones and suppressed flows are not independent ascertainment measurements. The read passenger table is not a national DRC surveillance denominator. The mobility adjustment is **zero**. It supports heterogeneous accessibility as background only, without extrapolating an October reporting rate or adding foreign-country counts.

### CFR plausibility and delay sensitivity

The apparent confirmed CFR at the anchor is `5,103/10,467`. Since `10,467×0.48=5,024.16`, the remainder is 78.84; `78.84/10,467≈0.00753224`. Thus the observed ratio is **0.48753224**, or **48.75%**. The repository's historical BDBV benchmark is **25–51%**, approximately corroborated by the CDC's 25–50% range. Historical reported CFRs also suffer selection and incomplete outcomes; this is a broad plausibility benchmark, not an exact expected true CFR.

For a comparable completed cohort, approximately `observed CFR=true CFR×R_death/R_case`. At the chosen medians, the illustrative implied true-CFR check is `0.48753224×(0.380/0.480)=0.48753224×19/24≈0.38596303`, or **38.60%**. A hand cross-check is `(5,103×19)/(10,467×24)=96,957/251,208`; `251,208×0.386=96,966.288`, so subtract `9.288/251,208≈0.00003697`. The high observed ratio is compatible with disproportionate omission of milder cases, but it does not identify absolute reporting rates.

To allow for outcome maturation, an analyst-selected sensitivity with a 10% higher observed ratio yields `0.38596303×1.10≈0.42455933`, or **42.46%**, still within the broad benchmark. The 10% is not an estimated delay correction. Recent cases may die after the anchor; such deaths are not underreported deaths at the anchor. Later reports of cases and deaths can move the ratio either way. The reference residual `10,467−5,103−2,824 recovered=2,540` is not a linked outcome cohort and receives no assumed fatality rate. No pending outcome is counted mechanically as permanently missed.

## Prior comparison and combination into one distribution per metric

The mounted prior used October 24 anchors of **9,964 cases and 4,841 deaths**, both unchanged in the current reference series. New reported increments are `10,467−9,964=503` cases and `5,103−4,841=262` deaths. Their current-total shares are approximately 4.81% and 5.13%: `10,467×0.048=502.416`, remainder 0.584; `5,103×0.051=260.253`, remainder 1.747. They mix new events, late reports and reconciliation. They do not reveal previously permanently missed events. There is no completed true-event denominator with which to validate the prior's rate distribution.

The prior apparent CFR was `4,841/9,964≈0.48584906`; the new change is `(0.48753224−0.48584906)×100≈0.168318` percentage points. This small change provides no reason for a large revision in relative ascertainment. The prior's 61.1% community share is still the latest weekly share. Listed-contact coverage is similar; daily burial gaps and new access disruptions remain concerning. The joint-model scale evidence has not been replaced by a newer identified completeness estimate. Agreement of a separate conditional forecast with the new reported total does not validate latent true totals.

I therefore retain both centres and interquartile ranges, while widening the lower reporting tail to represent the newly documented risk of more extensive cumulative omission. This is a judgmental uncertainty revision, not a measured deterioration. Specifically, lower p05 by 0.020 in each metric: cases `0.140−0.020=0.120`; deaths `0.180−0.020=0.160`. The small absolute movement avoids pretending that provincial programme gaps identify a national rate. No additional shifts are applied for each correlated access signal. Upper tails retain room for better eventual capture than contemporaneous models imply, including reports arriving late.

| Metric | p05 prior → current | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases | 0.140 → 0.120 | 0.280 | 0.380 | 0.500 | 0.700 |
| Deaths | 0.180 → 0.160 | 0.360 | 0.480 | 0.620 | 0.820 |

All knots are elicited judgments. Case p25–p75 retains a range around the compromised scale estimate; death knots reflect greater visibility but substantial unseen-community-death risk. Wide p05–p95 intervals account for model dependence, stale/community-selective observations, missing denominators and uncertainty about permanent versus delayed confirmation. These are not independently fitted distributions for U or F: each is an exact transform of its metric's single R distribution. Median factors remain 2.63 and 2.08; the high ends of their 90% intervals widen from 7.14 to 8.33 and from 5.56 to 6.25, respectively.

## Full quantile construction and hand transforms

Define an increasing piecewise-linear quantile function Q_R(p) through the current five knots above. Complete it with cases Q(0)=0.080, Q(1)=0.900, and deaths Q(0)=0.100, Q(1)=0.980. These support endpoints are explicit judgmental conventions, not observed bounds. They keep the full reporting distribution inside (0,1] and do not alter requested percentiles. For adjacent knots a,b, use `Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Hand increments for each five-percentile step are:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(0.280−0.120)/4=0.040` | `(0.360−0.160)/4=0.050` |
| p25–p50 | `(0.380−0.280)/5=0.020` | `(0.480−0.360)/5=0.024` |
| p50–p75 | `(0.500−0.380)/5=0.024` | `(0.620−0.480)/5=0.028` |
| p75–p95 | `(0.700−0.500)/4=0.050` | `(0.820−0.620)/4=0.050` |

For example, case p20=`0.120+3×0.040=0.240`; death p15=`0.160+2×0.050=0.260`; death p70=`0.480+4×0.028=0.592`. The table shows every complement and hand reciprocal. Each reciprocal is division of 1000 by the integer thousandths shown; values are rounded to nearest hundredth, with half-up rounding for `1000/320=3.125→3.13`.

| p | Case Q | 1−Q | Case 1/Q | Death Q | 1−Q | Death 1/Q |
|---:|---:|---:|---|---:|---:|---|
| 05 | 0.120 | 0.880 | `1000/120→8.33` | 0.160 | 0.840 | `1000/160→6.25` |
| 10 | 0.160 | 0.840 | `1000/160→6.25` | 0.210 | 0.790 | `1000/210→4.76` |
| 15 | 0.200 | 0.800 | `1000/200→5.00` | 0.260 | 0.740 | `1000/260→3.85` |
| 20 | 0.240 | 0.760 | `1000/240→4.17` | 0.310 | 0.690 | `1000/310→3.23` |
| 25 | 0.280 | 0.720 | `1000/280→3.57` | 0.360 | 0.640 | `1000/360→2.78` |
| 30 | 0.300 | 0.700 | `1000/300→3.33` | 0.384 | 0.616 | `1000/384→2.60` |
| 35 | 0.320 | 0.680 | `1000/320→3.13` | 0.408 | 0.592 | `1000/408→2.45` |
| 40 | 0.340 | 0.660 | `1000/340→2.94` | 0.432 | 0.568 | `1000/432→2.31` |
| 45 | 0.360 | 0.640 | `1000/360→2.78` | 0.456 | 0.544 | `1000/456→2.19` |
| 50 | 0.380 | 0.620 | `1000/380→2.63` | 0.480 | 0.520 | `1000/480→2.08` |
| 55 | 0.404 | 0.596 | `1000/404→2.48` | 0.508 | 0.492 | `1000/508→1.97` |
| 60 | 0.428 | 0.572 | `1000/428→2.34` | 0.536 | 0.464 | `1000/536→1.87` |
| 65 | 0.452 | 0.548 | `1000/452→2.21` | 0.564 | 0.436 | `1000/564→1.77` |
| 70 | 0.476 | 0.524 | `1000/476→2.10` | 0.592 | 0.408 | `1000/592→1.69` |
| 75 | 0.500 | 0.500 | `1000/500→2.00` | 0.620 | 0.380 | `1000/620→1.61` |
| 80 | 0.550 | 0.450 | `1000/550→1.82` | 0.670 | 0.330 | `1000/670→1.49` |
| 85 | 0.600 | 0.400 | `1000/600→1.67` | 0.720 | 0.280 | `1000/720→1.39` |
| 90 | 0.650 | 0.350 | `1000/650→1.54` | 0.770 | 0.230 | `1000/770→1.30` |
| 95 | 0.700 | 0.300 | `1000/700→1.43` | 0.820 | 0.180 | `1000/820→1.22` |

The CSV order lo90,lo80,...,lo10,median,hi10,...,hi90 corresponds to p05,p10,...,p45,p50,p55,...,p95. The R rows read the Q columns downward. Because `Q_U(p)=1−Q_R(1−p)` and `Q_F(p)=1/Q_R(1−p)`, the U and F rows read their table columns upward. Thus case U lo90=`1−0.700=0.300`, hi90=`1−0.120=0.880`; death F lo60=`1/0.670≈1.49`, hi60=`1/0.310≈3.23`. Medians map directly: cases U=0.620, F≈2.63; deaths U=0.520, F≈2.08. This construction traces every numeric CSV entry to a knot, interpolation, complement or reciprocal, with bounds reversed for both decreasing transforms.

## Implied corrected totals for context only

Let A denote the reported anchor and B later confirmations attributable to events through the anchor. Ignoring unresolved revisions and report-date/event-date mismatch, `R=(A+B)/T`, hence `T=(A+B)/R`. This task does not estimate B. The following A/R illustrations set B=0 for scale only; they are not complete delay-adjusted total estimates. Later reports would add B/R. Deaths occurring after the anchor never enter this death denominator.

| Metric | Illustrative median A/R | Illustrative central 90% A/R |
|---|---|---|
| Cases | `10,467/0.380=1,046,700/38≈27,544.74` | `10,467/0.700=104,670/7≈14,952.86` to `10,467/0.120=1,046,700/12=87,225.00` |
| Deaths | `5,103/0.480=510,300/48=10,631.25` | `5,103/0.820=510,300/82≈6,223.17` to `5,103/0.160=510,300/16=31,893.75` |

Hand checks: `38×27,544=1,046,672`, remainder 28; `7×14,952=104,664`, remainder 6; `12×87,225=1,046,700`. For deaths, `48×10,631=510,288`, remainder 12; `82×6,223=510,286`, remainder 14; `16×31,893=510,288`, remainder 12. Remainder divided by divisor gives each fractional part. These are separate marginal intervals, not paired case/death scenarios.

## Manual self-check

Discovery found no same-date outputs, so the files are `forecasts/underreporting/2026-11-03.csv` and `reasoning/2026-11-03_underreporting.md`, without a rerun suffix. The CSV has exactly six data rows: two metrics times three quantities. Its header exactly matches the requested 24 columns. Every row is labelled 2026-11-03, 2026-10-31, DRC; there are no horizon columns. Rates have three decimal places and factors two.

Manual inspection against the full transform table confirms every displayed reporting rate is in (0,1] (0.120–0.820), every underreporting rate in [0,1) (0.180–0.880), and every factor is at least one (1.22–8.33). The full distribution supports also obey these domains. All six rows are ordered lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90. Every median and bound uses the same metric-specific R distribution under the correct reversed complement/reciprocal transforms, within rounding. Case/death differences are justified by relative visibility, community mortality gaps and the CFR sensitivity. Every output value is traced above; all current-outbreak inputs used in the reasoning trace to the listed repository files actually read.

The resulting median permanently unreported shares are **62% of cases (90% interval 30–88%)** and **52% of deaths (18–84%)**. Median factors are **2.63 (1.43–8.33)** and **2.08 (1.22–6.25)**. Principal limitations are unobserved true/eventual denominators, model assumptions about ascertainment and delay, dated and selective community indicators, incomplete programme reporting, and unquantified effects of access failures. This is a present-state estimate of permanent non-confirmation, separate from late reporting and from any four-week forecast.
