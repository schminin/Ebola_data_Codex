# Turning-point forecast — 3 August 2026

## Scope and forecast frame

This is a **counts-only, point-in-time regime forecast** issued on 2026-08-03, using the frozen issue time `2026-08-03T14:42:20Z` and source commit `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`. It forecasts the reported curve's regime *at* each named Sunday endpoint relative to its anchor trajectory; it is not the probability that a change has occurred at any time before that endpoint and does not forecast case or death counts. Thus the four endpoint regimes are mutually exclusive and exhaustive, while the probabilities need not be monotone across horizons. `any_substantial_change` is exactly `plateau + peak_decline + reacceleration`; `continued_trend` is its complement.

The next four Sunday reporting week-endings on or after 2026-08-03 are **9, 16, 23 and 30 August**. The convention is directly consistent with the newest available numerical files: DRC has Sunday observations on 19 and 26 July, and Uganda has Sunday observations through 26 July. I use the actual latest report date as each anchor rather than artificially moving it to a Sunday.

Countries assessed are **DRC** and **Uganda**, as specified for this currently affected cross-border outbreak. Uganda remains included despite its zero-incidence reported chain because it is contained but not formally closed, and the frozen dashboard extract records 15 imported and 5 local cases—not a single imported/recovered case. No other country series exists in the frozen repository, so no additional country was added from web reporting. There is no such single-imported/recovered country in the available data to exclude.

## Sources and reproducibility

All current-outbreak numbers and country inclusion details come solely from the repository:

