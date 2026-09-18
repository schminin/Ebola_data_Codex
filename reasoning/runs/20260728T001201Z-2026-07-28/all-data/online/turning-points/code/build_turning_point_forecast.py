#!/usr/bin/env python3
"""Build and validate the 2026-07-28 endpoint turning-point forecast.

The probabilities are an elicited distribution informed by the calculations in
the accompanying reasoning note.  This script preserves the output schema and
enforces the probability identities required by the task.
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-07-28"
HORIZONS = [("+1", "2026-08-02"), ("+2", "2026-08-09"),
            ("+3", "2026-08-16"), ("+4", "2026-08-23")]
ANCHORS = {
    "DRC": ("2026-07-25", {"cases": 3200, "deaths": 1405}),
    "Uganda": ("2026-07-21", {"cases": 20, "deaths": 2}),
}

# Each tuple is (plateau, peak_decline, reacceleration).  continued_trend is
# the complement of their sum.  Values are endpoint, not cumulative, risks.
ELICITED = {
    "DRC": {
        "cases": [(0.12, 0.05, 0.13), (0.17, 0.10, 0.12),
                  (0.20, 0.16, 0.11), (0.21, 0.20, 0.10)],
        "deaths": [(0.11, 0.04, 0.12), (0.15, 0.08, 0.11),
                   (0.18, 0.14, 0.10), (0.20, 0.18, 0.09)],
    },
    "Uganda": {
        "cases": [(0.01, 0.01, 0.12), (0.02, 0.02, 0.14),
                  (0.03, 0.03, 0.16), (0.04, 0.04, 0.18)],
        "deaths": [(0.01, 0.01, 0.07), (0.01, 0.02, 0.09),
                   (0.02, 0.02, 0.10), (0.02, 0.03, 0.12)],
    },
}


def output_path() -> Path:
    directory = Path("forecasts/turning_points")
    directory.mkdir(parents=True, exist_ok=True)
    candidate = directory / f"{FORECAST_DATE}_full.csv"
    version = 2
    while candidate.exists():
        candidate = directory / f"{FORECAST_DATE}_full_v{version}.csv"
        version += 1
    return candidate


def build_rows():
    rows = []
    for country, (anchor, _values) in ANCHORS.items():
        for metric in ("cases", "deaths"):
            for index, (horizon, horizon_date) in enumerate(HORIZONS):
                plateau, peak_decline, reacceleration = ELICITED[country][metric][index]
                any_change = round(plateau + peak_decline + reacceleration, 2)
                probabilities = {
                    "continued_trend": round(1 - any_change, 2),
                    "any_substantial_change": any_change,
                    "plateau": plateau,
                    "peak_decline": peak_decline,
                    "reacceleration": reacceleration,
                }
                lead = (date.fromisoformat(horizon_date) - date.fromisoformat(anchor)).days
                for event in ("continued_trend", "any_substantial_change", "plateau",
                              "peak_decline", "reacceleration"):
                    rows.append({
                        "forecast_date": FORECAST_DATE, "anchor_date": anchor,
                        "days_from_anchor": lead, "country": country, "metric": metric,
                        "event": event, "horizon": horizon, "horizon_date": horizon_date,
                        "probability": f"{probabilities[event]:.2f}",
                    })
    return rows


def validate(rows):
    expected = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
                "event", "horizon", "horizon_date", "probability"]
    assert list(rows[0]) == expected
    assert len(rows) == 80
    assert Counter(r["country"] for r in rows) == {"DRC": 40, "Uganda": 40}
    groups = defaultdict(dict)
    for row in rows:
        probability = float(row["probability"])
        assert 0 <= probability <= 1
        groups[(row["country"], row["metric"], row["horizon"])][row["event"]] = probability
    for key, events in groups.items():
        assert set(events) == {"continued_trend", "any_substantial_change", "plateau",
                               "peak_decline", "reacceleration"}, key
        assert abs(events["continued_trend"] + events["any_substantial_change"] - 1) <= 0.01
        assert abs(events["any_substantial_change"] - events["plateau"] - events["peak_decline"]
                   - events["reacceleration"]) <= 0.01
    for country in ANCHORS:
        for horizon, _ in HORIZONS:
            deaths = groups[(country, "deaths", horizon)]["any_substantial_change"]
            cases = groups[(country, "cases", horizon)]["any_substantial_change"]
            assert deaths <= cases, (country, horizon, deaths, cases)


def main():
    rows = build_rows()
    validate(rows)
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(path)


if __name__ == "__main__":
    main()
