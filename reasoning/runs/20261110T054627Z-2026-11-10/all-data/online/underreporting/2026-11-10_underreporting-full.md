# DRC permanent-underreporting nowcast — 10 November 2026

This is a **present-state nowcast of permanent under-ascertainment**, not a forecast of future counts. It estimates the eventual fraction of true DRC Bundibugyo virus disease cases with onset through the anchor and true deaths through the anchor that will ever be reported as confirmed. Reports arriving after the anchor remain in the eventual-reporting numerator, so reporting delay is deliberately separate.

- Forecast date: **2026-11-10**
- Frozen issue time: **2026-11-10T06:09:12Z**
- Country: **DRC**
- Output: `forecasts/underreporting/2026-11-10_full.csv`
- Generator: `reasoning/code/underreporting_nowcast_2026-11-10.py`
- Machine-readable parameters, exact unrounded quantiles and validation: `reasoning/code/2026-11-10_underreporting-audit.json`

## Anchor and repository evidence

The latest eligible row at or before the issue time in `data/processed/DRC_numerical_data_daily.csv` is **7 November 2026**. It reports **10,920 cumulative confirmed cases** and **5,323 cumulative confirmed deaths**. These are the only current-outbreak case and death totals used in the calculation. The series metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, identifies the 7 November row as an INSP fallback; the processed series remains the required reference.

The apparent confirmed CFR is

```text
5,323 / 10,920 = 0.487454212 (48.745%)
```

For a conservative outcome-maturation nuisance check, the latest case total no later than 28 days before the anchor is 8,978 on 10 October. The report-date proxy for the recent share is

```text
(10,920 - 8,978) / 10,920 = 1,942 / 10,920 = 0.177838828.
```

This proxy only prevents recent, unfinished outcomes from being mistaken for permanent loss. It is not a model of reports arriving late.

I reviewed the newest processed series and metadata; the current context, spread, NPI and pharmaceutical summaries and source inventories; all current web-research summaries; the mobility inventory and README; and the 3 November prior forecast and reasoning. The mobility products are historical or partial movement/access measures, not an ascertainment audit, so no mobility multiplier is used. The processed suspected-case fields stop in August and provide no final disposition for suspected illnesses; they therefore cannot quantify the current share of suspected cases never confirmed.

## Triangulated signals

| Signal | Repository value or external context | Direction and model use |
|---|---|---|
| Apparent CFR | `5,323 / 10,920 = 48.745%`; 17.784% of reported cases fall in the 28-day recent proxy window. | High relative to some historical BDBV experience, but compatible with the current model's broad true-CFR range. Used only in a weak joint compatibility weight after allowing outcome maturation and relative reconciliation. |
| Newer outbreak-size synthesis | The WHO Collaboratory's 16 October synthesis, with 10 October cutoff, gives 14,028–29,258 infections against 8,978 confirmations: `14,028/8,978=1.562` and `29,258/8,978=3.259`, summarized as **1.6–3.3 times**. | Main case component (55%). It directly supports under-detection, but infections are not exactly the onset-defined symptomatic-case target and the estimate is model-based without completeness data. |
| Older size assessment | WHO's 28 August IHR committee report says triangulation suggested the epidemic was **3–4 times** surveillance. | High-undercount case component (25%), downweighted for age and shared structural assumptions. |
| Conservative target-mismatch scenario | Elicited case factor **1.25–2.0** (reporting 0.50–0.80 before residual variation). | A 20% counterweight because neither external multiplier exactly measures the requested onset-defined case target. It also represents the possibility that visibility improved after the older assessments. |
| Listed-contact follow-up and listing gaps | The repository summaries and WHO's 6 November update report a 14-day average of **86%**, 9 percentage points below the 95% target. Earlier WHO assessment says the listed-contact denominator itself was sparse and only about 20% of cases were being identified through listed contacts. Recent repository summaries also record missing provincial follow-up reports, insecurity-related interruption, and contacts leaving observation. | Supports missed transmission chains and a modest downward case-reporting update. The 86% is not inverted: it applies only to listed contacts. It motivates a small `-0.06` log-odds shift plus broad residual uncertainty. |
| Alert/care-access cascade | The repository context summary reports that during 26 October–1 November only **53.1%** of investigated suspected patients were isolated and transferred within 24 hours, versus 54.9% the previous week. It also records strikes, insecurity, refusal/resistance, service-access gaps and interruption of response work through early November. | Supports later detection and some cases never entering the confirmed series. It is not a population denominator, so it changes direction and uncertainty rather than being converted mechanically. |
| Community-death share | The latest complete weekly signal in the repository says **64.9%** of confirmed deaths during 26 October–1 November occurred in the community; the share was 64.3% in the previous week and 87.0% on 1 November. | Sets the mean reported-community pathway share `S` to 0.649. High community visibility of fatal illness helps detection, but death confirmation remains easier to miss outside formal care. |
| Missed death ascertainment and burial barriers | The repository summary gives **11 of 49 intended death-ascertainment attempts unsuccessful** in Ituri on 1 November: `11/49=0.22449`. It also records further failures, resistance, outstanding burial requests and insecurity in early November. | Supports a low and wide community-death capture component. The 22.4% is an attempt-specific failure rate, not the fraction of all true deaths missed; it is not inverted or applied directly. |
| Data harmonisation | The series and context summaries document retrospective reconciliation and unresolved internal inconsistencies. | Widens uncertainty. Reconciled or late data are not treated as permanent underreporting merely because they were absent at an earlier issue time. |

