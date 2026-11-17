# DRC permanent-underreporting nowcast — 17 November 2026

This is a present-state nowcast of the fraction of true DRC Bundibugyo virus disease events that will ever be reported as confirmed. It is not a forecast of future counts, a spillover forecast, or a reporting-delay estimate: reports arriving after the anchor remain in the numerator, while cases or deaths that never enter the confirmed series remain in the underreporting fraction.

- Forecast date: **2026-11-17**
- Frozen issue time: **2026-11-17T00:37:04Z**
- Information cutoff: **2026-11-17**
- Country: **DRC**
- CSV: `forecasts/underreporting/2026-11-17_full.csv`
- Generator: `reasoning/code/underreporting_nowcast_2026-11-17.py`
- Exact quantiles and validation inputs: `reasoning/code/2026-11-17_underreporting-audit.json`

## Anchor and data discipline

I used `data/processed/DRC_numerical_data_daily.csv` and its metadata as the sole source of current DRC confirmed case and death counts. The latest eligible DRC row is **2026-11-14**, so `anchor_date = 2026-11-14`; it reports **11,376 confirmed cases** and **5,568 confirmed deaths**. The processed-series metadata identifies the source/provenance of the latest row and points to the INSP situation-report stream. The numerical series remains the required reference when external summaries use a different date or total.

The observed cumulative CFR is:

```text
5,568 / 11,376 = 0.489451477  (48.945%)
```

As an outcome-maturation nuisance check only, the latest series row at least 28 days before the anchor is 17 October: 9,455 cases and 4,561 deaths. The report-date growth proxies are:

```text
recent case fraction  = (11,376 - 9,455) / 11,376 = 0.168864276
recent death fraction = ( 5,568 - 4,561) /  5,568 = 0.180854885
```

These are not late-reporting fractions and are not subtracted from the result. They only allow the CFR compatibility check to give some recent cases time to have an outcome, without treating outcome maturation or notification delay as permanent underreporting.

I reviewed the newest processed series and metadata, the current context/spread/NPI/pharmaceutical summary inventories through reports screened on 16 November, the web-research summaries accessed through 17 November, the mobility README and inventory, and the prior 10 November forecast. The mobility products are historical or partial movement/access measures, not an ascertainment audit, so no mobility multiplier is applied. Suspected-case fields in the processed series do not provide a current linked final-disposition denominator, so they are not mechanically converted into missing confirmed cases.

## Evidence triangulation

The permitted evidence supports substantial but not precisely measured under-ascertainment. It does not provide a linked all-case/all-death list, a population validation sample, independent overlapping registers for capture–recapture, or a denominator of all deaths that never generated an alert. Therefore the result is an evidence-calibrated distribution, not a direct completeness measurement.

### Cases

| Signal | Value and arithmetic | Direction and use |
|---|---|---|
| Current apparent CFR | `5,568 / 11,376 = 48.945%`; the 28-day recent-case proxy is `16.886%`. | An elevated apparent CFR is compatible with preferential capture of severe/fatal illness, but it is also affected by outcome maturation, outcome-specific ascertainment and data reconciliation. It is used only in a weak joint compatibility weight. |
| Current WHO detection estimate | WHO’s 11 November Member State briefing estimates **46% (45–48%)** of national infections detected. | This is the most direct current case-ascertainment signal, but “infections detected” is not exactly the onset-defined, ever-confirmed symptomatic-case target. It receives the largest case-mixture weight. |
| Model-based outbreak-size synthesis | The WHO Collaboratory page refreshed 16 October, with data cutoff 10 October, reports a **1.6–3.3×** infection-to-confirmed gap. The implied reporting range is `1/3.3 = 0.303` to `1/1.6 = 0.625`. | Supports substantial missed cases but is model-based and targets infections rather than exactly the requested case definition. It receives a large but not exclusive weight. |
| Older triangulation | WHO’s 28 August IHR report says available modelling suggested the true infection count could be **3–4×** the surveillance count, implying `1/4 = 0.25` to `1/3 = 0.333`. | Direction strongly supports underreporting, but it is older and shares structural assumptions with later modelling, so it is downweighted. |
| Contact follow-up | The repository context evidence records the national 14-day average at **86%** on 3 November, below the 95% target; the WHO DON published 6 November reports the same 86% indicator. WHO’s IHR assessment also describes low listed-contact coverage and only about one-fifth of cases identified through listed contacts. | The listed-contact denominator excludes unlisted chains, so the percentages are not inverted into case completeness. They support a modest downward case-reporting adjustment and wider uncertainty. |
| Access and care-seeking | Repository context summaries record delayed initial detection, mistrust/rumours, refusals or abscondments, insecurity, interrupted surveillance, weak alert notification and care-access barriers across affected areas. | These all point toward missed mild cases and unseen chains, but the permitted evidence supplies no population denominator. They are represented by a small log-odds shift and residual spread, not by multiplying operational percentages. |

