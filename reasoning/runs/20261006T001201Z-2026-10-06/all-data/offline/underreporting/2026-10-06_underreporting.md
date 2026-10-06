# DRC permanent underreporting nowcast — 6 October 2026

## Target and information boundary

The pipeline contract sets forecast_date to **2026-10-06** and the information cutoff to **2026-10-06T14:39:38Z**. The latest available observation in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-02**, with **8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths**. Both metrics therefore have anchor_date **2026-10-02**, with those respective anchors. No October 3–6 observation is present. This is DRC only, without forecast horizons.

The target is the fraction of true BDBV cases with onset through the anchor, or true BDBV deaths occurring through the anchor, that will EVER be reported as confirmed. The complement is permanent underreporting. Later confirmations of these events belong in the eventual reporting numerator; pending reports are not permanent omissions. Deaths that have not occurred by the anchor are outside the death target.

The spread summary identifies INSP SitRep 141 as covering October 2 and published October 3, notwithstanding its local filename `2026-10-01_n141_INSP_report.pdf`. Context report histories also date publication to October 3. The numerical metadata's top-level July check date is stale relative to its October contents; its report/file labels do not override the series observation date and the report-specific publication histories. All retained evidence was published before the issue cutoff. Date-accessed fields on October 6 do not establish a publication time; only earlier dated publications are used for calibration.

## Sources read and selection

Directory listings identified the cumulative summaries as newer in content than the separately dated September 26/28 run files. I read the numerical series, the prior, and relevant epidemiological entries of the current cumulative summaries, including source histories. Searches and JSON/text selection were used only to read files, not to calculate forecast values. All arithmetic and quantile construction below were done by hand. No internet, calculation scripts, or executable forecast code were used. Mixed-content material contributed only separable population-health findings; no biological or clinical procedures are included.

