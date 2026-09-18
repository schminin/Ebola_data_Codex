#!/usr/bin/env python3
"""Generate and validate the 2026-09-01 endpoint turning-point forecast."""
import csv
from datetime import date
from pathlib import Path

FORECAST_DATE = "2026-09-01"
OUT = Path("forecasts/turning_points/2026-09-01_full.csv")
HEADERS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "event", "horizon", "horizon_date", "probability",
]

# Each tuple is (continued trend, plateau, peak then decline, reacceleration).
# These are endpoint regime probabilities, not count forecasts.
REGIMES = {
    ("DRC", "cases"): [
        (0.62, 0.20, 0.08, 0.10),
        (0.52, 0.26, 0.13, 0.09),
        (0.45, 0.29, 0.18, 0.08),
        (0.43, 0.28, 0.21, 0.08),
    ],
    ("DRC", "deaths"): [
        (0.70, 0.15, 0.07, 0.08),
        (0.60, 0.21, 0.12, 0.07),
        (0.51, 0.25, 0.17, 0.07),
        (0.47, 0.25, 0.22, 0.06),
    ],
    ("Uganda", "cases"): [
        (0.87, 0.01, 0.01, 0.11),
        (0.84, 0.02, 0.01, 0.13),
        (0.82, 0.02, 0.01, 0.15),
        (0.83, 0.02, 0.01, 0.14),
    ],
    ("Uganda", "deaths"): [
        (0.93, 0.01, 0.01, 0.05),
        (0.90, 0.01, 0.01, 0.08),
        (0.88, 0.01, 0.01, 0.10),
        (0.89, 0.01, 0.01, 0.09),
    ],
}
ANCHORS = {
    "DRC": ("2026-08-30", ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"]),
    "Uganda": ("2026-07-28", ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"]),
}


def main():
    rows = []
    for (country, metric), values in REGIMES.items():
        anchor, horizons = ANCHORS[country]
        anchor_day = date.fromisoformat(anchor)
        for i, ((continued, plateau, peak, reaccel), horizon_date) in enumerate(zip(values, horizons), 1):
            change = round(plateau + peak + reaccel, 2)
            common = {
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor,
                "days_from_anchor": (date.fromisoformat(horizon_date) - anchor_day).days,
                "country": country,
                "metric": metric,
                "horizon": f"+{i}",
                "horizon_date": horizon_date,
            }
            for event, probability in [
                ("continued_trend", continued),
                ("any_substantial_change", change),
                ("plateau", plateau),
                ("peak_decline", peak),
                ("reacceleration", reaccel),
            ]:
                rows.append({**common, "event": event, "probability": f"{probability:.2f}"})

    assert len(rows) == 80
    assert set(rows[0]) == set(HEADERS)
    for country in ANCHORS:
        assert sum(r["country"] == country for r in rows) == 40
        for metric in ("cases", "deaths"):
            for horizon in ("+1", "+2", "+3", "+4"):
                group = {r["event"]: float(r["probability"]) for r in rows
                         if r["country"] == country and r["metric"] == metric and r["horizon"] == horizon}
                assert set(group) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
                assert all(0 <= p <= 1 for p in group.values())
                assert abs(group["continued_trend"] + group["any_substantial_change"] - 1) <= 0.01
                assert abs(group["any_substantial_change"] - group["plateau"] - group["peak_decline"] - group["reacceleration"]) <= 0.01
                deaths = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "deaths" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
                cases = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "cases" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
                assert deaths <= cases

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
