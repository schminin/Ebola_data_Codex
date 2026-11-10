# DRC permanent-underreporting nowcast — 10 November 2026

Forecast date **2026-11-10**; information cutoff **2026-11-10T06:09:12Z**, supplied by the pipeline runtime contract. Anchor **2026-11-07: 10,920 confirmed cases and 5,323 confirmed deaths**, both observed on that date in `data/processed/DRC_numerical_data_daily.csv`. The anchor is the last eligible date with either confirmed field; each metric uses its last nonmissing cumulative value through that date. Country: **DRC only**.

The target is the fraction of all true symptomatic BDBV cases with onset through the anchor, and all true BDBV deaths occurring through the anchor, that is **ever reported as confirmed**. Untested events belong in the denominators. Asymptomatic infection is outside the symptom-onset case definition. Late confirmations count as reported; future deaths do not belong to the death denominator. No forecast horizons are used.

These are **elicited, prior-dependent distributions**, not identified estimates from a measured true denominator. New evidence supports greater uncertainty about capture, but cannot quantify a change in cumulative national permanent ascertainment. The central mean assumptions are retained; the distributions are broadened.

## Reproduction and output

- CSV: `forecasts/underreporting/2026-11-10_full.csv`.
- Generator: `reasoning/code/2026-11-10_underreporting.py`.
- This report's template: `reasoning/code/2026-11-10_underreporting_template.md`.
- Full precision audit, input hashes, parameters, observations, arithmetic and quantiles: `reasoning/code/2026-11-10_underreporting-audit.json`.
- Independent validator: `reasoning/code/2026-11-10_validate_underreporting.py`.

From the repository root, run `python reasoning/code/2026-11-10_underreporting.py`, then `python reasoning/code/2026-11-10_validate_underreporting.py <audit-path>`. Both use the standard library. Reruns choose the next jointly free `_vN` suffix for the CSV, reasoning and audit. The generator calculates every output value from beta quantiles; the prior CSV is used for comparison and its anchor, not as the numerical output source. Numeric judgment calls are named in `PARAMETERS`; population observations and repository locators are named in `OBSERVATIONS`.

## Evidence discovery, provenance and cutoff

Directory listing identified the cumulative `context_summary.json`, `npi_summary.json`, `spread_summary.json` and `pharma_summary.json` as newer than the September run logs. All four have latest report-history dates **8 November 2026**, before cutoff. The 7 November INSP report is recorded as published on **8 November** and screened on **9 November** in the context/NPI `screened_reports.json` files. The WHO report named `2026-11-01_afro_who_reports.pdf` has report date **1 November** as recorded, and screening date **9 November**; the exact true publication time is not independently resolved, but recorded availability is before cutoff. It contains evidence not incorporated into the mounted prior, despite its earlier report date. No later information is used.

The processed national series is the sole authority for national counts, including recoveries and suspected fields. Its metadata records the anchor as an INSP fallback, with [repository-recorded provenance for SitRep 177](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/) (data 7 November; publication 8 November in the summary history). The metadata's July `checked_at` is internally stale and is not treated as a publication date. Component-cache latest dates of 6 November precede the combined series' explicit 7 November fallback.

The metadata also records count disagreements: on 30 October, the retained series has **5,058 deaths**, versus **5,372** in the alternate parser; on 6 November it has **10,878 cases**, versus **10,879** in the parser. These figures come solely from `data/processed/DRC_numerical_data_daily_metadata.json`; the combined series governs. Earlier missing confirmed fields on 7–8 October and an absent 2 November row are not zeros or evidence of permanent loss. The current series supplies a 30 October death count that the prior reasoning described as missing. This repair does not change the prior 31 October anchor and cannot independently validate ascertainment.

Only population surveillance, coverage, access, financing and geographic findings were used from the summaries. The pharma review uses only free-care access context in entry 0; biological/clinical implementation content is excluded. Original-report filenames, report dates and zero-based entry indices below locate every current-outbreak observation. No raw clinical or biological material was needed or retained in the generated artifacts.

Bounded external background was retrieved **10 November 2026** from publications before cutoff:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical **reported** BDBV CFRs of **30% and 50%**. Only that historical benchmark is used, as a weak plausibility check. It is not fatality among all true symptomatic cases. No current-outbreak web count is used.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): historical Ebola reporting estimates summarized as **0.33–0.83**, with important variation across place and time. This supports broad uncertainty and cautions against transferring estimates across outbreaks. It is neither a likelihood nor a hard support bound for this DRC estimate. Only population ascertainment findings are used.

