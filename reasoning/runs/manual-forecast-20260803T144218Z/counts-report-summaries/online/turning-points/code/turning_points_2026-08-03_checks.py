"""Arithmetic and schema checks for the 2026-08-03 turning-point forecast.

Uses only the frozen processed DRC series and the forecast CSV.  No outbreak
counts are fetched outside the repository.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
FORECAST = ROOT / "forecasts/turning_points/2026-08-03_full.csv"


def main() -> None:
    with SERIES.open(newline="") as f:
        data = list(csv.DictReader(f))
    for metric in ("national_cumulative_confirmed_cases", "national_cumulative_confirmed_deaths"):
        x = {date.fromisoformat(r["date"]): int(r[metric]) for r in data if r[metric]}
        print(metric)
        for end in (date(2026, 7, 18), date(2026, 7, 25), date(2026, 8, 1)):
            start = end - timedelta(days=7)
            a, b = x[start], x[end]
            r = math.log(b / a) / 7
            print(start, end, a, b, b - a, round(r, 4), round(math.log(2) / r, 1), round(math.exp(14*r), 2))

    with FORECAST.open(newline="") as f:
        rows = list(csv.DictReader(f))
    expected = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    assert list(rows[0]) == expected
    assert len(rows) == 40
    grouped = defaultdict(dict)
    for r in rows:
        p = float(r["probability"])
        assert 0 <= p <= 1
        grouped[(r["country"], r["metric"], r["horizon"])] [r["event"]] = p
    assert len(grouped) == 8
    for key, p in grouped.items():
        assert set(p) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
        assert abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= 0.01, key
        assert abs(p["any_substantial_change"] - p["plateau"] - p["peak_decline"] - p["reacceleration"]) <= 0.01, key
    for horizon in ("+1", "+2", "+3", "+4"):
        assert grouped[("DRC", "deaths", horizon)]["any_substantial_change"] <= grouped[("DRC", "cases", horizon)]["any_substantial_change"]
    print("PASS: 40 DRC rows; schema, bounds, additivity, and death<=case checks hold.")


if __name__ == "__main__":
    main()
