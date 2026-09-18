from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

OUT_DIR = Path("forecasts/future_underreporting")
OUT_DIR.mkdir(parents=True, exist_ok=True)
base = OUT_DIR / "2026-08-25_full.csv"
out = base
version = 2
while out.exists():
    out = OUT_DIR / f"2026-08-25_full_v{version}.csv"
    version += 1

header = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each tuple gives the median delay PMF after the cohort week: +1, +2, +3, +4, residual.
spec = {
    ("DRC", "cases"): {
        "anchor": "2026-08-20", "u": (0.640, 0.560, 0.720, 0.460, 0.820),
        "late": [(0.290, 0.220, 0.360, 0.150, 0.450), (0.150, 0.100, 0.210, 0.060, 0.300),
                 (0.080, 0.045, 0.130, 0.020, 0.210), (0.040, 0.018, 0.075, 0.008, 0.140)],
        "still": [(0.350, 0.240, 0.500, 0.130, 0.650), (0.200, 0.130, 0.340, 0.060, 0.520),
                  (0.120, 0.070, 0.250, 0.030, 0.420), (0.080, 0.040, 0.180, 0.020, 0.340)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-20", "u": (0.720, 0.630, 0.800, 0.520, 0.890),
        "late": [(0.300, 0.220, 0.390, 0.140, 0.490), (0.180, 0.115, 0.260, 0.065, 0.350),
                 (0.100, 0.055, 0.165, 0.025, 0.270), (0.050, 0.022, 0.095, 0.010, 0.170)],
        "still": [(0.420, 0.290, 0.580, 0.170, 0.730), (0.240, 0.145, 0.420, 0.075, 0.600),
                  (0.140, 0.080, 0.300, 0.035, 0.500), (0.090, 0.045, 0.210, 0.020, 0.390)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "u": (0.550, 0.340, 0.740, 0.150, 0.880),
        "late": [(0.200, 0.100, 0.340, 0.030, 0.540), (0.120, 0.045, 0.250, 0.015, 0.440),
                 (0.070, 0.020, 0.170, 0.006, 0.320), (0.040, 0.010, 0.110, 0.003, 0.240)],
        "still": [(0.350, 0.160, 0.640, 0.050, 0.850), (0.230, 0.100, 0.550, 0.025, 0.770),
                  (0.160, 0.060, 0.450, 0.012, 0.680), (0.120, 0.030, 0.370, 0.006, 0.600)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "u": (0.650, 0.400, 0.810, 0.190, 0.920),
        "late": [(0.220, 0.105, 0.360, 0.035, 0.570), (0.150, 0.055, 0.290, 0.018, 0.500),
                 (0.090, 0.025, 0.210, 0.008, 0.380), (0.050, 0.012, 0.140, 0.004, 0.290)],
        "still": [(0.430, 0.190, 0.730, 0.060, 0.880), (0.280, 0.120, 0.620, 0.030, 0.820),
                  (0.190, 0.070, 0.520, 0.015, 0.730), (0.140, 0.040, 0.440, 0.008, 0.650)],
    },
}

week_end = date(2026, 8, 23)
rows = []
for (country, metric), values in spec.items():
    u = values["u"]
    rows.append(["2026-08-25", values["anchor"], week_end.isoformat(), country, metric,
                 "unreported_this_week", "0", week_end.isoformat(), *u])
    for idx, vals in enumerate(values["late"], 1):
        end = week_end + timedelta(days=7 * idx)
        rows.append(["2026-08-25", values["anchor"], week_end.isoformat(), country, metric,
                     "late_report_fraction", f"+{idx}", end.isoformat(), *vals])
    for idx, vals in enumerate(values["still"], 1):
        end = week_end + timedelta(days=7 * idx)
        rows.append(["2026-08-25", values["anchor"], week_end.isoformat(), country, metric,
                     "still_unreported_fraction", f"+{idx}", end.isoformat(), *vals])

assert len(rows) == 36
for row in rows:
    assert all(0 <= x <= 1 for x in row[8:])
    lo50, hi50, lo90, hi90 = row[9:13]
    assert lo90 <= lo50 <= row[8] <= hi50 <= hi90
for country, metric in spec:
    group = [r for r in rows if r[3] == country and r[4] == metric]
    u = next(r[8] for r in group if r[5] == "unreported_this_week")
    late = [r[8] for r in group if r[5] == "late_report_fraction"]
    still = [r[8] for r in group if r[5] == "still_unreported_fraction"]
    assert abs(u - sum(late) - still[-1]) <= 0.0005
    assert all(abs(still[i] - (u - sum(late[:i + 1]))) <= 0.0005 for i in range(4))
    assert all(still[i] >= still[i + 1] for i in range(3))

with out.open("w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(header)
    for row in rows:
        writer.writerow([*row[:8], *(f"{x:.3f}" for x in row[8:])])
print(out)
