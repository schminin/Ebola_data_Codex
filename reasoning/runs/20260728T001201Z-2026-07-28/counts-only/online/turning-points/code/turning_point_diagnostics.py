#!/usr/bin/env python3
"""Create and validate the 2026-07-28 counts-only turning-point forecast.

The only outbreak inputs read are the two frozen processed CSV series.  The
probability elicitation is recorded in the accompanying reasoning note; this
script constructs the labelled output and enforces its accounting invariants.
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


ROOT = Path("/work")
OUT = ROOT / "forecasts/turning_points/2026-07-28_full.csv"
FORECAST_DATE = date(2026, 7, 28)

# Values are (continued, plateau, peak_decline, reacceleration).  Each change
# regime is an endpoint state relative to the anchor, not a cumulative event.
ELOCITATION = {
    ("DRC", "cases"): [
        (0.41, 0.27, 0.16, 0.16),
        (0.35, 0.28, 0.22, 0.15),
        (0.31, 0.27, 0.28, 0.14),
        (0.33, 0.22, 0.31, 0.14),
    ],
    ("DRC", "deaths"): [
        (0.55, 0.20, 0.13, 0.12),
        (0.44, 0.25, 0.18, 0.13),
        (0.37, 0.26, 0.24, 0.13),
        (0.35, 0.22, 0.30, 0.13),
    ],
    ("Uganda", "cases"): [
        (0.90, 0.02, 0.01, 0.07),
        (0.87, 0.02, 0.02, 0.09),
        (0.85, 0.03, 0.02, 0.10),
        (0.84, 0.03, 0.03, 0.10),
    ],
    ("Uganda", "deaths"): [
        (0.95, 0.02, 0.01, 0.02),
        (0.93, 0.02, 0.02, 0.03),
        (0.91, 0.03, 0.02, 0.04),
        (0.90, 0.03, 0.02, 0.05),
    ],
}
ANCHORS = {
    "DRC": date(2026, 7, 25),
    "Uganda": date(2026, 7, 21),
}
HORIZONS = [date(2026, 8, 2), date(2026, 8, 9), date(2026, 8, 16), date(2026, 8, 23)]


def read_latest(path: Path, date_column: str) -> str:
    with path.open(newline="") as f:
        return max(row[date_column] for row in csv.DictReader(f))


def build_rows() -> list[dict[str, str]]:
    assert read_latest(ROOT / "data/processed/DRC_numerical_data_daily.csv", "date") == "2026-07-25"
    assert read_latest(ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv", "date") == "2026-07-21"
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            for index, horizon_date in enumerate(HORIZONS, start=1):
                continued, plateau, peak, reacceleration = ELOCITATION[(country, metric)][index - 1]
                probabilities = {
                    "continued_trend": continued,
                    "any_substantial_change": plateau + peak + reacceleration,
                    "plateau": plateau,
                    "peak_decline": peak,
                    "reacceleration": reacceleration,
                }
                for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                    rows.append({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHORS[country].isoformat(),
                        "days_from_anchor": str((horizon_date - ANCHORS[country]).days),
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{index}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probabilities[event]:.2f}",
                    })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80
    for country in ("DRC", "Uganda"):
        assert sum(row["country"] == country for row in rows) == 40
        for metric in ("cases", "deaths"):
            for horizon in ("+1", "+2", "+3", "+4"):
                subset = {row["event"]: float(row["probability"]) for row in rows
                          if row["country"] == country and row["metric"] == metric and row["horizon"] == horizon}
                assert set(subset) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
                assert all(0 <= value <= 1 for value in subset.values())
                assert abs(subset["continued_trend"] + subset["any_substantial_change"] - 1) <= 0.01
                assert abs(subset["any_substantial_change"] - subset["plateau"] - subset["peak_decline"] - subset["reacceleration"]) <= 0.01
                assert 0 < subset["continued_trend"] < 1 and 0 < subset["any_substantial_change"] < 1
        for horizon in ("+1", "+2", "+3", "+4"):
            cases = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "cases" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
            deaths = next(float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "deaths" and r["horizon"] == horizon and r["event"] == "any_substantial_change")
            assert deaths <= cases


def main() -> None:
    rows = build_rows()
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"validated {len(rows)} rows: {OUT}")


if __name__ == "__main__":
    main()
