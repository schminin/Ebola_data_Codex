#!/usr/bin/env python3
"""Construct and validate the 2026-09-22 reported-count forecast.

Inputs are the frozen repository surveillance files only.  Forecast quantiles
are deliberately explicit so the judgmental, data-informed scenario choices
are auditable rather than hidden in a fitted black box.
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = "2026-09-22"
HORIZONS = [
    ("+1", "2026-09-27"),
    ("+2", "2026-10-04"),
    ("+3", "2026-10-11"),
    ("+4", "2026-10-18"),
]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
    "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Weekly-new reported-confirmed-count quantiles.  The first horizon contains
# eight days because the DRC anchor is Saturday and reporting week-end is Sunday.
FORECASTS = {
    "DRC": {
        "anchor_date": "2026-09-19",
        "anchors": {"cases": 7672, "deaths": 3699},
        "new": {
            "cases": [
                (540, 455, 635, 340, 800),
                (525, 420, 645, 290, 900),
                (515, 390, 665, 240, 1020),
                (505, 360, 685, 200, 1150),
            ],
            "deaths": [
                (265, 225, 315, 165, 395),
                (255, 205, 325, 125, 445),
                (250, 195, 345, 105, 500),
                (245, 185, 365, 85, 565),
            ],
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28",
        "anchors": {"cases": 20, "deaths": 2},
        "new": {
            "cases": [
                (0, 0, 1, 0, 8),
                (0, 0, 3, 0, 12),
                (0, 0, 5, 0, 16),
                (0, 0, 7, 0, 20),
            ],
            "deaths": [
                (0, 0, 0, 0, 1),
                (0, 0, 0, 0, 1),
                (0, 0, 1, 0, 2),
                (0, 0, 1, 0, 2),
            ],
        },
    },
}


def latest_value(path: Path, value_column: str) -> tuple[str, int]:
    with path.open(newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row.get(value_column)]
    row = max(rows, key=lambda row: row["date"])
    return row["date"], int(row[value_column])


def confirm_anchors() -> None:
    drc = ROOT / "data/processed/DRC_numerical_data_daily.csv"
    for metric, column in {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }.items():
        found_date, found_value = latest_value(drc, column)
        assert (found_date, found_value) == (
            FORECASTS["DRC"]["anchor_date"], FORECASTS["DRC"]["anchors"][metric]
        )

    uganda_cases = ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv"
    found_date, found_value = latest_value(uganda_cases, "cumulative_confirmed_cases")
    assert (found_date, found_value) == ("2026-07-28", 20)
    uganda_values = ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv"
    found_date, found_value = latest_value(uganda_values, "cumulative_deaths")
    assert (found_date, found_value) == ("2026-07-28", 2)


def make_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    issue = date.fromisoformat(FORECAST_DATE)
    for country, specification in FORECASTS.items():
        anchor_date = date.fromisoformat(specification["anchor_date"])
        for metric in ("cases", "deaths"):
            running = dict.fromkeys(QUANTILES, 0)
            for (horizon, horizon_date), values in zip(HORIZONS, specification["new"][metric]):
                forecast = dict(zip(QUANTILES, values))
                common = {
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (date.fromisoformat(horizon_date) - anchor_date).days,
                    "country": country,
                    "metric": metric,
                    "horizon": horizon,
                    "horizon_date": horizon_date,
                }
                rows.append({**common, "type": "new", **forecast})
                for quantile in QUANTILES:
                    running[quantile] += forecast[quantile]
                rows.append(
                    {
                        **common,
                        "type": "cumulative",
                        **{
                            quantile: specification["anchors"][metric] + running[quantile]
                            for quantile in QUANTILES
                        },
                    }
                )
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    assert HEADER == [
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
        "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
    ]
    assert len(rows) == 32
    for country in FORECASTS:
        assert sum(row["country"] == country for row in rows) == 16
    for row in rows:
        values = [int(row[key]) for key in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert values == sorted(values) and min(values) >= 0
        assert date.fromisoformat(str(row["horizon_date"])).weekday() == 6
        if row["type"] == "cumulative":
            assert int(row["lo90"]) >= FORECASTS[row["country"]]["anchors"][row["metric"]]

    for country in FORECASTS:
        for metric in ("cases", "deaths"):
            cumulative = [
                row for row in rows
                if row["country"] == country and row["metric"] == metric and row["type"] == "cumulative"
            ]
            for quantile in QUANTILES:
                expected = FORECASTS[country]["anchors"][metric]
                for number, row in enumerate(cumulative):
                    expected += int(
                        [item for item in rows if item["country"] == country and item["metric"] == metric
                         and item["type"] == "new" and item["horizon"] == row["horizon"]][0][quantile]
                    )
                    assert int(row[quantile]) == expected
            for width in (("hi50", "lo50"), ("hi90", "lo90")):
                widths = [int(row[width[0]]) - int(row[width[1]]) for row in cumulative]
                assert widths == sorted(widths)

    # Cumulative DRC case/death pairs stay within the observed 47.8--49.1% band.
    for horizon in [item[0] for item in HORIZONS]:
        case_rows = [row for row in rows if row["country"] == "DRC" and row["metric"] == "cases"
                     and row["type"] == "cumulative" and row["horizon"] == horizon]
        death_rows = [row for row in rows if row["country"] == "DRC" and row["metric"] == "deaths"
                      and row["type"] == "cumulative" and row["horizon"] == horizon]
        for key in QUANTILES:
            cfr = int(death_rows[0][key]) / int(case_rows[0][key])
            assert 0.478 <= cfr <= 0.491


def output_path() -> Path:
    directory = ROOT / "forecasts/numbers"
    directory.mkdir(parents=True, exist_ok=True)
    candidate = directory / f"{FORECAST_DATE}_full.csv"
    version = 2
    while candidate.exists():
        candidate = directory / f"{FORECAST_DATE}_full_v{version}.csv"
        version += 1
    return candidate


def main() -> None:
    confirm_anchors()
    rows = make_rows()
    validate(rows)
    path = output_path()
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(path.relative_to(ROOT))
    print("validation: passed (32 rows, anchors, Sunday horizons, quantiles, cumulative arithmetic, CFR)")


if __name__ == "__main__":
    main()