The mounted prior files are `reasoning/2026-11-03_underreporting-full.md` and `prior_forecasts/underreporting/2026-11-03_full.csv`; their referenced scripts are not mounted. This run implements and validates its own calculation.

## Signals and arithmetic

Apparent confirmed CFR is `5323/10920 = 48.7454%`, compared with `5103/10467 = 48.7532%` at the prior 31 October anchor: **-0.0078 percentage points**. Increments are **453 cases and 220 deaths**. These are report-date changes, not linked-cohort incidence. They represent only `453/10920 = 4.15%` and `220/5323 = 4.13%` of the current cumulative totals; short-term process deterioration need not imply the same proportional change in cumulative ascertainment. There are **2,940 recorded recoveries**, leaving `10920−5323−2940 = 2657` administratively unresolved cases (**24.33%**). This is not a measured cohort-maturity fraction; deaths divided by deaths plus recoveries is not used.

| Signal and repository locator | Value and arithmetic | Direction, magnitude and use |
|---|---|---|
| CFR; processed national CSV | 48.7454%; with matched timing, historical .30–.50 gives `r_case/r_death = f/CFR = 0.615–1.026` | Weak relative support for missed less severe cases, compatible with several fatality assumptions. Does not identify absolute capture. Used in timing sensitivity, not as a likelihood or a direct penalty. |
| Contact follow-up; context 18, NPI 3 | Prior `31621/36517 = 86.59%`; 3–7 November: **83.9%, 82.7%, 82.6%, 75.4%, 69.8%**. Endpoint change **-16.79 points** | Strong adverse recent case-detection signal. The latest unvisited share is `100−69.8 = 30.2%` of listed contacts for that day, not the permanent case-loss fraction. Supports broader uncertainty; no direct rate multiplication. |
| Local coverage and missing geography; context 18 | 7 November North Kivu **62.3%**, Tshopo **49.3%**, Ituri **82.9%**, Haut-Uele **80.9%**, Bas-Uele **99.6%**; South Ubangi missing and Bafwasende excluded | Strong local gap and changing geographic denominator. Even the aggregate may omit least-accessible areas. No national extrapolation without weights. The summary flags an unresolved editorial query in the key-message previous-day comparison; the contact table/surveillance value 69.8% is used. |
| Community deaths; context 141, WHO report week ending 1 November | **64.9%**, versus **64.3%** preceding week (`+0.6 points`); **87.0%** on 1 November. Prior's latest included week was 12–18 October at **61.1%** | Strong continuing access/death-capture concern; newer weekly estimate is `+3.8 points` above the prior's stale observation. These are already confirmed deaths, not omitted deaths. No conversion of the community fraction to permanent loss. |
| Burial request outcomes; NPI 4 | Ituri completion episodes on 1, 3, 4, 5 November: `49/73`, `83/115`, `53/90`, `69/102`; pooled `254/380 = 66.84%`. On 4 November a different subsection gives `76/79 = 96.20%`; WHO reports **92.5%** over 26 October–1 November | Moderate-to-strong concern, with substantial definition/scope conflict. Episode pooling is descriptive only, not unique deaths, and the windows differ. Neither `1−completion` nor the discrepancy estimates never-confirmed deaths. Broadens structural uncertainty. |
| Explicit burial failures and deferrals; NPI 4, 148 | Latest explicit Ituri failure example remains `16/72 = 22.22%` on 27 October; North Kivu weekly completion `407/510 = 79.80%`; 3 November has **23 deferred** requests | Failure episodes support baseline concern but are stale and may overlap/non-BDBV. Deferrals are potential delay. Do not infer permanent failure by subtracting completed requests from all requests. No fresh national penalty. |
| Alerts/investigations; context 134, 181 | North Kivu expected-alert coverage **87.2%** on 3 November versus **78.5%** on 31 October (`+8.7 points`); all notified provincial alerts verified and validated suspects investigated on 3 November. National verification **92.3%** on 6 November (`7.7%` pending); narrative says all validated suspects investigated | Mixed: favorable processing of received alerts, adverse incomplete verification. Expected alerts are not true BDBV events, and investigations do not establish eventual confirmation. Offsets a one-sided interpretation of process deterioration, without an additive numerical correction. |
| Access, trust, insecurity; context 234, 338, 415, 494, 527, 543 | Bafwasende response suspended since **24 October**, still reported on **5 November**; Tshopo strike ongoing **3 November**; ambulance attack **2 November**, response-office threat **5 November**, and flight of patients/contacts following a **5–6 November** attack | Strong local potential for never-captured events; duration and national weight unknown. Also causes delay. Does not imply that already confirmed people become unreported. Supports wider uncertainty for both metrics. |
| Favorable access counterweights; pharma 0; context 410, 502, 505, 506, 526 | Free-care support in Ituri reported **4 November**, constrained by Mambasa insecurity; prior funding shortfall **25 October**. Incident-specific burial acceptance and religious-leader support **4 November**; commitment to retract adverse messaging **5 November** | Potential favorable care seeking and alerts, unquantified and not proof of sustained improvement. No assumed effect size. Only high-level access/acceptance findings are used. |
| Harmonization; context 441, 481 | **29 October** reconciliation across **97%** of Ituri zones, with upward death revisions; **3 November** correction to an overstated suspected isolation stock | Administrative recovery/revision, not true new events or measured permanent loss. Reinforces caution in using report-date changes. No extra undercount adjustment. |
| Geographic coverage; spread 88 | Yakoma listed as affected **28 October**, with activity in the week ending **1 November** and new reporting **6 November**; exact first onset remains unspecified | Supports geographic heterogeneity. First appearance is not necessarily new onset, and neither zone counts nor other-country observations enter the DRC denominator. |
| Suspected/untested events; processed national CSV | Last suspected case value **282, 5 August**; suspected deaths **91, 11 July**; under-investigation field **14,673, 5 August**; current isolation stock **1,010, 7 November** | Stale/nonmonotone fields and a pending stock cannot identify true disease never confirmed. Final dispositions and disease status are unavailable. No assumed positivity or permanent-dropout multiplier. |

