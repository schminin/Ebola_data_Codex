#!/usr/bin/env python3
"""Build and validate the 2026-08-18 recoverable late-reporting forecast."""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-08-18"
CURRENT_WEEK_ENDING = date(2026, 8, 16)
OUT = Path("forecasts/future_underreporting/2026-08-18_full.csv")

# Each tuple is (median, lo50, hi50, lo90, hi90).  Intervals are marginal
# uncertainty summaries, so only the medians are constrained to be additive.
P = {
    ("DRC", "cases"): {
        "anchor": "2026-08-15",
        "on_time": 0.250,
        "unreported": (0.750, 0.630, 0.850, 0.470, 0.935),
        "late": {
            1: (0.330, 0.245, 0.410, 0.155, 0.505),
            2: (0.200, 0.130, 0.270, 0.070, 0.365),
            3: (0.110, 0.065, 0.165, 0.030, 0.245),
            4: (0.055, 0.028, 0.090, 0.010, 0.145),
        },
        "still": {
            1: (0.420, 0.250, 0.605, 0.085, 0.780),
            2: (0.220, 0.115, 0.420, 0.030, 0.620),
            3: (0.110, 0.050, 0.295, 0.010, 0.475),
            4: (0.055, 0.020, 0.150, 0.004, 0.290),
        },
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-15",
        "on_time": 0.170,
        "unreported": (0.830, 0.710, 0.910, 0.570, 0.970),
        "late": {
            1: (0.290, 0.220, 0.365, 0.135, 0.465),
            2: (0.240, 0.170, 0.310, 0.095, 0.405),
            3: (0.160, 0.100, 0.225, 0.045, 0.315),
            4: (0.080, 0.040, 0.125, 0.018, 0.210),
        },
        "still": {
            1: (0.540, 0.365, 0.700, 0.160, 0.850),
            2: (0.300, 0.170, 0.510, 0.055, 0.690),
            3: (0.140, 0.065, 0.350, 0.018, 0.535),
            4: (0.060, 0.022, 0.185, 0.006, 0.330),
        },
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "on_time": 0.620,
        "unreported": (0.380, 0.220, 0.560, 0.085, 0.780),
        "late": {
            1: (0.205, 0.105, 0.305, 0.045, 0.450),
            2: (0.085, 0.040, 0.140, 0.012, 0.235),
            3: (0.040, 0.012, 0.075, 0.003, 0.140),
            4: (0.020, 0.003, 0.040, 0.001, 0.090),
        },
        "still": {
            1: (0.175, 0.025, 0.350, 0.008, 0.590),
            2: (0.090, 0.008, 0.250, 0.003, 0.480),
            3: (0.050, 0.003, 0.190, 0.001, 0.400),
            4: (0.030, 0.001, 0.130, 0.001, 0.310),
        },
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "on_time": 0.520,
        "unreported": (0.480, 0.280, 0.680, 0.110, 0.860),
        "late": {
            1: (0.200, 0.100, 0.310, 0.040, 0.445),
            2: (0.115, 0.050, 0.185, 0.018, 0.295),
            3: (0.065, 0.025, 0.110, 0.007, 0.195),
            4: (0.035, 0.008, 0.070, 0.002, 0.145),
        },
        "still": {
            1: (0.280, 0.045, 0.450, 0.015, 0.680),
            2: (0.165, 0.015, 0.340, 0.006, 0.600),
            3: (0.100, 0.006, 0.255, 0.003, 0.480),
            4: (0.065, 0.003, 0.185, 0.003, 0.380),
        },
    },
}

HEAD = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90",
]


def row(country, metric, anchor, quantity, horizon, values):
    week_end = CURRENT_WEEK_ENDING + timedelta(days=7 * horizon)
    return [
        FORECAST_DATE, anchor, CURRENT_WEEK_ENDING.isoformat(), country, metric, quantity,
        "0" if horizon == 0 else f"+{horizon}", week_end.isoformat(),
        *(f"{x:.3f}" for x in values),
    ]


rows = []
for (country, metric), v in P.items():
    rows.append(row(country, metric, v["anchor"], "unreported_this_week", 0, v["unreported"]))
    for h in range(1, 5):
        rows.append(row(country, metric, v["anchor"], "late_report_fraction", h, v["late"][h]))
        rows.append(row(country, metric, v["anchor"], "still_unreported_fraction", h, v["still"][h]))

assert len(rows) == 36
assert {r[3] for r in rows} == {"DRC", "Uganda"}
for r in rows:
    nums = [float(x) for x in r[-5:]]
    median, lo50, hi50, lo90, hi90 = nums
    assert all(0 <= x <= 1 for x in nums), r
    assert lo90 <= lo50 <= median <= hi50 <= hi90, r

for key, v in P.items():
    u = v["unreported"][0]
    late = [v["late"][h][0] for h in range(1, 5)]
    still = [v["still"][h][0] for h in range(1, 5)]
    assert abs(u - (sum(late) + still[-1])) < 0.0005, key
    for h in range(1, 5):
        assert abs(still[h - 1] - (u - sum(late[:h]))) < 0.0005, (key, h)
    assert all(still[i] >= still[i + 1] for i in range(3)), key
    assert abs(v["on_time"] + u - 1) < 0.0005, key

OUT.parent.mkdir(parents=True, exist_ok=True)
if OUT.exists():
    raise FileExistsError(f"Refusing to overwrite existing output: {OUT}")
with OUT.open("w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(HEAD)
    writer.writerows(rows)
print(OUT)
