"""Create the 2026-08-04 recoverable reporting-delay nowcast.

The observed series has report dates only, not an occurrence-date by report-date
delay triangle.  This script therefore implements explicitly elicited, coherent
delay-PMF scenarios and validates the output arithmetic.
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


ROOT = Path("/work")
FORECAST_DATE = "2026-08-04"
CURRENT_WEEK = date(2026, 8, 2)
OUT = ROOT / "forecasts/future_underreporting/2026-08-04_full.csv"

# Values are five ordered scenario PMFs: 90% low, 50% low, median,
# 50% high, 90% high.  Each tuple is (missing at week 0, late +1..+4,
# residual after +4).  They are fractions of the same true-week cohort.
PMFS = {
    ("DRC", "cases"): [
        (0.250, (0.110, 0.060, 0.030, 0.020), 0.030),
        (0.300, (0.135, 0.075, 0.038, 0.022), 0.030),
        (0.380, (0.170, 0.090, 0.045, 0.025), 0.050),
        (0.490, (0.210, 0.120, 0.065, 0.035), 0.060),
        (0.660, (0.270, 0.170, 0.100, 0.055), 0.065),
    ],
    ("DRC", "deaths"): [
        (0.320, (0.130, 0.080, 0.050, 0.025), 0.035),
        (0.370, (0.150, 0.090, 0.055, 0.030), 0.045),
        (0.440, (0.180, 0.110, 0.070, 0.035), 0.045),
        (0.570, (0.225, 0.145, 0.100, 0.050), 0.050),
        (0.780, (0.300, 0.210, 0.150, 0.070), 0.050),
    ],
    ("Uganda", "cases"): [
        (0.420, (0.150, 0.095, 0.055, 0.025), 0.095),
        (0.550, (0.200, 0.135, 0.075, 0.040), 0.100),
        (0.670, (0.240, 0.170, 0.100, 0.055), 0.105),
        (0.840, (0.285, 0.225, 0.145, 0.075), 0.110),
        (0.960, (0.320, 0.270, 0.185, 0.075), 0.110),
    ],
    ("Uganda", "deaths"): [
        (0.480, (0.150, 0.120, 0.075, 0.045), 0.090),
        (0.610, (0.200, 0.150, 0.095, 0.055), 0.110),
        (0.730, (0.240, 0.190, 0.120, 0.065), 0.115),
        (0.880, (0.285, 0.250, 0.130, 0.090), 0.125),
        (0.970, (0.320, 0.250, 0.150, 0.090), 0.160),
    ],
}
ANCHOR = {"DRC": "2026-08-02", "Uganda": "2026-07-28"}


def load_drc_and_check() -> None:
    rows = list(csv.DictReader((ROOT / "data/processed/DRC_numerical_data_daily.csv").open()))
    by_date = {r["date"]: r for r in rows}
    assert by_date["2026-08-02"]["national_cumulative_confirmed_cases"] == "3802"
    assert by_date["2026-08-02"]["national_cumulative_confirmed_deaths"] == "1707"
    # 27 Jul--2 Aug report-date increments, computed from the first and last
    # dated cumulative values in the cohort (not assigned to onset dates).
    assert int(by_date["2026-08-02"]["national_cumulative_confirmed_cases"]) - int(by_date["2026-07-26"]["national_cumulative_confirmed_cases"]) == 540
    assert int(by_date["2026-08-02"]["national_cumulative_confirmed_deaths"]) - int(by_date["2026-07-26"]["national_cumulative_confirmed_deaths"]) == 270


def load_uganda_and_check() -> None:
    rows = list(csv.DictReader((ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open()))
    latest = rows[-1]
    assert latest["date"] == "2026-07-28"
    assert latest["cumulative_confirmed_cases"] == "20"
    assert latest["cumulative_deaths"] == "2"
    assert latest["active_contacts_under_follow_up"] == "0"
    assert latest["current_admissions"] == "0"


def five(values):
    """Return CSV interval columns from [lo90, lo50, median, hi50, hi90]."""
    values = [round(v, 12) for v in values]
    assert values == sorted(values), values
    return {
        "median": values[2], "lo50": values[1], "hi50": values[3],
        "lo90": values[0], "hi90": values[4],
    }


def build_rows():
    rows = []
    for (country, metric), scenarios in PMFS.items():
        for missing, late, residual in scenarios:
            assert abs(missing - sum(late) - residual) < 1e-9
        missing_vals = [x[0] for x in scenarios]
        rows.append({
            "forecast_date": FORECAST_DATE, "anchor_date": ANCHOR[country],
            "current_week_ending": CURRENT_WEEK.isoformat(), "country": country,
            "metric": metric, "quantity": "unreported_this_week", "horizon": "0",
            "horizon_week_ending": CURRENT_WEEK.isoformat(), **five(missing_vals),
        })
        for h in range(1, 5):
            horizon_date = (CURRENT_WEEK + timedelta(days=7*h)).isoformat()
            late_vals = [x[1][h - 1] for x in scenarios]
            still_vals = [x[0] - sum(x[1][:h]) for x in scenarios]
            rows.extend([
                {"forecast_date": FORECAST_DATE, "anchor_date": ANCHOR[country],
                 "current_week_ending": CURRENT_WEEK.isoformat(), "country": country,
                 "metric": metric, "quantity": "late_report_fraction", "horizon": f"+{h}",
                 "horizon_week_ending": horizon_date, **five(late_vals)},
                {"forecast_date": FORECAST_DATE, "anchor_date": ANCHOR[country],
                 "current_week_ending": CURRENT_WEEK.isoformat(), "country": country,
                 "metric": metric, "quantity": "still_unreported_fraction", "horizon": f"+{h}",
                 "horizon_week_ending": horizon_date, **five(still_vals)},
            ])
    return rows


def validate(rows):
    assert len(rows) == 36
    fields = ["lo90", "lo50", "median", "hi50", "hi90"]
    for row in rows:
        values = [float(row[f]) for f in fields]
        assert all(0 <= v <= 1 for v in values)
        assert values == sorted(values)
    for country, metric in PMFS:
        group = [r for r in rows if r["country"] == country and r["metric"] == metric]
        assert len(group) == 9
        missing = next(r for r in group if r["quantity"] == "unreported_this_week")["median"]
        lates = [next(r for r in group if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{h}")["median"] for h in range(1, 5)]
        still = [next(r for r in group if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{h}")["median"] for h in range(1, 5)]
        assert abs(missing - sum(lates) - still[-1]) < 1e-9
        assert all(abs(still[h - 1] - (missing - sum(lates[:h]))) < 1e-9 for h in range(1, 5))
        assert still == sorted(still, reverse=True)


def main():
    load_drc_and_check()
    load_uganda_and_check()
    rows = build_rows()
    validate(rows)
    names = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=names, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f"{row[k]:.3f}" if k in {"median", "lo50", "hi50", "lo90", "hi90"} else row[k] for k in names})
    print(OUT)


if __name__ == "__main__":
    main()