Context/NPI observations through 7 November are from report histories ending no later than 8 November. The WHO weekly observations are recorded in the in-repository 1 November report and screened before cutoff. Quantities in the table have deliberately different denominators. They overlap and cannot be multiplied as independent ascertainment probabilities.

The permitted evidence does not provide a representative mild-case denominator, complete contact-listing coverage, final outcomes of never-tested suspects, an all-death unsafe-burial fraction, or linked independent lists for capture–recapture. It cannot distinguish how many gaps will resolve later. Abscondment/refusal after confirmation does not undo a reported case. No operational biological assumptions are supplied to fill these gaps.

## Combining the evidence

For each metric use a single `Beta(alpha,beta)` distribution on eventual confirmed reporting rate `r`, with:

```
mu = prior_mean + sum(signal_mean_changes)
k = prior_concentration + concentration_change
alpha = mu*k; beta = (1−mu)*k
```

| Metric | Prior mean | Net mean shift | Prior k | k change | Current k | alpha | beta |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | .41 | .00 | 9 | −1 | 8 | 3.28 | 4.72 |
| deaths | .51 | .00 | 8 | −1 | 7 | 3.57 | 3.43 |

The six named signal groups in `PARAMETERS.signal_mean_changes` correspond to the table: CFR/timing; contact follow-up; community deaths/burials; alerts/suspects; access/trust/counterweights; harmonization/geographic heterogeneity. Each mean shift is zero. This is a deliberate **conservative cumulative carry-forward judgment**, not an assertion that effects cancel exactly or that deterioration is harmless. The newly observed process decline is partly recent, partly missing geographic reporting, and partly reversible delay; no known mapping converts it into the permanent national denominator. Assigning a precise mean decrement would claim more than these data establish.

The values **.41 and .51** remain elicitation assumptions from the mounted prior, reconsidered against the new evidence and broad historical reporting context. Deaths may have greater visibility and their own alert stream, whereas less severe cases can escape all streams. This supports the higher central death reporting rate. The **ten-percentage-point mean difference is judgment**, not a measured differential. Community death/access barriers justify substantial death uncertainty, so the rates need not have this ordering in every possible realization.

Reducing concentrations from **9 to 8** and **8 to 7** is a named structural-uncertainty judgment prompted by the sharper follow-up decline, continuing access suspension and unreconciled burial data. Concentrations are not sample sizes; the change of one is not estimated from the number of reports. The case standard deviation grows from `sqrt(.41*.59/10)=.1555` to `sqrt(.41*.59/9)=.1639`; death SD grows from `sqrt(.51*.49/9)=.1666` to `sqrt(.51*.49/8)=.1767`. This deliberately permits both worse capture and unexpectedly effective eventual recovery, while retaining broad centers. Sensitivity below exposes dependence on these choices.

CFR supplies only a weak relative constraint, and surveillance coverage indicators supply direction and uncertainty, not independent binomial observations. There is no pseudo-likelihood from these overlapping indicators. These are two marginal distributions; dependence is not estimated. Combining marginal endpoints as a joint corrected epidemic would be invalid.

For probabilities `p=.05,.10,...,.95`, the code computes the beta inverse CDF `Q(p)` and maps it directly:

