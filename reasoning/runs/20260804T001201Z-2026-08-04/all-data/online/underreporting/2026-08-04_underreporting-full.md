# Present-state permanent-under-ascertainment nowcast — 4 August 2026

## Scope, issue time, sources, and anchors

This is a nowcast of the part of the 2026 Bundibugyo virus disease (BVD) burden that will **never** enter the national confirmed series.  It is not a four-week count, regime, or spillover forecast, and it excludes late lab confirmation, retrospective reclassification, and batch harmonisation that may still backfill the official figures.  `forecast_date` is 2026-08-04; the frozen source issue time is 2026-08-04T07:57:49Z (commit `d695c2d35e5c4eeb195b0f95cdcf2554c32df5aa`).

All 2026 outbreak counts and operational signals are from the repository.  I read the newest numerical series, the context/spread/NPI/pharma summaries, the acceptance/effectiveness/other-findings/flexible research summaries, and the mobility-data description.  I inspected the 3-August reasoning and prior CSV only for comparison/calibration; I did not use either as data or copy it as this run's result.

| Country | `anchor_date` | reported confirmed cases | reported confirmed deaths | count source and reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-02 | 3,802 | 1,707 | final row of `data/processed/DRC_numerical_data_daily.csv`; `DRC_numerical_data_daily_metadata.json` identifies this as the INSP 2-August fallback and gives the same values.  It is preferred over non-date-matched media/aggregator totals. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and the dashboard date/provenance in `data/processed/uganda/numerical_data_uganda_metadata.json`. |

DRC is active: `data/spread-summaries/spread_summary.json` records 58 new confirmed cases on 2 August, 51 affected health zones in five provinces, and active transmission.  I include Uganda because the task designates DRC and Uganda as affected countries; Uganda's 20 cases include 15 imported and five linked local cases, so it is not a single medevac-only event.  The same repository evidence records Uganda's Ministry of Health declaration of outbreak end on 28 July.  Thus its result is a permanent-ascertainment assessment attached to the last national tally, not an assertion of ongoing Ugandan transmission.  France is excluded: it has one imported case linked to the DRC outbreak, no secondary transmission, and monitored contacts completed follow-up (`spread_summary.json`).

The DRC series also has 275 suspected cases, 707 people in isolation, and 14,466 persons under investigation at the anchor.  I do not add those figures to the permanent uncount because they may ultimately test negative or enter the official count; doing so would conflate a nowcast of never-captured disease with ordinary reporting delay.

## Estimand and calculation

For country `j` and metric `m`, let `p_jm = reported / true`, where `p` is the **permanent reporting rate**.  I elicited five quantile knots `[p05, p25, p50, p75, p95]` by triangulating the operational signals below.  The resulting distribution is bounded and piecewise-linear in quantile space; signals are deliberately not multiplied as independent probabilities, because surveillance, care seeking, tracing, laboratory access, and burial access are correlated.

The CSV rows are exact monotone transforms of the same unrounded knots:

* `reporting_rate = p`;
* `underreporting_rate = 1 - p`; and
* `underreporting_factor = 1 / p`.

