# Present-state ascertainment nowcast — 3 August 2026

## Scope, anchor, and source discipline

This is a nowcast of **permanent under-ascertainment**: BDBV infections or BDBV deaths that will never appear in the national confirmed tally.  It is neither a forecast of case counts, regimes, or cross-border spread nor an estimate of late-reporting/backfill.  `forecast_date` is 2026-08-03, the frozen issue date is 2026-08-03T14:42:20Z, and all outbreak counts below are from repository files, not web searches.

| Country | `anchor_date` | confirmed cases | confirmed deaths | count source |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | `data/processed/DRC_numerical_data_daily.csv`, final row; provenance and INSP 1-August fallback in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; date and dashboard provenance in `data/processed/uganda/numerical_data_uganda_metadata.json` |

DRC has continued active transmission: `data/spread-summaries/spread_summary.json` records new confirmed cases through 31 July in five affected provinces.  I include Uganda because the task expressly specifies DRC and Uganda and Uganda had 15 imported plus five local linked cases, so it was not a single imported/recovered medevac-only episode.  Transparency caveat: the same repository source says Uganda's Ministry of Health declared its outbreak over on 28 July.  Thus the Uganda result is the permanent undercount attached to its latest national tally, not a claim of ongoing Ugandan transmission on 3 August.  France is excluded: its single imported case linked to the DRC outbreak had no secondary cases and monitored contacts completed follow-up (`spread_summary.json`).

The large DRC pools of 227 suspected cases, 690 persons in isolation, and 13,988 contacts under investigation at the anchor are deliberately not added to the permanent undercount: they may be negative or still enter the official series.  This also avoids confusing data harmonization and batch reporting with forever-missed disease.

## Estimand and combination method

For each country--metric, `p = reported / true` is the permanent reporting rate.  I elicited the five knots `[p05, p25, p50, p75, p95]` by triangulating the correlated operational signals below.  This is a bounded piecewise-linear quantile distribution for `p`, not a multiplication of contact tracing, testing, and burial proxies as though they were independent samples.  The output is a deterministic tail-reversed transformation of those same unrounded knots:

* `reporting_rate = p`
* `underreporting_rate = 1 - p`
* `underreporting_factor = 1 / p`

The CFR check is only a plausibility constraint.  For a matched cumulative tally,

`CFR_true = (reported deaths / reported cases) * p_cases / p_deaths`.

Crude CFR is biased while outcomes are unresolved; this is why formal CFR methods account for outcome delay ([Nishiura et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19718434/)).  We lack onset-to-outcome and line-list data, so I did **not** fit a delay-deconvolution model.  Capture--recapture is also unavailable: the repository has no two independent, record-linked case lists; alerts, lab results, contacts, and burial records are operationally dependent.

