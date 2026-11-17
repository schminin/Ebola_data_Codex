# DRC permanent-underreporting nowcast, 17 November 2026

## Target, cutoff and anchor

The runtime contract sets forecast_date to **2026-11-17** and the information cutoff to **2026-11-17T00:37:04Z**. The last eligible row of `data/processed/DRC_numerical_data_daily.csv` is **2026-11-14: 11,376 cumulative confirmed cases and 5,568 cumulative confirmed deaths**. Both metrics use this anchor_date. The spread summary identifies SitRep 184 as published November 15; the context screening log records the November 14 report by November 16. The series is the reference for national counts, not secondary news totals or model outputs.

For each metric, R is eventual confirmed reports divided by all true BDBV events in DRC through the anchor: symptom onset for cases, date of death for deaths. The permanently unreported fraction is U=1−R and the factor is F=1/R. Later reports of eligible events belong in R's numerator. Future deaths among recent cases are outside the death target. There are no forecast horizons, foreign-country estimates or count forecasts.

This is a structured subjective uncertainty distribution. Aggregate surveillance does not identify the true denominators or eventual confirmation status. The intervals describe uncertainty in cumulative reporting completeness, not sampling confidence intervals. All arithmetic below was done by hand; tools only discovered, searched, read and wrote files. No scripts or code calculated forecast values or intermediate quantities. No internet or Git was used. Only separable population-level epidemiological findings were used; operational biological and clinical material was excluded.

## Source selection and provenance

Directory discovery found cumulative summary files containing November updates, older September run-output files, one mounted prior reasoning file and one prior CSV. The cumulative summaries were selected over the older run-output files. Underlying publication dates govern eligibility, not retrieval date or stale top-level metadata. Web entries accessed November 17 are used only for underlying publications dated November 16 or earlier. Undated social anecdotes and undated newer documents are not quantitative evidence. No external originals were fetched.

