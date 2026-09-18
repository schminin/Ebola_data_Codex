"""Build and validate the 2026-07-27 recoverable reporting-delay forecast.

The frozen bundle has report-date cumulative series but no successive vintage
snapshots or onset dates.  Thus it cannot identify an empirical delay triangle.
This script applies an evidence-elicited, country/metric-specific discrete delay
PMF to the current cohort and enforces the requested accounting identities.
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "forecasts/future_underreporting/2026-07-27_full.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)

# Median mass absent from its occurrence-week report, apportioned into the
# subsequent reporting weeks (+1..+4) and the >4-week / never-recovered tail.
# Intervals are evidence-elicited uncertainty ranges, not a permanent-undercount
# model.  The ordering is (median, lo50, hi50, lo90, hi90).
SCENARIOS = {
    ("DRC", "cases"): {
        "u": (0.420, 0.350, 0.490, 0.250, 0.610),
        "late": [(0.170, 0.140, 0.200, 0.100, 0.250),
                 (0.100, 0.080, 0.120, 0.050, 0.160),
                 (0.055, 0.040, 0.070, 0.020, 0.100),
                 (0.025, 0.015, 0.040, 0.005, 0.070)],
        "still": [(0.250, 0.195, 0.310, 0.100, 0.440),
                  (0.150, 0.105, 0.190, 0.050, 0.310),
                  (0.095, 0.065, 0.120, 0.030, 0.210),
                  (0.070, 0.045, 0.095, 0.015, 0.160)],
    },
    ("DRC", "deaths"): {
        "u": (0.490, 0.400, 0.570, 0.290, 0.690),
        "late": [(0.180, 0.140, 0.220, 0.100, 0.280),
                 (0.115, 0.085, 0.150, 0.050, 0.220),
                 (0.070, 0.045, 0.100, 0.020, 0.160),
                 (0.040, 0.020, 0.065, 0.005, 0.115)],
        "still": [(0.310, 0.230, 0.390, 0.110, 0.500),
                  (0.195, 0.135, 0.280, 0.060, 0.390),
                  (0.125, 0.080, 0.190, 0.030, 0.290),
                  (0.085, 0.045, 0.135, 0.010, 0.220)],
    },
    ("Uganda", "cases"): {
        "u": (0.520, 0.410, 0.630, 0.250, 0.780),
        "late": [(0.200, 0.130, 0.280, 0.050, 0.420),
                 (0.130, 0.075, 0.200, 0.020, 0.340),
                 (0.075, 0.035, 0.130, 0.005, 0.240),
                 (0.040, 0.015, 0.080, 0.002, 0.160)],
        "still": [(0.320, 0.210, 0.450, 0.080, 0.650),
                  (0.190, 0.110, 0.300, 0.030, 0.530),
                  (0.115, 0.055, 0.200, 0.010, 0.400),
                  (0.075, 0.025, 0.150, 0.003, 0.280)],
    },
    ("Uganda", "deaths"): {
        "u": (0.580, 0.460, 0.700, 0.300, 0.830),
        "late": [(0.200, 0.130, 0.290, 0.050, 0.450),
                 (0.150, 0.085, 0.240, 0.020, 0.380),
                 (0.100, 0.045, 0.180, 0.008, 0.290),
                 (0.055, 0.020, 0.110, 0.003, 0.200)],
        "still": [(0.380, 0.230, 0.570, 0.070, 0.720),
                  (0.230, 0.130, 0.430, 0.030, 0.620),
                  (0.130, 0.070, 0.300, 0.010, 0.500),
                  (0.075, 0.030, 0.200, 0.004, 0.350)],
    },
}

FORECAST_DATE = date(2026, 7, 27)
CURRENT_WEEK = date(2026, 7, 26)
ANCHOR = {"DRC": date(2026, 7, 25), "Uganda": date(2026, 7, 21)}

def ordered(x):
    median, lo50, hi50, lo90, hi90 = x
    return 0 <= lo90 <= lo50 <= median <= hi50 <= hi90 <= 1

rows = []
for (country, metric), s in SCENARIOS.items():
    assert ordered(s["u"])
    u = s["u"][0]
    for k, (late, still) in enumerate(zip(s["late"], s["still"]), 1):
        assert ordered(late) and ordered(still)
        assert abs(still[0] - (u - sum(x[0] for x in s["late"][:k]))) < 1e-12
    assert abs(u - sum(x[0] for x in s["late"]) - s["still"][-1][0]) < 1e-12
    def row(quantity, horizon, values):
        median, lo50, hi50, lo90, hi90 = values
        rows.append({
            "forecast_date": FORECAST_DATE.isoformat(),
            "anchor_date": ANCHOR[country].isoformat(),
            "current_week_ending": CURRENT_WEEK.isoformat(),
            "country": country, "metric": metric, "quantity": quantity,
            "horizon": horizon,
            "horizon_week_ending": (CURRENT_WEEK + timedelta(weeks=horizon)).isoformat(),
            "median": f"{median:.3f}", "lo50": f"{lo50:.3f}",
            "hi50": f"{hi50:.3f}", "lo90": f"{lo90:.3f}", "hi90": f"{hi90:.3f}",
        })
    row("unreported_this_week", 0, s["u"])
    for k, x in enumerate(s["late"], 1): row("late_report_fraction", k, x)
    for k, x in enumerate(s["still"], 1): row("still_unreported_fraction", k, x)

fields = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
          "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows(rows)

# File-level checks.
assert len(rows) == 36
assert set(rows[0]) == set(fields)
for country in ("DRC", "Uganda"):
    for metric in ("cases", "deaths"):
        subset = [r for r in rows if r["country"] == country and r["metric"] == metric]
        assert len(subset) == 9
        med = { (r["quantity"], r["horizon"]): float(r["median"]) for r in subset }
        u = med[("unreported_this_week", 0)]
        late = [med[("late_report_fraction", i)] for i in range(1, 5)]
        still = [med[("still_unreported_fraction", i)] for i in range(1, 5)]
        assert abs(u - sum(late) - still[-1]) <= 0.001
        assert all(abs(still[i] - (u - sum(late[:i + 1]))) <= 0.001 for i in range(4))
        assert all(still[i] >= still[i + 1] for i in range(3))
print(f"wrote {OUT} ({len(rows)} rows); validations passed")
