#!/usr/bin/env python3
"""Build and validate the 2026-08-03 reporting-delay PMF nowcast.

Five ordered, evidence-elicited scenarios provide the 90%/50% interval
quantiles (lo90, lo50, median, hi50, hi90).  Each scenario supplies the
missing-at-week-close fraction and its recoverable +1..+4 allocations.
"""
from __future__ import annotations

import csv
from pathlib import Path

FORECAST_DATE = "2026-08-03"
ANCHOR_DATE = "2026-08-01"
CURRENT_WEEK_ENDING = "2026-08-02"
Q = ("lo90", "lo50", "median", "hi50", "hi90")

# u is missing at end of reporting week; late is increment reported in k=1..4.
# Values are conditional fractions of the week's true event cohort.
SCENARIOS = {
    ("DRC", "cases"): {
        "u": (0.220, 0.280, 0.350, 0.450, 0.580),
        "late": ((0.140, 0.035, 0.015, 0.010),
                 (0.170, 0.052, 0.021, 0.012),
                 (0.200, 0.070, 0.030, 0.015),
                 (0.250, 0.095, 0.040, 0.020),
                 (0.300, 0.130, 0.060, 0.025)),
    },
    ("DRC", "deaths"): {
        "u": (0.320, 0.390, 0.480, 0.600, 0.720),
        "late": ((0.180, 0.070, 0.035, 0.015),
                 (0.210, 0.090, 0.045, 0.020),
                 (0.250, 0.110, 0.060, 0.025),
                 (0.300, 0.140, 0.075, 0.035),
                 (0.350, 0.170, 0.090, 0.040)),
    },
    ("Uganda", "cases"): {
        "u": (0.050, 0.080, 0.120, 0.180, 0.280),
        "late": ((0.025, 0.008, 0.003, 0.002),
                 (0.040, 0.012, 0.005, 0.003),
                 (0.060, 0.022, 0.009, 0.004),
                 (0.090, 0.032, 0.014, 0.006),
                 (0.140, 0.052, 0.023, 0.010)),
    },
    ("Uganda", "deaths"): {
        "u": (0.090, 0.140, 0.210, 0.300, 0.420),
        "late": ((0.040, 0.018, 0.010, 0.005),
                 (0.065, 0.028, 0.014, 0.007),
                 (0.095, 0.045, 0.023, 0.011),
                 (0.135, 0.065, 0.034, 0.017),
                 (0.190, 0.095, 0.050, 0.025)),
    },
}


def ordered(x):
    return all(a <= b for a, b in zip(x, x[1:]))


def validate():
    for key, spec in SCENARIOS.items():
        u, late = spec["u"], spec["late"]
        assert ordered(u), key
        assert all(len(a) == 4 for a in late), key
        residual = []
        for i in range(5):
            arr = late[i]
            assert all(0 <= x <= 1 for x in (u[i], *arr)), (key, i)
            r = u[i] - sum(arr)
            assert 0 <= r <= 1, (key, i, r)
            residual.append(r)
        assert ordered(residual), (key, residual)
        # Quantiles must be ordered for each output row.
        for k in range(4):
            assert ordered([late[i][k] for i in range(5)]), (key, k)
            still = [u[i] - sum(late[i][: k + 1]) for i in range(5)]
            assert ordered(still), (key, "still", k)
        # Within each scenario, cumulative missing is non-increasing and closes.
        for i in range(5):
            still = [u[i] - sum(late[i][: k + 1]) for k in range(4)]
            assert ordered(list(reversed(still))), (key, i, still)
            assert abs(u[i] - sum(late[i]) - still[-1]) < 1e-12


def values_by_quantile(values):
    return dict(zip(Q, values))


def fmt(d):
    return {q: f"{d[q]:.3f}" for q in Q}


def main():
    validate()
    path = Path("forecasts/future_underreporting/2026-08-03_full.csv")
    fields = ["forecast_date", "anchor_date", "current_week_ending", "country",
              "metric", "quantity", "horizon", "horizon_week_ending", "median",
              "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for (country, metric), spec in SCENARIOS.items():
        u, late = spec["u"], spec["late"]
        v = fmt(values_by_quantile(u))
        rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                     "unreported_this_week", "0", CURRENT_WEEK_ENDING, v["median"],
                     v["lo50"], v["hi50"], v["lo90"], v["hi90"]])
        for k in range(4):
            val = fmt(values_by_quantile([late[i][k] for i in range(5)]))
            ending = f"2026-08-{9 + 7*k:02d}"
            rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                         "late_report_fraction", f"+{k + 1}", ending, val["median"],
                         val["lo50"], val["hi50"], val["lo90"], val["hi90"]])
        for k in range(4):
            val = fmt(values_by_quantile([
                u[i] - sum(late[i][: k + 1]) for i in range(5)
            ]))
            ending = f"2026-08-{9 + 7*k:02d}"
            rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                         "still_unreported_fraction", f"+{k + 1}", ending, val["median"],
                         val["lo50"], val["hi50"], val["lo90"], val["hi90"]])
    assert len(rows) == 36
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        writer.writerows(rows)
    print(path)


if __name__ == "__main__":
    main()
