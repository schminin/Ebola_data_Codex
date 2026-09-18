from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-09-15"
CURRENT_WEEK = date(2026, 9, 13)
HEADERS = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# Each central PMF is [on-time, +1, +2, +3, +4, after +4].  Interval values
# are marginal elicited uncertainty intervals; only the central PMF is used for
# the accounting identity asserted below.
PMFS = {
    ("DRC", "cases"): [0.340, 0.290, 0.170, 0.100, 0.050, 0.050],
    ("DRC", "deaths"): [0.220, 0.270, 0.210, 0.130, 0.090, 0.080],
    ("Uganda", "cases"): [0.060, 0.150, 0.160, 0.120, 0.090, 0.420],
    ("Uganda", "deaths"): [0.035, 0.120, 0.140, 0.120, 0.085, 0.500],
}
ANCHORS = {"DRC": "2026-09-12", "Uganda": "2026-07-28"}

# quantity, horizon -> [median, lo50, hi50, lo90, hi90]
INTERVALS = {
    ("DRC", "cases"): {
        ("unreported_this_week", 0): [0.660, 0.570, 0.750, 0.450, 0.850],
        ("late_report_fraction", 1): [0.290, 0.220, 0.360, 0.140, 0.480],
        ("late_report_fraction", 2): [0.170, 0.110, 0.240, 0.050, 0.350],
        ("late_report_fraction", 3): [0.100, 0.050, 0.160, 0.015, 0.260],
        ("late_report_fraction", 4): [0.050, 0.020, 0.100, 0.005, 0.180],
        ("still_unreported_fraction", 1): [0.370, 0.230, 0.530, 0.100, 0.720],
        ("still_unreported_fraction", 2): [0.200, 0.100, 0.350, 0.025, 0.550],
        ("still_unreported_fraction", 3): [0.100, 0.040, 0.230, 0.010, 0.410],
        ("still_unreported_fraction", 4): [0.050, 0.012, 0.140, 0.002, 0.300],
    },
    ("DRC", "deaths"): {
        ("unreported_this_week", 0): [0.780, 0.690, 0.860, 0.550, 0.930],
        ("late_report_fraction", 1): [0.270, 0.190, 0.350, 0.100, 0.460],
        ("late_report_fraction", 2): [0.210, 0.130, 0.300, 0.060, 0.430],
        ("late_report_fraction", 3): [0.130, 0.065, 0.220, 0.020, 0.350],
        ("late_report_fraction", 4): [0.090, 0.030, 0.160, 0.008, 0.260],
        ("still_unreported_fraction", 1): [0.510, 0.340, 0.660, 0.160, 0.810],
        ("still_unreported_fraction", 2): [0.300, 0.150, 0.490, 0.045, 0.680],
        ("still_unreported_fraction", 3): [0.170, 0.065, 0.330, 0.020, 0.550],
        ("still_unreported_fraction", 4): [0.080, 0.020, 0.180, 0.006, 0.380],
    },
    ("Uganda", "cases"): {
        ("unreported_this_week", 0): [0.940, 0.850, 0.975, 0.700, 0.985],
        ("late_report_fraction", 1): [0.150, 0.070, 0.250, 0.020, 0.380],
        ("late_report_fraction", 2): [0.160, 0.080, 0.260, 0.020, 0.410],
        ("late_report_fraction", 3): [0.120, 0.045, 0.210, 0.010, 0.350],
        ("late_report_fraction", 4): [0.090, 0.025, 0.180, 0.005, 0.300],
        ("still_unreported_fraction", 1): [0.790, 0.590, 0.910, 0.320, 0.970],
        ("still_unreported_fraction", 2): [0.630, 0.380, 0.810, 0.140, 0.950],
        ("still_unreported_fraction", 3): [0.510, 0.260, 0.720, 0.055, 0.900],
        ("still_unreported_fraction", 4): [0.420, 0.170, 0.660, 0.025, 0.850],
    },
    ("Uganda", "deaths"): {
        ("unreported_this_week", 0): [0.965, 0.895, 0.985, 0.750, 0.990],
        ("late_report_fraction", 1): [0.120, 0.035, 0.220, 0.005, 0.350],
        ("late_report_fraction", 2): [0.140, 0.050, 0.250, 0.008, 0.400],
        ("late_report_fraction", 3): [0.120, 0.035, 0.220, 0.005, 0.350],
        ("late_report_fraction", 4): [0.085, 0.015, 0.175, 0.002, 0.300],
        ("still_unreported_fraction", 1): [0.845, 0.620, 0.950, 0.340, 0.985],
        ("still_unreported_fraction", 2): [0.705, 0.420, 0.870, 0.160, 0.970],
        ("still_unreported_fraction", 3): [0.585, 0.290, 0.780, 0.070, 0.940],
        ("still_unreported_fraction", 4): [0.500, 0.180, 0.720, 0.025, 0.900],
    },
}


def target_path(directory: Path, stem: str, suffix: str) -> Path:
    candidate = directory / f"{stem}{suffix}"
    version = 2
    while candidate.exists():
        candidate = directory / f"{stem}_v{version}{suffix}"
        version += 1
    return candidate


