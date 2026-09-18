"""Reproducible read-only metrics and forecast-coherence checks for 2026-07-27."""
import csv
import math
from collections import defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def drc_metrics():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        rows = {row["date"]: row for row in csv.DictReader(f)}
    dates = ["2026-06-27", "2026-07-04", "2026-07-11", "2026-07-18", "2026-07-25"]
    for field in ("national_cumulative_confirmed_cases", "national_cumulative_confirmed_deaths"):
        print(field)
        for start, end in zip(dates, dates[1:]):
            start_value, end_value = int(rows[start][field]), int(rows[end][field])
            days = (date.fromisoformat(end) - date.fromisoformat(start)).days
            r = math.log(end_value / start_value) / days
            print(
                f"{start}..{end}: cumulative {start_value}->{end_value}; "
                f"increment {end_value-start_value}; r={r:.4f}/day; "
                f"doubling={math.log(2)/r:.1f} days; exp(14r)={math.exp(14*r):.2f}"
            )


def check_forecast():
    forecast = ROOT / "forecasts/turning_points/2026-07-27_full.csv"
    with forecast.open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 80, len(rows)
    groups = defaultdict(dict)
    for row in rows:
        probability = float(row["probability"])
        assert 0 <= probability <= 1, row
        key = (row["country"], row["metric"], row["horizon"])
        groups[key][row["event"]] = probability
    assert len(groups) == 16, len(groups)
    for key, events in groups.items():
        assert set(events) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}, key
        assert abs(events["continued_trend"] + events["any_substantial_change"] - 1) <= .01, (key, events)
        assert abs(events["any_substantial_change"] - events["plateau"] - events["peak_decline"] - events["reacceleration"]) <= .01, (key, events)
    for country in {key[0] for key in groups}:
        for horizon in {key[2] for key in groups}:
            assert groups[(country, "deaths", horizon)]["any_substantial_change"] <= groups[(country, "cases", horizon)]["any_substantial_change"], (country, horizon)
    print(f"PASS: {len(rows)} rows, 40 per country; all probability identities and death<=case checks hold.")


if __name__ == "__main__":
    drc_metrics()
    check_forecast()
