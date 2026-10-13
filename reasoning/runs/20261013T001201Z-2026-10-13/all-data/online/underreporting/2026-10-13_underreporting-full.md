# DRC permanent underreporting nowcast — 13 October 2026

This estimates the fraction of true symptomatic BDBV cases, by onset, and BDBV deaths, by date of death, through **10 October 2026** that will **ever** be reported as confirmed. Events confirmed after that date belong in the numerator; pending reports are not permanently missing. This is a present-state population-level ascertainment estimate, with no forecast horizons. The distributions are a documented expert synthesis, not empirically identified completeness estimates.

Forecast date: **2026-10-13**. Frozen information cutoff: **2026-10-13T00:38:29Z**. Country: **DRC**.

Output: `forecasts/underreporting/2026-10-13_full.csv`. Generator and validation: `reasoning/code/underreporting_nowcast_2026-10-13.py`. Unrounded quantiles, parameters, sensitivities, input hash, and validation results: `reasoning/code/2026-10-13_underreporting-audit.json`.

## Anchor and source discipline

The newest eligible date with either cumulative confirmed metric in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-10**. Both metric values are present: **8,978 confirmed cases and 4,336 confirmed deaths**. Their apparent CFR is `4336 / 8978 = 0.482958343`, or **48.296%**. Missing case/death fields on 7–8 October are missing observations, not zero incidence.

The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` identifies the 10 October INSP fallback as the source of the latest row: [INSP SitRep 149](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/), data dated 10 October, published 11 October according to the repository report histories. This URL is provenance from the repository; it was not fetched for counts. The metadata's top-level `checked_at` is stale (July), and its GitHub per-metric latest values stop at 9 October. The combined CSV and explicit 10 October fallback take precedence.

All current-outbreak case/death counts and count arithmetic below use that CSV. Web material supplies only non-actionable ascertainment context or historical benchmarks; no current-outbreak web count replaces the series. The population-level portions of mixed sources were used; operational biological, laboratory, and clinical material was excluded.

The input review covered:

- The newest cumulative summaries `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, with their `screened_reports.json` inventories. These supersede the dated September run logs. The logs include the 10 October INSP report, screened 12 October. Pharmaceutical entries were limited to metadata and permissible population summaries; they supply no independent estimate of eventual reporting completeness and no treatment-effect adjustment is made.
- `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`, screening metadata, and relevant dated source histories. Undated social claims, future scenario endpoints, and unverified rumours do not become evidence of current ascertainment. Newly dated records run through publications on 12 October; all included source publications precede the issue time.
- `data/processed/README_bdbv2026_mobility_data.md`, the raw mobility inventory, and both raw Flowminder cohort tables `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_{ituri,nk}-cohort_subscriber-days-2026_06_08-v1.0-external.csv`. Each table has 519 rows, including 66 flagged “No data.” These are historical subscriber-presence summaries, not population ascertainment measurements. The README also identifies missing/redacted flow cells and uncertain matrix orientation. No mobility multiplier is inferred.
- Mounted prior `reasoning/2026-10-06_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-06_full.csv`. The prior script is not mounted; this run provides a new, self-contained generator.

Repository entry numbers below are **zero-based array indices**, providing precise locators without copying mixed-source content. Context entry 141's latest WHO history has a null publication date, but identifies `2026-10-04_afro_who_reports.pdf`, already screened on 10 October. It therefore predates the cutoff; 4 October is its data date, not an invented publication date.

## Ascertainment signals and their use

