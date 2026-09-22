# Recoverable reporting-delay nowcast — 22 September 2026

## Scope and frame

This is a population-level nowcast of recoverable reporting delay/backfill for a weekly occurrence cohort. It is **not** a four-week incidence forecast and does not estimate permanent undercount. `still_unreported_fraction` at +4 is the portion expected still to be absent from the reporting stream after four further reporting weeks; it is only the bridge to a separately estimated permanent-undercount tail.

The forecast date is 2026-09-22 and the frozen issue time is 2026-09-22T00:29:23Z. The most recent reporting week is Monday 14 September–Sunday **20 September 2026**. The DRC national numerical series ends on **19 September**, so the DRC anchor is one daily report short of that week end. Uganda's Ministry of Health snapshot ends on **28 July**, 54 days before the current week end.

The requested output scope is DRC and Uganda. DRC has ongoing reported transmission. The repository's Uganda record says that its Ministry of Health declared the outbreak over on 28 July, after the last confirmed case on 21 June; it is retained because the task explicitly specifies DRC and Uganda. Uganda's entries are therefore a **conditional, hypothetical current-cohort** delay profile, not evidence that Uganda has a current cohort or renewed transmission. France is excluded: the summaries characterize it as an imported case without onward transmission.

## Evidence read

Only repository files were used.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` give the DRC cumulative report-date series through 19 September. The metadata identifies this as the INSP-derived national cumulative series and gives 7,672 confirmed cases and 3,699 confirmed deaths on that anchor.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the last Uganda dashboard snapshot: 20 confirmed cases and two deaths on 28 July, and no new confirmed case after 21 June through that endpoint.
- `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` provide the reporting-quality evidence. The newest DRC record documents 58 national new confirmations on 19 September and active transmission in seven provinces and 63 health zones. It also documents incomplete surveillance reporting: national contact follow-up was 79.9% on 19 September, attributed to reduced reporting completeness in several health zones; Haut-Uele point-of-entry/control reporting was 63.6% on 14–15 September because four sites lacked connectivity; Tshopo reporting completeness fell to 44.4% on 14 September; and constraints in two Ituri health zones limited death ascertainment on 15 September. Historical reconciliation evidence includes a WHO allocation of 77 previously unallocated cases and 10 deaths to Ituri health zones and a period in which 272 of 839 additional cases and 174 of 470 deaths were identified through retrospective reconciliation/batch reporting.
- `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{acceptance_summary.json,effectiveness_summary.json,flexible_summary.json,other_findings_summary.json}` were reviewed. They contain no usable occurrence-to-report delay distribution. The high-level reporting evidence is compatible with a short initial catch-up plus a tail: a historical report of waits exceeding four days for some results, a current location-specific after-dark transfer constraint, and historical backlog-associated reporting jumps. These are used only to widen and shape uncertainty, not as measured current delay probabilities.
- `data/processed/README_bdbv2026_mobility_data.md` and the cross-border mobility README were reviewed. Their border data are static, partial passenger means with no reporting-delay time series, so they provide cross-border framing but no numerical delay parameter.
- `reasoning/2026-09-15_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-15.csv` were read as prior calibration only. Their values were not copied; the current estimate uses the newer 19 September DRC anchor and the new 14–20 September cohort.

## DRC endpoint truncation and delay shape

The DRC series is cumulative by report date, not an onset-date line list or a dated-vintage database. It establishes endpoint movement and the missing final report day but cannot by itself identify an occurrence-week delay distribution.

| Week end / available endpoint | Cases cumulative | Case movement | Deaths cumulative | Death movement |
|---|---:|---:|---:|---:|
| 30 Aug | 6,100 | `6,100 - 5,584 = 516` | 2,950 | `2,950 - 2,680 = 270` |
| 06 Sep | 6,686 | `6,686 - 6,100 = 586` | 3,226 | `3,226 - 2,950 = 276` |
| 13 Sep | 7,258 | `7,258 - 6,686 = 572` | 3,510 | `3,510 - 3,226 = 284` |
| 19 Sep (six observed days of current week) | 7,672 | `7,672 - 7,258 = 414` | 3,699 | `3,699 - 3,510 = 189` |

The three complete-week means are `(516 + 586 + 572) / 3 = 558.0` reported cases and `(270 + 276 + 284) / 3 = 276.7` reported deaths. Scaling the six observed days linearly gives `414 × 7 / 6 = 483.0` cases and `189 × 7 / 6 = 220.5` deaths, respectively `75.0 / 558.0 = 13.4%` and `56.2 / 276.7 = 20.3%` below those means. This difference is not treated as a transmission decline: report-date movement mixes new confirmations, delayed reports, and reconciliation, and the Sunday report is absent.

The numerical endpoint plus the current partial-submission evidence supports a material missing fraction at horizon 0. Historical backlog and reconciliation support a front-loaded catch-up with a nonzero +3/+4 tail. Death attribution has a higher missing fraction and longer tail than cases because the repository separately records retrospective death allocation and current gaps in death ascertainment. There is no measured onset-to-report PMF in the repository, so the selected PMFs below are transparent surveillance-nowcast judgments, rather than estimates of an observed individual-level delay distribution.

## Uganda: stale-observation conditional profile

The Uganda national series and metadata stop on 28 July. The case series is unchanged at 20 cumulative confirmed cases after 21 June; the numerical snapshot gives two cumulative deaths; and the country-level spread summary records the 28 July end-of-outbreak declaration. The staleness is `20 Sep - 28 Jul = 54` days. No August/September Uganda occurrence-date, report-date, revision, backlog, or reporting-completeness series is present. Accordingly, the wide profile below is conditional only, and must not be interpreted as a current Uganda incidence nowcast.

## Chosen median PMF and mapping

All figures are fractions of the true 14–20 September cohort. `u` is the fraction absent from the current-week report; `+k` is the incremental fraction arriving in the later reporting week; residual is still absent after +4.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.605 | 0.265 | 0.145 | 0.085 | 0.045 | 0.065 |
| DRC deaths | 0.690 | 0.250 | 0.175 | 0.105 | 0.065 | 0.095 |
| Uganda cases (conditional) | 0.975 | 0.335 | 0.235 | 0.155 | 0.090 | 0.160 |
| Uganda deaths (conditional) | 0.988 | 0.300 | 0.230 | 0.170 | 0.105 | 0.183 |

Median coherence arithmetic:

- DRC cases: `0.265 + 0.145 + 0.085 + 0.045 + 0.065 = 0.605`; still missing: `0.340, 0.195, 0.110, 0.065`.
- DRC deaths: `0.250 + 0.175 + 0.105 + 0.065 + 0.095 = 0.690`; still missing: `0.440, 0.265, 0.160, 0.095`.
- Uganda cases (conditional): `0.335 + 0.235 + 0.155 + 0.090 + 0.160 = 0.975`; still missing: `0.640, 0.405, 0.250, 0.160`.
- Uganda deaths (conditional): `0.300 + 0.230 + 0.170 + 0.105 + 0.183 = 0.988`; still missing: `0.688, 0.458, 0.288, 0.183`.

## Implied DRC report counts for context only

These are mechanical illustrations, not independent count forecasts. If the six observed DRC report-date increments were all on-time reports for the current occurrence cohort, the PMFs imply `414 / (1 - 0.605) = 1,048.1` cases and `189 / (1 - 0.690) = 609.7` deaths. The case profile would correspond to approximately `278, 152, 89, 47` late reports at +1 through +4 and 68 still absent; the death profile to `152, 107, 64, 40` and 58 still absent. Because the report-date increments contain several cohorts and reconciliation, these values are only a scale check; they are not a four-week case or death forecast. No Uganda count illustration is appropriate because the requested profile is conditional.

## Uncertainty and self-check

No onset-to-report line list or historical reporting-vintage series is available. DRC uncertainty therefore reflects the absent final daily report, lower six-day endpoint movement, incomplete current reporting, and the unresolved mix of new reports and reconciliation. Uganda uncertainty is wider because the official national snapshot is 54 days stale and records a closed outbreak. The CSV contains 18 rows per country; all fractions are in `[0,1]`; every interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`; median still-missing paths are non-increasing; and each median PMF sums exactly to `unreported_this_week`. This remains a recoverable reporting-delay/backfill nowcast, distinct from permanent undercount.