| Repository file actually read | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Sole reference for national case/death anchors, prior-anchor comparisons, recoveries and suspected-case stock. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Latest-value and source metadata; inconsistent top-level timestamp noted above. |
| `data/context-summaries/context_summary.json` | Surveillance, community behaviour and access entries through October 2; daily contact-follow-up and expected-alert coverage, community-death shares, reporting inconsistencies, Nizi suspension and burial refusals. Latest INSP histories run through October 3 publication. |
| `data/spread-summaries/spread_summary.json` | Publication/date verification for SitRep 141 and continuing detection in newly affected areas. No other-country counts or spillover model are used. |
| `data/npi-summaries/npi_summary.json` | North Kivu burial-response coverage through October 2, with October 3 publication in the North Kivu entry's history. The duplicate national entry has a stale history, so the province entry supplies provenance. |
| `data/pharma-summaries/pharma_summary.json` | High-level capacity only: Météo centre expansion still under way on September 30, published October 1 and supported by an October 2 history entry. No measured national ascertainment effect. |
| `data/web_research/acceptance_summary.json` | UNICEF-derived service-use decline, published August 7; September 24 report of improved access; October 1 reports of outlying Butembo resistance and disagreement over cooperation in Beni on September 30. |
| `data/web_research/effectiveness_summary.json` | Contact-listing versus follow-up denominators; conditional burial-coverage claim published September 24; October 2 reports of loss of Kigonze service capacity after the September 29 fire. |
| `data/web_research/other_findings_summary.json` | Dating and limitations of the Kigonze fire account and an October 2 account of unpaid surveillance/response workers protesting in Bunia. Exact protest date and any resulting work stoppage are unestablished. Repeated social-media accounts are not independent evidence. |
| `data/web_research/flexible_summary.json` | WHO IHR Committee assessment dated August 12, published August 28: true epidemic size estimated at three to four times surveillance size. Historical BDBV CFR comparator of 25–51% from July 9 review, corroborated by CDC's 25–50% comparator published June 11. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json` | Frozen mobility inventory, coverage and missingness limitations; manifest snapshot checked July 17. Static roads, historical partial displacement, pre-anchor phone-derived movements do not measure October reporting completeness. |
| `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` | Read the sparse passenger vector. No national ascertainment denominator or current surveillance link; no quantitative adjustment. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260524__static.csv` | Inspected the leading destination-share rows with the README. Cohort destination shares are neither exclusive population flows nor case-capture probabilities; no quantitative adjustment. |
| `reasoning/2026-09-29_underreporting.md`; `prior_forecasts/underreporting/2026-09-29.csv` | Mounted prior distributions and assumptions, reassessed against the new observations below. |

Mobility coverage is temporally and geographically limited: the displacement inputs end before this outbreak, relocation estimates extend to April, and subscriber-presence follow-up extends to June. The README flags repeated cohort-origin profiles, missing destinations and confidentiality suppression. These support caution about access heterogeneity but cannot be converted into an underreporting factor. No travel or cross-border count enters the DRC estimate.

The contextual reports are interpretation, not alternative national count series. In particular, the September 27 context entry reports conflicting contact-follow-up percentages within the same INSP report; October 2 leaves some Ituri confirmed deaths unallocated to health zones. Those are denominator/allocation problems, not additional national events. Source filename/report-day differences are also documented above. No conflicting secondary national total replaces the reference series.

## Signals and hand arithmetic

### Cases: central scale, downward pressures and offsets

**Institutional scale estimate, strong but imperfect prior.** WHO's three-to-four-fold estimate implies contemporaneous reporting between `1/4 = 0.250` and `1/3 = 0.333333`. This is the strongest scale guide in the permitted material. It is old, model-based, and does not isolate the fraction that will never be confirmed from cases awaiting reporting. I use it as a soft prior centred around 0.300, not a measured permanent reporting rate. Eventual capture can be substantially higher, motivating the upper reporting tail to 0.600 at p95. A current population survey or independent census is absent.

**Contacts, strong corroboration but no direct multiplier.** The effectiveness summary's July account gives roughly 97,000 expected contacts, 10,000 listed and 8,500 followed. By hand, `10,000/97,000 = 10/97 ≈ 0.1031`, while `8,500/97,000 = 8.5/97 ≈ 0.0876`. The September 3 account distinguishes 81% followed among listed contacts from only 19% of expected contacts traced. Therefore a high conditional follow-up percentage cannot establish population coverage. The current context reports national follow-up of 82.0% on September 28, 78.7% on September 29, 80.6% on September 30, 81.3% on October 1 and 73.1% on October 2. At the anchor the conditional gap is `100 − 73.1 = 26.9` percentage points, and the gap to the cited 95% benchmark is `95 − 73.1 = 21.9` points. These support continued low ascertainment and argue against assuming sustained improvement. They are daily observations among listed contacts, not permanent-case omission fractions; no multiplication with the expected-contact percentage is justified.

**Community alerts, sizeable but volatile coverage gaps.** North Kivu reported 39.8%, 42.6%, 39.4% and 71.7% of expected alerts on September 29, September 30, October 1 and October 2, respectively. The last two implied shortfalls are `100 − 39.4 = 60.6%` and `100 − 71.7 = 28.3%`; the coverage jump is `71.7 − 39.4 = 32.3` percentage points. This sharp variation cautions against using a single day as a national case-detection probability. Ituri community-engagement reporting on October 1 covered 9 of 28 health zones: `9/28 = 0.321429`, consistent with the published 32.1%. Reporting by programme units, expected all-cause alerts and true BDBV case capture have different denominators. Some gaps may be delayed data entry. Jointly these signals justify a broad low-reporting tail, with no additional independent numerical penalty.

**Care seeking, distrust and access, downward but unquantified nationally.** The acceptance summary reports a 42% April–June decline in essential-service use in four hotspots: a baseline index of 100 becomes `100 − 42 = 58`. This does not mean 42% of Ebola cases were missed. Continued outlying Butembo resistance and Beni cooperation concerns were reported October 1. Context records response suspension in Nizi on September 28, while October 2 news dates the Kigonze service-capacity loss to September 29. These newer reports temper the September 24 qualitative account of improving community access. Météo expansion still under way is a potential positive offset, not demonstrated effective coverage. Worker-pay grievances are another uncertainty, without an inferred new strike. No local incident has a measured national missed-case contribution. Confirmed patients who abscond remain captured cases; refusal or late presentation alone does not prove eventual non-confirmation.

**Mild illness and untested suspects, incompletely assessable.** Less conspicuous illness can escape both care seeking and community alerts, a general epidemiological reason to expect lower case capture than death capture. The permitted evidence supplies no representative mild-case prevalence or linked final dispositions for suspected cases never tested. The series lists 846 suspected cases in isolation on October 2; that is an unresolved stock, not a cumulative count of true cases permanently lost. It receives zero mechanical addition. Missing suspect-series entries are not zero suspects. There is no defensible positivity adjustment to this stock for the present target.

### Deaths: distinct ascertainment mechanisms

**Community-death share, continuing concern with an older improvement.** Context reports 75.0% of confirmed deaths in the community in the week ending September 6, 68.0% in the week ending September 13 and 61.3% during September 14–20. The latest measured decline is `68.0 − 61.3 = 6.7` percentage points. No newer comparable weekly share was found in the retained entries. All these deaths were already confirmed: none is added to the death anchor as an unreported event. Their predominance indicates reliance on community detection and access, but is compatible with successful eventual capture of many deaths. Definitions can include deaths in facilities outside designated centres, so this is not a pure at-home-death measure.

**Burial and confirmation gaps, downward with no national denominator.** Context records two burial failures associated with resistance in Boma Mangbetu on September 29 and a burial refusal in Isiro on October 2, alongside high-level evidence that family refusals prevented death ascertainment in Ituri. These demonstrate a pathway to permanent omission, but do not establish how many events were true BDBV deaths or never ultimately confirmed. Unsafe/obstructed burials have no representative national denominator here. Conversely, the North Kivu NPI entry reports all 51 requested burials completed on October 2: `51/51 = 1.000`, conditional on receiving an alert. That is an offset to pessimism, not 100% death reporting. The older September 24 claim also covered only identified community deaths. Neither excludes invisible deaths.

**Why death reporting is higher than case reporting.** Fatal events can be visible in family, community or facility records even when earlier illness was missed; surviving mild cases can leave fewer records. This supports a median death reporting rate 0.080 above cases: `0.380 − 0.300 = 0.080`. The magnitude is an analyst judgment, not a measured eight-point national difference. Community resistance and incomplete alerts affect both metrics, and death-specific confirmation losses keep the death distribution broad. The two marginal distributions do not assert that death capture must exceed case capture in every possible state.

### CFR, with outcome and reporting timing kept separate

From the reference series, `8,442 × 0.48 = 4,052.16`; the remainder is `4,080 − 4,052.16 = 27.84`. Hence `4,080/8,442 = 0.48 + 27.84/8,442 ≈ 0.483298`, or **48.33% crude confirmed CFR**. That is near the upper end of the historical 25–51% comparator and is consistent with missed less-severe cases, but does not identify either absolute reporting rate. Historical CFRs themselves have selection and outcome-completeness limitations.

For a comparable mature cohort, approximately `observed CFR = true CFR × r_deaths/r_cases`. A hypothetical true CFR of 40% would imply `r_cases/r_deaths ≈ 0.40/0.483298 ≈ 0.828`; for a hand check, `0.483298 × 0.828 ≈ 0.400171`. The selected median ratio is `0.300/0.380 = 15/19 ≈ 0.789474`, implying `0.483298 × 15/19 ≈ 0.381551`, within the historical comparator.

This equation is only a consistency check because onset-defined cases and death-date-defined deaths do not constitute an outcome-complete cohort. If maturation made a comparable confirmed-cohort CFR hypothetically 10% higher, then `0.483298 × 1.10 ≈ 0.531628`, and `0.531628 × 15/19 ≈ 0.419706`. This analyst-selected sensitivity remains plausible and is not a fitted delay correction. Later case/death reporting can shift the comparison in either direction. The series residual `8,442 − 4,080 − 2,213 recovered = 2,149` is not a linked active-case cohort; no future deaths are assigned to it. Pending outcomes and late reports receive no underreporting penalty.

## Combining evidence and reassessing the mounted prior

I use structured subjective elicitation, not a fitted likelihood. The WHO scale estimate supplies the approximate case centre; contacts, alerts and access jointly support substantial omission; the eventual-reporting definition and conditional response successes allow considerably higher capture. Those signals overlap, so they are not added or multiplied as independent penalties. Deaths use shared access evidence plus greater fatal-event visibility, balanced against death-specific losses. Sparse direct evidence about never-reported events warrants wide intervals rather than a precisely estimated national multiplier.

The current elicited reporting-rate knots at `[p05,p25,p50,p75,p95]` are:

- Cases: `[0.140, 0.220, 0.300, 0.400, 0.600]`. The median is within the institutional soft guide. The lower quartile/tail admit inaccessible populations and historical omissions; the upper quartile/tail admit eventual backfill, improved access and the institutional estimate's timing mismatch.
- Deaths: `[0.180, 0.280, 0.380, 0.500, 0.740]`. Fatal-event visibility shifts the centre upward; burial and community-detection gaps preserve a low tail; relatively good eventual mortality capture remains plausible in the upper tail. No population mortality enumeration supplies tighter limits.

Each knot is a probability judgment, not an observed coverage estimate. The precision of the CSV is a format requirement, not evidential precision.

The mounted September 29 nowcast used September 26 anchors of 8,067 cases and 3,901 deaths, which agree with the current reference series. Net additions are `8,442 − 8,067 = 375` cases and `4,080 − 3,901 = 179` deaths. These are reporting increments, not onset/death incidence or observed true totals. Relative to the current reported totals they are approximately `375/8,442 ≈ 0.0444` and `179/4,080 ≈ 0.0439`; most cumulative reported events predate the new interval. True-event temporal weights remain unknown.

The prior crude CFR was `3,901/8,067 ≈ 0.483575`; the change is `(0.483298 − 0.483575) × 100 ≈ −0.0277` percentage points. Thus the reported fatality ratio remains essentially unchanged. Subsequent reporting does not validate the prior's permanent-underreporting factors: the true denominator is still absent, and delayed reports are explicitly allowed by the prior target. Accuracy or interval coverage cannot be scored from these increments.

New evidence since that issue includes September 27–October 2 tracing and alert gaps, the Nizi suspension, the September 29 Kigonze loss, renewed resistance reports and conditional completion of requested North Kivu burials. The negative access evidence prevents extrapolating the prior's modest reporting improvement; the positive burial/alert evidence prevents inferring a nationwide collapse. None quantifies a change in cumulative eventual capture. I therefore **retain the prior marginal knots and support**, after reassessment, rather than invent a small numerical update from local incidents. What changes is the anchor, the CFR and count comparison, and the evidence supporting the retained uncertainty. The unchanged rates are a deliberate current judgment, not a claim of measured stability or an independent repeated estimate of the WHO scale signal.

## One distribution per metric and all CSV calculations

Define a continuous increasing quantile function Q(p) by linear interpolation between the five elicited knots. Complete its tails with Q(0)=0.080 and Q(1)=0.800 for cases, and Q(0)=0.100 and Q(1)=0.950 for deaths. These judgmental support choices make the distribution fully specified within (0,1] and do not change the requested p05–p95 values.

For percentile p between a and b, `Q(p) = Q(a) + [(p−a)/(b−a)] × [Q(b)−Q(a)]`. The hand-calculated increments per five percentile points are:

| Segment | Cases | Deaths |
|---|---|---|
| p05→p25 | `(0.220−0.140)/4 = 0.020` | `(0.280−0.180)/4 = 0.025` |
| p25→p50 | `(0.300−0.220)/5 = 0.016` | `(0.380−0.280)/5 = 0.020` |
| p50→p75 | `(0.400−0.300)/5 = 0.020` | `(0.500−0.380)/5 = 0.024` |
| p75→p95 | `(0.600−0.400)/4 = 0.050` | `(0.740−0.500)/4 = 0.060` |

For example, case p40 is `0.220 + 3×0.016 = 0.268`; death p70 is `0.380 + 4×0.024 = 0.476`. Every output below follows those additions, subtraction from one, and reciprocation. For rates expressed as k/1000, the factor is `1000/k`, rounded to two decimals. Examples: `1000/236 = 4.237288… → 4.24`; `1000/404 = 2.475248… → 2.48`; `1000/320 = 3.125 → 3.13`, with decimal half-up rounding. Rates use three decimals.

| p | Case Q(p) | 1−Q(p) | 1/Q(p) | Death Q(p) | 1−Q(p) | 1/Q(p) |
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

Reporting columns read downward give CSV values in header order. The two transformed columns read **upward** give their CSV values, since their entries at reporting percentile p belong to transformed percentile 100−p. Thus `Q_under(p)=1−Q_reporting(1−p)` and `Q_factor(p)=1/Q_reporting(1−p)`. The median maps to itself. CSV columns `lo90,…,lo10,median,hi10,…,hi90` represent percentiles `5,10,…,45,50,55,…,95`. This table, interpolation steps and reverse-order mapping account for every bound, not just selected intervals.

Examples of bounds: case underreporting lo90 is `1−0.600=0.400`, hi90 is `1−0.140=0.860`; death factor lo90 is `1/0.740=1.351351…→1.35`, hi90 is `1/0.180=5.555556…→5.56`. Death central-10% factor bounds are `1/0.404→2.48` and `1/0.360→2.78`. All quantities derive from the same marginal reporting distribution for each metric.

## Implied corrected totals, conditional on unresolved late reporting

Let A be the reported anchor and B be subsequent confirmations attributable to events occurring by the anchor. Ignoring unresolved retrospective reclassification, the appropriate relationship is `r=(A+B)/T`, hence `T=(A+B)/r`. This task estimates r, not B. The following A/r values set B=0 solely to illustrate the scale; they are not complete delay-adjusted true totals. Additional B adds `B/r`, and cannot be estimated from these files' aggregate counts alone.

- Cases: median `8,442/0.300 = 28,140`; central-90% scale range `8,442/0.600 = 14,070` to `8,442/0.140 = 60,300`. Hand checks: `28,140×0.300=8,442`; `60,300×0.140=8,442`.
- Deaths: median `4,080/0.380 = 408,000/38 = 10,736.842…`; central-90% scale range `4,080/0.740 = 408,000/74 = 5,513.514…` to `4,080/0.180 = 408,000/18 = 22,666.667…`. Hand division checks: `38×10,736=407,968`, remainder 32; `74×5,513=407,962`, remainder 38; `18×22,666=407,988`, remainder 12.

Only rates and factors appear in the CSV. Median permanently unreported shares are **70% for cases** (90% interval **40–86%**) and **62% for deaths** (90% interval **26–82%**). Median factors are **3.33** (90% interval **1.67–7.14**) and **2.63** (**1.35–5.56**), respectively.

## Manual self-check and remaining uncertainty

I manually checked the six CSV rows against the full quantile table. Reporting values lie between 0.140 and 0.740 across the two metric rows, wholly inside (0,1]; underreporting values lie between 0.260 and 0.860, wholly inside [0,1); factors lie between 1.35 and 7.14, all at least one. The full distribution supports also satisfy these domains. All rows increase in the exact requested lo90-through-hi90 order. Every median and bound uses the complement or reciprocal with reversed percentile order, within the specified rounding. The header matches the requested 24 columns exactly, with no horizon column, and there are exactly six data rows: two DRC metrics times three quantities. Dates and country labels are common to all rows.

Case/death differences follow the separate mechanisms above. Every epidemiological input number is sourced to a file actually read; national case/death counts come exclusively from the reference series. Every forecast number follows the stated judgmental knots and hand arithmetic. The main limitations are the old institutional scale estimate's mismatch with eventual capture, absent independent true-case and true-death denominators, incomplete contact listing, conditional and volatile alert/burial denominators, geographically selective news, missing final suspect dispositions and unresolved outcome/reporting timing. These are broad subjective uncertainty intervals, not empirically calibrated coverage guarantees. The output is a present-state nowcast of permanent omission, distinct from the late-reporting task and any four-week count forecast.
