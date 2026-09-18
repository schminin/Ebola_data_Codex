from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = "2026-08-25"
CURRENT_WEEK = date.fromisoformat("2026-08-23")
OUT = Path("forecasts/future_underreporting/2026-08-25_full.csv")

# Each five-number interval is (median, lo50, hi50, lo90, hi90).  The median
# rows obey the cohort accounting identity; uncertainty is elicited separately
# for each reported quantity because this source bundle lacks a revision triangle.
SPEC = {
    ("DRC", "cases"): {
        "anchor": "2026-08-20",
        "unreported": (0.620, 0.540, 0.710, 0.420, 0.840),
        "late": [
            (0.290, 0.225, 0.355, 0.140, 0.450),
            (0.160, 0.115, 0.210, 0.075, 0.290),
            (0.085, 0.055, 0.125, 0.030, 0.190),
            (0.045, 0.025, 0.075, 0.010, 0.130),
        ],
        "still": [
            (0.330, 0.255, 0.420, 0.150, 0.610),
            (0.170, 0.120, 0.250, 0.070, 0.440),
            (0.085, 0.050, 0.145, 0.025, 0.300),
            (0.040, 0.020, 0.080, 0.008, 0.200),
        ],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-20",
        "unreported": (0.700, 0.610, 0.790, 0.460, 0.900),
        "late": [
            (0.305, 0.230, 0.375, 0.145, 0.480),
            (0.170, 0.115, 0.230, 0.065, 0.325),
            (0.100, 0.060, 0.150, 0.030, 0.235),
            (0.060, 0.030, 0.100, 0.012, 0.180),
        ],
        "still": [
            (0.395, 0.295, 0.505, 0.165, 0.700),
            (0.225, 0.150, 0.335, 0.080, 0.540),
            (0.125, 0.075, 0.210, 0.035, 0.375),
            (0.065, 0.030, 0.120, 0.010, 0.265),
        ],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "unreported": (0.970, 0.930, 0.985, 0.800, 0.997),
        "late": [
            (0.180, 0.115, 0.250, 0.055, 0.350),
            (0.245, 0.165, 0.325, 0.085, 0.455),
            (0.205, 0.125, 0.290, 0.055, 0.410),
            (0.135, 0.070, 0.210, 0.030, 0.335),
        ],
        "still": [
            (0.790, 0.660, 0.890, 0.510, 0.950),
            (0.545, 0.400, 0.710, 0.240, 0.860),
            (0.340, 0.215, 0.510, 0.100, 0.730),
            (0.205, 0.105, 0.360, 0.040, 0.640),
        ],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "unreported": (0.980, 0.945, 0.990, 0.840, 0.998),
        "late": [
            (0.160, 0.095, 0.235, 0.040, 0.345),
            (0.235, 0.150, 0.320, 0.070, 0.450),
            (0.210, 0.125, 0.300, 0.055, 0.430),
            (0.145, 0.070, 0.230, 0.025, 0.370),
        ],
        "still": [
            (0.820, 0.680, 0.920, 0.510, 0.965),
            (0.585, 0.430, 0.750, 0.250, 0.885),
            (0.375, 0.235, 0.550, 0.105, 0.765),
            (0.230, 0.115, 0.405, 0.040, 0.650),
        ],
    },
}

HEADER = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90",
]


def ordered(x: tuple[float, float, float, float, float]) -> bool:
    median, lo50, hi50, lo90, hi90 = x
    return 0 <= lo90 <= lo50 <= median <= hi50 <= hi90 <= 1


def row(anchor: str, country: str, metric: str, quantity: str, horizon: int, x):
    week = CURRENT_WEEK + timedelta(days=7 * horizon)
    median, lo50, hi50, lo90, hi90 = x
    return [
        FORECAST_DATE, anchor, CURRENT_WEEK.isoformat(), country, metric, quantity,
        "0" if horizon == 0 else f"+{horizon}", week.isoformat(),
        *(f"{v:.3f}" for v in (median, lo50, hi50, lo90, hi90)),
    ]


rows = []
for (country, metric), s in SPEC.items():
    assert ordered(s["unreported"])
    assert all(ordered(x) for x in s["late"] + s["still"])
    u = s["unreported"][0]
    lates = [x[0] for x in s["late"]]
    stills = [x[0] for x in s["still"]]
    assert abs(u - sum(lates) - stills[-1]) < 0.0005
    assert all(abs(stills[k] - (u - sum(lates[: k + 1]))) < 0.0005 for k in range(4))
    assert all(stills[k] >= stills[k + 1] for k in range(3))
    rows.append(row(s["anchor"], country, metric, "unreported_this_week", 0, s["unreported"]))
    for h, (late, still) in enumerate(zip(s["late"], s["still"]), 1):
        rows.append(row(s["anchor"], country, metric, "late_report_fraction", h, late))
        rows.append(row(s["anchor"], country, metric, "still_unreported_fraction", h, still))

assert len(rows) == 36
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(HEADER)
    writer.writerows(rows)
print(OUT)
