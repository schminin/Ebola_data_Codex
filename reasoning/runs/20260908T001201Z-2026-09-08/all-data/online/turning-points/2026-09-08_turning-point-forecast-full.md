# Turning-point forecast: 2026-09-08

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of reported case or death incidence changes at each weekly endpoint over the next four weeks. It estimates regime probabilities, not future count levels, spillover, under-ascertainment, or operational response. Each endpoint is compared with the current country anchor; the probabilities are point-in-time snapshots and are not cumulative or forced to be monotone.

Run context: forecast date 2026-09-08 UTC; shared issue time 2026-09-08T00:39:10Z; frozen source commit 79d81d2ebb870673624d6aebb4733bad9988cfda; task `turning-points`; online/all-data mode.

The outbreak reporting cadence is daily in the current DRC numerical file, while the newest INSP situation-report data cut is 2026-09-05 and its report was published/dated 2026-09-06. The next Sunday reporting week-endings on or after the forecast date are 2026-09-13, 2026-09-20, 2026-09-27 and 2026-10-04. These dates and lead times are recorded in the CSV.

## Countries included and excluded

- **Democratic Republic of the Congo (DRC): included.** The in-repository national series is active through 2026-09-05, and the spread summary continues to classify DRC transmission as active.
- **Uganda: retained at the requested cross-border scope.** The latest repository dashboard snapshot is quiescent through 2026-07-28, and the local spread summary records the national end-of-outbreak declaration on 2026-07-28. Uganda is therefore not treated as a growing active epidemic; its salient possible change from the current zero-incidence baseline is reacceleration (renewed reported transmission). The long data gap increases uncertainty.
- France and Germany are excluded: the local spread summary classifies them as single imported/recovered episodes without reported local transmission. Other countries with only imported, recovered or non-ongoing episodes are likewise excluded. This is not an estimate of their importation risk.

## Sources and data discipline

Outbreak figures were taken only from the repository numerical files:

- DRC cases and deaths: `data/processed/DRC_numerical_data_daily.csv`. The companion metadata identifies the frozen processed case source ([INRB/INSP daily case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), latest source date 2026-09-05, value 6,604) and death source ([INRB/INSP daily death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), latest source date 2026-09-05, value 3,175). The same metadata links the latest data cut to [INSP Situation Report N°114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) and its [2026-09-05 PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf), report date 2026-09-06.
- Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`; Uganda deaths and the dashboard snapshot: `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. The repository metadata gives a dashboard-as-of date of 2026-07-28, 20 cumulative confirmed cases and 2 cumulative deaths. The local spread summary records the Africa CDC/WHO report history through late July and the end-of-outbreak status; the broader official situation is also indexed at the [WHO DRC 2026 outbreak page](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026) (repository research accessed 2026-09-08).
- Qualitative surveillance, spread, response and health-system context was read from the newest local files under `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/` and `data/web_research/`. The latest local context entries cite INSP reports for data/report dates through 2026-09-05/06, including continuing treatment-capacity pressure, incomplete surveillance/point-of-control reporting, incomplete IPC-ring reporting and access constraints. A 2026-09-07 [Actualite.cd report](https://actualite.cd/2026/09/07/ebolardc-refus-disolement-evasions-et-menaces-les-goulots-detranglement-de-la-riposte), accessed 2026-09-08 and already screened in `data/web_research`, adds a low-confidence late signal of patient resistance and response-site threats.
- High-level forecast context already screened in the repository: the [WHO IHR Emergency Committee report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and accessed 2026-09-01, reports a 2026-08-12 case-based doubling time of 52 days and Rt 1.24, and mortality-based doubling time of 21 days and Rt 1.55, while warning that incomplete ascertainment may understate transmission. A [medRxiv preprint](https://doi.org/10.64898/2026.07.16.26358218), posted 2026-07-17 and accessed 2026-07-28, provides a low-confidence detection-ceiling caution: a flat reported case series can reflect detection saturation rather than a true transmission plateau. These sources were used only for high-level epidemiological interpretation.
- Mobility inputs under `data/raw/bdbv2026_mobility_data/` and the description in `data/processed/README_bdbv2026_mobility_data.md` were inspected. They are partial, historical or lagged/limited-coverage mobility measures rather than current national outbreak mobility, so they were not converted into a numeric current-outbreak driver.
- The prior exact-setting forecast `reasoning/2026-09-01_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-09-01_full.csv` were reviewed for continuity and calibration, not copied. Probabilities below were re-estimated against the 2026-09-05 DRC anchor and the unchanged Uganda snapshot.

No operational biological or clinical-method details were used.

## Method

For DRC, reported cumulative counts were converted to exact seven-day incidence windows using differences between the latest available cumulative observations seven calendar days apart. For a cumulative series (C_t), the transparent log-growth diagnostic was (r_n = \ln(C_t/C_{t-n})/n), with doubling time (T_2 = \ln(2)/r_n), and a directional 14-day generation-time proxy (\exp(14r_{14})). This is not a fitted Rt model. Missing early dates were not interpolated; the recent series is sufficiently complete for the reported windows.

The four mutually exclusive endpoint regimes are: continued trend; plateau; peak-decline; and reacceleration. `any_substantial_change` is the sum of plateau, peak-decline and reacceleration. The allocation gives more weight to plateau than peak-decline while growth remains positive, retains a material reacceleration tail because surveillance/access constraints can sustain or reveal renewed growth, and keeps death changes no more probable than case changes at the same horizon because of the reporting lag.

## Anchor and growth read

### DRC cases

Anchor: **6,604 cumulative confirmed cases on 2026-09-05**.

The latest exact seven-day window is 6,604 - 6,041 = **563** reported cases, versus 6,041 - 5,514 = **527** in the preceding seven-day window, giving a window ratio of **563/527 = 1.07**. Over 14 days, 6,604/5,514 = 1.198, so r14 = ln(6604/5514)/14 = **0.0129/day**, T2 = **53.7 days**, and the directional 14-day proxy is **1.20**. Over 28 days, 6,604/4,294 = 1.538, r28 = **0.0154/day** and T2 = **45.1 days**. The read is **still growing, but substantially decelerated over the multi-week comparison; the latest week is near steady rather than a confirmed decline**.

Downward/turning forces are the much slower 14- and 28-day growth than in late July and the near-flat latest-week window relative to the prior week. Upward/persistence forces are positive incidence, the WHO surveillance-adjusted estimates above one, newly active locations in the latest local spread summary, and persistent access, care-capacity and surveillance gaps. Because a detection ceiling, backlog reconciliation or right-truncation can mimic a plateau, the recent soft inflection is not treated as a validated peak.

### DRC deaths

Anchor: **3,175 cumulative confirmed deaths on 2026-09-05**.

The latest exact seven-day window is 3,175 - 2,911 = **264** reported deaths, versus 2,911 - 2,642 = **269** in the preceding seven-day window, giving **264/269 = 0.98**. Over 14 days, 3,175/2,642 = 1.202, r14 = ln(3175/2642)/14 = **0.0131/day**, T2 = **52.9 days**, and the directional 14-day proxy is **1.20**. Over 28 days, 3,175/1,960 = 1.620, r28 = **0.0172/day** and T2 = **40.2 days**. The read is **positive but decelerating/near plateau in reported accumulation**.

The latest death window supports a near-term plateau interpretation, but deaths lag cases by roughly 1–3 weeks and are exposed to death backfill and delayed registration. That lag lowers the same-horizon change probabilities versus cases and shifts more of the peak-decline/plateau mass toward later horizons. Continued positive growth and the possibility of a preceding case reacceleration keep a non-trivial upward tail.

### Uganda cases

Anchor: **20 cumulative confirmed cases on 2026-07-28**. The case series records **zero new confirmed cases on every listed date from 2026-06-21 through 2026-07-28**. Thus the late-window reported read is **quiescent/continued absence of reported transmission**; (r=0) over the available late window, so a meaningful doubling/halving time or Rt proxy is not estimable.

### Uganda deaths

Anchor: **2 cumulative deaths on 2026-07-28**. The numerical-values snapshot remains at 2 deaths on 2026-07-17, 20, 21 and 28 July. The reported read is **quiescent/continued absence of reported deaths**; no meaningful growth-rate or Rt proxy is estimable. The low-probability change mass is concentrated in reacceleration because Uganda’s baseline is already zero-incidence, not because a particular importation event is being forecast.

## Probability rationale

The table gives probabilities in the CSV order: continued trend / any substantial change / plateau / peak-decline / reacceleration. Each row is a net endpoint comparison against the anchor; a path that rises and then falls back, or falls and then rises back, is classified by its net endpoint as specified in the task.

| Country, metric | +1 (2026-09-13) | +2 (2026-09-20) | +3 (2026-09-27) | +4 (2026-10-04) |
|---|---|---|---|---|
| DRC cases | 0.47 / 0.53 / 0.27 / 0.08 / 0.18 | 0.42 / 0.58 / 0.29 / 0.13 / 0.16 | 0.37 / 0.63 / 0.31 / 0.16 / 0.16 | 0.32 / 0.68 / 0.34 / 0.19 / 0.15 |
| DRC deaths | 0.55 / 0.45 / 0.23 / 0.08 / 0.14 | 0.48 / 0.52 / 0.26 / 0.12 / 0.14 | 0.42 / 0.58 / 0.29 / 0.16 / 0.13 | 0.37 / 0.63 / 0.32 / 0.19 / 0.12 |
| Uganda cases | 0.96 / 0.04 / 0.01 / 0.01 / 0.02 | 0.94 / 0.06 / 0.01 / 0.01 / 0.04 | 0.92 / 0.08 / 0.01 / 0.01 / 0.06 | 0.90 / 0.10 / 0.01 / 0.01 / 0.08 |
| Uganda deaths | 0.97 / 0.03 / 0.01 / 0.01 / 0.01 | 0.95 / 0.05 / 0.01 / 0.01 / 0.03 | 0.93 / 0.07 / 0.01 / 0.01 / 0.05 | 0.91 / 0.09 / 0.01 / 0.01 / 0.07 |

For DRC cases, any-substantial-change is 0.53, 0.58, 0.63 and 0.68. Plateau is the leading individual change regime because recent growth has slowed but not turned negative. Peak-decline rises later but remains below plateau because cumulative reported incidence is still positive and incomplete surveillance makes a clear sustained decline harder to distinguish from reporting noise. Reacceleration remains material because active geographic spread, response-access constraints and incomplete follow-up can preserve upward pressure or produce delayed case ascertainment.

For DRC deaths, any-substantial-change is 0.45, 0.52, 0.58 and 0.63, below the matching case probabilities at every horizon. The recent near-flat death window supports plateau, but lag and backfill make an immediate endpoint turn less likely to be resolved. The death reacceleration tail is lower than the case tail because a same-horizon death resurgence would generally require an earlier case resurgence.

For Uganda, continued trend is dominant: the latest reported trajectory is zero new cases and zero new deaths after a formally closed episode. Any-substantial-change is 0.04–0.10 for cases and 0.03–0.09 for deaths across the four endpoints, dominated by reacceleration. These small probabilities reflect ongoing DRC transmission and the stale Uganda anchor; they are not spillover probabilities or predictions of a specific event. Death change remains no higher than case change.

## Confounders, leading indicators and uncertainties

The main confounder is ascertainment and reporting rather than a directly observed change in transmission. Late DRC reports document incomplete or uneven contact follow-up, point-of-control reporting gaps, access/security interruptions, treatment-capacity strain, incomplete IPC-ring reporting and community resistance. Those conditions can produce backlog dumps, delayed death registration, right-truncation or apparent plateaus without a corresponding transmission turn; they can also hide or delay a real reacceleration. The latest DRC data cut is a Saturday report, so the first Sunday endpoint is particularly revision-sensitive. The latest Uganda anchor is 42 days before the forecast date, so its uncertainty is dominated by the absence of newer in-repository numerical observations.

Leading indicators of a genuine DRC plateau or peak-decline are repeated declines in exact seven-day incidence windows, improved reporting completeness and fewer retrospective revisions, followed by a lagged stabilization/decline in deaths. Leading indicators of reacceleration are a renewed rise in case windows across more than one reporting week, consistent new-case reporting across active health zones, and a subsequent aligned rise in deaths. For Uganda, the leading indicator is any confirmed case after the closed zero-incidence baseline, corroborated in successive reports; a single isolated or imported report would not by itself establish a sustained shape change.

The CSV was generated by `tmp/turning_points_generate.py`. The script and final checks enforce the required 80 rows (40 per country), exact header, two-decimal probabilities, probability bounds, both coherence identities, and the death-change constraint.