The latest WHO detection estimate raises the case reporting centre relative to the mounted 10 November forecast, but the external size synthesis, old triangulation and continuing surveillance gaps prevent interpreting 46% as a narrow measured completeness rate.

### Deaths

| Signal | Value and arithmetic | Direction and use |
|---|---|---|
| Community-death pathway | The repository context evidence used in the previous forecast reports **64.9%** of confirmed deaths in the 26 October–1 November period occurred in the community. This is rounded to `S = 0.649` in the model. | Community deaths are more exposed to missed alerts, resistance, access barriers and incomplete post-mortem ascertainment than facility deaths. The share is a reported-death pathway weight, not the share of all true deaths. |
| Failed death ascertainment | The repository context summary records **11 of 49** intended post-mortem samples unsuccessful on 1 November: `11/49 = 0.22449`; it later records a **12%** failure rate in Ituri on 12 November and continuing missed community-death sampling in Tshopo and Bas-Uele. | These are attempt-specific operational indicators, not the fraction of all true deaths missed. They support a low and wide community-pathway capture distribution. |
| Burial/access barriers | The repository summaries document outstanding or refused safe-burial activities, weak death-alert notification, insecurity, absent teams and community resistance in several affected areas. | These support lower death capture outside facilities and widen the death interval. They are not converted one-for-one into a death underreporting rate. |
| Facility pathway | Formal-care deaths are more visible than community deaths, but the repository also records health-system disruption, staffing gaps and data harmonisation. | A higher facility capture prior is used, with residual uncertainty; deaths are not assumed fully observed. |

The evidence therefore supports deaths being somewhat better reported than cases overall, because a fatal outcome is more visible and the WHO IHR assessment describes deaths as a more reliable growth indicator. The difference is limited because roughly two-thirds of reported deaths are on the community pathway and recent summaries continue to document incomplete community-death ascertainment.

## Model and named judgment parameters

The complete executable specification is `reasoning/code/underreporting_nowcast_2026-11-17.py`; it reads the processed series, samples 400,000 joint draws with seed `20261117`, writes the CSV, writes the audit JSON, and checks the output. All constants below are in that script.

### Case reporting rate

The mixture is:

```text
45%: WHO detection component, Normal(0.46, 0.025), truncated to [0.35, 0.60]
30%: 1/F, F ~ LogUniform(1.60, 3.30)
10%: 1/F, F ~ Uniform(3.00, 4.00)
15%: Uniform(0.50, 0.80), target-mismatch / improved-visibility scenario
```

For every draw, the mixture rate is then transformed as:

```text
Rcase = expit(logit(mixture_rate) - 0.03
              + Normal(0, 0.35^2))
```

