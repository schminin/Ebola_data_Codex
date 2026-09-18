from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-09-01"
CURRENT_WEEK_ENDING = date(2026, 8, 30)
HEADER = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]

# Each tuple is (median, lo50, hi50, lo90, hi90).  Medians form an accounting PMF;
# interval columns are marginal uncertainty summaries, not independently coherent PMFs.
P = {
    ("DRC", "cases"): {
        "anchor": "2026-08-30",
        "unreported": (0.820, 0.750, 0.880, 0.640, 0.950),
        "late": [(0.320, 0.260, 0.380, 0.180, 0.470), (0.210, 0.160, 0.270, 0.100, 0.370),
                 (0.130, 0.085, 0.195, 0.040, 0.305), (0.080, 0.045, 0.130, 0.015, 0.220)],
        "still": [(0.500, 0.400, 0.610, 0.290, 0.750), (0.290, 0.210, 0.400, 0.120, 0.590),
                  (0.160, 0.105, 0.280, 0.050, 0.450), (0.080, 0.040, 0.160, 0.015, 0.300)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-30",
        "unreported": (0.890, 0.820, 0.940, 0.720, 0.975),
        "late": [(0.260, 0.195, 0.335, 0.115, 0.440), (0.240, 0.170, 0.320, 0.095, 0.430),
                 (0.170, 0.105, 0.255, 0.045, 0.365), (0.110, 0.055, 0.190, 0.015, 0.290)],
        "still": [(0.630, 0.510, 0.740, 0.350, 0.850), (0.390, 0.280, 0.530, 0.140, 0.690),
                  (0.220, 0.135, 0.380, 0.060, 0.560), (0.110, 0.055, 0.220, 0.015, 0.390)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "unreported": (0.680, 0.450, 0.830, 0.220, 0.950),
        "late": [(0.250, 0.130, 0.360, 0.050, 0.520), (0.160, 0.070, 0.255, 0.020, 0.410),
                 (0.100, 0.035, 0.185, 0.008, 0.330), (0.060, 0.015, 0.135, 0.003, 0.260)],
        "still": [(0.430, 0.250, 0.640, 0.080, 0.850), (0.270, 0.120, 0.500, 0.030, 0.740),
                  (0.170, 0.060, 0.370, 0.012, 0.610), (0.110, 0.030, 0.280, 0.005, 0.500)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "unreported": (0.770, 0.540, 0.900, 0.300, 0.970),
        "late": [(0.220, 0.100, 0.340, 0.035, 0.510), (0.180, 0.070, 0.290, 0.020, 0.450),
                 (0.130, 0.040, 0.235, 0.008, 0.390), (0.080, 0.018, 0.170, 0.003, 0.310)],
        "still": [(0.550, 0.330, 0.730, 0.110, 0.880), (0.370, 0.180, 0.600, 0.045, 0.800),
                  (0.240, 0.090, 0.470, 0.015, 0.690), (0.160, 0.045, 0.350, 0.006, 0.570)],
    },
}


def row(country, metric, quantity, horizon, week, values, anchor):
    return [FORECAST_DATE, anchor, CURRENT_WEEK_ENDING.isoformat(), country, metric,
            quantity, horizon, week.isoformat(), *(f"{x:.3f}" for x in values)]


def validate(rows):
    assert len(rows) == 36
    assert all(len(r) == len(HEADER) for r in rows)
    groups = {}
    for r in rows:
        values = list(map(float, r[-5:]))
        assert all(0 <= x <= 1 for x in values)
        assert values[3] <= values[1] <= values[0] <= values[2] <= values[4]
        groups.setdefault((r[3], r[4]), []).append(r)
    for key, group in groups.items():
        assert len(group) == 9, key
        unreported = float(next(r for r in group if r[5] == "unreported_this_week")[8])
        late = [float(next(r for r in group if r[5] == "late_report_fraction" and r[6] == f"+{k}")[8]) for k in range(1, 5)]
        still = [float(next(r for r in group if r[5] == "still_unreported_fraction" and r[6] == f"+{k}")[8]) for k in range(1, 5)]
        assert abs(unreported - sum(late) - still[-1]) <= 0.001, key
        assert all(abs(still[k] - (unreported - sum(late[:k+1]))) <= 0.001 for k in range(4)), key
        assert all(still[k] >= still[k+1] for k in range(3)), key


def main():
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            p = P[(country, metric)]
            rows.append(row(country, metric, "unreported_this_week", "0", CURRENT_WEEK_ENDING,
                            p["unreported"], p["anchor"]))
            for k in range(1, 5):
                week = CURRENT_WEEK_ENDING + timedelta(days=7*k)
                rows.append(row(country, metric, "late_report_fraction", f"+{k}", week,
                                p["late"][k-1], p["anchor"]))
            for k in range(1, 5):
                week = CURRENT_WEEK_ENDING + timedelta(days=7*k)
                rows.append(row(country, metric, "still_unreported_fraction", f"+{k}", week,
                                p["still"][k-1], p["anchor"]))
    validate(rows)
    outdir = Path("forecasts/future_underreporting")
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"{FORECAST_DATE}_full.csv"
    version = 2
    while out.exists():
        out = outdir / f"{FORECAST_DATE}_full_v{version}.csv"
        version += 1
    with out.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(out)


if __name__ == "__main__":
    main()
