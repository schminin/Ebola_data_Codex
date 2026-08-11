# Reporting-delay / backfill nowcast — 11 August 2026

## Scope and time frame

- **Forecast date / frozen issue time:** 2026-08-11 / 2026-08-11T12:54:48Z.
- **Anchor date:** 2026-08-09, the latest observation in the frozen DRC numerical series.  The most recent *reporting week* is the Monday–Sunday week ending **2026-08-09**.  Thus horizons +1 to +4 end on 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06.
- **Countries included:** DRC and Uganda, as required by the task frame.  The in-repository spread summary labels the DRC outbreak active.  It labels Uganda's outbreak ended on 2026-07-28 (last confirmed case 2026-06-21); it is nevertheless retained because the task explicitly identifies DRC and Uganda as the countries to estimate.  Germany is excluded: it is a single medically evacuated patient, not country-level ongoing transmission.
- This is a cohort reporting-delay nowcast.  `unreported_this_week` is the share of true occurrence-week events absent by the week-end report.  Each `late_report_fraction` is the incremental share expected to be added in that later reporting week.  `still_unreported_fraction` is the remaining cumulative share.  It is not a four-week case-count forecast and it does not estimate total permanent under-ascertainment.

## Sources and evidence used

### Frozen outbreak data (all counts from the repository)

