# DRC permanent-underreporting nowcast — 10 November 2026

## Target and anchor

The pipeline runtime contract sets forecast_date **2026-11-10** and the information cutoff **2026-11-10T06:09:12Z**. The latest eligible national series row is **2026-11-07**, with **10,920 cumulative confirmed cases and 5,323 cumulative confirmed deaths** in `data/processed/DRC_numerical_data_daily.csv`. Both metrics use that anchor_date. The spread summary identifies INSP SitRep 177 as published November 8; the screening log records it by November 9. Publication after the anchor but before issue is eligible.

For cases, R is eventual confirmed reports divided by all true symptomatic BDBV cases with onset through the anchor in DRC. For deaths, R is eventual confirmed death reports divided by all true BDBV deaths occurring through the anchor. U=1−R is the permanently unreported fraction, and F=1/R is the underreporting factor. Reports arriving later belong in the numerator of R. Deaths that have not yet occurred do not belong in the death denominator. These are marginal present-state distributions, with no forecast horizons or future count projections.

The aggregate repository does not identify true event denominators or ultimate confirmation status. These are structured subjective uncertainty distributions, not fitted completeness estimates or calibrated frequentist confidence intervals. Every calculation below was performed by hand. Tools were used to list, search, read, and write literal text; no calculation scripts, internet, or Git were used. Only separable population-health findings were retained; operational biological and clinical content was excluded.

## Sources and eligibility

Directory listings selected the cumulative summaries updated November 9, instead of the September run-output files. Web summaries were updated November 10 at 06:02 and 06:08, before issue. Underlying publication dates govern use; file modification or access alone does not establish publication. Undated social posts were not used numerically. No linked external originals were fetched.

| File actually read | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole national count reference; October 10 and 31 and November 7 rows, including pending suspects and recoveries. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Explicit November 7 SitRep 177 fallback agrees with the series. Component entries end November 6; top-level July timestamp is stale. |
| `data/context-summaries/context_summary.json` | November 6–7 contact gaps, alert gaps, resistance, insecurity, incomplete provincial reporting; WHO week October 26–November 1 community deaths; earlier unconfirmed suspected discharges and October 29 harmonization. |
| `data/context-summaries/screened_reports.json` | November 7 INSP report screened November 9. |
| `data/spread-summaries/spread_summary.json` | National notification date November 7 and publication November 8; notification dates are not individual onset dates. |
| `data/npi-summaries/npi_summary.json` | November 7 provincial contact numerators and denominators; latest available North Kivu burial counts and weekly completion. |
| `data/pharma-summaries/pharma_summary.json` | High-level access only: November 4 free-care supply coverage in six Ituri zones, published November 5. No quantified ascertainment gain. |
| `data/web_research/acceptance_summary.json` | Dated November 7 accounts of burial-related resistance and intimidation. These are local incidents, not national acceptance prevalence. |
| `data/web_research/effectiveness_summary.json` | November 8–9 reports of November 6 response interruption; November 3–5 reports of Beni capacity pressure; November 7 account of unmet access in Lwemba; October 22 AP known-contact statistic. |
| `data/web_research/other_findings_summary.json` | November 3–4 ambiguity about Beni suspected versus confirmed census, and unreconciled national/regional scope and cutoff differences in news totals. |
| `data/web_research/flexible_summary.json` | October 16 outbreak-size synthesis and joint-model caveats; August WHO scale assessment; October 10 conditional scenario; historical BDBV CFR benchmark. Latest additions concerning environmental/food-security context provide no reporting denominator. |
| `data/processed/README_bdbv2026_mobility_data.md` | Inventory, dated coverage, missingness and units for all mobility datasets. Its September runtime reference is historical provenance, not this run's clock. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md` and `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` | Cohort definitions and leading subscriber-presence rows; not current population counts or reporting-completeness data. |
| `reasoning/2026-11-03_underreporting.md` and `prior_forecasts/underreporting/2026-11-03.csv` | Mounted prior, its rationale and full quantiles; assessed as a prior rather than independent evidence. |

Relevant context report histories date the November 7 observations to November 8 and the WHO weekly summary to November 1. Later news publications through November 9 describe pre-anchor disruptions. None establishes surveillance improvement after issue. The mobility mirror is historical: relocations through April, cohorts through June and earlier displacement data; no newer November mobility observation was found.

## Signals and hand calculations

### Overall case scale

