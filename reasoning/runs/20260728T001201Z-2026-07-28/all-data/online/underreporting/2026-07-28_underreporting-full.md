# Present-state ascertainment nowcast — 28 July 2026

## Scope, counts, and anchors

This is a nowcast of **permanent under-ascertainment**: infections and deaths that will never enter the confirmed national tally. It is not an incidence, regime, spillover, or +1--+4-week forecast, and it does not add reports that are merely delayed or still under investigation. `forecast_date` is 2026-07-28. Country-specific anchors preserve the latest reliable source date for each national series rather than falsely aligning different reporting cut-offs.

| Country | anchor_date | confirmed cases | confirmed deaths | primary repository evidence |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`; INSP provenance and matching latest dates in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` |

DRC is active: `data/spread-summaries/spread_summary.json` records transmission in five provinces and 48 health zones through 25 July. Uganda is also in scope as required: it has 15 imported and five local linked cases, so it is not a single recovered medevac-only episode. It is silent, not ended: its latest case was 21 June and its last patient discharge 16 July. France is excluded: its single self-reporting imported physician case had no secondary transmission and all five flight contacts completed monitoring, so it is the excluded imported-only situation (`spread_summary.json`).

## Estimand and method

For every country--metric pair, let `p = reported / true` be permanent reporting probability. I elicited its five quantiles `[p05,p25,p50,p75,p95]` from the signals below, treating shared causes (insecurity and distrust, for example) as correlated rather than multiplying weak proxies. A bounded, piecewise-linear quantile distribution through these points is the combined distribution. The CSV is then a deterministic transform:

* `reporting_rate = p`
* `underreporting_rate = 1 - p`
* `underreporting_factor = 1 / p`

The tail bounds reverse for the last two quantities, so no independently elicited intervals can conflict.

