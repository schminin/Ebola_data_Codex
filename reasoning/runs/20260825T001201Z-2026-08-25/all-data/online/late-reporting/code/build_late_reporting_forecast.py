from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-08-25"
WEEK_END = date(2026, 8, 23)
OUT = Path("forecasts/future_underreporting/2026-08-25_full.csv")

# Each central PMF is [on-time, +1, +2, +3, +4, later-than-4-weeks].
# Marginal intervals are elicited uncertainty summaries, not independent PMFs.
SPEC = {
    ("DRC", "cases"): {
        "anchor": "2026-08-22", "pmf": [0.230, 0.330, 0.200, 0.110, 0.070, 0.060],
        "unreported": (0.770, 0.690, 0.840, 0.560, 0.930),
        "late": [
            (0.330, 0.280, 0.380, 0.210, 0.470),
            (0.200, 0.160, 0.250, 0.105, 0.340),
            (0.110, 0.075, 0.160, 0.035, 0.245),
            (0.070, 0.040, 0.110, 0.012, 0.185),
        ],
        "still": [
            (0.440, 0.370, 0.530, 0.250, 0.660),
            (0.240, 0.180, 0.320, 0.100, 0.450),
            (0.130, 0.090, 0.190, 0.045, 0.310),
            (0.060, 0.035, 0.100, 0.012, 0.180),
        ],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-22", "pmf": [0.140, 0.280, 0.240, 0.160, 0.100, 0.080],
        "unreported": (0.860, 0.780, 0.920, 0.650, 0.970),
        "late": [
            (0.280, 0.220, 0.350, 0.140, 0.450),
            (0.240, 0.180, 0.310, 0.105, 0.405),
            (0.160, 0.110, 0.225, 0.055, 0.325),
            (0.100, 0.060, 0.160, 0.020, 0.260),
        ],
        "still": [
            (0.580, 0.480, 0.690, 0.330, 0.800),
            (0.340, 0.250, 0.460, 0.130, 0.620),
            (0.180, 0.110, 0.290, 0.045, 0.470),
            (0.080, 0.040, 0.150, 0.010, 0.300),
        ],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "pmf": [0.580, 0.210, 0.095, 0.045, 0.025, 0.045],
        "unreported": (0.420, 0.300, 0.570, 0.160, 0.750),
        "late": [
            (0.210, 0.140, 0.300, 0.070, 0.430),
            (0.095, 0.050, 0.160, 0.020, 0.270),
            (0.045, 0.020, 0.090, 0.006, 0.180),
            (0.025, 0.009, 0.060, 0.002, 0.130),
        ],
        "still": [
            (0.210, 0.120, 0.340, 0.040, 0.560),
            (0.115, 0.055, 0.230, 0.015, 0.430),
            (0.070, 0.025, 0.160, 0.006, 0.320),
            (0.045, 0.012, 0.110, 0.003, 0.250),
        ],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "pmf": [0.460, 0.210, 0.130, 0.075, 0.045, 0.080],
        "unreported": (0.540, 0.390, 0.690, 0.210, 0.840),
        "late": [
            (0.210, 0.130, 0.310, 0.055, 0.470),
            (0.130, 0.070, 0.220, 0.025, 0.350),
            (0.075, 0.030, 0.145, 0.008, 0.260),
            (0.045, 0.015, 0.100, 0.003, 0.210),
        ],
        "still": [
            (0.330, 0.190, 0.490, 0.060, 0.680),
            (0.200, 0.090, 0.360, 0.020, 0.570),
            (0.125, 0.045, 0.260, 0.008, 0.430),
            (0.080, 0.025, 0.170, 0.005, 0.300),
        ],
    },
}


def assert_interval(values: tuple[float, float, float, float, float]) -> None:
    median, lo50, hi50, lo90, hi90 = values
    assert 0 < lo90 <= lo50 <= median <= hi50 <= hi90 < 1, values


def row(anchor: str, country: str, metric: str, quantity: str, horizon: int,
        values: tuple[float, float, float, float, float]) -> dict[str, str]:
    assert_interval(values)
    horizon_end = WEEK_END + timedelta(days=7 * horizon)
    median, lo50, hi50, lo90, hi90 = values
    return {
        "forecast_date": FORECAST_DATE,
        "anchor_date": anchor,
        "current_week_ending": WEEK_END.isoformat(),
        "country": country,
        "metric": metric,
        "quantity": quantity,
        "horizon": "0" if horizon == 0 else f"+{horizon}",
        "horizon_week_ending": horizon_end.isoformat(),
        "median": f"{median:.3f}",
        "lo50": f"{lo50:.3f}",
        "hi50": f"{hi50:.3f}",
        "lo90": f"{lo90:.3f}",
        "hi90": f"{hi90:.3f}",
    }


rows: list[dict[str, str]] = []
for (country, metric), spec in SPEC.items():
    pmf = spec["pmf"]
    assert abs(sum(pmf) - 1) < 1e-9
    assert abs(spec["unreported"][0] - sum(pmf[1:])) < 1e-9
    assert abs(pmf[0] + spec["unreported"][0] - 1) < 1e-9
    rows.append(row(spec["anchor"], country, metric, "unreported_this_week", 0, spec["unreported"]))
    for horizon, values in enumerate(spec["late"], start=1):
        assert abs(values[0] - pmf[horizon]) < 1e-9
        rows.append(row(spec["anchor"], country, metric, "late_report_fraction", horizon, values))
    expected_still = spec["unreported"][0]
    for horizon, values in enumerate(spec["still"], start=1):
        expected_still -= pmf[horizon]
        assert abs(values[0] - expected_still) < 1e-9
        rows.append(row(spec["anchor"], country, metric, "still_unreported_fraction", horizon, values))

header = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity",
    "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90",
]
assert len(rows) == 36
assert list(rows[0]) == header
for country in ("DRC", "Uganda"):
    assert sum(r["country"] == country for r in rows) == 18
for (country, metric), spec in SPEC.items():
    group = [r for r in rows if r["country"] == country and r["metric"] == metric]
    late = [float(r["median"]) for r in group if r["quantity"] == "late_report_fraction"]
    still = [float(r["median"]) for r in group if r["quantity"] == "still_unreported_fraction"]
    unreported = next(float(r["median"]) for r in group if r["quantity"] == "unreported_this_week")
    assert abs(unreported - sum(late) - still[-1]) <= 0.001
    assert all(still[i] >= still[i + 1] for i in range(3))

OUT.parent.mkdir(parents=True, exist_ok=True)
if OUT.exists():
    raise FileExistsError(f"Refusing to overwrite existing output: {OUT}")
with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=header)
    writer.writeheader()
    writer.writerows(rows)
print(OUT)
