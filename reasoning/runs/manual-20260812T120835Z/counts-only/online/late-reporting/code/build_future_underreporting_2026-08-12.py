#!/usr/bin/env python3
"""Build and validate the 2026-08-12 recoverable-delay forecast CSV."""
from __future__ import annotations

import csv
from pathlib import Path

OUT = Path("forecasts/future_underreporting/2026-08-12_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# Each tuple gives missing mass at horizon 0, then incremental recovery at +1..+4
# and the residual after +4. Intervals are elicited separately and are deliberately
# wider where the frozen series cannot identify the reporting triangle.
spec = {
    ("DRC", "cases"): {
        "anchor": "2026-08-10", "m": (0.350, 0.165, 0.090, 0.055, 0.025, 0.015),
        "u": (0.280, 0.450, 0.210, 0.600),
        "late": [(0.125, 0.210, 0.095, 0.275), (0.070, 0.120, 0.050, 0.170),
                 (0.040, 0.080, 0.030, 0.120), (0.020, 0.040, 0.015, 0.070)],
        "still": [(0.140, 0.250, 0.115, 0.375), (0.070, 0.140, 0.060, 0.230),
                  (0.030, 0.060, 0.025, 0.110), (0.010, 0.025, 0.010, 0.055)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-10", "m": (0.455, 0.185, 0.120, 0.075, 0.040, 0.035),
        "u": (0.355, 0.570, 0.280, 0.720),
        "late": [(0.140, 0.235, 0.105, 0.310), (0.090, 0.160, 0.070, 0.230),
                 (0.055, 0.105, 0.045, 0.160), (0.030, 0.060, 0.025, 0.090)],
        "still": [(0.205, 0.375, 0.175, 0.525), (0.115, 0.215, 0.095, 0.325),
                  (0.055, 0.105, 0.050, 0.180), (0.025, 0.050, 0.020, 0.090)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "m": (0.840, 0.270, 0.220, 0.140, 0.080, 0.130),
        "u": (0.720, 0.920, 0.550, 0.980),
        "late": [(0.210, 0.310, 0.160, 0.350), (0.170, 0.270, 0.120, 0.310),
                 (0.100, 0.180, 0.070, 0.230), (0.060, 0.110, 0.040, 0.140)],
        "still": [(0.450, 0.710, 0.390, 0.820), (0.280, 0.440, 0.240, 0.610),
                  (0.160, 0.260, 0.140, 0.430), (0.100, 0.150, 0.090, 0.290)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "m": (0.890, 0.260, 0.230, 0.160, 0.100, 0.140),
        "u": (0.780, 0.950, 0.610, 0.985),
        "late": [(0.200, 0.310, 0.140, 0.350), (0.170, 0.290, 0.120, 0.330),
                 (0.110, 0.210, 0.080, 0.260), (0.070, 0.140, 0.050, 0.180)],
        "still": [(0.510, 0.750, 0.440, 0.850), (0.320, 0.500, 0.280, 0.660),
                  (0.190, 0.290, 0.170, 0.450), (0.110, 0.150, 0.100, 0.310)],
    },
}
weeks = ["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"]
rows = []
for (country, metric), s in spec.items():
    m0, *late, tail = s["m"]
    lo50, hi50, lo90, hi90 = s["u"]
    rows.append(["2026-08-12", s["anchor"], "2026-08-09", country, metric,
                 "unreported_this_week", "0", "2026-08-09", m0, lo50, hi50, lo90, hi90])
    still = m0
    for ix, (this_late, late_i, still_i) in enumerate(zip(late, s["late"], s["still"]), 1):
        still -= this_late
        rows.append(["2026-08-12", s["anchor"], "2026-08-09", country, metric,
                     "late_report_fraction", f"+{ix}", weeks[ix - 1], this_late, *late_i])
        rows.append(["2026-08-12", s["anchor"], "2026-08-09", country, metric,
                     "still_unreported_fraction", f"+{ix}", weeks[ix - 1], still, *still_i])

assert len(rows) == 36
for row in rows:
    values = list(map(float, row[8:]))
    assert all(0 <= x <= 1 for x in values), row
    assert values[3] <= values[1] <= values[0] <= values[2] <= values[4], row
for key, s in spec.items():
    m0, *late, tail = s["m"]
    assert abs(m0 - sum(late) - tail) < 1e-9, key
    still = m0
    for recovered in late:
        still -= recovered
        assert still >= -1e-9
    assert abs(still - tail) < 1e-9

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(FIELDS)
    for row in rows:
        w.writerow(row[:8] + [f"{float(x):.3f}" for x in row[8:]])
print(f"validated {len(rows)} rows: {OUT}")