The October 16 WHO Analytics Community of Practice beta synthesis, with October 10 cutoff, gives a highlighted joint-model interval of **14,028–29,258 infections** against **8,978 confirmed cases**, the latter agreeing with the reference series. The ratio analogues are `8,978/29,258≈0.307` and `8,978/14,028≈0.640`: `29,258×0.307=8,982.206`, whereas `14,028×0.640=8,977.920`. They suggest a broad scale around one-third to two-thirds reported. They do not directly estimate this target: infections may differ from symptomatic cases, and snapshot under-detection can include late reports. The accompanying October 16 model summary explicitly describes poorly informed ascertainment and delay assumptions. The ten analyses are dependent and are not ten independent measurements.

The older August WHO assessment placed epidemic size at three to four times surveillance size, corresponding to `1/4=0.250` to `1/3≈0.333`. It supports the lower-reporting possibilities, with substantial age and target-definition limitations. The prior's centre of 0.380 lay between that older scale and the newer interval midpoint: `(0.307+0.640)/2=0.4735`; `0.5×0.300+0.5×0.4735=0.38675`, rounded down to 0.380 for access concerns. This is an elicitation history, not a statistically justified model average. I retain its broad scale, then make the small new-evidence adjustment below; I do not reapply the blend and double-count its sources.

The October 10 Epistorm conditional scenario projected 10,465 reported and 15,225 symptomatic cases by October 31. The reference series has 10,467 reported cases then, just `10,467−10,465=2` higher. Its snapshot reporting analogue is `10,465/15,225≈0.687`, since `15,225×0.687=10,459.575`. This supports room for higher reporting in the upper tail; agreement of reported totals does not validate the unobserved symptomatic total or permanent completeness. No newer directly identified completeness estimate was located.

### Contacts, alerts and suspected cases

For November 7, the context summary gives **69.8%** listed-contact follow-up, with missing South Ubangi data and exclusion of Bafwasende because insecurity stopped activities. Its key-messages comparison with the preceding day contains an editorial query; I use the contact table/narrative and provincial counts instead. The five reported provincial counts in the NPI summary give a hand cross-check:

`8,630+11,931+1,821+628+266=23,276` followed;

`10,416+19,138+2,250+1,275+267=33,346` listed;

`33,346×0.698=23,275.508`, so `23,276/33,346≈0.698015`, rounding to **69.8%**. The conditional gap is `33,346−23,276=10,070`, about **30.2%**, versus the prior's rounded 13.4% gap. Follow-up changed `69.8−86.6=−16.8` percentage points relative to October 31. Denominators and reporting coverage changed, so this is not a matched-population trend or a 16.8-point change in permanent reporting. The November 6 reported rate was 75.4%; the sequence nevertheless supports concern about current reach.

Identification of contacts is also incomplete. AP on October 22 reported only **20% of confirmed cases** among known contacts, implying `100−20=80%` outside those lists, with an unspecified indicator cutoff. Those cases were confirmed despite being outside contact lists. Neither 80% nor the 30.2% daily follow-up gap measures permanently missed illness; multiplying these percentages would be invalid. Their rough implication is substantial case omission risk, concentrated in less visible illness and inaccessible areas, but an unidentifiable numerical national loss.

For November 6, **92.3%** of notified alerts were verified: `100−92.3=7.7%` not verified in that reporting window. The narrative says all validated suspected patients were investigated. These conditional indicators exclude alerts never raised and do not establish eventual confirmation. The WHO weekly summary reports **53.1%** of investigated suspected patients transferred within 24 hours, leaving `100−53.1=46.9%` outside that timely category. That is primarily a delay indicator and receives **zero direct permanent-loss adjustment**.

The context summary also records October 28–29 suspected discharges in Bas-Uele without confirmation. Only that high-level ascertainment outcome is used. There is no count linked to true illness and eventual disposition, so the share of true cases among suspects never tested cannot be estimated. The reference series has **1,010 suspected cases in isolation** at the anchor, versus **980** at the prior anchor: `1,010−980=30`. This pending stock is not an estimate of true cases or of permanent losses; its direct adjustment is zero. Blank suspect fields are not zeros.

### Community mortality and burial gaps

The newly available weekly evidence in the current summaries places **64.9% of confirmed deaths in the community during October 26–November 1**, versus **64.3%** the preceding week: `64.9−64.3=0.6` percentage points. The prior used the older October 12–18 figure of 61.1%; `64.9−61.1=3.8` points is a comparison across different weeks, not an inferred continuous trend. These deaths were already confirmed. The share is not a missed-death fraction, but shows that mortality capture depends heavily on community recognition. The context summary explicitly reports weak Tshopo death-alert notification on November 6.