1. `data/processed/DRC_numerical_data_daily.csv`, ingested 2026-08-11 12:36 UTC; its companion metadata records the official INRB/INSP processed national-series source and its raw series URLs, including [cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest dated 2026-08-09.  Metadata also identifies [INSP SitRep 85](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) (report date 2026-08-07) and its [PDF](https://insp.cd/wp-content/uploads/2026/08/SITREP_MVEBDB_085_070826_TK-2.pdf).
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and `numerical_data_uganda_metadata.json`, frozen in the repository.  The dashboard snapshot is dated 2026-07-28 (metadata says “Updated 12 days ago”); it still has 20 cumulative cases, two deaths, zero current admissions and zero contacts under follow-up.  The associated `data/spread-summaries/spread_summary.json` records the Africa CDC report date 2026-07-28 and the Uganda MoH outbreak-over declaration.  No web outbreak figures were used.
3. `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json`, screened through 2026-08-11.  These summaries attribute their DRC reporting-quality evidence to INSP / WHO AFRO / Africa CDC dated through 2026-08-08, and their Uganda status evidence to Africa CDC dated 2026-07-28.

### Method context (not outbreak inputs)

The calculation follows the standard nowcasting distinction between the observed recent report-date series and a reporting-delay distribution: CDC describes estimating the delay distribution from event and report dates to adjust incomplete recent surveillance observations ([CDC, accessed 2026-08-11](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)).  Here no external delay distribution was imported: the discrete four-week PMFs below are transparent, evidence-weighted judgements from the frozen series and qualitative reporting signals.  This is intentionally a reporting-delay model, not a transmission model.

## Truncation and delay-shape assessment

### DRC

The current report-date weekly increments are `4381 - 3802 = 579` confirmed cases and `2011 - 1707 = 304` confirmed deaths, comparing 9 August with 2 August.  The prior reporting week had `3802 - 3360 = 442` cases and `1707 - 1487 = 220` deaths.  The 31% and 38% increases, respectively, cannot be read as incidence growth alone: the daily series has missing death values on 6 August, a lower 7-August cumulative snapshot (3,636 cases; 1,551 deaths), then 4,209/1,916 on 8 August.  This is direct numerical evidence of a volatile, revised right edge rather than a stable occurrence-date curve.

The qualitative evidence raises both the amount missing at the right edge and the probability of a tail beyond two weeks: INSP says national data are provisional, subject to retrospective allocation, harmonisation and batch reporting, and that 5-August fluctuations reflected reporting delays and progressive consolidation.  As of 7 August, North Kivu laboratory results were incomplete and Tshopo submitted no laboratory data; contact follow-up was 50.1% in Haut-Uélé and 77.1% in North Kivu, and only 68.8% of validated suspects had been investigated.  Insecurity, low community alert generation (36.6% of expected suspect alerts in North Kivu on 3 August), and ongoing resistance to post-mortem swabbing especially support a longer death-attribution tail.  Conversely, previously reported North Kivu laboratory backlog had been cleared by 5 July and national follow-up improved to 83.4% by 7 August, supporting a modal catch-up in +1 rather than allocating all missing reports to a long backlog.

### Uganda

The frozen Uganda feed has no new confirmed cases from 22 June through its last row (28 July), and the 28-July snapshot has zero active contacts and admissions.  That evidence argues for a lower and faster recoverable-delay PMF than DRC.  However, the anchor is 12 days newer than the last Uganda dashboard snapshot, so the current reporting-week cohort has no contemporaneous local release; uncertainty is deliberately broad.  Death fractions have an extra tail because the feed contains only two cumulative deaths and no recent death-date revision series.  These are conditional completeness fractions; with zero reported current-week events there is no defensible implied count calculation for Uganda.

## PMF, arithmetic, and mapping to CSV rows

The median delay PMFs are fractions of the true occurrence-week cohort.  Values at +1 to +4 are the incremental late-report fractions; the final value is residual after four weeks.

| Country | Metric | Not reported by week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.430 | 0.230 | 0.085 | 0.040 | 0.020 | 0.055 |
| DRC | deaths | 0.570 | 0.270 | 0.130 | 0.065 | 0.035 | 0.070 |
| Uganda | cases | 0.260 | 0.120 | 0.045 | 0.020 | 0.010 | 0.065 |
| Uganda | deaths | 0.370 | 0.160 | 0.085 | 0.045 | 0.025 | 0.055 |

For every row group, `still_unreported(+k) = unreported_this_week - sum(late reports +1..+k)`.  For example, DRC cases are `0.430 - 0.230 = 0.200` after +1, then 0.115, 0.075 and 0.055.  The corresponding death sequence is 0.300, 0.170, 0.105 and 0.070.  Hence, at the median, each row group exactly satisfies `unreported_this_week = sum(late +1..+4) + still_unreported(+4)`.

Intervals are marginal uncertainty intervals for each quantity, not a simulated joint ensemble; their widened upper tails reflect intermittent data transmission, reclassification, and the lack of a historical revision archive.  They are ordered in every row (`lo90 <= lo50 <= median <= hi50 <= hi90`) and do not use 0 or 1 endpoints.

## Illustrative count scale (not a forecast)

If the DRC report-date increments are treated only as the on-time portion of the current cohort, the median implied cohort sizes are about `579 / 0.570 = 1,016` cases and `304 / 0.430 = 707` deaths.  The corresponding recoverable delayed additions are approximately 234, 86, 41 and 20 cases in +1..+4 (56 still missing after +4), and 191, 92, 46 and 25 deaths (49 still missing after +4).  These merely translate fractions onto the current observed scale; they should not be read as expected future reported counts because report-date increments can include other occurrence weeks, backlog, and revision effects.  Uganda has zero current-week reported increments in the frozen feed, so no analogous count translation is supplied.

## Main uncertainties and limits

The DRC series is cumulative report-date data, not a line list with both event and report dates; consequently it cannot empirically identify a cohort-specific delay distribution or distinguish backfill from ongoing transmission.  The 7-August inconsistency could be a snapshot/source reconciliation artifact rather than an actual revision, and incomplete provincial laboratory data can create either quick catch-up when data resumes or a longer tail.  Uganda's observed zero is compatible with true absence after its declared endpoint, but the stale snapshot means it does not prove same-week completeness.  Finally, the +4 residual is only the share not expected to arrive **within four weeks**; it is a bridge to, not an estimate of, permanent undercount or unobserved transmission.
