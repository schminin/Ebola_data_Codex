# Reporting-delay / backfill nowcast — 12 August 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-08-12 / 2026-08-12T15:46:48Z.
- **Anchor date:** 2026-08-10, the latest dated national numerical observation in the frozen DRC series.  The reporting cohort assessed is the most recent completed Monday--Sunday week, **2026-08-03 through 2026-08-09** (`current_week_ending=2026-08-09`).  The report-arrival horizons end on 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.
- **Country scope:** DRC and Uganda, as specified in the task frame.  DRC has active reported transmission.  The frozen Uganda material records its outbreak as declared over on 2026-07-28, no cases after 21 June, no active contacts, and no admissions; its requested rows are therefore **conditional completeness estimates for a hypothetical current-week cohort**, not evidence of current Uganda transmission.  Germany is excluded: the frozen material describes only a medically evacuated patient, not country-level transmission.
- **Meaning:** `unreported_this_week` is the fraction of the occurrence-week cohort absent from that week's report.  `late_report_fraction` is the incremental, recoverable fraction arriving in each later reporting week.  `still_unreported_fraction` is the cumulative fraction not yet reported by each horizon.  The +4 value is a bridge to, but **not an estimate of**, permanent undercount.

## Inputs and provenance

Outbreak figures are from the frozen repository only; no web outbreak figures were used.

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`, read 12 August.  The metadata identifies the official processed national case and death series at [INRB/UMIE national cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both through 2026-08-10, and the [INSP SitRep 85 page](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) (7 August 2026).  These are the numerical source for the DRC edge and the anchor.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 12 August.  The latest dashboard snapshot is 2026-07-28: 20 cumulative confirmed cases, two confirmed deaths, zero active contacts and zero admissions.  `data/spread-summaries/spread_summary.json` preserves the Africa CDC report of Uganda's 28 July end-of-outbreak declaration and the 9 August context report that calls out surveillance risks in DRC.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, screened through reports dated 10 August.  They provide the qualitative reporting-dynamics evidence below.  Only population-level surveillance and reporting context was used.
4. Method framing only: CDC describes nowcasting as correcting right-truncated recent surveillance data using the delay between event and report dates, with archived snapshots needed to estimate a delay distribution ([CDC, *Behind the Model: Nowcasting*, 30 January 2026](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)).  This frozen data set has no event-date/report-date archive, so the distributions below are transparent evidence-weighted judgements rather than fitted delays.

## Reporting-edge evidence and estimation

### DRC

The 3--9 August reporting-week increase is `4,381 - 3,802 = 579` cases and `2,011 - 1,707 = 304` deaths.  It follows a 27 July--2 August increase of 442 cases and 220 deaths, respectively.  These are report-date changes, not clean occurrence-week incidence: the observed 7 August snapshot fell to 3,636 cases and 1,551 deaths, followed by 4,209/1,916 on 8 August and 4,381/2,011 on 9 August; the 10 August anchor is 4,449/2,061.  The 7-to-10-August pattern is direct evidence of reconciliation and a highly incomplete reporting edge.  The 10 August update adds 68 cases and 50 deaths after the cohort week ended, although those changes cannot be assigned uniquely to that cohort.

Qualitative reports add a meaningful tail rather than a purely one-week correction: North Kivu had incomplete laboratory-result reporting on 6--7 August; Tshopo transmitted no surveillance, laboratory, infection-prevention, or burial data on 7 August; and Africa CDC (report dated 9 August) identified weak alert escalation and incomplete contact listing around confirmed cases.  Previous provincial harmonisation and retrospective additions in the same frozen summaries, plus security/access disruption at points of control, support a 3--4-week component.  Conversely, recent national reporting still produced large updates and wider response coverage, so the modal missing mass is placed at +1 rather than entirely in the long tail.  Deaths receive a lower week-end completeness and a heavier +2--+4 allocation because death totals show the same revisions and their retrospective attribution/reconciliation can lag case confirmation.

### Uganda

Uganda's case file reports zero new confirmed cases from 22 June through 28 July, while the 28 July dashboard snapshot reports no active contacts or admissions.  The frozen spread summary records the outbreak declaration as over on 28 July and continued closed-outbreak historical reporting through 7 August.  This supports a smaller, faster recoverable delay profile than DRC if a current-week case cohort existed.  The national numerical feed is nevertheless 15 days older than the DRC anchor and has no contemporaneous revision archive, so all Uganda intervals remain wide, especially for deaths.  No Uganda count translation is defensible because the observed current-week increment is zero and the country is recorded as closed.

## Chosen reporting-delay PMFs and mapping

All cells are fractions of the true 3--9 August occurrence-week cohort.  The +1--+4 entries are incremental late-report fractions; `residual` is still absent after +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.470 | 0.240 | 0.100 | 0.050 | 0.020 | 0.060 |
| DRC | deaths | 0.620 | 0.295 | 0.150 | 0.075 | 0.045 | 0.055 |
| Uganda | cases | 0.245 | 0.110 | 0.043 | 0.017 | 0.008 | 0.067 |
| Uganda | deaths | 0.335 | 0.145 | 0.070 | 0.035 | 0.018 | 0.067 |

For each country-metric group, `still_unreported(+k) = missing at week end − sum(late reports through +k)`.  For example, DRC cases are 0.230, 0.130, 0.080, and 0.060 after +1 through +4.  DRC deaths are 0.325, 0.175, 0.100, and 0.055.  Thus every median exactly obeys `unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_fraction(+4)`.  Intervals are marginal uncertainty intervals, not jointly sampled PMFs; they widen for the absence of a delay archive, the unstable DRC edge, and the stale Uganda feed.

## Illustrative observed-scale translation (not a count forecast)

Using the DRC reporting-week changes only as rough on-time portions gives implied cohort scales of about `579 / 0.530 = 1,092` cases and `304 / 0.380 = 800` deaths.  Applying the case PMF corresponds to roughly 262, 109, 55, and 22 late case reports in +1..+4, with 66 still absent after +4.  The death PMF corresponds to roughly 236, 120, 60, and 36 late death reports, with 44 still absent after +4.  These figures are an arithmetic context check only: cumulative report changes can contain older cohorts, revisions, and reconciliations, and are not future report-count forecasts.

## Validation and key limitations

- Output: `forecasts/future_underreporting/2026-08-12_full.csv`.
- Validation script: `tmp/check_future_underreporting.py`; it checks the exact header, 36 rows (18 per country), bounds, interval ordering, country/metric structure, median mass balance, and non-increasing cumulative remaining shares.
- The repository lacks paired event and report dates and an archive of successive frozen releases.  The DRC 7 August lower snapshot may be a reconciliation artifact rather than a measurable cohort revision; that uncertainty is represented in the intervals.  Uganda's closed status and zero observed current-week reports are not evidence of same-week completeness, hence the conditional framing and wide ranges.