Applied external severity benchmark, used only for the DRC plausibility check: a recent BDBV evidence review gives a historical CFR range of 25--51% ([PubMed record](https://pubmed.ncbi.nlm.nih.gov/42426656/)).  The repository independently records WHO's previous *reported* BDBV CFRs of 30% in Uganda (2007) and 50% in DRC (2012) in `data/web_research/flexible_summary.json`.  These are not imported 2026 case counts or assumed infection-fatality ratios.  Evidence from the 2014--16 epidemic identifies non-hospitalized deaths that never reach safe-and-dignified-burial sampling as a principal undercount mechanism ([Dalziel et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806896/)); it supports use of the current burial evidence, not transfer of a numerical reporting rate.

## DRC evidence, arithmetic, and combined distribution

At the 1-August anchor, the reported cumulative CFR is `1,657 / 3,748 = 0.442`.  The outcome-resolved ratio is `1,657 / (1,657 + 708) = 0.701`, showing why the cumulative crude ratio alone cannot be read as final severity.

| Metric | Signal and arithmetic from the repository | Net implication for permanent ascertainment |
|---|---|---|
| Cases | WHO's reported assessment was that true outbreak scale could be two to four times official figures (`data/web_research/other_findings_summary.json`), equivalent to `p_cases` about 0.25--0.50. | Principal quantitative case anchor; permits substantial missed mild/community infection. |
| Cases | 13,988/17,472 contacts under follow-up were seen on 1 August = **80.1%**, below the 95% target; provincial values were 83.4% Ituri, 75.1% North Kivu, 66.7% Haut-Uélé and 66.2% Tshopo.  Damas, Logo and Kambala had no usable data (`data/context-summaries/context_summary.json`; `data/npi-summaries/npi_summary.json`). | Lowers case `p` and broadens its lower tail; coverage of known contacts is not itself the all-case reporting rate. |
| Cases | Only **32.4%** of confirmed infections were detected through contact follow-up; the summary attributes many infections outside known lists to insecurity, displacement/mobility, delayed detection, resistance and incomplete investigation.  Mistrust, refusals/fleeing referral, insufficient proximity laboratories, and non-compliant/missing forms in Tshopo continued into 30--31 July (`context_summary.json`; `data/web_research/acceptance_summary.json`). | Supports a reporting median below the WHO scale midpoint.  The cleared North-Kivu backlog is treated as late reporting rather than permanent loss. |
| Deaths | **62.8%** of deaths during 20--26 July occurred outside designated treatment centres (`context_summary.json`).  Only **13/32 = 40.6%** health zones reported burial-pillar data on 1 August. | Deaths are more conspicuous than mild infection but have a sizeable unobserved community component; lowers death `p` and creates a low tail. |
| Deaths | Refusal of post-mortem swabbing and safe burial persisted in Mandima, Mambasa, Nyankunde, Aru and Bambu; attacks, insecurity and payment disruption impeded burial work (`context_summary.json`; `data/web_research/acceptance_summary.json`). | Supports missing unswabbed deaths rather than assuming all community deaths were captured. |
| Both | Response included active/community-death review, 19 testing units and ongoing safe burials, while data remained provisional with laboratory/surveillance discrepancies and batch harmonization (`data/npi-summaries/npi_summary.json`; `context_summary.json`). | Prevents both perfect ascertainment and an extreme near-zero reporting assumption. |

The resulting reporting knots are cases `[0.20, 0.27, 0.36, 0.46, 0.56]` and deaths `[0.32, 0.40, 0.48, 0.58, 0.70]`.  They retain the independently reported two-to-four-times scale assessment as the main case constraint and give deaths better median ascertainment, but not near-complete ascertainment.  CFR cross-check at the medians: `0.442 * 0.36 / 0.48 = 0.332`, which is within the applied historical 25--51% BDBV range.  Implied median corrected totals, for context only, are `3,748 / 0.36 = 10,411` cases and `1,657 / 0.48 = 3,452` deaths.

## Uganda evidence, arithmetic, and combined distribution

| Metric | Signal and arithmetic from the repository | Net implication for permanent ascertainment |
|---|---|---|
| Cases | At 28 July, **821/831 = 98.8%** of listed contacts had completed 21-day follow-up, zero were active, 594 alerts had been verified, and 2,482 people tested (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`). | High case ascertainment; it supports a markedly higher `p_cases` than DRC but not 1.0. |
| Cases | All 20 detected patients had an outcome (18 recoveries, two deaths); the latest case was 21 June.  Uganda deployed digital tracing, quarantine/isolation, official and unofficial border screening and risk communication (`data/npi-summaries/npi_summary.json`; `data/spread-summaries/spread_summary.json`). | Completion and closure reduce the chance of a permanent missing tail; small event size keeps the 5th percentile conservative. |
| Deaths | Uganda enhanced nationwide reporting and swabbing of non-trauma deaths, especially in border districts and Kampala (`data/npi-summaries/npi_summary.json`).  There is no repository signal of safe-burial refusal or a community-death gap in Uganda. | Death reporting is somewhat more complete than case reporting, while only two observed deaths leaves uncertainty. |
| Both | Cross-border trucking and informal crossings continued and WHO assessed high reintroduction risk on 26 July (`data/context-summaries/context_summary.json`; mobility description at `data/processed/README_bdbv2026_mobility_data.md`). | Keeps all knots below 1.0; it does not add future imports or forecast a new chain. |

The combined reporting knots are cases `[0.70, 0.82, 0.90, 0.95, 0.98]` and deaths `[0.82, 0.90, 0.95, 0.98, 0.995]`.  The observed CFR is `2/20 = 0.10`.  It is too sparse, and includes 15 imported cases plus response/care selection, to force the historical BDBV CFR benchmark onto ascertainment; doing so would falsely interpret outcome heterogeneity as missed disease.  Median implied totals are `20 / 0.90 = 22.2` cases and `2 / 0.95 = 2.11` deaths, expectations rather than fractional persons.

## Self-check

`forecasts/underreporting/2026-08-03_full.csv` has the requested exact header and no horizon columns.  It has 12 rows: six per included country (three quantities × two metrics).  All 12 reporting rates are in `(0,1]`, all underreporting rates in `[0,1)`, and all factors are at least one.  Each row is ascending as `lo90 <= lo50 <= median <= hi50 <= hi90`.

For every country--metric group, the underreporting-rate and factor bounds are the reverse-tail transforms of the reporting-rate knots: `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1 / reporting_rate`.  Any tiny apparent discrepancy is only output rounding (rates to three decimals; factors to two).  The country difference is driven by DRC's active insecure, partially observed community epidemic versus Uganda's completed tracing and enhanced death surveillance; the within-country case/death differences follow the distinct detection mechanisms documented above.