The named parameters are `WHO_DETECTION_WEIGHT=.45`, `WHO_SIZE_FACTOR_WEIGHT=.30`, `OLDER_SIZE_FACTOR_WEIGHT=.10`, `TARGET_MISMATCH_WEIGHT=.15`, `CASE_SURVEILLANCE_LOGIT_SHIFT=-.03`, and `CASE_RESIDUAL_LOGIT_SD=.35`. The `-0.03` shift is an elicited modest penalty for below-target follow-up, unlisted chains and access barriers; it is not a transformation of the 86% follow-up percentage.

### Death reporting rate

The pathway model samples:

```text
S    ~ Beta(0.649*24, (1-0.649)*24)
Rcom ~ Beta(0.32*8,    (1-0.32)*8)
Rfac ~ Beta(0.90*18,   (1-0.90)*18)

Rdeath_raw = 1 / [S/Rcom + (1-S)/Rfac]
Rdeath     = expit(logit(Rdeath_raw) - 0.02 + Normal(0, 0.22^2))
```

The concentrations 24, 8 and 18 are uncertainty-shaping judgments, not sample sizes. The means `Rcom=.32` and `Rfac=.90` are also judgments: the former is lowered by the repeated community-death ascertainment failures, while the latter reflects greater visibility in formal care but allows residual loss and reconciliation. At the parameter means before the residual adjustment:

```text
1 / [0.649/0.32 + 0.351/0.90] = 0.413543551
```

This harmonic/pathway construction keeps deaths separate from cases and avoids treating the 22.449% failed-attempt rate as if it were the fraction of all deaths missed.

### CFR compatibility and separation from late reporting

For each joint case/death draw, the apparent CFR is reconciled weakly to a true-CFR centre of `0.47` with log-scale SD `0.25`, informed by the WHO Collaboratory outbreak-size synthesis, whose 90% true-CFR interval is approximately 0.39–0.60. The weight is:

```text
M = 1 - recent_case_fraction * Uniform(0, 0.75)
L = exp(Normal(0, 0.12^2))
implied_true_CFR = 0.489451477 * Rcase / (Rdeath * M * L)
weight = exp(-0.5 * [log(implied_true_CFR / 0.47) / 0.25]^2)
```

Draws with an implied true CFR at or above one receive zero weight. `M` and `L` only soften the CFR check; they do not alter `Rcase` or `Rdeath`. Thus the output is not a four-week forecast and does not count reports pending after the anchor as permanent underreporting.

## Quantiles, transforms and results

The model first computes weighted quantiles of the same unrounded reporting-rate distribution. For every probability `p`, it then applies the required monotone transforms:

```text
Q_underreporting_rate(p)   = 1 - Q_reporting_rate(1-p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1-p)
```

Displayed rates are rounded to three decimals and factors to two decimals only after these transforms. The exact 5th, 50th and 95th percentiles are:

| Metric | Reporting rate | Underreporting rate | Underreporting factor |
|---|---:|---:|---:|
| Cases | 0.265083 / **0.437296** / 0.639715 | 0.360285 / **0.562704** / 0.734918 | 1.56320 / **2.28678** / 3.77241 |
| Deaths | 0.272616 / **0.468888** / 0.691898 | 0.308102 / **0.531112** / 0.727384 | 1.44530 / **2.13271** / 3.66817 |

Each triplet is `lo90 / median / hi90`; the full set of 19 exact quantiles for all six rows is in the audit JSON and is what generated the CSV. For contextual scale only, dividing the anchor counts by the median reporting rates gives implied true totals of approximately **26,014 cases** and **11,875 deaths**. These are not revised official totals and are not forecasts of events after 14 November.

## Comparison with the mounted prior

The mounted prior was the 10 November forecast, anchored on 7 November at 10,920 cases and 5,323 deaths. It gave case underreporting factor **2.43 (1.50–4.39)** and death factor **2.18 (1.45–4.03)**. The current series adds 456 confirmed cases and 245 confirmed deaths, and the apparent CFR changes from `5,323/10,920 = 48.753%` to `5,568/11,376 = 48.945%`; this small change does not independently identify completeness because the increments combine new events, older reports and reconciliation.