The NPI summary reports **407 of 510 requested burials completed in North Kivu during October 26–November 1**. Hand calculation: `510−407=103`; `407/510≈0.798039` and `103/510≈0.201961`, or **20.2% not completed in the window**. The later November 4 observation is **71 completed following 100 alerts**, including **25 carried over**: `100−71=29`, or **29%** not completed in that window. November 5 lists **64 completions** without a corresponding denominator in the read passage, so no new completion rate is inferred. These are programme counts, not alternative national outbreak counts.

Carryover, later completion, non-Ebola deaths and already confirmed deaths prevent translating these gaps into never-confirmed deaths. Nor do they measure the national unsafe-burial share. Dated November 7 acceptance accounts describe burial-related resistance and intimidation of volunteers, supporting the direction of risk but supplying no prevalence. Direct numerical conversion of burial gaps to permanent missed deaths is zero; they support a broad lower-reporting tail and the modest combined adjustment.

Deaths are generally more conspicuous than mild illness and have additional community recognition opportunities. I judge death reporting higher than case reporting by **0.100** at the median: `0.470−0.370=0.100`; `0.470/0.370=47/37≈1.2703`. This advantage is not measured by a death-completeness study. Heavy dependence on community notification, weak alerts and resistance argue against near-complete mortality capture. The case and death marginal intervals overlap substantially.

### Access, harmonization, mobility and missing signals

November 8–9 news summaries relay the same WHO account of violence displacing monitored contacts and interrupting response work on November 6; they are one account, not independent corroborating observations. INSP records people fleeing observation during the November 5–6 attack, without a resumption date. November 3–5 Beni capacity-pressure reports and the November 7 Lwemba access account add concern, but unmeasured duration and confirmation status prohibit assigning extra unreported counts. Existing confirmed patients who leave care remain reported cases. Tshopo resistance and threats, missing provincial reports, and known strike interruptions support both case and death omission risk. Mild-presentation prevalence and its reporting probability are not quantified.

The pharma summary's November 4 free-care access support in six Ituri zones is a favourable offset, but supplies no national uptake or ascertainment gain. No clinical or biological implementation detail is used. These access signals overlap with contact and death-alert gaps; I combine them once rather than stack penalties.

The October 29 harmonization covered **97% of Ituri health zones**, with upward death revisions but no revision amount. That is exercise coverage, not death-reporting completeness. The current series also fills the October 30 death cell at **5,058**, which the prior reasoning had described as blank. The October 31 anchor remains 10,467/5,103. These demonstrate revision and delayed reconciliation, not newly identified permanent losses. Metadata component totals of 10,878/5,302 are explicitly November 6; the November 7 fallback and series agree at the later anchor. News summaries flag mixed regional/national scopes, unspecified cutoffs, and ambiguous suspected/confirmed Beni census figures; none replaces the national series.

Mobility data are historical/static and selectively observed. The read cohort vector contains subscriber presence days, not persons or true-case denominators; repeated profiles and missing/suppressed zones are not independent reporting measurements. The described road and displacement data cannot measure November service reach or permanent non-confirmation. Their direct numerical adjustment is zero. They support only the background possibility of heterogeneous access. No foreign counts enter this nowcast.

### CFR check, with outcome and reporting-delay uncertainty

At the anchor, apparent confirmed CFR is `5,323/10,920`. Since `10,920×0.4875=5,323.5`, subtract `0.5/10,920≈0.00004579`: CFR≈**0.48745421**, or **48.75%**. The flexible summary's historical BDBV benchmark is **25–51%**, with a corroborating 25–50% range. Historical reported CFRs themselves reflect selection and incomplete outcomes, so this is a broad benchmark, not a fixed expected true CFR.

For approximately comparable completed cohorts, `observed CFR≈true CFR×R_death/R_case`. At the chosen medians the plausibility calculation is

`(5,323/10,920)×(0.370/0.470)=196,951/513,240≈0.38374055`, or **38.37%**.

Hand check: `513,240×0.384=197,084.16`; subtract `133.16/513,240≈0.00025945`. Thus elevated observed CFR is compatible with preferential omission of milder cases, while it cannot identify the absolute reporting rates.

An explicitly judgmental sensitivity allowing the observed ratio to mature upward by 10% gives `0.38374055×1.10≈0.42211461`, or **42.21%**, still within the benchmark. This is not an estimated delay multiplier. Late case and death reports can move CFR in either direction, and future deaths among recent cases are outside the anchor death target. The residual `10,920−5,323−2,940 recovered=2,657` is not a linked unresolved cohort; it receives no assumed fatality rate or permanent-loss correction. There is insufficient event-linked information for a formal outcome-delay adjustment.