```
reporting_rate(p)        = Q(p)
underreporting_rate(p)   = 1 − Q(1−p)
underreporting_factor(p) = 1 / Q(1−p)
```

Columns are `lo90,...,lo10,median,hi10,...,hi90`; decreasing transforms swap the sides. All calculations use unrounded quantiles, then format rates to three decimals and factors to two. The audit contains all 114 unrounded numerical output values, and the executable formulas trace every CSV cell.

## Results and timing sensitivity

Intervals are central 90% intervals.

| Metric | Reporting rate | Never-reported share | Underreporting factor | Anchor-scaled total, context only |
|---|---|---|---|---|
| cases | 0.402 (0.154–0.693) | 0.598 (0.307–0.846) | 2.49 (1.44–6.50) | 27,154 (15,753–70,992) |
| deaths | 0.511 (0.217–0.799) | 0.489 (0.201–0.783) | 1.96 (1.25–4.60) | 10,417 (6,660–24,504) |

The context totals are `anchor/r`, using the named illustrative late-completion multiplier **1**. They exclude pending reports and are **not complete event-date totals**. True events through the anchor would instead be `anchor × L_metric / r_metric`, where `L_metric` converts current reports to eventual confirmations of already-occurring events, estimated in the separate late-reporting task. Report-date totals cannot independently identify that mapping. Future deaths are excluded from the death target.

A simplified CFR coherence check is

```
eventual fatality among the onset cohort ≈ (D/C) × (r_case/r_death) × (L_death/L_case) / maturity
```

`maturity` is the fraction of eventual fatal outcomes in the onset cohort already occurring by the anchor; `L` refers only to late confirmations of already-occurring events. Neither is estimated here. At marginal median rates and balanced late completion, maturity scenarios **1, .95, .90** give **38.36%, 40.38%, 42.62%**. Adding relative late-completion scenarios **.90, 1, 1.10** spans **34.53–46.89%**. These are named illustrative scenarios, not empirically established timing bounds. They show why the observed CFR must not be interpreted entirely as missed mild cases. The historical .30–.50 reported-CFR range is a weak comparison rather than a true-fatality prior; more extreme timing or selection could change the interpretation. The ratio of marginal medians is not a median of a fitted joint CFR distribution.

## Comparison with the mounted prior

The 3 November estimate anchored **31 October**, at **10,467 cases and 5,103 deaths**. It reported case factor **2.48 (1.47–6.03)** and death factor **1.96 (1.28–4.28)**. The current series adds 453/220 reports and leaves the apparent CFR almost unchanged. Those increments cannot validate or invalidate the permanent-loss estimates without true denominators or linked event dates; the prior did not predict future counts, so count forecast errors are inapplicable.

The main new evidence is the drop in contact follow-up to 69.8%, continued insecure/suspended access, the newly available WHO community-death share of 64.9%, mixed alert-processing improvement, and incompatible burial-process totals. The prior's 61.1% community-death observation is replaced in the evidence assessment, while historical explicit failure episodes are not counted as fresh losses. The anchors and arithmetic are updated; mean assumptions are retained and concentrations lowered by one. The changed CSV quantiles are recomputed from the broader distributions and are not copied from the prior.

Sensitivity, holding other parameters fixed:

- cases: mean −.03/+.03 gives median factors 2.71/2.30; halving concentration gives a 90% factor interval 1.26–12.48.
- deaths: mean −.03/+.03 gives median factors 2.09/1.84; halving concentration gives a 90% factor interval 1.13–8.06.

These are diagnostics, not extra forecast rows. They emphasize that elicitation and width assumptions dominate uncertainty; the data do not warrant narrow intervals.

## Validation and limitations

The generator checks eligibility dates, exact schema, six rows, domains and quantile ordering. The separate validator checks all 114 formatted values, recomputes beta CDFs at every base quantile with independent numerical integration, verifies input hashes and anchors, and tests all decreasing transforms using intervals that account for rounding. Validation is saved beside the audit. Required domains are reporting `(0,1]`, never-reported share `[0,1)`, factor `≥1`; ordering is `lo90≤lo80≤...≤lo10≤median≤hi10≤...≤hi90`. The exact 24-column header contains no horizon field.

All current-outbreak numbers trace to the named repository files; all external inputs have publication dates and URLs above. Case/death differences and every numerical judgment are named and justified. Principal limitations are unobserved true denominators, incomplete contact listing, changing geographic coverage, repeated alert/burial episodes, unknown permanent dispositions, access barriers, administrative revisions and absent onset/death/report linkage. This is a present-state estimate of **never-reported cases and deaths**, separate from reporting delay and from forecasts of future counts, regimes or spillover.