| Signal and repository locator | Value, arithmetic, and interpretation | Model contribution |
|---|---|---|
| Older independent burden estimate; `flexible_summary.json[93]`, verified against WHO | WHO's August synthesis places epidemic size at 3–4 times surveillance: inverse reporting rates `1/4 = .250` to `1/3 = .333`. It is an older model estimate, not an audit of permanent missingness. Its references to infections/epidemic size do not exactly match symptomatic cases. | Centers a broad case prior at .250. Definition mismatch, age, possible delay contamination, and correlated mortality inputs prevent using 3–4 as a narrow interval. |
| Contact follow-up; `context_summary.json[18,28]` | 82.0%, 80.0%, 83.5%, 83.1%, and 81.0% on 6–10 October. Latest nominal shortfall is `95.0 − 81.0 = 14.0` percentage points; Ituri and South Ubangi supplied no updated data on 10 October. WHO's average for 28 September–4 October was 78.5%, versus 79.0% previously. | Persistent gaps favor the low-capture end of the historical estimate, without an additional multiplicative penalty. The apparent improvement over 73.1% at the previous anchor is not a comparable national completeness measure. |
| Community alerts; `context_summary.json[134]` | North Kivu reported `396/650 = 60.9%` of expected alerts on 10 October; the gap is `254/650 = 39.1%`. Earlier October values were 26.8% on 4 October and 41.4% on 7 October. Expected alerts are not a count of true cases. | Supports broad low-capture uncertainty for cases and community deaths. Correlated with contacts and access, so it is not multiplied into either reporting rate. |
| Community deaths; `context_summary.json[141]` | Reported confirmed deaths in the community were 61.3%, 64.1%, and 67.0% over successive weeks ending 20 September, 27 September, and 4 October: increases of 2.8 and 2.9 percentage points. These are **already reported deaths**, not missing deaths. | Latest share .67 informs an uncertain reported-location mixture. A low community capture assumption, separate from facility capture, is needed to infer missing deaths. Transfer from a recent week to cumulative deaths is uncertain. |
| Burial refusals and access; `context_summary.json[63,30,126]` | Ituri burial failures represented 32.3%, 28.6%, and 21.3% of reported burial alerts on 8–10 October. Transport constraints and attacks on responders persist. These denominators do not isolate true BDBV deaths, and failed burial service does not imply failed eventual confirmation. | Justifies a broad community-death reporting prior, not `1 − burial-failure share` as a reporting estimate. Existing confirmation cannot be undone by a subsequent service failure. |
| Suspected cases and alert processing; CSV and `context_summary.json[181]` | The last nonblank suspected-case value is 282 on 5 August; suspected deaths are 91 on 11 July. There are 945 suspected cases in isolation on 10 October. Alert verification was 92.5% in the week ending 4 October, while investigation of validated suspected cases was 99.2%; on 9 October verification was 97.1%. | No linked final-status cohort identifies never-confirmed true cases. The 945 are neither all true cases nor permanently missing cases. Strong processing among detected alerts is a counter-signal, but says little about illnesses never alerted. No additive count correction. |
| Care seeking, distrust, abscondments, insecurity; context and acceptance summaries | Access barriers and local resistance persist. Confirmed patients described as having left facilities on 8 October are already counted and cannot be counted again as unascertained cases. Mild cases can be less visible, but no quantitative mild-case completeness estimate is available. | Access and trust influence the broad case/community priors once. No local incident, abscondment, or rumour is converted into a national numeric loss. |
| CFR and data harmonization; CSV and context | Apparent CFR 48.296% is high relative to a historical benchmark near 25–32%, but within broader historical variability. Reconciliation can move counts without implying permanent loss. Recoveries are not sufficiently complete to use a resolved-case CFR. | A broad CFR compatibility weight links the case and death distributions, with separate nuisance allowances for unfinished outcomes and relative reporting delays. |

The spread and NPI summaries corroborate heterogeneous reach but contain no independent completeness audit. Mobility, displacement, and access make homogeneity doubtful; they supply uncertainty context, not a quantitatively identified detection rate. No probability survey, linked capture-recapture lists, onset-to-outcome line list, or follow-up audit of unconfirmed suspected illness is available. Consequently, capture-recapture and direct back-calculation of permanent missingness are not identifiable here.

## Dated external context

Only these directly verified web findings enter the quantitative synthesis; accessed 13 October 2026, with publication dates before the frozen issue time:

1. [WHO IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), **28 August 2026**, assessment through 12 August: multi-method epidemic-size estimate of 3–4 times surveillance, with fatal outcomes considered relatively better ascertained. This is not a permanent-ascertainment gold standard.
2. [de Padua and Akhmetzhanov, historical Uganda 2007 reanalysis](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article), originally published **16 September 2026**: adjusted CFR estimates of 31.4% before and 25.1% after intervention, with broad uncertainty. Its assumption of fully recorded deaths and estimated 15% missed cases are **not transferred** to DRC. It supports only a broad severity benchmark and illustrates the dependence of ascertainment inference on assumptions.
3. [CDC MMWR historical BDBV risk assessment](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e2.htm), **11 June 2026** issue: historical outbreak CFR range 25–50%. This is a consistency benchmark, not a statement of the current true CFR.

