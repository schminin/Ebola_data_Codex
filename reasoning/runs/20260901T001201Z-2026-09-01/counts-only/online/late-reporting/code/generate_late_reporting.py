#!/usr/bin/env python3
"""Write and validate the 2026-09-01 recoverable reporting-delay nowcast."""
import csv
from pathlib import Path

OUT = Path("forecasts/future_underreporting/2026-09-01_full.csv")
HEAD = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# q: (median, lo50, hi50, lo90, hi90).  The median components are a PMF
# (on-time share plus four weekly late shares plus an unresolved >4-week tail).
SPEC = {
    ("DRC", "cases"): {
        "anchor": "2026-08-28", "p": [0.550, 0.230, 0.100, 0.045, 0.025, 0.050],
        "u": (0.450, 0.390, 0.520, 0.300, 0.650),
        "late": [(0.230, 0.195, 0.270, 0.150, 0.325), (0.100, 0.080, 0.125, 0.060, 0.160),
                 (0.045, 0.030, 0.065, 0.018, 0.095), (0.025, 0.015, 0.040, 0.008, 0.065)],
        "still": [(0.220, 0.165, 0.295, 0.090, 0.420), (0.120, 0.075, 0.185, 0.035, 0.280),
                  (0.075, 0.040, 0.130, 0.015, 0.220), (0.050, 0.020, 0.095, 0.005, 0.160)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-28", "p": [0.450, 0.270, 0.120, 0.065, 0.035, 0.060],
        "u": (0.550, 0.480, 0.630, 0.370, 0.750),
        "late": [(0.270, 0.230, 0.320, 0.180, 0.380), (0.120, 0.090, 0.160, 0.060, 0.220),
                 (0.065, 0.040, 0.100, 0.020, 0.150), (0.035, 0.020, 0.060, 0.010, 0.100)],
        "still": [(0.280, 0.200, 0.400, 0.120, 0.570), (0.160, 0.100, 0.280, 0.050, 0.430),
                  (0.095, 0.050, 0.180, 0.020, 0.320), (0.060, 0.025, 0.120, 0.008, 0.240)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "p": [0.015, 0.115, 0.220, 0.235, 0.165, 0.250],
        "u": (0.985, 0.970, 0.993, 0.940, 0.998),
        "late": [(0.115, 0.060, 0.180, 0.015, 0.280), (0.220, 0.130, 0.310, 0.030, 0.420),
                 (0.235, 0.130, 0.350, 0.030, 0.500), (0.165, 0.070, 0.280, 0.010, 0.430)],
        "still": [(0.870, 0.720, 0.930, 0.550, 0.975), (0.650, 0.430, 0.790, 0.250, 0.940),
                  (0.415, 0.200, 0.620, 0.070, 0.830), (0.250, 0.080, 0.450, 0.010, 0.700)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "p": [0.010, 0.095, 0.195, 0.240, 0.180, 0.280],
        "u": (0.990, 0.980, 0.996, 0.950, 0.999),
        "late": [(0.095, 0.040, 0.170, 0.008, 0.270), (0.195, 0.100, 0.290, 0.020, 0.420),
                 (0.240, 0.120, 0.360, 0.020, 0.520), (0.180, 0.070, 0.320, 0.010, 0.480)],
        "still": [(0.895, 0.740, 0.950, 0.550, 0.985), (0.700, 0.460, 0.840, 0.250, 0.955),
                  (0.460, 0.220, 0.670, 0.060, 0.860), (0.280, 0.090, 0.500, 0.010, 0.750)],
    },
}
WEEKS = ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"]
rows = []
for (country, metric), s in SPEC.items():
    p, u = s["p"], s["u"]
    assert abs((1 - p[0]) - (sum(p[1:5]) + p[5])) < 1e-12
    assert abs(u[0] - (1 - p[0])) < 1e-12
    for k in range(4):
        assert abs(s["still"][k][0] - ((1-p[0])-sum(p[1:k+2]))) < 1e-12
    rows.append(["2026-09-01", s["anchor"], "2026-08-30", country, metric,
                 "unreported_this_week", "0", "2026-08-30", *u])
    for k, values in enumerate(s["late"], 1):
        rows.append(["2026-09-01", s["anchor"], "2026-08-30", country, metric,
                     "late_report_fraction", f"+{k}", WEEKS[k-1], *values])
    for k, values in enumerate(s["still"], 1):
        rows.append(["2026-09-01", s["anchor"], "2026-08-30", country, metric,
                     "still_unreported_fraction", f"+{k}", WEEKS[k-1], *values])

assert len(rows) == 36
for row in rows:
    qs = row[-5:]
    assert all(0 <= x <= 1 for x in qs)
    assert qs[3] <= qs[1] <= qs[0] <= qs[2] <= qs[4]
for key in SPEC:
    still_medians = [x[0] for x in SPEC[key]["still"]]
    assert all(a >= b for a, b in zip(still_medians, still_medians[1:]))

with OUT.open("w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(HEAD)
    for row in rows:
        writer.writerow(row[:8] + [f"{x:.3f}" for x in row[8:]])
print(f"wrote {OUT} ({len(rows)} rows)")