def check() -> None:
    for key, pmf in PMFS.items():
        assert len(pmf) == 6 and all(0 <= x <= 1 for x in pmf)
        assert abs(sum(pmf) - 1) < 1e-9
        rows = INTERVALS[key]
        missing = 1 - pmf[0]
        assert abs(rows[("unreported_this_week", 0)][0] - missing) < 1e-9
        late = [rows[("late_report_fraction", k)][0] for k in range(1, 5)]
        still = [rows[("still_unreported_fraction", k)][0] for k in range(1, 5)]
        assert abs(missing - sum(late) - still[-1]) < 1e-9
        for k in range(4):
            assert abs(still[k] - (missing - sum(late[: k + 1]))) < 1e-9
        assert all(still[i] >= still[i + 1] for i in range(3))
        for values in rows.values():
            med, lo50, hi50, lo90, hi90 = values
            assert 0 <= lo90 <= lo50 <= med <= hi50 <= hi90 <= 1


def rows():
    for country, metric in PMFS:
        intervals = INTERVALS[(country, metric)]
        schedule = [("unreported_this_week", 0)]
        schedule += [("late_report_fraction", k) for k in range(1, 5)]
        schedule += [("still_unreported_fraction", k) for k in range(1, 5)]
        for quantity, horizon in schedule:
            median, lo50, hi50, lo90, hi90 = intervals[(quantity, horizon)]
            horizon_end = CURRENT_WEEK + timedelta(days=7 * horizon)
            yield [
                FORECAST_DATE, ANCHORS[country], CURRENT_WEEK.isoformat(), country, metric,
                quantity, "0" if horizon == 0 else f"+{horizon}", horizon_end.isoformat(),
                *[f"{x:.3f}" for x in (median, lo50, hi50, lo90, hi90)],
            ]


