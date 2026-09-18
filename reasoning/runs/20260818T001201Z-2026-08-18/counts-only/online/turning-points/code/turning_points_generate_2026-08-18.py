"""Write and validate the 2026-08-18 turning-point probability artifact."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-08-18"
HORIZONS = [
    ("+1", "2026-08-23"),
    ("+2", "2026-08-30"),
    ("+3", "2026-09-06"),
    ("+4", "2026-09-13"),
]

# Each tuple is: plateau, peak_decline, reacceleration.  The aggregate and
# continued-trend probabilities are calculated, rather than independently set.
PROBABILITIES = {
    ("DRC", "cases"): [(0.17, 0.08, 0.17), (0.21, 0.14, 0.16),
                       (0.22, 0.19, 0.15), (0.21, 0.21, 0.14)],
    ("DRC", "deaths"): [(0.12, 0.08, 0.13), (0.16, 0.12, 0.12),
                        (0.18, 0.18, 0.11), (0.17, 0.22, 0.11)],
    ("Uganda", "cases"): [(0.01, 0.01, 0.07), (0.01, 0.02, 0.09),
                            (0.02, 0.02, 0.10), (0.02, 0.02, 0.09)],
    ("Uganda", "deaths"): [(0.01, 0.01, 0.02), (0.01, 0.01, 0.04),
                             (0.01, 0.01, 0.05), (0.02, 0.01, 0.05)],
}
ANCHORS = {("DRC", "cases"): "2026-08-11", ("DRC", "deaths"): "2026-08-11",
           ("Uganda", "cases"): "2026-07-28", ("Uganda", "deaths"): "2026-07-28"}


def main() -> None:
    rows = []
    for (country, metric), distributions in PROBABILITIES.items():
        anchor = ANCHORS[(country, metric)]
        anchor_day = date.fromisoformat(anchor)
        for (horizon, horizon_date), (plateau, peak, reacceleration) in zip(HORIZONS, distributions):
            change = round(plateau + peak + reacceleration, 2)
            continued = round(1 - change, 2)
            days = (date.fromisoformat(horizon_date) - anchor_day).days
            values = [
                ("continued_trend", continued),
                ("any_substantial_change", change),
                ("plateau", plateau),
                ("peak_decline", peak),
                ("reacceleration", reacceleration),
            ]
            for event, probability in values:
                rows.append({"forecast_date": FORECAST_DATE, "anchor_date": anchor,
                             "days_from_anchor": days, "country": country, "metric": metric,
                             "event": event, "horizon": horizon, "horizon_date": horizon_date,
                             "probability": f"{probability:.2f}"})

    assert len(rows) == 80
    for country in ("DRC", "Uganda"):
        assert sum(r["country"] == country for r in rows) == 40
        for metric in ("cases", "deaths"):
            for horizon, _ in HORIZONS:
                cell = {r["event"]: float(r["probability"]) for r in rows
                        if r["country"] == country and r["metric"] == metric and r["horizon"] == horizon}
                assert set(cell) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
                assert abs(cell["continued_trend"] + cell["any_substantial_change"] - 1) <= 0.01
                assert abs(cell["any_substantial_change"] - cell["plateau"] - cell["peak_decline"] - cell["reacceleration"]) <= 0.01
                assert all(0 <= value <= 1 for value in cell.values())
                death = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "deaths" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
                case = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "cases" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
                assert death <= case

    output = Path("forecasts/turning_points/2026-08-18_full.csv")
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {output} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