Accordingly, the lower/upper quantiles reverse for the latter two quantities: for example, factor `lo90 = 1/p95` and `hi90 = 1/p05`.  The source evidence identifies under-ascertainment but does not identify a record-linked second list, so I did not fit capture--recapture: the method requires cross-referenced source lists and is vulnerable to dependence between them ([Santé publique France overview](https://www.santepubliquefrance.fr/en/docs/article/capture-recapture-method-epidemiology-principles-limitations-and-applications)).  Nor are onset-to-outcome records available to fit CFR delay deconvolution.  A cumulative crude CFR during an evolving outbreak is biased by unresolved outcomes; formal confirmed-CFR methods explicitly correct that right censoring ([Nishiura et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19718434/)).

I use the crude-CFR calculation only as a plausibility constraint, not an estimator:

`CFR_true = (reported deaths / reported cases) × p_cases / p_deaths`.

The applied historical severity benchmark is BDBV CFR 25–51% from a systematic scoping review ([Boatemaa et al., 2026](https://pubmed.ncbi.nlm.nih.gov/42426656/)); the repository separately records WHO's reported BDBV CFRs of 30% in Uganda (2007) and 50% in DRC (2012) in `data/web_research/flexible_summary.json`.  These are severity benchmarks, not current-outbreak data and not infection-fatality ratios.  Evidence from Ebola reporting analyses also identifies non-hospitalized deaths that do not reach safe-burial/swab systems as a primary undercount mechanism ([Dalziel et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806896/)); it informs interpretation of current burial evidence rather than supplying a transferred numerical reporting rate.

## DRC: evidence, arithmetic, and distribution

The 2-August apparent cumulative CFR is `1,707 / 3,802 = 0.449`.  The simple outcome-resolved ratio is `1,707 / (1,707 + 727 recovered) = 0.701`, which confirms why the apparent cumulative ratio cannot be treated as final severity.

| Metric | Current repository signal and arithmetic | Direction and treatment in the elicitation |
|---|---|---|
| Cases | The WHO assessment reported in `data/web_research/other_findings_summary.json` was that true outbreak scale could be two to four times official figures: `p_cases ≈ 1/4` to `1/2`. | Main quantitative case constraint; centres the reporting distribution below one half. |
| Cases | On 2 August, teams saw `14,466 / 18,276 = 79.2%` of contacts under follow-up, below the 95% target.  Performance was 82.1% in Ituri, 74.7% in North Kivu, 66.7% in Haut-Uélé; Tshopo did not report.  Mangala, Fataki, and Bunia accounted for 76.5% of unseen Ituri contacts, and Kambala/Logo/Damas had no contacts listed despite infections (`data/context-summaries/context_summary.json`; `data/npi-summaries/npi_summary.json`). | Lowers case `p` and broadens its lower tail.  Known-contact completion is not mistaken for population case capture. |
| Cases | Only 32.4% of confirmed infections were detected through contact follow-up; WHO attributed the rest to insecurity, displacement/mobility, delayed detection, resistance, and incomplete investigation.  Proximity laboratories remained needed; Haut-Uélé had one of 13 planned laboratories operational and Tshopo had unreliable/incomplete specimen documentation (`context_summary.json`; `npi_summary.json`). | Supports material missed community/mild infection.  The cleared North-Kivu backlog is late reporting, so it is not counted as permanent loss. |
| Cases and deaths | Mistrust, refusal/fleeing of referral, insecurity/attacks, overloaded treatment capacity, and count reclassification/harmonisation persisted.  On the latter, the 2-August report documented retrospective North-Kivu reclassification and inconsistent/stale provincial tables (`context_summary.json`; `data/web_research/acceptance_summary.json`; `data/pharma-summaries/pharma_summary.json`). | Keeps `p` far below 1 but treats expected reconciliation/backfill as uncertainty, not automatically as permanent undercount. |
| Deaths | The latest burial-alert completion was 82%, but nine refusals remained in Nia-Nia, Mandima, Bunia and Nyankunde.  Burial-pillar reporting was only `16 / 32 = 50%` of Ituri health zones on 2 August (`context_summary.json`). | Deaths are more visible than mild cases but the incomplete alert/burial chain supports substantial unrecorded death risk and the low-`p` tail. |
| Deaths | North Kivu had very late detection: 48% of that day's suspected patients were community deaths; mortality within treatment centres was 35%.  Deaths continued predominantly before designated-centre access (`context_summary.json`). | Lowers death `p`, but not to case `p`: some community deaths still generate alerts and there are active mortality/safe-burial systems. |

The combined DRC reporting knots are:

| Metric | `[p05, p25, p50, p75, p95]` | Implied median corrected total (context only) |
|---|---|---:|
| Cases | `[0.20, 0.27, 0.36, 0.46, 0.56]` | `3,802 / 0.36 = 10,561` |
| Deaths | `[0.34, 0.42, 0.50, 0.60, 0.72]` | `1,707 / 0.50 = 3,414` |

The death median is slightly higher than the prior-day calibration because the newest source records 82% burial-alert completion and 121 safe burials across Ituri/North Kivu, while retaining unresolved refusal and reporting-completeness gaps.  This is a data-based recalibration, not a change to case counts.  CFR plausibility at the medians is `0.449 × 0.36 / 0.50 = 0.323`, inside the applied 25–51% historical BDBV range.  The wide tails retain uncertainty from unresolved outcomes, incomplete reporting, active transmission, and the fact that WHO's two-to-four statement is an assessment rather than a line-list estimate.

## Uganda: evidence, arithmetic, and distribution

| Metric | Current repository signal and arithmetic | Direction and treatment in the elicitation |
|---|---|---|
| Cases | At the 28-July anchor, `821 / 831 = 98.8%` listed contacts had completed 21-day follow-up, none was active; 594 alerts had been verified and 2,482 people tested (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).  The final case was 21 June and all identified contacts completed institutional quarantine/follow-up (`data/npi-summaries/npi_summary.json`; `data/web_research/effectiveness_summary.json`). | Strong evidence for high reporting; event size of 20 and cross-border/informal crossing exposure justify a conservative low tail rather than `p = 1`. |
| Deaths | Uganda enhanced nationwide reporting and swabbing of non-trauma deaths, especially in border districts and Kampala (`npi_summary.json`).  There is no repository signal of burial refusal, missing community deaths, or a laboratory backlog in Uganda. | Death reporting is more complete than case reporting, but only two observed deaths makes the interval necessarily judgmental. |
| Both | Official and unofficial crossings remained a reintroduction exposure: static repository mobility data cover seven Uganda-side PoEs with 4,357 mean daily passengers, but are incomplete and not a time series (`data/processed/README_bdbv2026_mobility_data.md`).  This is used only to keep a permanent unobserved tail, not to add future imports. | Supports high but non-perfect `p`; no forecasted new transmission is included. |

The combined Uganda reporting knots are cases `[0.70, 0.82, 0.90, 0.95, 0.98]` and deaths `[0.82, 0.90, 0.95, 0.98, 0.995]`.  The observed cumulative CFR is `2 / 20 = 0.10`; with 15 imported cases, completed outcomes, modern response/care selection, and only two deaths, forcing the historical 25–51% benchmark onto this small event would create a spurious undercount estimate.  Median implied totals are `20 / 0.90 = 22.2` cases and `2 / 0.95 = 2.11` deaths, expectation values provided only for interpretation.

## Output checks

The output `forecasts/underreporting/2026-08-04_full.csv` has the exact requested header, no horizon columns, 12 rows, and six rows per country.  It contains exactly two countries × two metrics × three quantities.  Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1; no rate is perfect ascertainment.

For all four country–metric groups, `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.  The `underreporting_rate` and `underreporting_factor` values are the reverse-tail transforms of the reporting-rate knots for the median, 50%, and 90% bounds; small differences from exact equalities arise only from formatting rates to three decimals and factors to two.  The documented country contrast reflects active, insecure and incompletely observed DRC transmission versus completed high-coverage Ugandan follow-up; the case/death contrast reflects different symptom/death visibility and the specific community-burial evidence above.
