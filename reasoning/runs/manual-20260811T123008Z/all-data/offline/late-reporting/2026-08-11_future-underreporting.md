# Recoverable reporting-delay nowcast — 11 August 2026

## Scope and frame

This is an offline, population-level reporting-delay/backfill nowcast. It estimates the reporting completion of a **hypothetical true occurrence-week cohort**, not infections forecast over the next four weeks and not the permanent undercount. `forecast_date` is 2026-08-11. The most recent reporting week in the current DRC outbreak series ends Sunday 2026-08-09; that is the common cohort week used in the CSV, and horizons therefore end 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06.

The DRC anchor is 2026-08-09, the final row in `data/processed/DRC_numerical_data_daily.csv`. Uganda's most recent dashboard observation is 2026-07-28, from `data/processed/uganda/numerical_data_uganda_metadata.json`; it is retained as a separate requested country series, with that earlier country-specific anchor. The spread summary says Uganda's last confirmed case was 2026-06-21 and the Ministry declared its outbreak over on 2026-07-28 (`data/spread-summaries/spread_summary.json`, Uganda country record). Accordingly, the Uganda fractions are a conditional reporting-lag profile if an August 3–9 occurrence were found, **not evidence of a non-zero Uganda August cohort**. France's single imported episode with no secondary transmission is excluded.

## Evidence actually used

1. `data/processed/DRC_numerical_data_daily.csv` is the numerical primary signal. Cumulative confirmed cases/deaths were 3,802/1,707 on 2 August and 4,381/2,011 on 9 August. Thus the observed reporting-week increments are `4,381 - 3,802 = 579` cases and `2,011 - 1,707 = 304` deaths. The sequence was irregular: 4,120 cases on 6 August fell to 3,636 on 7 August (`3,636 - 4,120 = -484`), then rose to 4,209 on 8 August (`4,209 - 3,636 = 573`) and 4,381 on 9 August (`+172`). Deaths similarly fell from 1,850 on 5 August to 1,551 on 7 August (`-299`) and rose to 1,916 on 8 August (`+365`) and 2,011 on 9 August (`+95`). The 8 August upward adjustment alone is `573 / 579 = 99.0%` of the week’s observed case increment and `365 / 304 = 120.1%` of the observed death increment. These are report-date revisions, not proof that all were 3–9 August onsets; they show that the newest national point is highly right-truncated/revisable.
2. The same processed data's metadata identifies 9 August as the latest case and death datum. I did not treat the missing 6 August death value as zero. No occurrence-date line list, test-turnaround series, or successive frozen snapshots is present, so no numerical onset-to-report lag was invented.
3. `data/context-summaries/context_summary.json` records multiple current completeness constraints: only 68.8% of validated suspects investigated on 7 August; Tshopo transmitted no laboratory or IPC/burial data; and Ituri burial reporting covered 10 of 29 health zones (34%) on 7 August, after 46.8% on 4 August. These favour a larger and longer death tail than case tail.
4. `data/npi-summaries/npi_summary.json` reports ongoing active case finding, retrospective review of cases and community deaths, and mortality surveillance; on 7 August, 305 suspected cases were investigated and 198 transferred. These mechanisms support substantial recoverable early catch-up, especially in weeks +1 and +2, rather than assigning all missing reports to a permanent tail.
5. DRC remains active: `data/spread-summaries/spread_summary.json` reports 89 new confirmed cases on 7 August across Ituri, North Kivu and Haut-Uélé and ongoing national transmission. The same file records Uganda as ended. `data/web_research/effectiveness_summary.json` documents Uganda's 28 July declaration after 42 days without a new case, completed contact follow-up and continued intensive surveillance; its processed case series remained cumulative 20 through 28 July. The August data gap dominates Uganda's high same-week missing fraction, while the documented surveillance capacity supports a front-loaded catch-up if a case occurs.
6. I read `data/processed/README_bdbv2026_mobility_data.md` and the mobility files under `data/raw/bdbv2026_mobility_data/`. They are population movement/coupling data (with cross-border routes) rather than report-versus-onset or laboratory-delay observations. They support keeping Uganda in scope as an at-risk cross-border surveillance setting but contribute no numerical delay parameter.

The mounted prior comparison, `prior_forecasts/future_underreporting/2026-08-04.csv`, used an earlier 2 August DRC anchor and a 28 July Uganda anchor. It is not copied: the large 7–9 August DRC revision and the extra week of stale Uganda reporting shift the present right-truncation assessment upward.

## Chosen delay PMFs and mapping

All entries below are fractions of the **true 3–9 August occurrence cohort**. `u` is the unreported share at horizon 0. The four following values are incremental late-report fractions, followed by the residual after four weeks. They are the CSV medians.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.670 | 0.300 | 0.130 | 0.060 | 0.030 | 0.150 |
| DRC deaths | 0.780 | 0.250 | 0.180 | 0.120 | 0.060 | 0.170 |
| Uganda cases | 0.850 | 0.550 | 0.160 | 0.060 | 0.030 | 0.050 |
| Uganda deaths | 0.880 | 0.550 | 0.180 | 0.080 | 0.030 | 0.040 |

The arithmetic is exact at the reported precision:

- DRC cases: `0.300 + 0.130 + 0.060 + 0.030 + 0.150 = 0.670`; remaining shares are `0.370, 0.240, 0.180, 0.150`.
- DRC deaths: `0.250 + 0.180 + 0.120 + 0.060 + 0.170 = 0.780`; remaining shares are `0.530, 0.350, 0.230, 0.170`.
- Uganda cases: `0.550 + 0.160 + 0.060 + 0.030 + 0.050 = 0.850`; remaining shares are `0.300, 0.140, 0.080, 0.050`.
- Uganda deaths: `0.550 + 0.180 + 0.080 + 0.030 + 0.040 = 0.880`; remaining shares are `0.330, 0.150, 0.070, 0.040`.

Thus `still_unreported_fraction(+k) = u − cumulative late reports through k` and is non-increasing. The 50% and 90% intervals intentionally widen in data-poor, revision-prone settings but remain ordered and bounded away from exact 0 and 1.

## Count-scale context (not a count forecast)

For DRC only, mechanically scaling the observed 3–9 August report-date increments by the on-time shares gives an illustrative implied true cohort of `579 / (1 - 0.670) = 1,755` cases and `304 / (1 - 0.780) = 1,382` deaths. The median recoverable late case reports would then be about 527, 228, 105 and 53 in weeks +1 through +4 (residual about 263); death late reports about 345, 249, 166 and 83 (residual about 235). Those calculations are merely a scale check: the reported weekly increments include the documented correction/backlog and cannot identify the occurrence-week cohort.

Uganda has no 3–9 August national report-date increment in the frozen source and its outbreak is recorded as ended, so an implied August count would be falsely precise. Its CSV fractions are conditional completeness parameters only.

## Main uncertainties

The most important limitation is absence of a line list or successive vintage series linking report dates to onset dates. The DRC national revisions could reflect corrections, deduplication, or backlog release rather than late discovery of the current cohort; current Tshopo laboratory non-reporting and low Ituri burial reporting also make death attribution especially uncertain. The residual after +4 is **still missing after four weeks** and is only the bridge to permanent undercount; it must not be interpreted as an estimate of all cases/deaths that will never be captured.
