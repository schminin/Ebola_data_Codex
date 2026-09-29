# DRC Bundibugyo Ebola forecast — 2026-09-29

## Scope and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts, dynamic-regime probabilities, cross-border event probabilities, present-state reporting completeness, and recoverable reporting delays. It uses no operational biological, laboratory, clinical, treatment, dosing, or protocol material.

The pipeline fixes `forecast_date` at **2026-09-29** and the information cutoff at **2026-09-29T08:48:40Z**. The five outputs are DRC-only except for the spillover destination rows. The latest national surveillance observation available before the cutoff is INSP SitRep 136, reporting data through 2026-09-27; therefore `anchor_date` is **2026-09-27**, with anchor values **8,116 confirmed cases** and **3,924 confirmed deaths**. The current completed reporting week is also Sunday 2026-09-27. The four Sunday horizons are 2026-10-04, 2026-10-11, 2026-10-18, and 2026-10-25, at 7, 14, 21, and 28 days from the anchor.

The land-border neighbour set is exactly: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. Uganda is included as a destination because it shares a DRC land border and had confirmed imported and locally acquired cases earlier in this outbreak; it is not included in the DRC reported-count series.

## Sources and collected surveillance data

The primary count source is the DRC Ministry of Health / Institut National de Santé Publique (INSP) daily situation-report series. The PDF's “date de rapportage” is used as the epidemiological observation date, and its publication date is within the cutoff. The extracted national daily confirmed increments are:

| report date | confirmed cases | confirmed deaths | source |
|---|---:|---:|---|
| 2026-09-19 | 58 | 23 | [INSP SitRep 128 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf), published 2026-09-20 |
| 2026-09-20 | 61 | 33 | [INSP SitRep 129 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_129_20_09_2026.pdf), published 2026-09-21 |
| 2026-09-21 | 40 | 27 | [INSP SitRep 130 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_130_21_09_2026.pdf), published 2026-09-22 |
| 2026-09-22 | 47 | 20 | [INSP SitRep 131 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_131_22_09_2026.pdf), published 2026-09-23 |
| 2026-09-23 | 70 | 20 | [INSP SitRep 132 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_132_23_09_2026.pdf), published 2026-09-24 |
| 2026-09-24 | 56 | 34 | [INSP SitRep 133 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_133_24_09_2026.pdf), published 2026-09-25 |
| 2026-09-25 | 43 | 19 | [INSP SitRep 134 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_134_25_09_2026.pdf), published 2026-09-26 |
| 2026-09-26 | 78 | 49 | [INSP SitRep 135 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf), published 2026-09-27 |
| 2026-09-27 | 49 | 23 | [INSP SitRep 136 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf), published 2026-09-28 |

