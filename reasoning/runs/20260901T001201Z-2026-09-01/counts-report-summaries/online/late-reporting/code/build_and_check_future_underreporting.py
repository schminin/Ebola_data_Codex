"""Build and validate the 2026-09-01 reporting-delay nowcast."""
from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path("/work")
OUT = ROOT / "forecasts/future_underreporting/2026-09-01_full.csv"
HEADER = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# Values are reporting-delay PMFs for the occurrence-week cohort.  Interval
# values are elicited uncertainty bounds for each displayed quantity.
SPECS = {
    ("DRC", "cases"): {
        "anchor": "2026-08-28", "missing": (0.680, 0.600, 0.760, 0.480, 0.860),
        "late": [(0.310, 0.240, 0.390, 0.160, 0.490), (0.160, 0.105, 0.235, 0.055, 0.330),
                 (0.080, 0.045, 0.135, 0.018, 0.225), (0.040, 0.018, 0.080, 0.006, 0.150)],
        "still": [(0.370, 0.250, 0.530, 0.140, 0.700), (0.210, 0.130, 0.370, 0.060, 0.560),
                  (0.130, 0.075, 0.275, 0.030, 0.450), (0.090, 0.045, 0.205, 0.018, 0.350)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-28", "missing": (0.760, 0.670, 0.840, 0.550, 0.920),
        "late": [(0.310, 0.225, 0.405, 0.140, 0.510), (0.200, 0.125, 0.290, 0.070, 0.390),
                 (0.110, 0.060, 0.180, 0.025, 0.290), (0.055, 0.025, 0.105, 0.010, 0.190)],
        "still": [(0.450, 0.300, 0.625, 0.170, 0.790), (0.250, 0.150, 0.450, 0.075, 0.640),
                  (0.140, 0.080, 0.315, 0.035, 0.530), (0.085, 0.042, 0.220, 0.018, 0.420)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "missing": (0.600, 0.390, 0.780, 0.180, 0.900),
        "late": [(0.220, 0.105, 0.365, 0.035, 0.570), (0.130, 0.050, 0.265, 0.016, 0.460),
                 (0.075, 0.022, 0.180, 0.007, 0.340), (0.045, 0.012, 0.120, 0.004, 0.260)],
        "still": [(0.380, 0.175, 0.675, 0.055, 0.865), (0.250, 0.095, 0.575, 0.025, 0.800),
                  (0.175, 0.055, 0.480, 0.012, 0.720), (0.130, 0.030, 0.400, 0.006, 0.650)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "missing": (0.700, 0.450, 0.840, 0.220, 0.940),
        "late": [(0.230, 0.110, 0.375, 0.035, 0.590), (0.170, 0.060, 0.315, 0.020, 0.530),
                 (0.100, 0.028, 0.230, 0.009, 0.410), (0.055, 0.014, 0.150, 0.004, 0.310)],
        "still": [(0.470, 0.215, 0.730, 0.065, 0.900), (0.300, 0.120, 0.640, 0.030, 0.840),
                  (0.200, 0.070, 0.540, 0.015, 0.750), (0.145, 0.040, 0.460, 0.008, 0.680)],
    },
}
WEEKS = {0: "2026-08-30", 1: "2026-09-06", 2: "2026-09-13", 3: "2026-09-20", 4: "2026-09-27"}


def row(country, metric, quantity, horizon, values):
    return ["2026-09-01", SPECS[(country, metric)]["anchor"], "2026-08-30", country,
            metric, quantity, str(horizon) if horizon == 0 else f"+{horizon}", WEEKS[horizon],
            *[f"{x:.3f}" for x in values]]


rows = []
for key, spec in SPECS.items():
    country, metric = key
    rows.append(row(country, metric, "unreported_this_week", 0, spec["missing"]))
    rows += [row(country, metric, "late_report_fraction", i, v) for i, v in enumerate(spec["late"], 1)]
    rows += [row(country, metric, "still_unreported_fraction", i, v) for i, v in enumerate(spec["still"], 1)]


def check():
    assert len(rows) == 36 and all(len(r) == len(HEADER) for r in rows)
    for r in rows:
        vals = list(map(float, r[-5:]))
        assert 0 <= min(vals) <= max(vals) <= 1
        lo50, hi50, lo90, hi90 = vals[1:]
        assert lo90 <= lo50 <= vals[0] <= hi50 <= hi90
    for country, metric in SPECS:
        group = [r for r in rows if r[3] == country and r[4] == metric]
        missing = float(group[0][8])
        late = [float(r[8]) for r in group if r[5] == "late_report_fraction"]
        still = [float(r[8]) for r in group if r[5] == "still_unreported_fraction"]
        assert abs(missing - sum(late) - still[-1]) <= 0.001
        assert all(abs(still[i] - (missing - sum(late[:i + 1]))) <= 0.001 for i in range(4))
        assert all(still[i] >= still[i + 1] for i in range(3))


check()
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(HEADER)
    writer.writerows(rows)
print(f"validated {len(rows)} rows: {OUT}")