## Prior comparison and combined distribution

The November 3 prior used October 31 anchors of 10,467 cases and 5,103 deaths. Added reported totals are `10,920−10,467=453` cases and `5,323−5,103=220` deaths. They represent approximately **4.15%** and **4.13%** of the current totals: `453/10,920≈0.04148`; `220/5,323≈0.04133`. These increments mix recent events, late reports and revisions; they cannot validate permanent-underreporting rates. Prior CFR was `5,103/10,467≈0.48753224`; the new change is `(0.48745421−0.48753224)×100≈−0.007803` percentage points, essentially stable. There is no observed true denominator with which to score the prior distribution.

The new contact deterioration, newer high community-death share, weak death alerts, interruption and access evidence support slightly worse eventual completeness than the prior. They do not justify mapping one week's process deterioration onto the entire cumulative outbreak. Most reported accumulation predates the new week, some missed follow-up will be recovered, local supportive access measures continue, and the scale evidence has not been replaced.

I therefore apply **one combined judgmental shift of −0.010 to every reporting-rate quantile for each metric**, including support endpoints. This is a one-percentage-point change in completeness, not a measured effect or a sum of independently estimated mechanisms. Holding the prior fixed would also be defensible within this uncertainty. The shift is deliberately small compared with the 16.8-point conditional follow-up decline and the existing wide cumulative uncertainty. No additional independent numerical penalties are applied for CFR, burial gaps, suspects, mobility or correlated access accounts.

| Metric | p05 prior → current | p25 prior → current | p50 prior → current | p75 prior → current | p95 prior → current |
|---|---|---|---|---|---|
| Cases | .120 → .110 | .280 → .270 | .380 → .370 | .500 → .490 | .700 → .690 |
| Deaths | .160 → .150 | .360 → .350 | .480 → .470 | .620 → .610 | .820 → .810 |

Case p25–p75 spans the elicited scale from model and access evidence. Death p25–p75 reflects greater visibility but potentially substantial unseen community mortality. The broad tails account for stale/selective indicators, latent true denominators, model dependence, and uncertainty separating permanent omission from delay. Their widths are retained, not narrowed on the strength of one week's data. Median factors move from 2.63 to **2.70** for cases and 2.08 to **2.13** for deaths; their 90% intervals move from 1.43–8.33 to **1.45–9.09**, and 1.22–6.25 to **1.23–6.67**.

## Complete quantile construction and transforms

For each metric define one increasing piecewise-linear quantile function Q_R through the five current knots above. Complete the distribution with cases Q(0)=0.070 and Q(1)=0.890, and deaths Q(0)=0.090 and Q(1)=0.970. These endpoints are judgmental support conventions, not measured physical limits. The whole support is within (0,1]. For adjacent knots a,b, `Q(p)=Q(a)+(p−a)/(b−a)×[Q(b)−Q(a)]`.

