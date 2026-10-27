# DRC eventual-confirmation underreporting nowcast — 27 October 2026

Estimated median shares of true symptomatic cases and deaths **never reported as confirmed** are **52.8% of cases** and **36.2% of deaths**. These are broad, assumption-dependent ascertainment distributions. Aggregate reported counts identify neither absolute completeness nor its change; the results are not a measured undercount or calibrated confidence intervals.

## Target, cutoff and repository evidence

The runtime contract in [run-context.json](../run-context.json) fixes forecast date **2026-10-27** and shared issue time **2026-10-27T00:39:54Z**, agreeing with [bundle-metadata.json](../bundle-metadata.json). All inputs are frozen at that issue time. The latest eligible date with either cumulative confirmed metric in [DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv) is **2026-10-24**. Both metrics are observed on that date: **9,964 confirmed cases and 4,841 confirmed deaths**, with apparent CFR `4,841 / 9,964 = 0.485849057`, or **48.5849%**. No counts are extrapolated to the issue date. The CSV lacks row-level publication timestamps, so eligibility relies on the pipeline's frozen-availability contract and observation dates.

The case target comprises all true symptomatic BDBV cases in DRC with symptom onset through the anchor, including untested and mild cases. The death target comprises true BDBV deaths occurring through the anchor. Asymptomatic infections lack a symptom-onset date and are outside this case definition. Reports that eventually arrive are included in the numerator of eventual completeness, even if pending at the anchor. Future deaths among existing cases are outside the death target. There are no forecast horizons, future-count projections, or other-country inputs.

Other observations from that same reference CSV are **2,670 recoveries** and **1,008 suspected cases in isolation** at the anchor. The isolation stock is `1,008 / 9,964 = 10.116%` of cumulative confirmations, but is not a true-case denominator. The residual `9,964 − 4,841 − 2,670 = 2,453` is not a linked cohort of unresolved outcomes, and `4,841 / (4,841 + 2,670) = 64.452%` is not a completed-cohort CFR. Neither enters the model. Latest other fields are **282 suspected cases** and **14,673 under investigation** on **2026-08-05**, and **91 suspected deaths** on **2026-07-11**. Their histories are nonmonotone despite some column names saying cumulative. They cannot be interpreted as permanently unconfirmed true events.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) attributes the anchor to the 24 October INSP fallback, report 163. Its source-file summaries end on 21 October at 9,765 cases and 4,727 deaths, which agree with that earlier CSV date. Its `checked_at` timestamp remains 17 July and is stale. Parser fallback entries for 7 and 8 October contain 4 cases and 2 deaths, whereas the reference series leaves both confirmed metrics missing on those dates. Those parser values are not used; missing observations are not zero. Suspected/investigation metadata summaries also stop before the CSV's last nonmissing values. These discrepancies motivate caution about harmonization, not an extra permanent-loss multiplier. No outdated-report file or other-country series enters the model.

## Bounded external evidence

Only high-level epidemiological findings and qualitative population surveillance context were retained. All listed publications predate the cutoff; access was on 27 October. Current-outbreak numerical observations in this note and model come exclusively from the repository. Web case/death totals, community-death counts and shares, contact counts and percentages, and individual clinical narratives are excluded as inputs. No operational biological or clinical methods are retained.

