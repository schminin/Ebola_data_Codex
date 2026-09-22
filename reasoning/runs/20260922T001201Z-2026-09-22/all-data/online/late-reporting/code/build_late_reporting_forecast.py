#!/usr/bin/env python3
"""Build and validate the 2026-09-22 recoverable late-report nowcast.

The central rows are elicited delay PMFs for the latest occurrence-week cohort.
The script only materialises the requested fraction rows; it does not forecast
future incidence.
"""

from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 9, 22)
CURRENT_WEEK_ENDING = date(2026, 9, 20)

HEADER = [
    "forecast_date",
    "anchor_date",
    "current_week_ending",
    "country",
    "metric",
    "quantity",
    "horizon",
    "horizon_week_ending",
    "median",
    "lo50",
    "hi50",
    "lo90",
    "hi90",
]


def q(median: float, lo50: float, hi50: float, lo90: float, hi90: float):
    vals = (median, lo50, hi50, lo90, hi90)
    assert all(0 < x < 1 for x in vals), vals
    assert lo90 <= lo50 <= median <= hi50 <= hi90, vals
    return {
        "median": median,
        "lo50": lo50,
        "hi50": hi50,
        "lo90": lo90,
        "hi90": hi90,
    }


# Each PMF is [on-time, +1, +2, +3, +4, after +4].  The first five masses
# are the current-week report and recoverable four-week backfill; the final
# mass is the residual outside the four-week recovery window.
PMFS = {
    ("DRC", "cases"): {
        "anchor": date(2026, 9, 19),
        "pmf": [0.340, 0.290, 0.170, 0.100, 0.060, 0.040],
        "intervals": {
            "unreported_this_week": q(0.660, 0.570, 0.750, 0.430, 0.860),
            "late_report_fraction": [
                q(0.290, 0.215, 0.355, 0.125, 0.485),
                q(0.170, 0.105, 0.235, 0.045, 0.355),
                q(0.100, 0.050, 0.155, 0.015, 0.270),
                q(0.060, 0.025, 0.105, 0.005, 0.190),
            ],
            "still_unreported_fraction": [
                q(0.370, 0.225, 0.525, 0.080, 0.740),
                q(0.200, 0.095, 0.355, 0.020, 0.560),
                q(0.100, 0.035, 0.235, 0.008, 0.430),
                q(0.040, 0.010, 0.140, 0.002, 0.320),
            ],
        },
    },
    ("DRC", "deaths"): {
        "anchor": date(2026, 9, 19),
        "pmf": [0.200, 0.270, 0.210, 0.140, 0.100, 0.080],
        "intervals": {
            "unreported_this_week": q(0.800, 0.680, 0.880, 0.520, 0.950),
            "late_report_fraction": [
                q(0.270, 0.180, 0.360, 0.070, 0.500),
                q(0.210, 0.120, 0.300, 0.040, 0.440),
                q(0.140, 0.060, 0.220, 0.015, 0.370),
                q(0.100, 0.030, 0.170, 0.008, 0.300),
            ],
            "still_unreported_fraction": [
                q(0.530, 0.360, 0.680, 0.170, 0.830),
                q(0.320, 0.150, 0.500, 0.055, 0.700),
                q(0.180, 0.065, 0.340, 0.020, 0.560),
                q(0.080, 0.020, 0.180, 0.006, 0.390),
            ],
        },
    },
    ("Uganda", "cases"): {
        "anchor": date(2026, 7, 28),
        "pmf": [0.050, 0.150, 0.160, 0.120, 0.090, 0.430],
        "intervals": {
            "unreported_this_week": q(0.950, 0.880, 0.975, 0.720, 0.990),
            "late_report_fraction": [
                q(0.150, 0.070, 0.250, 0.015, 0.400),
                q(0.160, 0.075, 0.270, 0.015, 0.430),
                q(0.120, 0.045, 0.220, 0.008, 0.360),
                q(0.090, 0.025, 0.180, 0.004, 0.310),
            ],
            "still_unreported_fraction": [
                q(0.800, 0.580, 0.910, 0.300, 0.975),
                q(0.640, 0.360, 0.820, 0.120, 0.950),
                q(0.520, 0.240, 0.730, 0.040, 0.900),
                q(0.430, 0.160, 0.670, 0.020, 0.860),
            ],
        },
    },
    ("Uganda", "deaths"): {
        "anchor": date(2026, 7, 28),
        "pmf": [0.030, 0.120, 0.140, 0.120, 0.090, 0.500],
        "intervals": {
            "unreported_this_week": q(0.970, 0.900, 0.985, 0.750, 0.990),
            "late_report_fraction": [
                q(0.120, 0.040, 0.230, 0.005, 0.360),
                q(0.140, 0.050, 0.250, 0.008, 0.420),
                q(0.120, 0.035, 0.230, 0.005, 0.360),
                q(0.090, 0.015, 0.180, 0.002, 0.300),
            ],
            "still_unreported_fraction": [
                q(0.850, 0.620, 0.950, 0.340, 0.985),
                q(0.710, 0.420, 0.880, 0.160, 0.970),
                q(0.590, 0.280, 0.790, 0.070, 0.940),
                q(0.500, 0.180, 0.720, 0.025, 0.900),
            ],
        },
    },
}