* `data/processed/DRC_numerical_data_daily.csv`, newest observation **2026-08-01**, supplies the DRC anchors (3,748 confirmed cases; 1,657 confirmed deaths). Its metadata (`data/processed/DRC_numerical_data_daily_metadata.json`) attributes the 1 August fallback row to the official [INSP Situation Report No. 79, 1 August 2026](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) and records its [PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf). These URLs are provenance recorded in the frozen metadata; no online count was substituted.
* `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, newest observation **2026-07-28**, supply Uganda's 20 confirmed cases and 2 deaths, plus zero active contacts and admissions, 18 recoveries, and the 15/5 imported/local split. `data/processed/uganda/numerical_data_uganda_metadata.json` identifies this as the frozen dashboard extract and reports dashboard-as-of 28 July; it contains no upstream URL, so none is invented.
* I read `reasoning/2026-07-28_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-07-28_full.csv` as priors for comparison only. All diagnostics and distributions here were freshly calculated from the newer frozen series.

Method interpretation—not outbreak counts—uses the following external sources, accessed 2026-08-03. Wallinga & Lipsitch, [*How generation intervals shape the relationship between growth rates and reproductive numbers*](https://pubmed.ncbi.nlm.nih.gov/17476782/) (2007), establishes that the growth-rate-to-R relationship depends on the generation-interval distribution; this is why the reported `Rt` values below are deliberately labelled a simple 14-day **proxy**, not a formal Rt estimate. Parag et al., [*Are epidemic growth rates more informative than reproduction numbers?*](https://pubmed.ncbi.nlm.nih.gov/35942192/) (2022), motivates reading the local log-growth rate alongside R rather than letting a model-dependent R estimate dominate. WHO's historical [DRC EVD Strategic Response Plan](https://cdn.who.int/media/docs/default-source/documents/drc-srp4-9august2019.pdf) (2019, Annex 1) illustrates branching-process use of time-varying R and that time-to-control is variable; it is used only as qualitative calibration, not as an imported parameter or a source of 2026 counts. WHO's [Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease) (24 April 2025) describes the control levers—surveillance, contact tracing, laboratory services, IPC, safe burials and community engagement—whose actual coverage is unavailable here.

The reproducible calculation/output path is `tmp/turning_point_diagnostics.py`. It reads only the two frozen country series, confirms anchors, writes `forecasts/turning_points/2026-08-03_full.csv`, and checks the 80-row schema and every probability identity.

## Diagnostic method

For non-zero cumulative series I calculate a comparable 14-day local growth estimate `r = ln(C_t/C_{t-14}) / 14`, doubling time `ln(2)/r`, and the prompt-specified approximate 14-day-generation `Rt proxy = exp(14r) = C_t/C_{t-14}`. This is a transparent summary of *reported cumulative growth*, not a renewal-model Rt: it cannot correct reporting delays, backfill, changing detection, or use onset dates. I also compare matched seven-day cumulative increments and the preceding 14-day window as a simple change-point screen. At zero recent incidence, rate, doubling time and Rt proxy are undefined, so I do not manufacture a denominator.

The probability elicitation then weighs (1) persistence of the observed local growth/decline, (2) evidence for a sustained change across adjacent windows, (3) documented reporting artifacts, (4) the time available for a response effect, and (5) sparse-count stochasticity. A `peak_decline` means a clear, sustained fall by the endpoint; an apparent rise followed by return to the present level is `plateau`. Death probabilities are held below the corresponding case `any_substantial_change` probability at the same endpoint to respect the requested 1–3 week outcome lag.

## Quantitative anchors and current regime read

### DRC — anchor 1 August 2026

The anchor is **3,748 confirmed cases and 1,657 confirmed deaths on 2026-08-01**. Cases grew from 2,344 on 18 July to 3,748: `3,748 / 2,344 = 1.599`, `r = ln(1.599)/14 = 0.0335/day`, doubling time `20.7 days`, and 14-day proxy `1.60`. The preceding 4–18 July window was 1,561 to 2,344: ratio `1.502`, `r = 0.0290/day`, doubling `23.9 days`, proxy `1.50`. Thus reported cases are **still strongly growing**, with a modest elevation versus early July but a slight deceleration from the immediately preceding 11–25 July window (`1.661`, `0.0363/day`, 19.1 days, proxy 1.66).

Deaths grew from 930 on 18 July to 1,657: `1,657 / 930 = 1.782`, `r = ln(1.782)/14 = 0.0413/day`, doubling `16.8 days`, proxy `1.78`. The 4–18 July comparison was 506 to 930: ratio `1.838`, `r = 0.0435/day`, doubling `15.9 days`, proxy 1.84; the 11–25 July window was even faster (702 to 1,405: ratio 2.001, `r = 0.0496/day`, doubling 14.0 days). Reported deaths are **still growing very rapidly but decelerating modestly**, consistent with their lagged response to cases.

Matched weekly increments show why this is not declared a peak: cases were +418 (11–18 July), +856 (18–25 July), then +548 (25 July–1 August), a final/previous weekly ratio of `548/856 = 0.64`; deaths were +228, +475, then +252, ratio `0.53`. The 22 July report alone added +369 cases and +236 deaths, and 27–30 July has a three-day reporting gap followed by a +245-case/+100-death aggregate. Those concentrations, plus right truncation at the newest report, mean the latest slowing could be a backlog/reconciliation or reporting-cadence effect rather than a transmission turning point. Conversely, the 1 August report still adds +74 cases and +36 deaths and both two-week ratios are well above one. No onset-date line list, testing volume, contact follow-up, intervention coverage, access/security, or death-backfill explanation is present in the supplied data, so neither a near-certain peak nor a clean acceleration call is defensible.

The balance is therefore: continued high growth remains the largest single named regime at every DRC case endpoint; plateau and then peak/decline gain mass with lead time if the recent deceleration is sustained; re-acceleration retains material mass because recent cumulative growth is high and the apparent deceleration is artifact-prone. For deaths, the same forces are shifted later and reduced at shorter leads because deaths lag cases and are especially liable to retrospective notification.

### Uganda — anchor 28 July 2026

The anchor is **20 confirmed cases and 2 deaths on 2026-07-28**. The latest non-zero daily case is +1 on 21 June; every reported daily observation from 22 June through 28 July is zero (37 days). The 28 July numerical dashboard extract has zero active contacts under follow-up and zero admissions, while retaining 18 recoveries. The reported chain is **quiescent/contained**, not a curve with estimable positive or negative exponential growth: growth rate, doubling/halving time and Rt proxy are undefined at zero incidence.

Continued quiescence is overwhelmingly the most likely endpoint regime. `reacceleration` is nevertheless kept non-zero because this is an included cross-border, not-formally-closed chain with five local cases, and a sustained local sequence—not an isolated imported/reclassified record—would change the regime. Small plateau/peak-decline mass represents late record correction or endpoint classification uncertainty in an already near-zero curve; it is not a claim of an unseen wave. Death-change mass is smaller throughout because an outcome change would normally follow a case change and the death series is sparse.

## Endpoint probability assessment

The table reports the three change components; `change` is their sum and `continued` is `1 - change`. All values are probabilities at the named endpoint, not cumulative event risks.

| Country / metric | Endpoint | continued | plateau | peak/decline | re-acceleration | change |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | Aug 9 | 0.47 | 0.22 | 0.15 | 0.16 | 0.53 |
| DRC cases | Aug 16 | 0.39 | 0.25 | 0.22 | 0.14 | 0.61 |
| DRC cases | Aug 23 | 0.34 | 0.25 | 0.28 | 0.13 | 0.66 |
| DRC cases | Aug 30 | 0.36 | 0.21 | 0.30 | 0.13 | 0.64 |
| DRC deaths | Aug 9 | 0.60 | 0.17 | 0.12 | 0.11 | 0.40 |
| DRC deaths | Aug 16 | 0.50 | 0.22 | 0.17 | 0.11 | 0.50 |
| DRC deaths | Aug 23 | 0.42 | 0.24 | 0.23 | 0.11 | 0.58 |
| DRC deaths | Aug 30 | 0.39 | 0.21 | 0.28 | 0.12 | 0.61 |
| Uganda cases | Aug 9 | 0.91 | 0.02 | 0.01 | 0.06 | 0.09 |
| Uganda cases | Aug 16 | 0.88 | 0.02 | 0.02 | 0.08 | 0.12 |
| Uganda cases | Aug 23 | 0.86 | 0.03 | 0.02 | 0.09 | 0.14 |
| Uganda cases | Aug 30 | 0.85 | 0.03 | 0.03 | 0.09 | 0.15 |
| Uganda deaths | Aug 9 | 0.96 | 0.02 | 0.01 | 0.01 | 0.04 |
| Uganda deaths | Aug 16 | 0.94 | 0.02 | 0.02 | 0.02 | 0.06 |
| Uganda deaths | Aug 23 | 0.92 | 0.03 | 0.02 | 0.03 | 0.08 |
| Uganda deaths | Aug 30 | 0.91 | 0.03 | 0.02 | 0.04 | 0.09 |

## Leading indicators and key uncertainty

For DRC, the decisive indicators are whether report-date weekly increments remain lower *across multiple complete weeks*, whether an onset-date curve independently peaks, and whether deaths follow a case slowdown after 1–3 weeks. A new isolated very large report, especially after a reporting gap, should be treated as a likely backlog signal until corroborated by subsequent reports; it is not by itself re-acceleration. Conversely, persistent high increments without another release-day concentration, or a rising confirmed sequence after an apparent pause, would favour continued growth/re-acceleration. Availability of contact-tracing completion, testing turnaround, isolation, geographic spread, safe-burial and access data would substantially narrow the distribution.

For Uganda, a locally acquired confirmed case followed by active contacts, admissions, or a sustained non-zero sequence is the principal re-acceleration indicator. Continuing zero reports with no active contacts/admissions would support continued quiescence; a one-off late correction or imported/reclassified case alone should not be read as sustained re-acceleration. The key uncertainty is that a zero reported count cannot distinguish perfect interruption from incomplete observation, particularly with a sparse small chain.

## Output self-check

`tmp/turning_point_diagnostics.py` produced 80 rows (40 per country) in `forecasts/turning_points/2026-08-03_full.csv` with the exact required header. It verifies every probability is in `[0,1]`, `continued_trend + any_substantial_change = 1`, `any_substantial_change = plateau + peak_decline + reacceleration` to 0.01, the death change probability does not exceed case change probability for the same country/horizon, and the Sunday leads are DRC +8/+15/+22/+29 and Uganda +12/+19/+26/+33 days. All component regime probabilities are interior; endpoint values were not constrained to be monotone.