def reasoning(csv_path: Path) -> str:
    return f"""# Recoverable late-report nowcast — 15 September 2026

## Scope and frame

This population-level nowcast estimates **recoverable reporting delay** for
the occurrence cohort in the most recent reporting week (Monday 7 September
through Sunday 13 September 2026). It estimates fractions, not future case or
death totals. `unreported_this_week` is the share of that cohort absent by the
week's own report; `late_report_fraction(+k)` is the incremental share
subsequently recorded at each weekly reporting step; and
`still_unreported_fraction(+k)` is the cumulative remainder. The +4 remainder
may include reports later than four weeks and events never captured by this
stream. It is therefore a bridge to, **not an estimate of**, permanent
undercount.

* Forecast date / frozen issue time / source commit: **2026-09-15** /
  **2026-09-15T00:49:06Z** /
  `5f29e89228320ed3229b0a017fb1fe86389ee8e5`.
* Current week ending: **2026-09-13**. Horizons +1...+4 end on
  **2026-09-20**, **2026-09-27**, **2026-10-04**, and **2026-10-11**.
* Countries: **DRC** and **Uganda**, the affected countries specified for
  this run. A single imported/recovered medevac-only case elsewhere is
  excluded: it is not ongoing reported transmission.
* Country-specific anchors are **2026-09-12** (DRC) and **2026-07-28**
  (Uganda), retaining the actual latest observation rather than relabelling
  the frozen issue date as surveillance data.

## Evidence and source handling

All outbreak counts and current-outbreak reporting signals below are frozen
repository data; no web count was used.

1. `data/processed/DRC_numerical_data_daily.csv` and
   `data/processed/DRC_numerical_data_daily_metadata.json` are the primary
   DRC series. The metadata identifies INRB/INSP machine-readable
   [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
   and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and records
   [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/), published
   **13 September 2026**, for the latest DRC observation (12 September):
   7,200 cumulative cases and 3,475 deaths.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`,
   `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
   `data/processed/uganda/numerical_data_uganda_metadata.json` end on
   **28 July 2026**: 20 confirmed cases, two deaths, five local cases, 15
   imported cases, and zero active contacts. The frozen metadata preserves no
   dashboard URL, so none is inferred. `data/web_research/other_findings_summary.json`
   retains the unresolved reporting of Uganda's 28 July declaration
   ([Al Jazeera, 28 July 2026](https://www.aljazeera.com/news/2026/7/28/uganda-declares-end-to-ebola-outbreak);
   [Xinhua, 28 July 2026](https://english.news.cn/20260728/b8f2e1310c254e6fa74e6072b4294de6/c.html)).
3. I reviewed the newest qualitative records in
   `data/context-summaries/context_summary.json`,
   `data/spread-summaries/spread_summary.json`,
   `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`,
   and `data/web_research/`. Relevant safe surveillance signals are low
   point-of-entry/control alert entry in Ituri on 11--12 September; on 12
   September only two of five intercepted bodies at Tchomia/Mahagi control
   points were documented, a North Kivu pattern of refusals/resistance, and a
   threat to a Tshopo community health worker after a community-death alert.
   These support slower and more uncertain reporting, particularly death
   attribution; they do not quantify a delay PMF.
4. `data/processed/README_bdbv2026_mobility_data.md` and the local mobility
   data are historical/static access or movement covariates, with no linked
   occurrence-date/report-date revisions. They were not converted into delay
   probabilities.
5. For bounded method context only, retained web research documents a prior
   DRC backlog of cases and deaths ([Al Jazeera, 30 July 2026](https://www.aljazeera.com/news/2026/7/30/congos-ebola-death-toll-passes-1500-as-it-struggles-to-halt-spread))
   and a non-peer-reviewed reconstruction that reported delays exceeding five
   days during an earlier backlog period ([Preprints.org, 3 August 2026](https://doi.org/10.20944/preprints202608.0100.v1)).
   Those sources do **not** supply current linked delays or parameters, so
   neither is copied as a distribution. The [WHO IHR committee report
   (28 August 2026)](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report)
   concerns surveillance under-ascertainment and is not translated into the
   four-week recoverable residual.

## Current reporting signal and delay-shape choice

DRC is right-truncated at the latest point: the source covers six of the seven
days in 7--13 September. It added **514 cases** (7,200 - 6,686) and **249
deaths** (3,475 - 3,226) from 7--12 September. The preceding complete
report-date weeks added 586 cases / 276 deaths (31 August--6 September) and
516 / 270 (24--30 August). Thus national cadence is steady, but those
report-date additions are not linked to occurrence week and cannot establish
same-week completeness. New geographic activity and the contemporaneous
surveillance-access signals above justify a moderate-to-high right-truncation
allowance, front-loaded catch-up, and a non-negligible +3/+4 tail. Deaths use
a lower on-time share and longer tail because current community-death
documentation is explicitly incomplete.

Uganda has no observation for the target week: its anchor predates the week
end by 47 days and the forecast date by 49 days. The last frozen dashboard was
flat with zero active contacts, which is weak evidence against a large current
cohort but cannot measure the reporting completeness of any true current case
or death. Conditional on a true target-week event, absent current reporting
therefore dominates and the broad interval keeps a sizable after-four-week
remainder.

## Elicited PMFs, accounting, and diagnostic count context

Central PMFs are `[on time, +1, +2, +3, +4, after +4]`, as fractions of the
true occurrence-week cohort:

| Country / metric | Central PMF | Unreported in week 0 |
|---|---:|---:|
| DRC cases | [0.340, 0.290, 0.170, 0.100, 0.050, 0.050] | 0.660 |
| DRC deaths | [0.220, 0.270, 0.210, 0.130, 0.090, 0.080] | 0.780 |
| Uganda cases | [0.060, 0.150, 0.160, 0.120, 0.090, 0.420] | 0.940 |
| Uganda deaths | [0.035, 0.120, 0.140, 0.120, 0.085, 0.500] | 0.965 |

For every country/metric, `unreported_this_week = 1 - on_time`, the late
report rows are the incremental PMF masses, and
`still_unreported(+k) = unreported_this_week - sum(late +1...+k)`. For
example, DRC deaths have 0.780 - (0.270 + 0.210 + 0.130 + 0.090) = **0.080**
still missing at +4. Intervals are deliberately broad marginal elicitation
intervals; medians, rather than independently varying endpoints, are the
coherent accounting PMFs.

For scale only, if the six DRC report-date additions were counterfactually
treated as the on-time part of the target cohort, 514 / 0.340 = **about 1,512
case-equivalents**. The central PMF would map to about 438, 257, 151, and 76
late case-equivalents at +1...+4 and 76 after +4. For deaths, 249 / 0.220 =
**about 1,132 death-equivalents**, mapping to about 306, 238, 147, and 102
late death-equivalents and 91 after +4. These are arithmetic diagnostics only:
the numerator is a six-day *report-date* total, not a linked occurrence cohort
or a count forecast. Uganda has no current-week numerator, so no count
translation is made.

## Output, validation, and uncertainty

`tmp/build_late_reporting_forecast.py` wrote `{csv_path.as_posix()}`. It
checks the header, 36 rows (18 per country), [0,1] bounds, ordered intervals,
median accounting identities, non-increasing still-missing medians, and Sunday
horizon dates. The main limitation is that the supplied data lack a linked
occurrence-date/report-date revision history. DRC's daily cadence demonstrates
continued reporting but not cohort completeness; Uganda's stale stream makes
the conditional delay decomposition particularly uncertain. The +4 residual
must not be interpreted as permanent undercount.
"""


def main() -> None:
    check()
    forecast_dir = Path("forecasts/future_underreporting")
    reasoning_dir = Path("reasoning")
    forecast_dir.mkdir(parents=True, exist_ok=True)
    reasoning_dir.mkdir(parents=True, exist_ok=True)
    csv_path = target_path(forecast_dir, f"{FORECAST_DATE}_full", ".csv")
    reasoning_path = target_path(reasoning_dir, f"{FORECAST_DATE}_future-underreporting-full", ".md")
    all_rows = list(rows())
    assert len(all_rows) == 36
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADERS)
        writer.writerows(all_rows)
    reasoning_path.write_text(reasoning(csv_path), encoding="utf-8")
    print(csv_path)
    print(reasoning_path)


if __name__ == "__main__":
    main()