SitRep 136 gives the anchor totals of 8,116 cases and 3,924 deaths. The [INSP SitRep index](https://insp.cd/category/sitrep/) listed SitRep 136 on 2026-09-29, while the PDF itself states publication on 2026-09-28; the PDF is the frozen count source. The 21–27 September totals are therefore 383 new confirmed cases and 192 new confirmed deaths.

Important high-level evidence used for calibration:

- The [WHO Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618), published **2026-09-25**, reported 7,890 cases and 3,799 deaths as of 23 September, described a seven-day moving-average resurgence followed by a decline in the most recent reporting days, and noted major heterogeneity: gradual decline in Ituri, a mid-September North Kivu peak followed by recent decline, sustained Haut-Uélé transmission, renewed Tshopo activity, sporadic Bas-Uélé activity, and no recent South Kivu transmission. It also reported 63 affected health zones in seven provinces, high community-death burden, incomplete contact monitoring, insecurity/displacement, and continued cross-border risk.
- The earlier [WHO Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), published **2026-09-10**, reported 6,757 cases and 3,267 deaths as of 7 September, 85.3% contact monitoring in the preceding 24 hours, a high crude CFR, delayed detection, and access constraints. These are used as surveillance-completeness and uncertainty signals, not as replacement counts.
- The [WHO rapid risk assessment v4](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4), published **2026-08-20**, assessed DRC risk as very high and neighbouring-country risk as high, while noting imported cases outside DRC but no sustained transmission outside DRC at that assessment date.
- The [WHO/Africa CDC Uganda end-of-outbreak release](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown), published **2026-08-27**, reported 20 confirmed Ugandan cases, 15 imported from DRC, five locally acquired, two deaths, and no new confirmed case after the last imported patient was discharged on 16 July. It supports a high importation precedent but a lower conditional local-transmission probability after strong containment.
- The WHO Collaboratory [risk-of-spread synthesis](https://who-collaboratory.github.io/ebola-resources/risk-of-spread/), refreshed **2026-08-19** with analysis cutoff 2026-08-12, summarized earlier model estimates that ranked Uganda and South Sudan highest, with Rwanda and Burundi lower. I use this only as an ordering/calibration check because its cutoff predates the current anchor and its probabilities are not copied into the four-week forecast.
- For a high-level historical comparator only, WHO DON618 reports prior Bundibugyo CFRs of 30% in Uganda (2007) and 50% in DRC (2012). This informs the broad death-reporting prior; it is not a biological or clinical parameter estimate.

The public sources do not provide a complete current onset-to-notification line list, a direct national fraction of suspected cases never tested, or a direct national care-seeking/access denominator. Those signals are therefore represented as uncertainty and are explicitly not treated as observed quantities.

## Reproducible model and code

All CSV values are generated by [reasoning/code/generate_all_forecast.py](code/generate_all_forecast.py), using seed `20260929` and 50,000 paths. The validator is [reasoning/code/validate_all_forecast.py](code/validate_all_forecast.py). The quantile columns are the 5th through 95th percentiles at 5-point increments, ordered as required; counts are rounded non-negative integers, rates have three decimals, factors two decimals, and probabilities three decimals except turning points, which have two.

### Numbers

The model treats the most recent seven-day totals (383 cases, 192 deaths) as the current reported level. Each path samples one of four named dynamic states separately for cases and deaths. The state weights are:

```text
cases:  continued_trend 0.34, reacceleration 0.31, plateau 0.15, peak_decline 0.20
deaths: continued_trend 0.40, reacceleration 0.22, plateau 0.18, peak_decline 0.20
```

The target weekly reported-rate factors at +1 through +4 are:

```text
cases continued [1.00,1.00,1.00,1.00], reacceleration [1.05,1.15,1.28,1.40],
      plateau [1.00,0.99,0.99,0.98], peak_decline [1.04,0.94,0.84,0.75]
deaths continued [1.00,1.00,1.00,1.00], reacceleration [1.05,1.12,1.22,1.32],
       plateau [1.00,0.99,0.99,0.98], peak_decline [1.04,0.94,0.86,0.78]
```

Each path also has a shared lognormal intensity multiplier (`log SD = 0.12`) and gamma-Poisson-like overdispersion (`0.55` cases and `0.65` deaths). The fresh-report component is reduced by the same current-cohort backlog arrivals used in the late-reporting model below; the total new count is fresh reports plus those arrivals. Thus late reports inside a forecast week are part of Numbers rather than being added after the fact. Cumulative values are computed path by path as `anchor + running sum(new)`, so cumulative quantiles are not formed by adding marginal quantiles. At +1 the output explicitly uses `anchor + new quantile`, which enforces the required exact translation.

The resulting median new-count forecast is 389, 390, 392, 392 cases and 194, 192, 192, 191 deaths. Intervals widen because state, intensity, and count noise diverge across future weeks: the case `lo90–hi90` width is 171 at +1 and 347 at +4; the cumulative case width is 171 at +1 and 894 at +4. The recent dip in daily reports is not interpreted as pure transmission decline because the model includes a recoverable backlog and the WHO summary describes both a national recent decline and simultaneous provincial resurgence/heterogeneity.

### Turning points

Turning points are classified from the same path-level weekly `new` arrays used by Numbers, never from cumulative values. For each metric and horizon, the endpoint is compared with the current seven-day level. An endpoint more than 12% above the current level and not falling from the prior endpoint is `reacceleration`; an endpoint within ±12% is `plateau`; an endpoint more than 12% below now after a prior path value at least 5% above now and declining from the previous endpoint is `peak_decline`; all remaining paths are `continued_trend`. The 12% and 5% thresholds are named judgment parameters in the code.

The current case curve is high and noisy rather than a clean exponential trend: 40, 47, 70, 56, 43, 78, 49 in the latest seven days. Deaths are similarly noisy and lag-like: 27, 20, 20, 34, 19, 49, 23. A descriptive log-linear fit to those seven positive daily observations gives slopes of 0.0405/day for cases and 0.0450/day for deaths, nominal doubling times of 17.1 and 15.4 days, and seven-day multiplicative factors of 1.33 and 1.37; these are unstable reporting-rate proxies, not Rt estimates. An Rt estimate is not attempted because the public frozen data do not provide a current onset line list or generation-interval framework; the model instead represents the conflicting provincial signals and reporting artifacts through the four named states. The resulting regime probabilities for cases at +1/+2/+3/+4 are respectively: continued 0.15/0.21/0.23/0.25; plateau 0.62/0.55/0.43/0.34; peak-decline 0.00/0.01/0.03/0.07; reacceleration 0.23/0.24/0.32/0.34. Deaths are: continued 0.17/0.24/0.25/0.27; plateau 0.59/0.56/0.48/0.41; peak-decline 0.00/0.02/0.04/0.07; reacceleration 0.24/0.19/0.23/0.25. `any_substantial_change` is computed as the complement of continued trend, and the three alternative regimes sum to it after displayed rounding.

The evidence supports allowing non-pharmaceutical surveillance and response scale-up to produce plateau/decline paths: WHO describes an ongoing response scale-up and the observed Ituri decline, while Uganda’s experience demonstrates that rapid containment can interrupt local transmission. It does not support a deterministic pharmaceutical-driven decline in this four-week window: WHO reported that evidence for programmatic use of the licensed Zaire Ebola vaccine against Bundibugyo remained insufficient at the latest relevant assessment, and no BVD-specific approved countermeasure was established. The model therefore includes intervention effects as a broad plateau/decline scenario component, not as a guaranteed effect and not as an excluded possibility.

### Spillover

Spillover is a cumulative event probability after the cutoff, not an estimate of total infections. The route priors are named in the code as four-week imported probabilities: Angola .08, Burundi .16, Central African Republic .13, Republic of the Congo .05, Rwanda .22, South Sudan .38, Tanzania .18, Uganda .55, and Zambia .12. They combine WHO’s high neighbour-risk assessment, the large active DRC burden, the realized DRC-to-Uganda importation and five locally acquired Ugandan cases, movement corridors, and preparedness/containment differences. The route priors are deliberately lower for more distant/less connected routes and for Uganda’s local-transmission conditional probability because Uganda ended its outbreak after a documented chain interruption.

For each week, the hazard is scaled by `I_k = E[DRC cases new at k] / 383` from the Numbers paths. For a neighbour with four-week prior `p4`, `lambda = -log(1-p4)/sum(I)` and imported risk at horizon k is `1-exp(-lambda*sum(I_1:k))`. Local-transmission risk uses the same intensity with a named local fraction ranging from .15 to .35, always below the importation risk. `ANY_NEIGHBOUR` uses the conditional-independence approximation `1 - product(1-p_i)` on the displayed country-level risks; this is a stated approximation, not a claim that border events are truly independent. It satisfies `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)`, while shared DRC intensity is represented through the common weekly scaling.

At +4, imported-case probabilities are 0.550 for Uganda, 0.380 for South Sudan, 0.220 for Rwanda, 0.180 for Tanzania, 0.160 for Burundi, 0.130 for Central African Republic, 0.120 for Zambia, 0.080 for Angola, and 0.050 for Republic of the Congo. The corresponding `ANY_NEIGHBOUR` probabilities are 0.900 for imported case and 0.382 for local transmission. The DRC trajectory enters every route through the same rising weekly intensity multiplier (1.024, 1.033, 1.053, 1.071); border-specific proximity, corridors, prior importation, and preparedness enter through the named route and local-fraction priors. Exact route-specific passenger volumes, informal-crossing volumes, and border preparedness scores could not be assessed from the public sources and are absorbed into the priors.

### Present-state underreporting

Underreporting is the never-confirmed share by anchor, distinct from reports that are pending. I sample reporting rates independently by metric from beta distributions `Beta(5,13)` for cases and `Beta(8,10)` for deaths. The case reporting-rate median is 0.269 (underreporting rate 0.731; factor 3.72), and the death reporting-rate median is 0.442 (underreporting rate 0.558; factor 2.26). The case rate is lower because the high CFR and community deaths are consistent with missed cases and delayed detection; death reporting is also incomplete but somewhat more observable once a death is investigated. At median rates, the implied true CFR is approximately `(3924/0.442)/(8116/0.269) = 0.294`, close to the lower historical Bundibugyo comparator while retaining broad uncertainty.

The distributions are coherent deterministic transforms of the same sampled reporting-rate paths: `underreporting_rate = 1 - reporting_rate` with reversed quantile sides, and `underreporting_factor = 1/reporting_rate` with reversed quantile sides. The model assumes stable ascertainment over the four-week count window; changes in reporting appear only through the explicit backlog/late-report process, not as an unannounced change in the Numbers trend. Direct fractions of suspected cases never tested, care-seeking barriers, and community-death capture were not available nationally, so they widen these priors rather than enter as separate additive corrections.

### Recent-week late reporting

The cohort is the seven days ending 2026-09-27. `unreported_this_week` is the pending fraction among the eventually reportable portion of the cohort; permanent non-reporting is excluded here and handled by the underreporting distribution. Cases use a median pending share of 0.441; deaths use 0.329. The mean delay-shape weights are cases [.30, .24, .16, .10, .20 after +4] and deaths [.38, .25, .16, .08, .13 after +4]. Each scenario is generated as `late_k = u * weight_k` and `still_k = u - sum(late_1:k)`, so the identities hold path by path. The code uses high-concentration delay-shape uncertainty (10,000) because the public data support a broad initial pending share but not independent extreme uncertainty in each weekly fraction.

Median case fractions are: `u=.441`, late +1/.+2/.+3/.+4 = .129/.103/.068/.041, still-unreported +4 = .086. Median death fractions are: `u=.329`, late = .123/.080/.051/.024, still-unreported +4 = .041. Under the reconciliation assumption that cohort ascertainment matches the present-state reporting-rate medians, the implied share of true cohort cases reported by +1/+2/+3/+4 is `0.269 × (1-still)` = approximately **0.186/0.215/0.234/0.246**; for deaths it is `0.442 × (1-still)` = approximately **0.352/0.389/0.412/0.424**. These are plausible because deaths are expected to be confirmed more quickly than all symptomatic cases, while a substantial fraction of the eventual case-reportable cohort remains delayed after four weeks.

The late-reporting model is linked to Numbers by setting `eventual_reports = current_week_reports/(1-u)` and adding the resulting weekly backlog arrivals to the fresh-report component in each Numbers path. Thus late reports are counted in future reported totals. The public reports do not provide complete onset/death-date delay curves or a full right-truncation audit, so the delay shape and the split between fresh notifications and backlog remain judgmental.

## Reconciliation and prior-run comparison

- **Numbers ↔ turning points:** both are computed from the same 50,000 path arrays; regime probabilities sum path classifications, not median classifications.
- **Numbers ↔ underreporting:** Numbers are reported confirmed counts. Stable ascertainment is assumed except for the explicit backlog arrival process; cases and deaths retain separate reporting-rate distributions and separate count processes.
- **Late reporting ↔ underreporting:** pending reports are not treated as permanent undercount. The reported-by-+k calculations above are the explicit `reporting_rate × (1-still_unreported_+k)` check.
- **Late reporting ↔ Numbers:** the current-cohort backlog is converted to weekly report arrivals and included in the future new-count paths. This is why the reported case median is roughly flat/slightly declining even while reacceleration paths remain possible.
- **Spillover ↔ the rest:** one shared DRC case-intensity trajectory drives all route hazards; the WHO-described Ituri/North Kivu/hotspot heterogeneity and the Uganda importation precedent determine the route priors and local fractions.

A prior forecast was mounted at [reasoning/2026-09-22_all-forecast-full.md](2026-09-22_all-forecast-full.md). Its anchor was 2026-08-23 with 5,584 cases and 2,680 deaths, and it projected only 6,224 cases and 3,015 deaths cumulatively by 2026-09-27. The official observed 2026-09-27 anchor is 8,116 cases and 3,924 deaths, so that prior run materially underpredicted the subsequent growth and had stale/non-current shared-frame fields. This run replaces the stale anchor with the INSP national series, restricts the Numbers/turning/underreporting outputs to DRC as required, removes Kenya from the neighbour set, uses `source_countries=DRC`, and derives turning points and spillover from one current path ensemble.

## Self-check and deliverables

`python reasoning/code/validate_all_forecast.py` returned:

```text
PASS: headers, row counts, shared frame, intervals, transforms, partitions, monotonicity, and reconciliations
```

The five paths are:

- `forecasts/all/numbers/2026-09-29_full.csv` — 16 rows.
- `forecasts/all/turning_points/2026-09-29_full.csv` — 40 rows.
- `forecasts/all/spread/2026-09-29_full.csv` — 80 rows.
- `forecasts/all/underreporting/2026-09-29_full.csv` — 6 rows.
- `forecasts/all/future_underreporting/2026-09-29_full.csv` — 18 rows.

The anchor is 2026-09-27: 8,116 confirmed cases and 3,924 confirmed deaths. The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. In summary, the model forecasts roughly 389–392 new reported cases and 191–194 new reported deaths per week over the next four Sundays, with widening uncertainty and substantial probability of plateau or rebound. Present-state median reporting completeness is 0.269 for cases and 0.442 for deaths, while recent-week recoverable delay is larger for cases than deaths. Four-week imported-case risk is highest for Uganda and South Sudan, with a 0.900 chance that at least one DRC neighbour reports an imported case under the stated conditional-independence aggregation; local-transmission risk is 0.382 for at least one neighbour. The five deliverables are mutually coherent because counts, regime probabilities, late reports, reporting completeness, and spillover intensity are generated from one shared anchor and one documented reconciliation framework.
