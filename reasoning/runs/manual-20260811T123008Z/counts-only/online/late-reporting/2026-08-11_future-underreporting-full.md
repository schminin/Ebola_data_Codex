# Recoverable reporting-delay nowcast — 2026-08-11

## Scope and frame

This is a **reporting-delay/backfill** assessment of the occurrence-week cohort, not a four-week incidence forecast and not an estimate of permanent ascertainment. The frozen bundle issue time is 2026-08-11T12:54:48Z. I use Sunday-ended reporting weeks, so the most recent cohort is the week ending **2026-08-09**. DRC is anchored on 2026-08-09; Uganda is anchored on its much older last dashboard value, 2026-07-28. Both countries are retained because the task defines them as currently affected/ongoing-transmission countries. No medevac-only country is included.

`unreported_this_week` is the fraction of the 2026-08-09 occurrence-week cohort absent from that week's report. Each `late_report_fraction` is an *incremental* fraction of that same cohort expected to arrive in the named subsequent week; `still_unreported_fraction` is the remaining cumulative fraction at the end of that week. The `+4` remainder is only the bridge to a permanent-undercount assessment; it is not asserted to be the permanent undercount.

## Sources and extraction

Outbreak counts came only from the mounted repository:

- `data/processed/DRC_numerical_data_daily.csv`, through 2026-08-09, and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata records the INRB/UMIE processed-source base URL `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/` and the case/death series URLs, both latest on 2026-08-09. It also records the relevant INSP situation reports, including [7 August](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) and [5 August](https://insp.cd/sitrep-n083-mve-b_05-08-2026/). Accessed from the frozen bundle 2026-08-11; no web current-outbreak count was used.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, all frozen 2026-08-11. The dashboard snapshot is explicitly dated 2026-07-28 (20 cumulative confirmed cases, 2 deaths; 5 local and 15 imported) and says it was updated 12 days earlier. The counts-only mounted metadata does not preserve the dashboard URL, so no external replacement was used.
- `prior_forecasts/future_underreporting/2026-08-04_full.csv`, read only as prior calibration, not copied. No matching prior reasoning file was mounted.
- `tmp/derive_reporting_signals.py` (run 2026-08-11) computes report-date weekly increments from the cumulative series, retaining a monotone baseline after an anomalously lower cumulative report. It is a transparent descriptive extraction, not a transmission model.
- Method context: McGough et al., 2020, [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), accessed 2026-08-11. It supports modelling an incomplete reporting triangle with an explicit, potentially time-varying delay distribution and temporal smoothing. This counts-only bundle lacks onset/report line lists and historical snapshots, so I used a documented, conservative discrete delay-PMF elicitation rather than claiming a fitted NobBS model.

## Evidence on truncation and delay shape

The script's monotone report-date increments for DRC were: week ending 2026-07-19, 460 cases / 248 deaths (six observed dates); 2026-07-26, 839 / 470; 2026-08-02, 540 / 270 (five observed dates); and 2026-08-09, 579 / 304. Thus the newest week is not a simple low final point, but it contains an important data-quality warning: the 7 August cumulative report drops from 4,120 to 3,636 cases and from 1,850 to 1,551 deaths, before higher values resume on 8–9 August. I do not interpret the artificial rebound as a real one-day backlog. The large 22 July increase (369 cases, 236 deaths) and intermittent missing calendar days nevertheless support appreciable one- and two-week catch-up. Deaths receive a larger and longer tail than cases because the observed death series has missing recent values and retrospective attribution/confirmation can lag case confirmation.

Uganda has no new individual count update after 2026-07-28, while the target cohort is 2026-08-03 through 2026-08-09. Zero observed reports after the last snapshot should not be read as zero true cases conditional on an ongoing affected-country cohort: it produces much more severe right truncation than DRC and the widest intervals. The prior output used the same 2026-07-28 anchor for the 2026-08-02 cohort; the additional week of source staleness is why the current medians are higher and why probability is spread through +3/+4.

## Chosen delay PMFs and arithmetic

The median mass missing from the contemporaneous report is allocated over the four following report weeks plus an unresolved tail:

| Country / metric | Missing now | +1 | +2 | +3 | +4 | Still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.360 | 0.170 | 0.090 | 0.055 | 0.025 | 0.020 |
| DRC deaths | 0.460 | 0.190 | 0.120 | 0.075 | 0.040 | 0.035 |
| Uganda cases | 0.840 | 0.270 | 0.220 | 0.140 | 0.080 | 0.130 |
| Uganda deaths | 0.890 | 0.260 | 0.230 | 0.160 | 0.100 | 0.140 |

Each row satisfies `missing now = sum(+1…+4) + still missing after +4`. For example, DRC cases are `0.360 = 0.170 + 0.090 + 0.055 + 0.025 + 0.020`; the successive still-unreported medians are the initial missing mass less cumulative late mass. The CSV intervals are deliberately wider for the Uganda dashboard outage and for death attribution, while remaining bounded away from exact 0 and 1.

For DRC only, an illustrative conversion of the report-date flow into counts is possible: 579 observed cases divided by the on-time share (0.640) gives about 905 cohort cases, implying about 154, 81, 50, and 23 late case reports in +1…+4 (about 18 still missing after +4). For deaths, 304 divided by 0.540 gives about 563, implying 107, 68, 42, and 23 late death reports (about 20 remaining after +4). These are arithmetic context conditional on the nowcast fractions, not a four-week case forecast. Uganda's frozen current-week reported increments are zero because the dashboard has not updated, so an analogous count conversion is unidentified; per 100 true cohort events, the median late masses are 27/22/14/8 cases and 26/23/16/10 deaths.

## Main uncertainty

The principal limitation is that the repository provides report-date cumulative counts, not an onset-by-report-date revision triangle; incidence changes and older-case backlog cannot be fully separated. DRC's late superseded-looking reports may represent source inconsistency rather than actual catch-up, and Uganda's stale dashboard may be either a publication outage or genuinely quiet reporting. Those alternatives motivate broad, asymmetric 90% ranges and are why the output confines its claim to recoverable reporting delay rather than permanent undercount or transmission intensity.