Hand increments per five percentile points:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(.270−.110)/4=.040` | `(.350−.150)/4=.050` |
| p25–p50 | `(.370−.270)/5=.020` | `(.470−.350)/5=.024` |
| p50–p75 | `(.490−.370)/5=.024` | `(.610−.470)/5=.028` |
| p75–p95 | `(.690−.490)/4=.050` | `(.810−.610)/4=.050` |

For example case p20=`.110+3×.040=.230`; death p40=`.350+3×.024=.422`; death p70=`.470+4×.028=.582`. The table supplies every complement and reciprocal, calculated by hand. Dividing 1000 by integer thousandths gives factors rounded to the nearest hundredth; rates are exact at the displayed three decimals.

| p | Case Q | 1−Q | Case 1/Q calculation | Death Q | 1−Q | Death 1/Q calculation |
|---:|---:|---:|---|---:|---:|---|
| 05 | .110 | .890 | `1000/110→9.09` | .150 | .850 | `1000/150→6.67` |
| 10 | .150 | .850 | `1000/150→6.67` | .200 | .800 | `1000/200→5.00` |
| 15 | .190 | .810 | `1000/190→5.26` | .250 | .750 | `1000/250→4.00` |
| 20 | .230 | .770 | `1000/230→4.35` | .300 | .700 | `1000/300→3.33` |
| 25 | .270 | .730 | `1000/270→3.70` | .350 | .650 | `1000/350→2.86` |
| 30 | .290 | .710 | `1000/290→3.45` | .374 | .626 | `1000/374→2.67` |
| 35 | .310 | .690 | `1000/310→3.23` | .398 | .602 | `1000/398→2.51` |
| 40 | .330 | .670 | `1000/330→3.03` | .422 | .578 | `1000/422→2.37` |
| 45 | .350 | .650 | `1000/350→2.86` | .446 | .554 | `1000/446→2.24` |
| 50 | .370 | .630 | `1000/370→2.70` | .470 | .530 | `1000/470→2.13` |
| 55 | .394 | .606 | `1000/394→2.54` | .498 | .502 | `1000/498→2.01` |
| 60 | .418 | .582 | `1000/418→2.39` | .526 | .474 | `1000/526→1.90` |
| 65 | .442 | .558 | `1000/442→2.26` | .554 | .446 | `1000/554→1.81` |
| 70 | .466 | .534 | `1000/466→2.15` | .582 | .418 | `1000/582→1.72` |
| 75 | .490 | .510 | `1000/490→2.04` | .610 | .390 | `1000/610→1.64` |
| 80 | .540 | .460 | `1000/540→1.85` | .660 | .340 | `1000/660→1.52` |
| 85 | .590 | .410 | `1000/590→1.69` | .710 | .290 | `1000/710→1.41` |
| 90 | .640 | .360 | `1000/640→1.56` | .760 | .240 | `1000/760→1.32` |
| 95 | .690 | .310 | `1000/690→1.45` | .810 | .190 | `1000/810→1.23` |

CSV lo90,lo80,...,lo10,median,hi10,...,hi90 corresponds to p05,p10,...,p45,p50,p55,...,p95. Read the Q columns downward for R. Both transforms are decreasing: `Q_U(p)=1−Q_R(1−p)` and `Q_F(p)=1/Q_R(1−p)`. Therefore read the complement and reciprocal columns upward for U and F. Examples: case U lo90=`1−.690=.310`, hi90=`1−.110=.890`; death F lo60=`1/.660≈1.52`, hi60=`1/.300≈3.33`. Medians map directly: U=.630/.530 and F≈2.70/2.13 for cases/deaths. This traces all 114 numeric CSV cells to one metric-specific distribution and its transforms.

## Implied totals, for scale only

Let A be the reported anchor and B the later reports attributable to events through that anchor. Ignoring revisions and aggregate event-date mismatch, `R=(A+B)/T`, so `T=(A+B)/R`. This task does not estimate B. The following illustrations set B=0 and are not complete delay-adjusted totals. Later capture would add B/R; deaths occurring after the anchor do not enter this death denominator.

| Metric | Median A/R | Central 90% A/R illustration |
|---|---|---|
| Cases | `10,920/.370=1,092,000/37≈29,513.51` | `1,092,000/69≈15,826.09` to `1,092,000/11≈99,272.73` |
| Deaths | `5,323/.470=532,300/47≈11,325.53` | `532,300/81≈6,571.60` to `532,300/15≈35,486.67` |

Hand remainders: `37×29,513=1,091,981`, remainder 19; `69×15,826=1,091,994`, remainder 6; `11×99,272=1,091,992`, remainder 8. For deaths, `47×11,325=532,275`, remainder 25; `81×6,571=532,251`, remainder 49; `15×35,486=532,290`, remainder 10. Divide each remainder by its divisor for the fractional part. These are separate marginal intervals, not paired case/death scenarios; no joint dependence or extreme-tail CFR is asserted.

## Manual self-check

No same-date files were found, so the outputs use unsuffixed paths `forecasts/underreporting/2026-11-10.csv` and `reasoning/2026-11-10_underreporting.md`. Manual review confirms six data rows, exactly the requested 24-column header, no horizon columns, DRC labels, forecast date November 10 and anchor November 7 throughout. Rates have three decimals; factors have two.

All reported R values are within (0,1] (.110–.810), U within [0,1) (.190–.890), and F≥1 (1.23–9.09). The full distribution supports also satisfy the domains. All six rows increase in the required order. Every median and bound is the correct complement or reciprocal with bounds reversed, within rounding; the table explicitly checks each value. Separate case/death assumptions are supported by differential visibility, community-alert dependence and the CFR sensitivity. Every CSV value traces to the stated knots, interpolation and transforms, and every outbreak input used here traces to an in-repository file actually read. Source counts are kept distinct from modelled totals and programme indicators.

The result is **63% of cases permanently unreported (90% interval 31–89%)** and **53% of deaths (19–85%)**. Dominant uncertainties are the unobserved true and eventual-confirmed denominators, dated/model-dependent case-scale estimates, incomplete programme coverage, changing access and overlapping delays. This is a present-state nowcast of permanent non-confirmation, distinct from late reporting and from a four-week forecast.