| In-repository file actually read | Relevant evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | November 7 and 14 anchors, recent trajectory, recoveries and pending suspects; October 10 comparison with model synthesis. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Component latest values and SitRep 184 fallback date agree with the November 14 series; the July checked-at field is stale and is not the issue date. |
| `data/context-summaries/context_summary.json` | Contact coverage, community-death share, burial failures, missing provincial reporting, unconfirmed suspected discharges, access barriers and harmonization. |
| `data/context-summaries/screened_reports.json` | November 14 report screened November 16, before the issue time. |
| `data/spread-summaries/spread_summary.json` | November 15 publication of SitRep 184; dates of notifications are not individual onset dates. |
| `data/npi-summaries/npi_summary.json` | November 14 provincial contact numerators/denominators, North Kivu burial completions and deferrals, Bas-Uele gaps. |
| `data/pharma-summaries/pharma_summary.json` | High-level access finding only: Mambasa centre launch reported for November 12, published November 13; exact opening date unspecified. No quantified reporting-completeness gain. |
| `data/web_research/acceptance_summary.json` | Newly retrieved August 23 U-Report care-seeking perceptions and hypothetical cooperation findings; nonrepresentative, not a November trend. |
| `data/web_research/effectiveness_summary.json` | November 12–14 strike/disruption accounts and partial service restoration, plus November 13 reporting of frontline resource gaps. |
| `data/web_research/other_findings_summary.json` | November 14 announcement of direct worker payments, without evidence of implementation or resolution. |
| `data/web_research/flexible_summary.json` | November 11 WHO/Imperial/INRB model-based detection estimate through November 8; October 16 outbreak-size synthesis; August WHO scale assessment; historical BDBV CFR; November 2 qualitative uncertainty assessment. |
| `data/processed/README_bdbv2026_mobility_data.md` | Inventory, units, dates and limitations of roads, relocations, displacement, border movements and subscriber cohorts. Its September runtime reference is historical provenance. |
| `data/raw/bdbv2026_mobility_data/manifest.json` | Historical mirror provenance, not November mobility observations. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md` and `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` | Cohort-level subscriber-presence data and leading vector rows; not persons or case-ascertainment denominators. |
| `reasoning/2026-11-10_underreporting.md` and `prior_forecasts/underreporting/2026-11-10.csv` | Prior assumptions and all quantiles, used as a prior rather than independent observations. |

Numerical current-outbreak observations below trace to these sources. Model estimates, programme counts and national confirmed counts are explicitly distinguished. No claim is made that every paragraph of the large cumulative summaries was read; targeted passages supplied the listed evidence.

## Evidence and hand calculations

### Case-scale evidence: a meaningful new model estimate, with target mismatch

The flexible summary's **November 11 WHO Member State briefing**, drawing on Imperial College London, INRB and WHO, estimates **46% of infections detected, with a reported model interval of 45–48%, using data through November 8**. This is the strongest newly available numerical ascertainment signal. It favours higher case reporting than the prior median of 37%. It is not a measured fraction of symptomatic cases eventually confirmed: the summary does not establish that the infection denominator, cumulative weighting, delay treatment and confirmation definition match this task. Its narrow conditional model interval therefore cannot replace the much wider uncertainty about permanent case omission. The model also shares surveillance inputs with other evidence, so it is not an independent completeness survey.

The October 16 beta synthesis, with October 10 cutoff, reported **14,028–29,258 modelled cumulative infections** against **8,978 confirmed cases**. The October 10 series agrees at 8,978. The snapshot reporting analogues are `8,978/29,258≈.307` and `8,978/14,028≈.640`: `29,258×.307=8,982.206`; `14,028×.640=8,977.920`. These support a broad reporting scale rather than a precisely known permanent-loss fraction. The older WHO assessment of epidemic size at three to four times surveillance size corresponds to `.250–.333` reporting (`1/4`, `1/3`), but is older and has the same target-definition problem. These older findings are already represented in the prior and are not counted again as independent measurements. The November 2 qualitative CDC assessment in the flexible summary explicitly retains major uncertainty about detection and contact tracing; it supplies no additional numerical completeness estimate.

### Contacts, alerts and suspects

The latest context summary reports **83.1% contact follow-up on November 14**, versus **69.8% on November 7** in the prior. The NPI summary allows a manual cross-check of the five reporting provinces:

`4,258+14,130+2,227+723+154 = 21,492` followed;

`5,298+17,074+2,497+841+154 = 25,864` listed;

`25,864×.831=21,492.984`, so `21,492/25,864≈.830962`, or **83.1%**.

The gap is `25,864−21,492=4,372`, about **16.9%**; the reported daily improvement is `83.1−69.8=13.3` percentage points. South Ubangi data remain unavailable, while Bafwasende's earlier suspension and incomplete provincial coverage limit comparability. Listed contacts and the provincial mix changed; this is not a matched-cohort measure and does not imply a 13.3-point gain in cumulative reporting. The newer WHO weekly figure for November 1–7 is **80.6%**, down from **85.3%** (`80.6−85.3=−4.7` points), demonstrating variability rather than sustained recovery. Neither unlisted contacts nor eventual outcomes of missed follow-up are enumerated. Direction: continuing case-omission risk, with an encouraging latest-day improvement; magnitude of permanent national loss is not identified.

For November 11, **99.6% of notified alerts** were verified in reporting provinces: `100−99.6=.4%` were not verified in that window, but Haut-Uele data were missing. Its alert reporting resumed November 13. This cannot measure alerts never raised or later completion. The weekly summary gives **51.0%** of investigated suspects transferred within 24 hours on the five days with a complete cascade: `100−51=49%` fell outside that timely category. That is primarily delay, so its direct permanent-loss adjustment is **zero**.

At the anchor the series has **1,681 suspects in isolation**, versus **1,010** on November 7: `1,681−1,010=671`. Pending suspicion is neither true illness nor permanent non-confirmation; direct adjustment is zero. The context summary records suspected patients discharged without confirmation in Bas-Uele on October 28–29. This is evidence of a route to omission, but no true-case denominator or eventual status is supplied. The national fraction of suspects never tested, the illness fraction among them, the prevalence of mild illness and its reporting probability cannot be quantified. Blank fields are not zeros.

### Community deaths and burial gaps

The newest weekly community-death finding in the context summary is **66.8% of confirmed deaths occurring in the community during November 1–7**, described as unchanged from October 25–31. The prior used **64.9% for October 26–November 1**. The numerical difference is `66.8−64.9=1.9` points, but these overlapping, differently bounded weeks are not a clean trend. All these deaths were already confirmed: **66.8% is not the missed-death fraction**. It shows how dependent mortality capture is on community notification.

WHO summary burial refusals increased from **75 during October 23–29 to 113 during October 30–November 5**: `113−75=38`; `38/75≈.5067`, or **50.7%** more refusals. There is no denominator of all requested burials, and later acceptance is unknown. On November 13, the context summary gives a **20% Ituri burial-failure rate**, combining refusals and service constraints. The NPI summary reports **53 North Kivu burials completed and 20 deferred on November 14**; explicitly deferred burials are delay evidence, not permanent losses. Bas-Uele's dedicated teams performed none and did not manage **four reported community deaths** that day. These programme counts are not four additional confirmed or true Ebola deaths.

At the high level, the November 14 Tshopo summary reports deaths left without diagnostic ascertainment, and the November 12–14 Haut-Uele accounts describe persistent resistance affecting death ascertainment. The November 12 Bas-Uele finding also demonstrates that a burial failure can coexist with ascertainment activity; the two outcomes must not be equated. No national unsafe-burial share or death-completeness denominator is available. Net direction is substantial missed-death risk with a broad lower-reporting tail; no burial fraction is mechanically converted into permanently missing deaths.

### Care seeking, service access, reconciliation and mobility

The effectiveness summary dates the Komanda–Yedi strike to November 12, with no confirmed resumption. Butembo-area disruption also began November 12; reporting on November 14 describes minimum service at **50% staffing** agreed the previous day, not a resolved strike. News accounts of unpaid workers and resource gaps largely relay the same underlying MSF assessment, not independent measurements. These findings support omission risk but cannot quantify its national cumulative effect. The Mambasa centre-launch report is a favourable access offset without a measured uptake or confirmation gain. The payment announcement in the other-findings summary establishes neither payment nor restored coverage.

The acceptance summary's August 23 U-Report care-seeking poll has **10,181 answers**, of which **5,857** felt safe and **2,774+914+636=4,324** expressed doubts, feeling unsafe, or uncertainty. `4,324/10,181≈.4247` because `10,181×.425=4,327.925`, about **42.5%**. This self-selected perception measure is not a population care-avoidance fraction and is not new November behaviour. Hypothetical willingness to cooperate also cannot supply actual reporting probabilities. It supports keeping distrust in the uncertainty assessment, with no separate numeric penalty.

Abscondment has uncertain confirmation status in some accounts; a person already confirmed remains a reported case. The report of a returned patient further illustrates possible recovery of follow-up gaps. Neither abscondment nor a daily missed contact is automatically permanent loss.

The October 29 harmonization covered **97% of Ituri health zones** and raised cumulative reported deaths, without a revision amount. This is coverage of reconciliation, not 97% completeness. Revisions and resumed provincial reporting can recover previously missing records and must not be counted as permanent omission. The series and latest metadata agree on the anchor. The context's inconsistent November 13 North Kivu occupancy presentation is not used numerically; neither such programme discrepancies nor differently scoped news totals override the series.

The mobility inventory's latest relocation observations end in April and subscriber-cohort follow-up ends June 8; road data are static and displacement coverage is historical and partial. The read subscriber vector contains presence days, not population totals. Suppressed/missing destinations, repeated cohort profiles and incomplete coverage preclude converting mobility into November completeness. Direct numerical adjustment is zero. Mobility supports heterogeneous-access uncertainty only; no foreign counts or spillover model enters this estimate.

### CFR plausibility, allowing for unresolved outcomes and late reports

The anchor confirmed CFR is `5,568/11,376 = 116/237`. Since `237×.490=116.130`, subtract `.130/237≈.000548523`: CFR≈**.489451477**, or **48.95%**. The historical BDBV range in the flexible summary is **25–51%**, corroborated there by **25–50%** for earlier outbreaks. These are historical reported CFRs with their own selection and incomplete outcomes, not a fixed expected true CFR. The present apparent CFR is near their upper end, supporting preferential omission of milder cases but not proving it.

For comparable completed cohorts, approximately `observed CFR = true CFR × R_death/R_case`. At the chosen medians, the implied plausibility ratio is

`(116/237)×(.410/.470) = 4,756/11,139 ≈ .4269683`, or **42.70%**.

Hand check: `11,139×.427=4,756.353`, so subtract `.353/11,139≈.0000317`. A judgmental sensitivity allowing the apparent ratio to mature upward by 10% gives `.4269683×1.10≈.4696651`, or **46.97%**, still inside the broad historical range. This is a sensitivity, not an estimated delay correction. Late case and death reports can move the ratio in either direction; deaths yet to occur are outside the anchor death denominator. The series residual `11,376−5,568−3,083 recovered=2,725` is not a linked unresolved cohort and receives no assumed fatality rate. There is insufficient event-linked information to identify a formal outcome-delay adjustment.

## Prior comparison and combination into one distribution per metric

The mounted November 10 nowcast used November 7 anchors of **10,920 cases and 5,323 deaths**, with reporting medians **.370 and .470**. Current increments are `11,376−10,920=456` and `5,568−5,323=245`, approximately **4.01%** and **4.40%** of current reported totals: `456/11,376=19/474≈.040084`; `245/5,568≈.044001`. These increments mix new events, late reports and reconciliation. They cannot score the prior permanent-loss distribution because the true and eventual-confirmed denominators remain unobserved. Prior CFR was `5,323/10,920≈.4874542`; its change is `(.4894515−.4874542)×100≈.19973` percentage points. This small movement does not independently identify ascertainment.

**Case median judgment:** give the new .460 detection estimate and prior .370 median equal influence on the elicited centre: `(.370+.460)/2=.415`. Apply one combined **−.005** judgmental offset for persistent access/confirmation gaps and target ambiguity: `.415−.005=.410`. Equal weighting and the half-point offset are subjective choices, not fitted coefficients or a mixture-distribution calculation. The latest contact improvement supports accepting some upward revision; persistent strikes, unconfirmed suspects and uncertain infection-versus-case definitions prevent adopting .460 directly. These correlated signals are combined once, not added as separate numerical penalties. The net change is **+.040** at all case quantiles, preserving uncertainty width. It is an update in belief about cumulative completeness, not evidence of a four-point real-world improvement during one week.

**Death median judgment:** retain **.470**, with no shift in quantiles. The new infection model does not identify death completeness. Improved contact coverage and some restored access offset continuing community ascertainment failures and burial refusal evidence; none is strong enough to establish a cumulative death-completeness change. The old width is retained rather than narrowed or repeatedly penalized for correlated persistent problems.

Deaths are generally more visible than mild illness, with additional community notification opportunities. This supports death reporting higher by `.470−.410=.060` at the median, or `.470/.410=47/41≈1.1463` times case reporting. The advantage is judgmental and now smaller than the prior's .100 because the new numerical evidence concerns infections rather than deaths. Deaths remain substantially missed because community notification is fragile. Marginal intervals overlap widely; no matched case/death extreme-tail scenario is asserted.

| Metric | p05 prior → current | p25 prior → current | p50 prior → current | p75 prior → current | p95 prior → current |
|---|---|---|---|---|---|
| Cases | .110 → .150 | .270 → .310 | .370 → .410 | .490 → .530 | .690 → .730 |
| Deaths | .150 → .150 | .350 → .350 | .470 → .470 | .610 → .610 | .810 → .810 |

The case interquartile interval brackets the new model centre while retaining older low-detection possibilities. The 90% interval remains much wider than the model's 45–48% because of target mismatch, model dependence, cumulative heterogeneity and unknown permanent versus late loss. Mortality uncertainty is at least as broad because there is no comparable current mortality-completeness estimate. The shifts and support limits below are elicitation conventions, not data-derived bounds. Holding the prior case centre or moving closer to .460 would also be defensible within these intervals.

## Full quantile specification and all transforms

Define each R distribution by an increasing piecewise-linear quantile function through the five current knots above. Set case support endpoints `Q(0)=.110, Q(1)=.930` and death endpoints `Q(0)=.090, Q(1)=.970`. These define valid distributions entirely inside (0,1]. Between knots a and b,

`Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Hand increments per five percentile points:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(.310−.150)/4=.040` | `(.350−.150)/4=.050` |
| p25–p50 | `(.410−.310)/5=.020` | `(.470−.350)/5=.024` |
| p50–p75 | `(.530−.410)/5=.024` | `(.610−.470)/5=.028` |
| p75–p95 | `(.730−.530)/4=.050` | `(.810−.610)/4=.050` |

Examples: case p20=`.150+3×.040=.270`; case p65=`.410+3×.024=.482`; death p40=`.350+3×.024=.422`. The complete table supplies every complement and reciprocal, calculated manually. Reciprocals divide 1000 by the integer thousandths and round to two decimals; rates are exact to three decimals here.

| p | Case Q | 1−Q | Case reciprocal | Death Q | 1−Q | Death reciprocal |
|---:|---:|---:|---|---:|---:|---|
| 05 | .150 | .850 | `1000/150→6.67` | .150 | .850 | `1000/150→6.67` |
| 10 | .190 | .810 | `1000/190→5.26` | .200 | .800 | `1000/200→5.00` |
| 15 | .230 | .770 | `1000/230→4.35` | .250 | .750 | `1000/250→4.00` |
| 20 | .270 | .730 | `1000/270→3.70` | .300 | .700 | `1000/300→3.33` |
| 25 | .310 | .690 | `1000/310→3.23` | .350 | .650 | `1000/350→2.86` |
| 30 | .330 | .670 | `1000/330→3.03` | .374 | .626 | `1000/374→2.67` |
| 35 | .350 | .650 | `1000/350→2.86` | .398 | .602 | `1000/398→2.51` |
| 40 | .370 | .630 | `1000/370→2.70` | .422 | .578 | `1000/422→2.37` |
| 45 | .390 | .610 | `1000/390→2.56` | .446 | .554 | `1000/446→2.24` |
| 50 | .410 | .590 | `1000/410→2.44` | .470 | .530 | `1000/470→2.13` |
| 55 | .434 | .566 | `1000/434→2.30` | .498 | .502 | `1000/498→2.01` |
| 60 | .458 | .542 | `1000/458→2.18` | .526 | .474 | `1000/526→1.90` |
| 65 | .482 | .518 | `1000/482→2.07` | .554 | .446 | `1000/554→1.81` |
| 70 | .506 | .494 | `1000/506→1.98` | .582 | .418 | `1000/582→1.72` |
| 75 | .530 | .470 | `1000/530→1.89` | .610 | .390 | `1000/610→1.64` |
| 80 | .580 | .420 | `1000/580→1.72` | .660 | .340 | `1000/660→1.52` |
| 85 | .630 | .370 | `1000/630→1.59` | .710 | .290 | `1000/710→1.41` |
| 90 | .680 | .320 | `1000/680→1.47` | .760 | .240 | `1000/760→1.32` |
| 95 | .730 | .270 | `1000/730→1.37` | .810 | .190 | `1000/810→1.23` |

CSV order `lo90,lo80,...,lo10,median,hi10,...,hi90` means p05,p10,...,p45,p50,p55,...,p95. For R, read Q downwards. Since both transforms decrease, `Q_U(p)=1−Q_R(1−p)` and `Q_F(p)=1/Q_R(1−p)`: read the complement and reciprocal columns upwards. Thus case U lo90=`1−.730=.270`, hi90=`1−.150=.850`; case F lo30=`1/.482≈2.07`, hi30=`1/.350≈2.86`. Death F lo60=`1/.660≈1.52`, hi60=`1/.300≈3.33`. Medians map directly. These rules and the table trace every numeric CSV quantile to a single distribution for its metric.

Median case factor changes from **2.70 to 2.44**, its 90% interval from **1.45–9.09 to 1.37–6.67**. Death factor remains **2.13 (1.23–6.67)**. The permanently unreported shares are **59.0% of cases (90% interval 27.0–85.0%)** and **53.0% of deaths (19.0–85.0%)**.

## Implied corrected totals for context only

If A is the reported anchor and B is later reporting of events through the anchor, then, ignoring revisions and aggregate event-date mismatch, `R=(A+B)/T`, so `T=(A+B)/R`. This task does not estimate B. The following scale illustrations set B=0; they are not complete delay-adjusted totals. Additional eligible reports would add B/R, while deaths occurring after the anchor are excluded.

| Metric | Median A/R | Central 90% A/R illustration |
|---|---|---|
| Cases | `11,376/.410=1,137,600/41≈27,746.34` | `1,137,600/73≈15,583.56` to `1,137,600/15=75,840` |
| Deaths | `5,568/.470=556,800/47≈11,846.81` | `556,800/81≈6,874.07` to `556,800/15=37,120` |

Manual remainders: `41×27,746=1,137,586`, remainder 14; `73×15,583=1,137,559`, remainder 41; `15×75,840=1,137,600`. For deaths, `47×11,846=556,762`, remainder 38; `81×6,874=556,794`, remainder 6; `15×37,120=556,800`. Divide remainders by their divisors for fractional parts. These are marginal scale intervals, not paired case/death scenarios or joint totals.

## Manual self-check

No same-date output files were found, so unsuffixed paths are used. Manual review confirms **six data rows**, the exact requested **24-column header**, DRC throughout, forecast date November 17 and anchor date November 14, with no horizon columns. Rates use three decimals and factors two.

Every reported R is in (0,1] (range .150–.810), U in [0,1) (.190–.850), and F≥1 (1.23–6.67). Full support endpoints also satisfy the domains. All six rows are ordered `lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90`. Every median and bound uses the same underlying metric distribution with the proper reversed-bound complement or reciprocal, within rounding; the full calculation table permits a cell-by-cell check. Case/death differences rest on differential visibility, current case-model evidence, community mortality dependence and the CFR sensitivity. Every CSV value traces to the elicitation, knots, interpolation and transformation table; all current-outbreak input figures trace to the repository sources read above.

The main limitations are unidentified true/eventual-report denominators, infection-versus-case target mismatch, dependence and conditional uncertainty of model estimates, selective programme coverage, overlapping access indicators, and imperfect separation of outcome delay from reporting delay and permanent omission. This is a present-state nowcast of events never confirmed, distinct from the late-reporting task and from a four-week forecast.
