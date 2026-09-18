"""Build the 2026-07-28 four-Sunday reported-count forecast.

The DRC band is a common lognormal reporting/incidence scenario multiplier
applied to each weekly central increment.  Common scenarios deliberately make
each cumulative quantile equal the anchor plus the running sum of its matching
weekly-new quantiles.  Uganda uses explicit ordered sparse-chain scenarios.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "forecasts/numbers/2026-07-28_full.csv"

ISSUE = "2026-07-28"
PERCENTILES = ("lo90", "lo50", "median", "hi50", "hi90")
# Standard-normal quantiles for 5%, 25%, 50%, 75%, and 95%.
Z = (-1.644853627, -0.674489750, 0.0, 0.674489750, 1.644853627)
HORIZONS = {
    "DRC": [("+1", "2026-08-02", 8), ("+2", "2026-08-09", 15),
            ("+3", "2026-08-16", 22), ("+4", "2026-08-23", 29)],
    "Uganda": [("+1", "2026-08-02", 12), ("+2", "2026-08-09", 19),
               ("+3", "2026-08-16", 26), ("+4", "2026-08-23", 33)],
}
ANCHORS = {
    "DRC": {"date": "2026-07-25", "cases": 3200, "deaths": 1405},
    "Uganda": {"date": "2026-07-21", "cases": 20, "deaths": 2},
}


def lognormal_scenarios(central, sigma):
    """Return rounded ordered [5,25,50,75,95] increments."""
    return [max(0, round(central * math.exp(sigma * z))) for z in Z]


# The first DRC week is eight days; thereafter each is seven days.  The central
# path increases gently because the series has not turned, while sigma absorbs
# delayed confirmation and the 22 July backlog-like increase.
new = {
    "DRC": {
        "cases": [lognormal_scenarios(x, 0.45) for x in (720, 760, 800, 840)],
        # Reported deaths are constructed one weekly reporting bin behind cases
        # and retain a 42.8% four-week central increment CFR (1,335 / 3,120).
        "deaths": [lognormal_scenarios(x, 0.48) for x in (300, 320, 345, 370)],
    },
    # Ordered scenario quantiles for a contained but not closed chain.  All
    # medians are zero, but the upper tail remains non-zero at every horizon.
    "Uganda": {
        "cases": [(0, 0, 0, 1, 3), (0, 0, 0, 1, 5),
                  (0, 0, 0, 1, 8), (0, 0, 0, 1, 12)],
        "deaths": [(0, 0, 0, 0, 1), (0, 0, 0, 0, 1),
                   (0, 0, 0, 0, 1), (0, 0, 0, 1, 2)],
    },
}


def as_row(country, metric, kind, index, values):
    horizon, hdate, days = HORIZONS[country][index]
    return {
        "forecast_date": ISSUE,
        "anchor_date": ANCHORS[country]["date"],
        "days_from_anchor": days,
        "country": country,
        "metric": metric,
        "type": kind,
        "horizon": horizon,
        "horizon_date": hdate,
        "median": values[2],
        "lo50": values[1],
        "hi50": values[3],
        "lo90": values[0],
        "hi90": values[4],
    }


def validate_source_anchors():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        row = list(csv.DictReader(f))[-1]
    assert (row["date"], int(row["national_cumulative_confirmed_cases"]),
            int(row["national_cumulative_confirmed_deaths"])) == ("2026-07-25", 3200, 1405)
    with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
        row = list(csv.DictReader(f))[-1]
    assert (row["date"], int(row["cumulative_confirmed_cases"]),
            int(row["cumulative_deaths"])) == ("2026-07-21", 20, 2)


def build_rows():
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            running = [0] * 5
            for i, week in enumerate(new[country][metric]):
                rows.append(as_row(country, metric, "new", i, week))
                running = [a + b for a, b in zip(running, week)]
                cumulative = [ANCHORS[country][metric] + x for x in running]
                rows.append(as_row(country, metric, "cumulative", i, cumulative))
    return rows


def validate(rows):
    assert len(rows) == 32
    assert set(rows[0]) == {
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
        "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"}
    grouped = defaultdict(list)
    for row in rows:
        ordered = [row[k] for k in PERCENTILES]
        assert all(isinstance(x, int) and x >= 0 for x in ordered)
        assert ordered == sorted(ordered)
        grouped[(row["country"], row["metric"], row["type"])].append(row)
    for (country, metric, kind), seq in grouped.items():
        assert len(seq) == 4
        previous_50 = previous_90 = -1
        for row in seq:
            width50 = row["hi50"] - row["lo50"]
            width90 = row["hi90"] - row["lo90"]
            assert width50 >= previous_50 and width90 >= previous_90
            previous_50, previous_90 = width50, width90
        if kind == "cumulative":
            previous = [ANCHORS[country][metric]] * 5
            for row in seq:
                now = [row[k] for k in PERCENTILES]
                assert all(x >= ANCHORS[country][metric] for x in now)
                assert all(b >= a for a, b in zip(previous, now))
                previous = now
    # Exact same-quantile cumulative arithmetic, preserving the requested basis.
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            running = [0] * 5
            for i, week in enumerate(new[country][metric]):
                running = [a + b for a, b in zip(running, week)]
                cumulative = next(r for r in rows if r["country"] == country and r["metric"] == metric
                                  and r["type"] == "cumulative" and r["horizon"] == f"+{i+1}")
                assert [cumulative[k] for k in PERCENTILES] == [ANCHORS[country][metric] + x for x in running]
    # Endpoint incremental CFR bounds used in the reasoning note.
    drc_case_low = 4689 - 3200
    drc_case_high = 9740 - 3200
    drc_death_low = 2011 - 1405
    drc_death_high = 4346 - 1405
    assert 0.40 <= drc_death_low / drc_case_low <= 0.50
    assert 0.40 <= drc_death_high / drc_case_high <= 0.50
    ug_case_high, ug_death_high = 48 - 20, 7 - 2
    assert 0.10 <= ug_death_high / ug_case_high <= 0.40
    for country, weeks in HORIZONS.items():
        assert all(date.fromisoformat(hdate).weekday() == 6 for _, hdate, _ in weeks)


def main():
    validate_source_anchors()
    rows = build_rows()
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
                  "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(OUT)


if __name__ == "__main__":
    main()
