#!/usr/bin/env python3
"""Generate and validate the 2026-09-01 reported-count forecast artifact."""

from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

OUT = Path("forecasts/numbers/2026-09-01_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")
HORIZONS = [
    ("+1", "2026-09-06", 7),
    ("+2", "2026-09-13", 14),
    ("+3", "2026-09-20", 21),
    ("+4", "2026-09-27", 28),
]

# Values are weekly new reported confirmed counts, ordered median, lo50, hi50, lo90, hi90.
SCENARIOS = {
    ("DRC", "cases"): {
        "anchor_date": "2026-08-30", "anchor": 6100,
        "new": [(500, 420, 610, 330, 780), (470, 365, 625, 255, 900),
                (440, 320, 650, 200, 1030), (420, 285, 680, 165, 1180)],
    },
    ("DRC", "deaths"): {
        "anchor_date": "2026-08-30", "anchor": 2950,
        "new": [(270, 220, 335, 175, 430), (250, 195, 350, 135, 505),
                (235, 175, 370, 105, 585), (225, 155, 395, 85, 670)],
    },
    ("Uganda", "cases"): {
        "anchor_date": "2026-07-28", "anchor": 20,
        "new": [(0, 0, 3, 0, 10), (0, 0, 5, 0, 15),
                (0, 0, 7, 0, 22), (0, 0, 9, 0, 30)],
    },
    ("Uganda", "deaths"): {
        "anchor_date": "2026-07-28", "anchor": 2,
        "new": [(0, 0, 0, 0, 1), (0, 0, 1, 0, 2),
                (0, 0, 1, 0, 4), (0, 0, 2, 0, 6)],
    },
}


def values(row):
    return {q: row[q] for q in QUANTILES}


def main() -> None:
    rows = []
    for (country, metric), scenario in SCENARIOS.items():
        running = dict.fromkeys(QUANTILES, scenario["anchor"])
        anchor_day = date.fromisoformat(scenario["anchor_date"])
        for (horizon, horizon_date, expected_days), new_values in zip(HORIZONS, scenario["new"]):
            days = (date.fromisoformat(horizon_date) - anchor_day).days
            assert days == expected_days if country == "DRC" else days == expected_days + 33
            new_row = dict(zip(QUANTILES, new_values))
            base = {
                "forecast_date": "2026-09-01", "anchor_date": scenario["anchor_date"],
                "days_from_anchor": days, "country": country, "metric": metric,
                "horizon": horizon, "horizon_date": horizon_date,
            }
            rows.append(base | {"type": "new"} | new_row)
            for quantile, value in new_row.items():
                running[quantile] += value
            rows.append(base | {"type": "cumulative"} | running.copy())

    assert len(rows) == 32
    assert set(rows[0]) == set(HEADER)
    for row in rows:
        q = values(row)
        assert all(isinstance(value, int) and value >= 0 for value in q.values())
        assert q["lo90"] <= q["lo50"] <= q["median"] <= q["hi50"] <= q["hi90"]

    groups = defaultdict(list)
    for row in rows:
        groups[(row["country"], row["metric"], row["type"])].append(row)
    for key, group in groups.items():
        group.sort(key=lambda row: row["horizon"])
        widths = [row["hi90"] - row["lo90"] for row in group]
        assert widths == sorted(widths), (key, widths)
        if key[2] == "cumulative":
            assert all(group[i]["median"] <= group[i + 1]["median"] for i in range(3))

    for country, metric in ((country, metric) for country, metric in SCENARIOS):
        anchor = SCENARIOS[(country, metric)]["anchor"]
        new_rows = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
        cumulative_rows = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
        for i, cumulative in enumerate(cumulative_rows):
            for q in QUANTILES:
                assert cumulative[q] == anchor + sum(row[q] for row in new_rows[:i + 1])
                assert cumulative[q] >= anchor

    # Pair matching cumulative quantiles to check reported-CFR plausibility.
    for index in range(4):
        drc_case = [r for r in rows if r["country"] == "DRC" and r["metric"] == "cases" and r["type"] == "cumulative"][index]
        drc_death = [r for r in rows if r["country"] == "DRC" and r["metric"] == "deaths" and r["type"] == "cumulative"][index]
        for q in QUANTILES:
            cfr = drc_death[q] / drc_case[q]
            assert 0.48 <= cfr <= 0.52, (index, q, cfr)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