I used CFR deconvolution only as an internal constraint. The identity is `CFR_true = (reported deaths / reported cases) * p_case / p_death`. Standard early-epidemic CFR work shows why outcome delay must be addressed before using crude CFR as severity ([Nishiura et al., 2009](https://pubmed.ncbi.nlm.nih.gov/19718434/)); onset-to-death/outcome data are absent, so this is **not** a formal delay-deconvolution estimate. Capture--recapture is inappropriate: the repository has no two independent, record-linked case lists, and its alert, laboratory, contact, and burial lists are operationally dependent.

Applied external benchmark (plausibility constraint, **not** an assumed 2026 IFR): the 2024 meta-analysis estimated Bundibugyo CFR at 32.8% (95% CI 25.8--40.2) ([Izudi & Bajunirwe, PubMed](https://pubmed.ncbi.nlm.nih.gov/37992431/)). This agrees with the repository's WHO historical BDBV reported-CFR record of 30% (Uganda, 2007) and 50% (DRC, 2012) in `data/web_research/flexible_summary.json`. Published Ebola surveillance work identifies non-hospitalized, unswabbed community deaths as an important undercount source ([Dalziel et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806896/)); this supports use of the burial evidence rather than treating recorded deaths as complete.

The DRC's 340 current suspected cases, 773 in isolation, and 12,010 under investigation on 25 July are deliberately excluded from permanent undercount: they can be negative or reported later. I also do not replace INSP with the vague conflicting media tallies flagged for 27 July in `data/web_research/other_findings_summary.json`; the national series has a precise as-of date and is more authoritative.

## DRC evidence, arithmetic, and combination

At 25 July, crude confirmed CFR is `1,405 / 3,200 = 0.439`; resolved confirmed CFR is `1,405 / (1,405 + 571) = 0.711`. Neither estimates final severity because outcomes remain unresolved and detection differs by outcome.

| Metric | repository signal / arithmetic | combination effect |
|---|---|---|
| Cases | WHO's reported scale assessment is two--four times official figures (`data/web_research/other_findings_summary.json`): equivalent case `p` about 0.25--0.50. | Main quantitative anchor; central `p=0.38`, broad 90% range 0.22--0.58. |
| Cases | 32.4% of confirmed infections arose through contact follow-up; follow-up on 25 July was 75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo (`data/context-summaries/context_summary.json`). | Lowers case ascertainment and widens the low tail; it is not itself an all-case reporting probability. |
| Cases | Insecurity blocks alerts/referral; mistrust delays care; patients refused/fled isolation; local diagnostics, data integration and logistics remain insufficient. The North Kivu backlog was cleared by 5 July (`context_summary.json`; `data/web_research/acceptance_summary.json`). | Supports permanently missed mild/community infections, without treating late lab reports as permanently missed. |
| Deaths | 59.4% of deaths in 24 June--19 July and 65.4% in 13--19 July occurred outside treatment centres (`context_summary.json`). | Strong pre-referral mortality signal: deaths are incomplete but generally more visible than mild infections. |
| Deaths | Post-mortem/safe-burial resistance persisted; burial teams were attacked and operations were at times paralysed by insecurity and payment strikes (`context_summary.json`; `acceptance_summary.json`; `data/web_research/effectiveness_summary.json`). | Lowers death `p` and gives a broad low tail for unswabbed community deaths. |
| Both | DRC data are provisional/harmonized; response has 16 laboratory/testing units, active finding and community-death review (`context_summary.json`; `data/npi-summaries/npi_summary.json`). | Prevents inferring near-zero reporting or perfect ascertainment. |

Combined reporting quantiles are cases `[0.22, 0.29, 0.38, 0.47, 0.58]` and deaths `[0.35, 0.43, 0.50, 0.60, 0.72]`. Median CFR check: `0.439 * 0.38 / 0.50 = 0.334`, close to the 32.8% BDBV benchmark. It is a consistency check, not a fitted severity estimate. Median implied totals for context are `3,200 / 0.38 = 8,421` cases and `1,405 / 0.50 = 2,810` deaths.

## Uganda evidence, arithmetic, and combination

| Metric | repository signal / arithmetic | combination effect |
|---|---|---|
| Cases | At 21 July, 821/831 listed contacts completed follow-up (`0.988`), zero were active, 604 alerts were verified, and 2,482 persons tested (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`). | High ascertainment: central case `p=0.88`; small outbreak leaves a 0.68 low 90% tail. |
| Cases | Last case 21 June, no admissions, and all 20 have an outcome (18 recoveries, two deaths). Digital tracing, quarantine, isolation, enhanced non-trauma death swabbing and official/unofficial border screening were deployed (`uganda` data; `spread_summary.json`; `data/npi-summaries/npi_summary.json`). | Raises reporting probability but does not justify `p=1`. |
| Deaths | No repository signal of Uganda community deaths missed by burials; enhanced nationwide non-trauma death reporting and near-complete contact monitoring apply (`npi_summary.json`). | Death detection stronger than case detection: central `p=0.94`, with uncertainty because only two deaths occurred. |
| Both | Cross-border trucking and informal crossings continue; WHO still assessed high reintroduction risk despite no active Ugandan chain (`context_summary.json`). | Maintains non-perfect ascertainment; it is not a forecast of importations. |

Combined reporting quantiles are cases `[0.68, 0.80, 0.88, 0.93, 0.97]` and deaths `[0.82, 0.90, 0.94, 0.97, 0.99]`. Observed CFR is `2/20 = 0.10`, but two deaths, care differences and a silent episode make it too sparse to deconvolve against historical BDBV CFR; it widens uncertainty rather than re-centres `p`. Median implied totals are `20/0.88 = 22.7` cases and `2/0.94 = 2.13` deaths (expectations, not fractional events).

## Self-check

`forecasts/underreporting/2026-07-28_full.csv` has the exact requested header, no horizon columns, and 12 rows: six per country. All reporting rates are in `(0,1]`, underreporting rates in `[0,1)`, and factors at least one. Every group has ascending `lo90 <= lo50 <= median <= hi50 <= hi90`. The three quantities are tail-reversed transforms of the same unrounded `p` knots, so `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate` at corresponding quantiles; output differences are rounding only.
