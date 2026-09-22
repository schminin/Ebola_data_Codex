"""Write and validate the 2026-09-22 recoverable reporting-delay forecast.

The inputs below are a transparent, evidence-elicited weekly delay PMF.  They
are not a fitted line-list model: the frozen data have report-date cumulative
totals but no event/report-date linkage or historical data vintages.
"""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "forecasts" / "future_underreporting"
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
WEEKS = {0: "2026-09-20", 1: "2026-09-27", 2: "2026-10-04", 3: "2026-10-11", 4: "2026-10-18"}

# (anchor date, unreported-at-week-end, late PMF +1..+4, residual after +4,
#  intervals by quantity/horizon).  All values are fractions of a true
# occurrence-week cohort, not fractions of the contemporaneous report stream.
SPECS = {
    ("DRC", "cases"): {
        "anchor": "2026-09-19", "u": (0.680, 0.600, 0.765, 0.490, 0.860),
        "late": [(0.300, 0.225, 0.385, 0.135, 0.510), (0.160, 0.100, 0.245, 0.055, 0.360),
                 (0.085, 0.042, 0.155, 0.018, 0.270), (0.050, 0.020, 0.105, 0.007, 0.195)],
        "still": [(0.380, 0.245, 0.550, 0.130, 0.710), (0.220, 0.125, 0.395, 0.050, 0.565),
                  (0.135, 0.068, 0.295, 0.024, 0.455), (0.085, 0.032, 0.215, 0.010, 0.350)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-09-19", "u": (0.790, 0.680, 0.875, 0.560, 0.945),
        "late": [(0.300, 0.220, 0.415, 0.130, 0.545), (0.210, 0.125, 0.305, 0.065, 0.425),
                 (0.115, 0.058, 0.205, 0.023, 0.320), (0.070, 0.026, 0.150, 0.009, 0.250)],
        "still": [(0.490, 0.305, 0.680, 0.175, 0.830), (0.280, 0.155, 0.495, 0.070, 0.680),
                  (0.165, 0.078, 0.365, 0.028, 0.555), (0.095, 0.035, 0.260, 0.012, 0.450)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "u": (0.700, 0.435, 0.855, 0.200, 0.945),
        "late": [(0.225, 0.090, 0.395, 0.028, 0.610), (0.160, 0.055, 0.300, 0.016, 0.505),
                 (0.105, 0.026, 0.230, 0.008, 0.405), (0.060, 0.012, 0.160, 0.004, 0.310)],
        "still": [(0.475, 0.190, 0.765, 0.060, 0.915), (0.315, 0.098, 0.675, 0.028, 0.855),
                  (0.210, 0.050, 0.585, 0.012, 0.780), (0.150, 0.024, 0.480, 0.006, 0.720)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "u": (0.800, 0.500, 0.900, 0.245, 0.970),
        "late": [(0.225, 0.092, 0.395, 0.028, 0.615), (0.190, 0.060, 0.345, 0.018, 0.565),
                 (0.130, 0.030, 0.280, 0.009, 0.475), (0.080, 0.015, 0.195, 0.005, 0.360)],
        "still": [(0.575, 0.230, 0.825, 0.070, 0.945), (0.385, 0.115, 0.735, 0.032, 0.895),
                  (0.255, 0.058, 0.645, 0.014, 0.825), (0.175, 0.028, 0.550, 0.006, 0.760)],
    },
}


def row(country, metric, quantity, horizon, values, anchor):
    median, lo50, hi50, lo90, hi90 = values
    return {
        "forecast_date": "2026-09-22", "anchor_date": anchor,
        "current_week_ending": "2026-09-20", "country": country, "metric": metric,
        "quantity": quantity, "horizon": str(horizon) if horizon == 0 else f"+{horizon}",
        "horizon_week_ending": WEEKS[horizon], "median": f"{median:.3f}",
        "lo50": f"{lo50:.3f}", "hi50": f"{hi50:.3f}", "lo90": f"{lo90:.3f}", "hi90": f"{hi90:.3f}",
    }


def validate(rows):
    assert len(rows) == 36
    assert all(tuple(r) == tuple(FIELDS) for r in rows)
    groups = {}
    for r in rows:
        values = [float(r[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert 0 < values[0] <= values[1] <= values[2] <= values[3] <= values[4] < 1, r
        groups.setdefault((r["country"], r["metric"]), []).append(r)
    for key, group in groups.items():
        assert len(group) == 9, key
        u = next(float(r["median"]) for r in group if r["quantity"] == "unreported_this_week")
        late = [float(next(r["median"] for r in group if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        still = [float(next(r["median"] for r in group if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        assert abs(u - sum(late) - still[-1]) <= 0.001, key
        assert all(abs(still[k] - (u - sum(late[: k + 1]))) <= 0.001 for k in range(4)), key
        assert all(still[k] >= still[k + 1] for k in range(3)), key


def main():
    rows = []
    for (country, metric), spec in SPECS.items():
        rows.append(row(country, metric, "unreported_this_week", 0, spec["u"], spec["anchor"]))
        rows.extend(row(country, metric, "late_report_fraction", k, spec["late"][k - 1], spec["anchor"]) for k in range(1, 5))
        rows.extend(row(country, metric, "still_unreported_fraction", k, spec["still"][k - 1], spec["anchor"]) for k in range(1, 5))
    validate(rows)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / "2026-09-22_full.csv"
    suffix = 2
    while path.exists():
        path = OUT_DIR / f"2026-09-22_full_v{suffix}.csv"
        suffix += 1
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