Permissible contextual counter-evidence in the repository includes `effectiveness_summary.json[48]`, [Radio Okapi, 8 October 2026](https://www.radiookapi.net/2026/10/08/actualite/sante/aucun-centre-de-traitement-debola-na-ferme-ses-portes-beni), reporting continued services in Beni despite closure rumours. It receives no numerical effect. Reports of local improvement or high follow-up among listed contacts do not establish completeness of contact identification. Current-outbreak web counts encountered during bounded searches were excluded.

## Reproducible synthesis and every judgment parameter

The script uses Python's standard library, random seed **20261013**, and **400,000** joint draws. It constructs continuous priors, weights them by CFR compatibility, and obtains one weighted marginal distribution for each reporting rate. This is an elicited synthesis; WHO's case benchmark already used mortality information, so the compatibility weighting is **not an independent new likelihood or a claim of a calibrated Bayesian posterior**. The model assumes prior independence of case capture, location share, and location-specific death capture; the CFR weighting induces their dependence. Overlap between surveillance indicators is handled by joint judgments rather than separate likelihood factors.

| Named parameter(s) | Value and justification |
|---|---|
| `who_factor_low`, `who_factor_high` | 3, 4: WHO's older range. |
| `persistent_gap_position` | 1.0: select the upper factor endpoint because persistent contact, alert, and access gaps do not establish an improvement since the prior run. This is a judgment, not fitted to the percentages. |
| `case_logit_sd` | .65: a wide logit-normal uncertainty band, allowing substantial improvement or much worse capture and infection/case-definition mismatch. Prior factor 90% interval is about 2.03–9.72. |
| `reported_community_share`, `community_share_concentration` | .67, 20: `S ~ Beta(13.4,6.6)`. Twenty is a subjective uncertainty concentration, **not** a sample size. It allows the latest observed share to differ from the cumulative eventual reported-death share. |
| `community_capture_mean`, `community_capture_concentration` | .30, 7: `R_com ~ Beta(2.1,4.9)`. Large presumed loss among community deaths, reflecting reach, trust, and burial gaps; broad uncertainty because no death audit exists. Neither parameter is an observed completeness estimate. |
| `facility_capture_mean`, `facility_capture_concentration` | .90, 20: `R_fac ~ Beta(18,2)`. Fatal events in facilities are more visible, while eventual confirmed reporting can still be incomplete. This assumption is not borrowed from the Uganda study's complete-death assumption. |
| `cfr_median`, `cfr_log_sd` | .32, .30: lognormal severity benchmark, with central 90% roughly .195–.524. It spans historical variation and setting differences; implied CFRs above one receive zero weight. |
| `maturation_window_days` | 28: a statistical sensitivity window, not an inferred biological interval. Reports from this recent window proxy cases whose fatal outcomes might remain unrealized. |
| `recent_outcomes_unrealized_min`, `recent_outcomes_unrealized_max` | 0, .75: deliberately broad uncertainty in the fraction of potential fatal outcomes in the recent proxy cohort that have not happened yet. Older outcomes are assumed mature; imperfect proxy and this simplifying assumption are limitations. |
| `relative_delay_log_sd` | .15: allow the death/case ratio of already-arrived versus eventually-arriving confirmations to vary lognormally around one (90% .781–1.280). This is a nuisance sensitivity, not an estimate of either delay distribution. It affects CFR weighting only. |

For each draw:

```text
case_prior_center = 1 / (3 + 1.0 × (4 − 3)) = .250
logit(R_case) ~ Normal(logit(.250), .65²)

R_death = 1 / [S / R_com + (1 − S) / R_fac]
```

The death formula is harmonic because `S` is the community fraction of **reported**, not true, deaths. If reported deaths equal `D`, the implied true death total is `S D / R_com + (1−S) D / R_fac`. At input means, the rate is `1 / (.67/.30 + .33/.90) = .384615`; uncertainty and weighting mean this plug-in calculation is not the final median.

The CSV has 7,200 cases at 12 September, 28 days before the anchor. The recent report fraction is `(8978 − 7200)/8978 = .198039652`. Let `U ~ Uniform(0,.75)` and `M = 1 − .198039652 U`, giving `M` between .851470261 and 1. `M` discounts fatal outcomes that have not yet happened; it is **not permanent death underreporting**. Because onset dates are unavailable, this report-date proxy is a sensitivity assumption, not a fitted deconvolution.

Let `L` be the relative arrival-completeness ratio for deaths versus cases: `log(L) ~ Normal(0,.15²)`. If `d_case` and `d_death` are the fractions of eventual reports already present, `L = d_death/d_case`. No absolute values of these fractions are estimated or added to the output factors.

```text
A = 4336/8978
implied_eventual_CFR = A × R_case / (R_death × M × L)
weight = exp{−0.5 × [log(implied_eventual_CFR/.32)/.30]²}
weight = 0 if implied_eventual_CFR ≥ 1
```

This follows the population relationship `A = L × (R_death/R_case) × M × CFR`. With a lower expected true CFR, an elevated apparent CFR favors lower case reporting relative to death reporting. Delayed deaths and deaths yet to occur can also change the ratio, hence `L` and `M`. No observed-versus-expected CFR ratio is itself assigned as an underreporting factor. The effective weighted sample size is **204,243**; joint weighted draws place death reporting above case reporting with probability **94.1%**. That difference is supported directionally by fatal-event visibility, while community death losses remain substantial.

For each metric, the script sorts reporting-rate draws and chooses the first draw whose cumulative normalized weight reaches each requested probability `.05, .10, …, .95`. All output values follow from those 19 weighted quantiles. The other quantities are defined by direct quantile transformation:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

No output quantile was typed into the generator. Rates are rounded to three decimal places and factors to two only after transformation. The audit JSON preserves all unrounded quantiles; for example case reporting p05/p50/p95 are `.125149341/.249767664/.433880597`, giving factor p05/p50/p95 `2.304781559/4.003720839/7.990453566`. Death reporting p05/p50/p95 are `.196593942/.407251675/.666478396`, giving factors `1.500423729/2.455484069/5.086626738`.

## Results, sensitivity, and comparison with the prior

| Metric | Reporting rate, median (90%) | Never-reported fraction, median (90%) | Factor, median (90%) |
|---|---:|---:|---:|
| Cases | .250 (.125–.434) | .750 (.566–.875) | **4.00 (2.30–7.99)** |
| Deaths | .407 (.197–.666) | .593 (.334–.803) | **2.46 (1.50–5.09)** |

For context only, multiplying the already-confirmed anchors by the unrounded median factors gives `8978 × 4.003720839 = 35,945` cases and `4336 × 2.455484069 = 10,647` deaths; corresponding 90% anchor-scaled ranges are 20,692–71,738 and 6,506–22,056. These are **conditional anchor-scaled equivalents**, not full estimates of true event totals: if additional confirmations of pre-anchor events are pending, the correct numerator is the unknown eventual confirmed total, not the anchor. Thus these contextual totals assume no pending confirmations; they do not silently turn delay into permanent underreporting. The late-reporting task supplies the additional component.

The prior anchored on **2 October**, with **8,442 cases and 4,080 deaths**, and factors **4.00 (2.33–9.52)** for cases and **2.56 (1.50–6.67)** for deaths. The series has since added `8978−8442 = 536` cases and `4336−4080 = 256` deaths; the apparent CFR changed by only **−0.03395 percentage points**. These increments include subsequent events and potentially late reports. They cannot validate or falsify a prior prediction of events that will never be confirmed. No eventual-status audit has appeared.

The new evidence is mixed: reported contact follow-up is higher on some days, with major missing-province caveats; the community-death share has risen and burial refusals persist. Accordingly the case prior center stays at .250. This run replaces the prior's manually elicited quantile knots and additive death penalty with explicit location-specific death capture and broad CFR compatibility. The final case center is effectively unchanged; the death reporting median rises from .390 to .407. **That small change and the narrower tails principally reflect the model revision, not measured improvement in death surveillance.** The prior's statement that the last suspected-case update was 4 August is also corrected: the current reference CSV contains a 5 August entry.

Sensitivity checks use the same simulated draws, changing only the named compatibility components:

| Synthesis variant | Case factor median (90%) | Death factor median (90%) |
|---|---:|---:|
| Main | 4.00 (2.30–7.99) | 2.46 (1.50–5.09) |
| No CFR weighting | 4.00 (2.03–9.72) | 2.75 (1.47–9.97) |
| Assume all fatal outcomes already mature, `M=1` | 3.88 (2.24–7.76) | 2.53 (1.53–5.30) |
| Assume equal reporting-arrival completeness, `L=1` | 3.99 (2.32–7.93) | 2.45 (1.50–5.01) |

The no-CFR comparison shows that the final upper tails depend meaningfully on the severity benchmark. The final intervals are conditional on the specified synthesis and do not claim to span every plausible structural model. Principal uncertainties are unobserved community deaths, unlisted mild illness, cumulative versus recent location mix, mismatch between infection and symptomatic-case benchmarks, access heterogeneity, imperfect report-date maturation proxies, and correlated inputs. Clinical-outcome changes or substantially different permanent capture by period could also alter the CFR relationship.

## Self-check

The generator checked the written CSV and passed: **six rows**, two metrics × three quantities; the exact **24-column** requested header; `DRC` only; forecast and anchor dates as specified; no horizon columns; reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors `≥1`; and nondecreasing quantiles from `lo90` through `hi90`. Every median and bound is a direct transform of the same metric-specific unrounded distribution. Post-rounding checks include both the .0005 rate rounding error and .005 factor rounding error, rather than incorrectly demanding exact reciprocals of rounded rates.

Every CSV value is reproducible from the cited script and parameters; the audit preserves the intermediate values. All current-outbreak count arithmetic traces to the reference CSV, qualitative surveillance figures have repository locators and dates, and web inputs have dated URLs. This nowcast estimates permanent missingness through the anchor; it does not forecast four-week counts, a transmission regime, spillover, or reporting delay.