def output_path() -> Path:
    out_dir = ROOT / "forecasts" / "future_underreporting"
    out_dir.mkdir(parents=True, exist_ok=True)
    base = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def rows():
    for (country, metric), spec in PMFS.items():
        on_time, *late_and_tail = spec["pmf"]
        unreported = 1 - on_time
        assert abs(unreported - sum(late_and_tail)) < 1e-9
        current = spec["intervals"]["unreported_this_week"]
        yield {
            "forecast_date": FORECAST_DATE.isoformat(),
            "anchor_date": spec["anchor"].isoformat(),
            "current_week_ending": CURRENT_WEEK_ENDING.isoformat(),
            "country": country,
            "metric": metric,
            "quantity": "unreported_this_week",
            "horizon": "0",
            "horizon_week_ending": CURRENT_WEEK_ENDING.isoformat(),
            **current,
        }
        for index in range(4):
            horizon = index + 1
            horizon_date = CURRENT_WEEK_ENDING + timedelta(days=7 * horizon)
            for quantity in ("late_report_fraction", "still_unreported_fraction"):
                interval = spec["intervals"][quantity][index]
                yield {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": spec["anchor"].isoformat(),
                    "current_week_ending": CURRENT_WEEK_ENDING.isoformat(),
                    "country": country,
                    "metric": metric,
                    "quantity": quantity,
                    "horizon": f"+{horizon}",
                    "horizon_week_ending": horizon_date.isoformat(),
                    **interval,
                }


def validate(all_rows):
    assert len(all_rows) == 36
    assert set(all_rows[0]) == set(HEADER)
    for row in all_rows:
        floats = [float(row[key]) for key in ("median", "lo50", "hi50", "lo90", "hi90")]
        assert all(0 < x < 1 for x in floats), row
        assert floats[3] <= floats[1] <= floats[0] <= floats[2] <= floats[4], row
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            subset = [r for r in all_rows if r["country"] == country and r["metric"] == metric]
            assert len(subset) == 9
            u = next(r for r in subset if r["quantity"] == "unreported_this_week")
            u_med = float(u["median"])
            late = [next(r for r in subset if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{k}") for k in range(1, 5)]
            still = [next(r for r in subset if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}") for k in range(1, 5)]
            late_meds = [float(r["median"]) for r in late]
            still_meds = [float(r["median"]) for r in still]
            assert abs(u_med - sum(late_meds) - still_meds[-1]) <= 0.001
            for k in range(4):
                assert abs(still_meds[k] - (u_med - sum(late_meds[: k + 1]))) <= 0.001
            assert all(still_meds[k] >= still_meds[k + 1] for k in range(3))


def main():
    all_rows = list(rows())
    validate(all_rows)
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        for row in all_rows:
            writer.writerow({key: f"{value:.3f}" if key in {"median", "lo50", "hi50", "lo90", "hi90"} else value for key, value in row.items()})
    print(path)


if __name__ == "__main__":
    main()