The permitted evidence does **not** provide a linked all-case or all-death list, independent population validation sample, capture–recapture overlaps, final disposition for every suspected illness, complete onset-to-outcome histories, or a denominator of all deaths that never generated an alert. Mild/non-alerted illness, never-reached households and completely unseen deaths therefore remain only indirectly informed. This is an evidence-calibrated elicitation with simulation, not a measured completeness survey.

## External population-level sources

No web case or death total is used as a current-outbreak input. Current totals come only from the processed repository series. The following public sources inform model context and were published before the issue time:

1. WHO Ebola Outbreak Analytics Community of Practice, [Outbreak Size](https://who-collaboratory.github.io/ebola-resources/outbreak-size/), page refreshed **16 October 2026**, analysis cutoff **10 October 2026**, accessed **10 November 2026**. Used for the 1.6–3.3× model-based infection multiplier, its stated target limitations, and the Abbott-model true-CFR centre/interval.
2. WHO, [Second meeting of the IHR Emergency Committee](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published **28 August 2026**, accessed **10 November 2026**. Used for the older 3–4× triangulation, greater relative ascertainment of fatal outcomes, sparse contact listing, and insecurity-limited surveillance.
3. WHO, [Disease Outbreak News: DRC, Kenya and Nigeria](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625), published **6 November 2026**, accessed **10 November 2026**. Used only to corroborate population-level qualitative surveillance context and the 86% listed-contact follow-up statistic; its case/death totals are not model inputs.

No operational biological or clinical material from any source is used.

## Reproducible model

The generator uses Python's standard library, fixed seed **20261110**, and **400,000** joint draws. Every judgment call is a named constant in `reasoning/code/underreporting_nowcast_2026-11-10.py`.

### Named case-reporting parameters

| Parameter | Value | Basis |
|---|---:|---|
| `ABBOTT_FACTOR_LOW`, `ABBOTT_FACTOR_HIGH`, `ABBOTT_WEIGHT` | `1.6`, `3.3`, `0.55` | Most recent multi-model outbreak-size signal; largest weight, limited by infection/case target mismatch. |
| `WHO_AUGUST_FACTOR_LOW`, `WHO_AUGUST_FACTOR_HIGH`, `WHO_AUGUST_WEIGHT` | `3.0`, `4.0`, `0.25` | Older WHO triangulation; reduced weight for age. |
| `CONSERVATIVE_FACTOR_LOW`, `CONSERVATIVE_FACTOR_HIGH`, `CONSERVATIVE_WEIGHT` | `1.25`, `2.0`, `0.20` | Elicited counter-scenario for target mismatch and possible improved visibility. |
| `CASE_RESIDUAL_LOGIT_SD` | `0.42` | Residual geographic, definitional and surveillance heterogeneity beyond the mixture. |
| `RECENT_SURVEILLANCE_LOGIT_SHIFT` | `-0.06` | Elicited odds multiplier `exp(-.06)=0.942`, reflecting new below-target follow-up and interruption evidence without treating those operational percentages as population completeness. |

For each draw, a factor `F0` is selected from the mixture:

```text
F0 ~ LogUniform(1.6, 3.3) with probability .55
     Uniform(3.0, 4.0)    with probability .25
     LogUniform(1.25, 2.0) with probability .20

Rcase = expit(logit(1/F0) - 0.06 + Normal(0, 0.42^2)).
```

`Rcase` is the eventual case reporting rate.

### Named death-reporting parameters

| Parameter | Value | Basis |
|---|---:|---|
| `COMMUNITY_SHARE_MEAN`, `COMMUNITY_SHARE_CONCENTRATION` | `.649`, `24` | Latest complete reported community-death share; concentration is elicited, not a sample size. |
| `COMMUNITY_CAPTURE_MEAN`, `COMMUNITY_CAPTURE_CONCENTRATION` | `.34`, `8` | Broad eventual capture among the community-death pathway, lowered from the prior `.36` after continuing death-ascertainment failures and access/resistance evidence. It is not `1-11/49`. |
| `FACILITY_CAPTURE_MEAN`, `FACILITY_CAPTURE_CONCENTRATION` | `.88`, `18` | Higher visibility of deaths in formal care, with residual loss and reconciliation uncertainty; elicited. |

```text
S    ~ Beta(.649*24, (1-.649)*24)
Rcom ~ Beta(.34*8, (1-.34)*8)
Rfac ~ Beta(.88*18, (1-.88)*18)
Rdeath = 1 / [S/Rcom + (1-S)/Rfac].
```

`S` is the share among **reported** deaths. If `D` deaths are reported, the implied true total is `S*D/Rcom + (1-S)*D/Rfac`, producing the harmonic expression. At parameter means, this construction gives

```text
1 / [.649/.34 + .351/.88] = 0.43333.
```

That is a parameter-mean check, not the posterior median.

### Weak CFR compatibility weight

The Abbott synthesis centres true CFR near 0.47 and gives a 90% interval of roughly 0.39–0.60. I use `TRUE_CFR_MEDIAN=.47` but deliberately widen the soft log-scale compatibility width to `TRUE_CFR_LOG_SD=.25` to cover target, place and model uncertainty.

Other named nuisance parameters are `MATURATION_WINDOW_DAYS=28`, `RECENT_OUTCOMES_UNREALIZED_MIN=0`, `RECENT_OUTCOMES_UNREALIZED_MAX=.75`, and `RELATIVE_ARRIVAL_LOG_SD=.12`. For each joint draw:

```text
A = 5,323 / 10,920 = .487454212
recent_fraction = (10,920 - 8,978) / 10,920 = .177838828
U ~ Uniform(0, .75)
M = 1 - recent_fraction*U, hence M is in [.866621, 1]
L = exp(Normal(0, .12^2))
implied_true_CFR = A * Rcase / (Rdeath * M * L)
weight = exp(-.5 * [log(implied_true_CFR/.47)/.25]^2).
```

Draws with implied true CFR at least one receive zero weight. The total retained simulation weight is **149,709.4521**. `M` and `L` affect only this weak compatibility weight; they never enter either reporting rate. Thus pending outcomes, notification timing and reconciliation are not themselves counted as permanent underreporting.

### Quantiles and transforms

Weighted reporting-rate quantiles are evaluated at `p=.05,.10,...,.95`. The other quantities are computed from the same unrounded distribution, never independently:

```text
Q_underreporting_rate(p)   = 1 - Q_reporting_rate(1-p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1-p).
```

Rates are rounded to three decimals and factors to two decimals only after the transforms. The audit JSON records all 19 exact quantiles for all six rows, making every displayed CSV cell traceable to the code and parameters.

## Results and contextual totals

| Metric | Eventual reporting, median (90%) | Never reported, median (90%) | Underreporting factor, median (90%) |
|---|---:|---:|---:|
| Cases | .412 (.228–.667) | .588 (.333–.772) | **2.43 (1.50–4.39)** |
| Deaths | .458 (.248–.692) | .542 (.308–.752) | **2.18 (1.45–4.03)** |

Deaths are estimated to be somewhat better reported than cases because a fatal outcome is more visible and the older WHO assessment explicitly viewed deaths as relatively more reliable. The gap is limited because almost two-thirds of reported deaths occur in the community pathway and recent evidence shows missed death ascertainment, burial barriers and access disruption.

For context only, the unrounded median rates imply anchor-scaled totals of approximately

```text
cases:  10,920 / .412235657 = 26,490 (90%: 16,362–47,959)
deaths:  5,323 / .458309608 = 11,614 (90%:  7,693–21,443).
```

These are not forecasts of future events, revised official totals, or estimates of reports pending after the anchor.

## Comparison with the mounted prior

The mounted 3 November forecast was anchored on 31 October at 10,467 cases and 5,103 deaths. Its case factor was **2.40 (1.41–4.42)** and death factor **2.14 (1.42–3.99)**. The processed series now adds `10,920-10,467=453` confirmations and `5,323-5,103=220` deaths. Apparent CFR changes from `5,103/10,467=48.7532%` to `48.7454%`, a negligible **-0.0078 percentage-point** change. Those increments combine newly reported events, reports of older events and reconciliation, so they cannot validate permanent completeness.

The update removes the prior's expired 31 October projection component and replaces it with the explicit 1.25–2.0 conservative target-mismatch scenario. The newer interruption evidence adds the small `-0.06` case log-odds shift; the community-death share is updated from .67 to .649; and continuing missed-death evidence lowers mean community capture from .36 to .34. The result is a small increase in both median factors, while the stable apparent CFR and lack of a direct completeness study argue against a large shift or a narrower interval.

## Main uncertainties and self-check

The largest uncertainties are structural: external size models target infections rather than exactly onset-defined symptomatic cases; case and death reporting are geographically heterogeneous; listed-contact follow-up excludes unlisted contacts; community-death attempts do not enumerate completely unseen deaths; and current data do not identify final outcomes for all suspected illnesses. The CFR check cannot separately identify case capture, death capture and outcome timing, so it is intentionally weak.

The generator verifies:

- exactly **6 rows** and the required **24-column** header, with no horizon fields;
- `reporting_rate` in `(0,1]`, `underreporting_rate` in `[0,1)`, and `underreporting_factor >= 1` for every exact value;
- for each metric, all three quantities are exact monotone transforms of the same unrounded reporting-rate distribution at the median and every bound;
- ordering `lo90 <= ... <= lo10 <= median <= hi10 <= ... <= hi90` for every row;
- DRC only, with two metrics and three quantities; and
- current-outbreak case/death counts sourced only from the in-repository processed series, with every external quantitative assumption cited above.

All checks passed. Displayed reciprocals can differ slightly if recomputed from rounded reporting rates; the audit JSON contains the exact values used before rounding.