This run changes the case model by adding the 11 November WHO 46% detection estimate as the largest component and reducing the prior case mixture’s reliance on older/indirect signals; the result is a modestly higher case reporting median and a narrower upper tail. It keeps the separate community/facility death model, slightly lowers community capture for continuing missed post-mortem and burial evidence, and applies a small residual death-surveillance penalty; the CFR compatibility step and improved facility visibility leave the death median factor close to the prior while reducing its upper tail. No change is made to the reporting-delay task.

## Sources and scope

Current DRC counts are only from the repository files:

- `data/processed/DRC_numerical_data_daily.csv` (latest DRC row used: 14 November 2026) and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the corresponding screened-report inventories, latest files screened through 16 November 2026. These provide qualitative and operational surveillance context; they are not substituted for the processed confirmed-count series.
- `reasoning/2026-11-10_underreporting-full.md` and `prior_forecasts/underreporting/2026-11-10_full.csv` were read as the prior, not copied as current evidence.

External public-health context, all published by the cutoff and accessed 17 November 2026:

1. WHO, [Member State Information Session PDF](https://apps.who.int/gb/MSPI/pdf_files/2026/11/Item1_11-11.pdf), **11 November 2026**. Used only for the population-level model estimate that 46% (45–48%) of national infections were detected; no current DRC case/death count from this PDF is used.
2. WHO Ebola Outbreak Analytics Collaboratory, [Outbreak Size](https://who-collaboratory.github.io/ebola-resources/outbreak-size/), page refreshed **16 October 2026**, analysis cutoff **10 October 2026**. Used for the 1.6–3.3× size synthesis, the model’s structural caveats, and the approximate 0.39–0.60 true-CFR interval; no current count from the page is used.
3. WHO, [Disease Outbreak News DON625](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625), published **6 November 2026**. Used for high-level confirmation of the 86% contact-follow-up indicator and continuing community-death ascertainment concerns; its current case/death totals are not used.
4. WHO, [Second IHR Emergency Committee meeting report](https://www.who.int/pitcairnislands/news/detail-global/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), **28 August 2026**. Used for the older 3–4× modelling signal, the statement that deaths can be relatively more reliable for growth assessment, and high-level access/surveillance context; no current count is used.
5. CDC, [Notes from the Field: Characteristics and Monitoring](https://www.cdc.gov/mmwr/volumes/75/wr/mm7535e1.htm), **10 September 2026**. Used only as high-level corroboration that surveillance, contact tracing, care-seeking, isolation and death-management indicators had gaps; no current count is used.
6. CDC Emerging Infectious Diseases, [Capture–Recapture to Estimate Underreporting of Ebola](https://wwwnc.cdc.gov/eid/article/21/12/15-0756_article), **December 2015**. Used for the general population-surveillance method rationale: overlapping lists can estimate reporting completeness. No capture–recapture estimate is applied here because the current repository has no linked overlapping registers.

No operational biological or clinical implementation material is used or summarized.

## Self-check

The generator completed these checks on the unrounded distributions and output:

- exactly **6 rows**, with the required header and no `horizon` or `days_from_anchor` column;
- `country = DRC`, `metric ∈ {cases, deaths}`, and all three required quantities per metric;
- reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors `>= 1`;
- per metric, all quantities are monotone transforms of the same reporting-rate distribution at the median and every bound;
- each row is ordered `lo90 <= lo80 <= ... <= lo10 <= median <= hi10 <= ... <= hi90`;
- case/death differences are produced by distinct, documented pathways and evidence; and
- every displayed CSV value is generated by the cited script and traceable to the exact quantiles in the audit JSON.

The output is therefore a present-state estimate of the share of cases and deaths through **14 November 2026** that may never be reported as confirmed, distinct from late reporting and distinct from a four-week forecast.
