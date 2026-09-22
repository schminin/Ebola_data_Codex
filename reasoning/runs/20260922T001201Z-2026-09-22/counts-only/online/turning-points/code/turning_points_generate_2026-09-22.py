#!/usr/bin/env python3
"""Create and validate the 2026-09-22 endpoint-regime probability artifact.

Input counts are used only to verify anchors and lead times.  Probability
vectors are the documented calibrated expert endpoint judgments in the paired
reasoning note, not fitted count forecasts.
"""
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 9, 22)
HORIZONS = [("+1", date(2026, 9, 27)), ("+2", date(2026, 10, 4)),
            ("+3", date(2026, 10, 11)), ("+4", date(2026, 10, 18))]
EVENTS = ["continued_trend", "any_substantial_change", "plateau",
          "peak_decline", "reacceleration"]

# Endpoint distributions in horizon order: plateau, peak/decline, reacceleration.
COMPONENTS = {
    ("DRC", "cases"): [(0.18, 0.10, 0.11), (0.22, 0.14, 0.10),
                        (0.23, 0.20, 0.08), (0.22, 0.24, 0.06)],
    ("DRC", "deaths"): [(0.14, 0.07, 0.08), (0.18, 0.10, 0.08),
                         (0.20, 0.16, 0.06), (0.19, 0.20, 0.05)],
    ("Uganda", "cases"): [(0.05, 0.02, 0.20), (0.05, 0.03, 0.22),
                           (0.05, 0.03, 0.22), (0.05, 0.03, 0.19)],
    ("Uganda", "deaths"): [(0.03, 0.01, 0.11), (0.04, 0.01, 0.13),
                            (0.04, 0.02, 0.12), (0.03, 0.02, 0.10)],
}
ANCHORS = {
    "DRC": (date(2026, 9, 19), {"cases": 7672, "deaths": 3699}),
    "Uganda": (date(2026, 7, 28), {"cases": 20, "deaths": 2}),
}

def assert_source_anchors():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        drc = list(csv.DictReader(f))[-1]
    assert drc["date"] == "2026-09-19"
    assert int(drc["national_cumulative_confirmed_cases"]) == 7672
    assert int(drc["national_cumulative_confirmed_deaths"]) == 3699
    with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
        uganda = list(csv.DictReader(f))[-1]
    assert uganda["date"] == "2026-07-28"
    assert int(uganda["cumulative_confirmed_cases"]) == 20
    assert int(uganda["cumulative_deaths"]) == 2

def build_rows():
    rows = []
    for country in ("DRC", "Uganda"):
        anchor, _values = ANCHORS[country]
        for metric in ("cases", "deaths"):
            for i, (horizon, horizon_date) in enumerate(HORIZONS):
                plateau, peak, reacceleration = COMPONENTS[(country, metric)][i]
                any_change = round(plateau + peak + reacceleration, 2)
                probabilities = {
                    "continued_trend": round(1 - any_change, 2),
                    "any_substantial_change": any_change,
                    "plateau": plateau,
                    "peak_decline": peak,
                    "reacceleration": reacceleration,
                }
                for event in EVENTS:
                    rows.append({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor.isoformat(),
                        "days_from_anchor": (horizon_date - anchor).days,
                        "country": country, "metric": metric, "event": event,
                        "horizon": horizon, "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probabilities[event]:.2f}",
                    })
    return rows

def validate(rows):
    assert len(rows) == 80
    groups = {}
    for row in rows:
        assert 0 <= float(row["probability"]) <= 1
        key = (row["country"], row["metric"], row["horizon"])
        groups.setdefault(key, {})[row["event"]] = float(row["probability"])
    assert len(groups) == 16
    for values in groups.values():
        assert set(values) == set(EVENTS)
        assert abs(values["continued_trend"] + values["any_substantial_change"] - 1) <= 0.01
        assert abs(values["any_substantial_change"] - values["plateau"] - values["peak_decline"] - values["reacceleration"]) <= 0.01
    for country in ("DRC", "Uganda"):
        for horizon, _ in HORIZONS:
            assert groups[country, "deaths", horizon]["any_substantial_change"] <= groups[country, "cases", horizon]["any_substantial_change"]
    assert sum(r["country"] == "DRC" for r in rows) == 40
    assert sum(r["country"] == "Uganda" for r in rows) == 40

def main():
    assert_source_anchors()
    rows = build_rows()
    validate(rows)
    output = ROOT / "forecasts/turning_points/2026-09-22_full.csv"
    suffix = 2
    while output.exists():
        output = ROOT / f"forecasts/turning_points/2026-09-22_full_v{suffix}.csv"
        suffix += 1
    with output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
        writer.writeheader()
        writer.writerows(rows)
    print(output)

if __name__ == "__main__":
    main()
