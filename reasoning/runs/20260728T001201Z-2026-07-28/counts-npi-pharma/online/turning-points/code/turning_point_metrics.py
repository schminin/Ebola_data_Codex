#!/usr/bin/env python3
"""Reproducible diagnostics and validation for the 2026-07-28 turning-point forecast."""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORECAST_DATE = date(2026, 7, 28)
HORIZONS = [date(2026, 8, 2) + timedelta(days=7 * i) for i in range(4)]
EVENTS = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]

# Endpoint probabilities, elicited after inspection of the frozen reported series and
# intervention summaries. Tuples are (plateau, peak_decline, reacceleration).
CHANGE = {
    ("DRC", "cases"): [(0.05, 0.04, 0.13), (0.07, 0.06, 0.14), (0.10, 0.09, 0.14), (0.13, 0.12, 0.13)],
    ("DRC", "deaths"): [(0.04, 0.03, 0.08), (0.06, 0.05, 0.09), (0.08, 0.07, 0.10), (0.10, 0.09, 0.11)],
    ("Uganda", "cases"): [(0.01, 0.01, 0.04), (0.01, 0.01, 0.06), (0.02, 0.01, 0.08), (0.02, 0.02, 0.09)],
    ("Uganda", "deaths"): [(0.01, 0.01, 0.01), (0.01, 0.01, 0.02), (0.01, 0.01, 0.04), (0.01, 0.02, 0.05)],
}
ANCHORS = {
    ("DRC", "cases"): date(2026, 7, 25),
    ("DRC", "deaths"): date(2026, 7, 25),
    ("Uganda", "cases"): date(2026, 7, 21),
    ("Uganda", "deaths"): date(2026, 7, 21),
}


def read_drc():
    rows = []
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open(newline="") as f:
        for r in csv.DictReader(f):
            rows.append((date.fromisoformat(r["date"]), int(r["national_cumulative_confirmed_cases"]), int(r["national_cumulative_confirmed_deaths"])))
    return rows


def value_at(rows, wanted, index):
    return next(r[index] for r in rows if r[0] == wanted)


def growth(later, earlier, days):
    r = math.log(later / earlier) / days
    return r, math.log(2) / r, math.exp(14 * r)


def choose_output():
    base = ROOT / "forecasts/turning_points" / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    i = 2
    while True:
        candidate = base.with_name(f"{FORECAST_DATE.isoformat()}_full_v{i}.csv")
        if not candidate.exists():
            return candidate
        i += 1


def make_rows():
    out = []
    for country, metric in CHANGE:
        anchor = ANCHORS[(country, metric)]
        for i, horizon in enumerate(HORIZONS, start=1):
            plateau, peak, reacc = CHANGE[(country, metric)][i - 1]
            any_change = round(plateau + peak + reacc, 2)
            probabilities = {
                "continued_trend": round(1 - any_change, 2),
                "any_substantial_change": any_change,
                "plateau": plateau,
                "peak_decline": peak,
                "reacceleration": reacc,
            }
            for event in EVENTS:
                out.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor.isoformat(),
                    "days_from_anchor": (horizon - anchor).days, "country": country, "metric": metric,
                    "event": event, "horizon": f"+{i}", "horizon_date": horizon.isoformat(),
                    "probability": f"{probabilities[event]:.2f}",
                })
    return out


def validate(rows):
    groups = defaultdict(dict)
    for row in rows:
        p = float(row["probability"])
        assert 0 <= p <= 1, row
        groups[(row["country"], row["metric"], row["horizon"])][row["event"]] = p
    assert len(groups) == 16
    for key, g in groups.items():
        assert set(g) == set(EVENTS), (key, g)
        assert abs(g["continued_trend"] + g["any_substantial_change"] - 1) <= 0.01, (key, g)
        assert abs(g["any_substantial_change"] - g["plateau"] - g["peak_decline"] - g["reacceleration"]) <= 0.01, (key, g)
    for country in ("DRC", "Uganda"):
        for horizon in ("+1", "+2", "+3", "+4"):
            assert groups[(country, "deaths", horizon)]["any_substantial_change"] <= groups[(country, "cases", horizon)]["any_substantial_change"]
    assert sum(r["country"] == "DRC" for r in rows) == 40
    assert sum(r["country"] == "Uganda" for r in rows) == 40


def main():
    drc = read_drc()
    for metric, index in (("cases", 1), ("deaths", 2)):
        anchor = value_at(drc, date(2026, 7, 25), index)
        prior7 = value_at(drc, date(2026, 7, 18), index)
        prior14 = value_at(drc, date(2026, 7, 11), index)
        r7, t7, rt7 = growth(anchor, prior7, 7)
        r14, t14, rt14 = growth(anchor, prior14, 14)
        print(f"DRC {metric}: 7d increment={anchor-prior7}; r7={r7:.4f}/d; doubling={t7:.1f}d; proxy14={rt7:.2f}; 14d increment={anchor-prior14}; r14={r14:.4f}/d; doubling={t14:.1f}d; proxy14={rt14:.2f}")
    rows = make_rows()
    validate(rows)
    output = choose_output()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
        w.writeheader()
        w.writerows(rows)
    print(f"validated {len(rows)} rows: {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