- [historical_cfr](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602), published 2026-05-16; accessed 2026-10-27. Historical reported BDBV CFR approximately 30%-50%; no current counts used.
- [cfr_method](https://www.bmj.com/content/350/bmj.h1115), published 2015-03-16; accessed 2026-10-27. Atkins et al.: severity selection, unequal reporting and outcome/notification timing bias aggregate CFR. No numeric estimates imported.
- [surveillance](https://www.afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo), published 2026-09-30; accessed 2026-10-27. Qualitative surveillance improvement alongside access, resource and trust barriers.
- [previous_contacts](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619), published 2026-10-08; accessed 2026-10-27. Qualitative contact-follow-up shortfalls; no web counts or rates used.
- [new_surveillance](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622), published 2026-10-23; accessed 2026-10-27. Continued community deaths and contact-follow-up shortfalls, ongoing response expansion and funding constraints; qualitative only.
- [new_trust](https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-response-disinformation-kills-care-saves-lives), published 2026-10-26; accessed 2026-10-27. Distrust can deter care seeking; community engagement can improve access. No individual clinical narrative or counts used.

The historical 30%–50% benchmark describes reported CFRs, not a representative estimate of fatality among every true symptomatic case. Transferring it to the latter is a major judgment, made explicit through wider support and sensitivity analysis. The methodological paper motivates separating outcome maturity, notification timing, and severity selection; it supplies no numerical parameters.

The 23 October WHO update adds current qualitative evidence of incomplete surveillance and community deaths. The 26 October account supports continuing trust barriers while also describing improved community access. Neither provides an independently enumerated total of true events or eventual reporting outcomes. These findings support retaining broad uncertainty; they cannot calibrate a permanent-loss trend since the prior. Reports of delayed care seeking alone are not evidence that cases will never be reported.

The older DON618 link cited in the mounted prior redirected to DON621 during this review, so the old source's asserted publication/content pairing was not reused as fresh evidence. The prior's CDC overall-magnitude assessment also remains context in that prior, not an input or likelihood in this run: its target did not distinguish cases from deaths or permanent omission from delay. No new target-matched ascertainment estimate was established by the bounded search. No representative symptomatic-case denominator, independent overlapping case lists for capture-recapture, or linked event histories for deconvolution are mounted. These methods therefore cannot identify absolute completeness here. No web numerical series was substituted for the reference series; the numerical provenance conflicts used in the analysis are documented above.

## Signals and quantitative treatment

| Signal | Permitted evidence and value | Direction and magnitude used |
|---|---|---|
| Apparent versus expected CFR | Reference CFR 48.5849%; historical reported benchmark approximately 30%–50%. At central true CFR 40%, `0.40 / O = 0.823301`. | Suggests lower case than death capture at the centre. With central maturity, `R_C / R_D = 0.782566`. True CFR and selective reporting are confounded; high CFR does not prove missing mild cases. |
| Recent cases and unrealized fatal outcomes | Recency arithmetic below; central maturity 0.950521879, scenario range 0.893115215–0.987229024. | Maturity modestly increases inferred case underreporting relative to assuming all outcomes are realized. Future deaths are not added to the anchor's death total. |
| Community-death share and unsafe burials | WHO qualitatively reports continuing community deaths; no usable repository community-death or burial denominator. | Possible missed deaths justify a broad death-reporting prior. Exact magnitude unidentified; no invented burial share or extra penalty. A recorded community death is already captured. |
| Contact-follow-up gaps | Old and new WHO updates describe persistent shortfalls. No repository follow-up denominator linked to eventual case capture. | Potentially lowers case ascertainment, but a missed contact visit is neither a true case nor necessarily a permanent omission. Zero separately calibrated adjustment. |
| Suspected cases never confirmed | Isolation stock 1,008; older suspected/investigation fields above; no linked final status or denominator of true unconfirmed cases. | Could include noncases and pending reports. No conversion of the stock into missing true cases or deaths. Magnitude unidentifiable. |
| Care seeking, distrust and mild presentation | Qualitative trust/access concerns and surveillance improvement; no measured mild-case fraction. | Lower visibility of milder illness is represented through CFR scenarios and the capture prior, without a second multiplier. Distrust can affect both eventual capture and timing. |
| Insecurity, access and abscondments | Prior context and WHO surveillance account describe access constraints; no calibrated permanent-loss series or usable abscondment data. | Supports uncertainty for both metrics; no quantified new shift. Abscondment effects cannot be assessed. |
| Harmonization and report timing | Missing days, metadata discrepancies, no onset/death dates or linked outcomes. | Use authoritative cumulative counts and allow relative notification uncertainty only within the CFR identity. Do not call pending reports permanently missing. |

Recent-case shares use the last nonmissing cumulative value at or before each boundary, with no interpolation:

| Window (days) | Boundary | Actual base date | Case increment | Increment / anchor cases |
|---|---|---|---|---|
| 7 | 2026-10-17 | 2026-10-17 | 9,964 − 9,455 = 509 | 0.051083902 |
| 14 | 2026-10-10 | 2026-10-10 | 9,964 − 8,978 = 986 | 0.098956242 |
| 21 | 2026-10-03 | 2026-10-03 | 9,964 − 8,544 = 1,420 | 0.142513047 |

These signals are correlated, so they are combined once in a joint scenario distribution rather than multiplied as independent penalties. Numerical updating is confined to the observed CFR and recency shares. Qualitative evidence informs the continuing uncertainty and direction, not a spurious numerical undercount.

## Reproducible model and all judgments

Generator: [reasoning/code/underreporting_nowcast_2026-10-27.py](code/underreporting_nowcast_2026-10-27.py). This note is generated from [the template](code/underreporting_reasoning_2026-10-27.template.md). The [audit](../reasoning/code/2026-10-27_underreporting-audit.json) contains all parameters, 135 component weights and multipliers, evidence arithmetic, unrounded quantiles, sensitivities, prior reconstruction, file hashes and validation results. No output quantile is typed into the code.

Let `R_C` and `R_D` denote eventual confirmed reporting fractions; `F` true eventual fatality among all symptomatic cases with onset by the anchor; `M` the fraction of those eventual fatal outcomes already occurring by the anchor; and `H = L_D / L_C`, where `L_D` and `L_C` are the already-notified fractions among eventual reports eligible for the respective event-time targets. With approximately stable capture across contributing cohorts:

```text
O = reported cumulative confirmed deaths / reported cumulative confirmed cases
O ≈ F × M × H × R_D / R_C
K = F × M × H / O
R_C = K × R_D
M = 1 − u × recent_reported_case_share(window)
```

For intuition, if `T_C` is onset-defined true cases, then anchor-eligible true deaths are approximately `F×M×T_C`; observed tallies are approximated by `L_C×R_C×T_C` and `L_D×R_D×F×M×T_C`. This gives the identity above. It is approximate because report-date increments are a proxy for onset cohorts, capture varies over place/time/severity, and aggregate counts lack event linkage. The maturity term addresses outcomes not yet occurring; `H` addresses notifications not yet arriving. Neither is an additional permanent-loss factor. The nuisance ratio is marginalized, not exported as a late-reporting estimate.

At central inputs, `R_C = 0.64 × 0.40 × 0.950521879 / 0.485849057 = 0.500842`. The mixture median differs because quantiles of mixtures are nonlinear. The previous posterior is not used as a new prior; the original elicited assumptions documented in the mounted 20 October note are retained and recomputed.

| Named parameter in code | Value | Judgment and basis |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Retained elicitation from mounted prior. Qualitative death/access concerns justify substantial possible loss, but cannot identify this centre. |
| `death_reporting_logit_sd` | 1.05 | Retained broad logit-normal uncertainty, roughly 24%–91% reporting at central 90% before conditioning. No independent death denominator. |
| `true_cfr_scenarios` | Values 0.25, 0.30, 0.40, 0.50, 0.55; weights 0.05, 0.20, 0.50, 0.20, 0.05 | Historical reported 30%–50% benchmark informs support. Centre, weights, and extension to 25%/55% are elicited, not measured true CFR. |
| `recency_window_days` | 7, 14, 21; weights 0.25, 0.50, 0.25 | Retained coarse proxy windows, not fitted time-to-outcome or notification distributions. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75; weights 0.25, 0.50, 0.25 | Broad elicited shares of eventual fatal outcomes not yet occurring among recent cases. |
| `relative_notification_fraction` | 0.85, 1, 1/0.85; weights 0.20, 0.60, 0.20 | Symmetric multiplicative timing uncertainty in `H`, not permanent loss. Broader support is tested. |
| `new_qualitative_evidence_logit_shift` | 0 | No calibrated new denominator or evidence of a quantifiable cumulative permanent-loss change; no narrowing. |
| `input_independence` | true | Prior components independent before feasibility conditioning. Not a claim that real mechanisms are independent. |
| `feasibility_rule` | condition on case reporting at most one | Exclude impossible combinations rather than clipping at one. |
| `recent_case_proxy` | last nonmissing cumulative at/before boundary, no interpolation | Only aggregate report dates are available. |
| `cohort_assumption` | approximately stable cumulative capture across contributing cohorts | Necessary structural approximation; heterogeneous capture not identified. |
| `older_outcomes_realized` | true | Coarse approximation, assessed by the maturity sensitivity. |
| `bisection_iterations` | 70 | Numerical precision, not evidence. |
| `sensitivity_death_medians` | 0.50, 0.80 | Expose dependence on unidentifiable absolute death completeness. |
| `sensitivity_fixed_cfr` | 0.30, 0.50 | Historical benchmark endpoints; not new observations. |
| `sensitivity_notification_support` | 0.70, 1, 1/0.70, with main timing weights | Expose wider timing ambiguity without assigning pending reports to permanent loss. |

The continuous prior is `logit(R_D) ~ Normal(logit(0.64), 1.05²)`. Let `G` be its CDF, extended to zero below zero and one above one. There are `5×3×3×3 = 135` discrete components `j` with multiplier `k_j` and product prior weight `w_j`. Feasibility conditioning gives:

```text
cap_j = min(1, 1/k_j)
Z = sum_j w_j G(cap_j)
CDF_cases(x)  = sum_j w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = sum_j w_j G(min(cap_j, x)) / Z
```

`Z=0.992381867178591`; **0.7618%** of prior mass is excluded. There is no artificial atom at complete capture. The joint model induces one marginal reporting-rate distribution for each metric. Death reporting is higher centrally, but some high-CFR/timing components permit case reporting to exceed death reporting. Broad marginal intervals overlap substantially; the case/death difference is conditional on fatality assumptions, not direct proof of different capture.

Bisection inverts each marginal at `p=0.05,0.10,…,0.95`. For every requested percentile:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

Thus bounds reverse sides before rounding, medians map to medians, and all 114 numeric CSV cells come from the same two distributions. Rates are formatted to three decimals; factors to two. `loX` and `hiX` are the `(50−X/2)`th and `(50+X/2)`th percentiles, respectively.

## Results, conditional totals and sensitivity

| Metric | Reporting rate: median (90%) | Never-reported share: median (90%) | Underreporting factor: median (90%) |
|---|---|---|---|
| Cases | 0.472 (0.172–0.816) | 0.528 (0.184–0.828) | 2.12 (1.22–5.82) |
| Deaths | 0.638 (0.239–0.906) | 0.362 (0.094–0.761) | 1.57 (1.10–4.18) |

Applying unrounded permanent-gap factor quantiles to already-reported anchors gives conditional corrected notification equivalents, median (central 90%): **cases: 21,107 (12,204–57,944); deaths: 7,591 (5,341–20,216)**. These are contextual quantities, not identified event-time totals. If `A` eligible eventual confirmations are still pending, the relevant total is `(anchor + A)/R`, not `anchor/R`. Neither `A` nor deaths occurring after the anchor are estimated in this task.

| Sensitivity; all other assumptions fixed | Median case factor | Median death factor |
|---|---|---|
| Main | 2.12 | 1.57 |
| Equal notification fractions | 2.10 | 1.56 |
| Mature outcomes and equal notifications | 2.00 | 1.57 |
| Death prior median 0.50 | 2.67 | 2.00 |
| Death prior median 0.80 | 1.71 | 1.26 |
| Fixed true CFR 0.30 | 2.69 | 1.56 |
| Fixed true CFR 0.50 | 1.63 | 1.58 |
| Wider relative notification uncertainty | 2.17 | 1.58 |

Absolute death completeness and true symptomatic fatality dominate uncertainty. The high apparent CFR relative to the central fatality benchmark, after allowing for outcomes not yet realized, drives lower central case completeness. Possible community losses support substantial death underascertainment despite greater central visibility of fatal illness. The intervals represent elicited model uncertainty, not calibrated coverage guarantees. True CFR beyond the selected support, stronger dependence between severity and capture, greater timing imbalance, classification error, or geographic changes could move the results outside these intervals. More aggregate reports alone cannot eliminate this structural uncertainty.

## Comparison with the mounted prior

The latest mounted prior is [20 October reasoning](../reasoning/2026-10-20_underreporting-full.md), with [its CSV](../prior_forecasts/underreporting/2026-10-20_full.csv). Its referenced scripts are not mounted. The current generator reconstructs **all 114 prior numeric cells and all row labels exactly** from the prior note's assumptions and the prior anchor in the frozen series, before updating the current data. This confirms method continuity, not forecast calibration.

The prior anchor was **2026-10-18**, with **9,552 cases and 4,602 deaths**. Over **6 days**, the current anchor adds **412 reported cases and 239 reported deaths**. CFR changes from **48.1784%** to **48.5849%**, or **+0.4065 percentage points**. Isolation stock changes from 937 to 1,008. All these figures trace to the reference CSV. Observed reporting increases cannot reveal events that never appear, so they cannot establish that the earlier completeness estimates were right or wrong.

| Metric | Prior factor: median (90%) | Updated factor: median (90%) |
|---|---|---|
| Cases | 2.10 (1.22–5.78) | 2.12 (1.22–5.82) |
| Deaths | 1.57 (1.10–4.18) | 1.57 (1.10–4.18) |

The newly reviewed 23 and 26 October qualitative evidence reinforces persistent ascertainment concerns without quantifying permanent omissions. Accordingly the death prior, fatality support, and timing/maturity assumptions remain unchanged; the updated CFR and recency fractions drive the numerical revision. This avoids treating qualitative repetition as independent likelihood evidence or inferring that response expansion necessarily improved cumulative eventual completeness. The new note also records the source redirect and preserves the wider timing sensitivity from the prior.

## Artifacts and self-check

CSV: [forecasts/underreporting/2026-10-27_full.csv](../forecasts/underreporting/2026-10-27_full.csv). Audit: [reasoning/code/2026-10-27_underreporting-audit.json](../reasoning/code/2026-10-27_underreporting-audit.json). Reproduce from the repository root:

```text
python -B reasoning/code/underreporting_nowcast_2026-10-27.py
python -B reasoning/code/validate_underreporting_2026-10-27.py
```

The generator preserves existing results and uses the next free shared `_vN` suffix on reruns. The validator accepts an optional audit path; otherwise it selects the latest generated audit. It recomputes every cell without writing files and verifies artifact hashes.

Validation confirms **six unique metric/quantity rows, exact requested header, DRC only, correct dates, and no horizon columns**. Every reporting rate lies in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least one. All rows satisfy `lo90 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. Complements and reciprocals match for the median and every interval bound, accounting for both rate and factor rounding. Every numeric cell is reproduced by the code, case/death differences and all judgment calls are documented, every current-outbreak numeric input comes from a repository file, and all web inputs have dated URLs. This is an anchor-date nowcast of permanent omission, distinct from late reporting and from a four-week forecast.
