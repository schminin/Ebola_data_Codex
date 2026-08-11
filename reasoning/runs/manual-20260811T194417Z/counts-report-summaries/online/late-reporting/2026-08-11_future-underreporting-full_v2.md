# Reporting-delay / backfill nowcast — 11 August 2026 (v2)

## Scope, date frame, and interpretation

- **Forecast date / frozen issue time:** 2026-08-11 / 2026-08-11T20:16:00Z.
- **Anchor date:** 2026-08-09, the latest observation in the frozen DRC national numerical series.  The most recent complete reporting-week boundary is the Monday–Sunday week ending **2026-08-09**.  The four report-arrival horizons therefore end on 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.
- **Countries:** DRC and Uganda, following the task frame.  DRC is active in `data/spread-summaries/spread_summary.json`.  That same frozen file records Uganda's last confirmed case as 2026-06-21 and its national outbreak declaration as ended on 2026-07-28.  Uganda is nevertheless retained as the requested cross-border country; its current-week fractions are conditional completeness estimates rather than evidence of new Uganda transmission.  Germany is excluded because the frozen spread summary describes one medically evacuated patient, not country-level transmission.
- **Meaning:** this is a reporting-delay nowcast for the 2026-08-03--2026-08-09 occurrence-week cohort.  `unreported_this_week` is the share not in the week-end report; `late_report_fraction` is the incremental recoverable share arriving in each later week; and `still_unreported_fraction` is the remaining share.  The value at +4 is **not** a permanent-undercount estimate: it is only the share not expected to have arrived within four weeks.

## Inputs and provenance

All outbreak figures below come from the frozen repository, not from web lookups.

1. `data/processed/DRC_numerical_data_daily.csv` (latest row 2026-08-09) and `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata identifies the processed national cumulative series at [INRB/UMIE cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each dated 2026-08-09.  It also records the official [INSP SitRep 85 page](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) and its [7 August PDF](https://insp.cd/wp-content/uploads/2026/08/SITREP_MVEBDB_085_070826_TK-2.pdf).  Only population-level numerical and surveillance-reporting information was used.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  The frozen dashboard snapshot is dated 2026-07-28 (the metadata says it was updated 12 days earlier), with 20 cumulative cases, two deaths, zero active contacts, and zero admissions.  The frozen metadata does not retain a source URL for this dashboard; the dated source provenance is therefore the repository record itself.  The 2026-07-28 Africa CDC/MoH outbreak-end status is preserved in `data/spread-summaries/spread_summary.json`.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, screened through 2026-08-11.  Relevant source histories in these files are INSP, WHO AFRO, and Africa CDC reports dated through 2026-08-08.  No clinical, laboratory-protocol, or operational biological material was used.
4. Method framing only: CDC describes nowcasting as using historical report delays to adjust right-truncated recent data, and notes that archives with event and report dates are important for estimating those delays ([CDC, 30 January 2026](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)).  This frozen data set lacks such an archive, so the PMFs below are explicit evidence-weighted judgement distributions, not fitted delay distributions.

## Right-truncation and delay-shape evidence

### DRC

The observed weekly cumulative change from 2026-08-02 to 2026-08-09 is `4,381 - 3,802 = 579` cases and `2,011 - 1,707 = 304` deaths.  The prior 7-day change, from 2026-07-27 to 2026-08-02, is 442 cases and 220 deaths.  These 31% and 38% increases are not interpretable as pure occurrence-week growth: the national series has a missing death value on 6 August, a lower 7-August snapshot (3,636 cases and 1,551 deaths), then 4,209/1,916 on 8 August and 4,381/2,011 on 9 August.  This is direct evidence of an unstable, right-truncated reporting edge and of revisions/consolidation.

The qualitative summaries state that national data are provisional and may change through retrospective allocation, harmonisation, batch reporting, and reconciliation; they specifically attribute 5-August fluctuations to reporting delays and progressive consolidation.  They also record incomplete North Kivu laboratory results and no Tshopo laboratory data on 7 August; only 68.8% of validated suspects had been investigated then, and contact follow-up was 50.1% in Haut-Uélé and 77.1% in North Kivu.  Insecurity and community resistance support a material 3--4-week tail, especially for death attribution.  Against that, the older North Kivu backlog was reported cleared by 5 July and national contact follow-up improved to 84.6% by 8 August, favouring a modal +1-week catch-up rather than assigning all missing events to a very long delay.

### Uganda

The Uganda cases file reports zero new confirmed cases on every day from 22 June through its final row on 28 July.  Its latest dashboard snapshot has zero active contacts and admissions, and the spread summary records that the national outbreak was declared over on 28 July.  That supports lower and faster recoverable reporting delay than DRC.  However, the country-specific feed is 12 days older than the DRC anchor and provides no contemporaneous 3--9 August revision history; its uncertainty bounds are therefore broad.  The death PMF retains a longer relative tail because only two cumulative deaths and no recent death-revision series are available.

## Chosen discrete delay PMFs and CSV mapping

The PMF cells are fractions of the true occurrence-week cohort.  +1 to +4 are incremental late-report fractions; the final column is the residual not expected to have arrived by the end of +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.455 | 0.235 | 0.095 | 0.045 | 0.020 | 0.060 |
| DRC | deaths | 0.600 | 0.290 | 0.140 | 0.070 | 0.040 | 0.060 |
| Uganda | cases | 0.230 | 0.105 | 0.040 | 0.016 | 0.007 | 0.062 |
| Uganda | deaths | 0.320 | 0.140 | 0.065 | 0.032 | 0.016 | 0.067 |

For each country-metric group, `still_unreported(+k) = missing-at-week-end - sum(late reports through +k)`.  For example, DRC cases give `0.455 - 0.235 = 0.220` after +1, then 0.125, 0.080, and 0.060; DRC deaths give 0.310, 0.170, 0.100, and 0.060.  Thus each median obeys `unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_fraction(+4)`.  The intervals are marginal uncertainty intervals, not jointly simulated draws, and are intentionally wider for the stale Uganda feed and for DRC's revision-prone edge.

## Illustrative observed-scale translation (not a count forecast)

Treating the 579 case and 304 death weekly changes only as rough on-time portions gives median cohort scales of `579 / 0.545 = 1,062` cases and `304 / 0.400 = 760` deaths.  Applying the PMF would correspond to approximately 249, 101, 48, and 21 case reports in +1..+4 (64 still absent at +4), and 220, 106, 53, and 30 death reports (46 still absent at +4).  These numbers are merely an arithmetic translation of the fractions: weekly cumulative changes can already mix older backfill, other occurrence weeks, and revisions, so they are not forecasts of future report-date counts.  Uganda has zero observed current-week increment and therefore has no defensible count translation.

## Output and checks

- CSV: `forecasts/future_underreporting/2026-08-11_full.csv`.
- Validation script: `tmp/check_future_underreporting.py`.
- The script checks the exact header, 36 rows (18 per country), country scope, [0,1] bounds, interval ordering, the nine-row country-metric structure, median mass balance, and non-increasing cumulative remaining shares.

## Key limitations

There is no cohort line list, event-date/report-date pair, or historical archive of frozen revisions, so neither country supports empirical estimation of a cohort-specific delay distribution.  The DRC 7-August lower snapshot may be a reconciliation artifact rather than a true revision, and missing provincial reporting can resolve quickly or persist.  Uganda's reported zero and outbreak-end declaration are evidence against ongoing local transmission, but the stale snapshot is not evidence of same-week reporting completeness.  The +4 residual should therefore be read only as the bridge to a separately estimated permanent undercount, never as that permanent estimate itself.
