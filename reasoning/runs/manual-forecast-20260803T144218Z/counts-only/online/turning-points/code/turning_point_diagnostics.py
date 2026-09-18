"""Create and validate the 2026-08-03 point-in-time turning-point forecast.

This script only reads the frozen repository time series.  The probability
distributions are a documented expert elicitation; calculations below both
derive the anchors and enforce the output contract.
"""
import csv
import datetime as dt
import math
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORECAST_DATE = dt.date(2026, 8, 3)
OUT = ROOT / "forecasts/turning_points/2026-08-03_full.csv"


def read_cumulative(path, date_col, value_col):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    usable = [r for r in rows if r.get(value_col, "") != ""]
    latest = max(usable, key=lambda r: r[date_col])
    return dt.date.fromisoformat(latest[date_col]), int(latest[value_col])


def next_sundays(start, n=4):
    first = start + dt.timedelta(days=(6 - start.weekday()) % 7)
    return [first + dt.timedelta(days=7 * i) for i in range(n)]


# Each triple is (plateau, peak_decline, reacceleration), at the endpoint.
# continued_trend and any_substantial_change are derived, not independently set.
E = {
    ("DRC", "cases"): [(0.22, 0.15, 0.16), (0.25, 0.22, 0.14),
                        (0.25, 0.28, 0.13), (0.21, 0.30, 0.13)],
    ("DRC", "deaths"): [(0.17, 0.12, 0.11), (0.22, 0.17, 0.11),
                         (0.24, 0.23, 0.11), (0.21, 0.28, 0.12)],
    ("Uganda", "cases"): [(0.02, 0.01, 0.06), (0.02, 0.02, 0.08),
                           (0.03, 0.02, 0.09), (0.03, 0.03, 0.09)],
    ("Uganda", "deaths"): [(0.02, 0.01, 0.01), (0.02, 0.02, 0.02),
                            (0.03, 0.02, 0.03), (0.03, 0.02, 0.04)],
}


def main():
    drc_cases = read_cumulative(ROOT / "data/processed/DRC_numerical_data_daily.csv",
                                "date", "national_cumulative_confirmed_cases")
    drc_deaths = read_cumulative(ROOT / "data/processed/DRC_numerical_data_daily.csv",
                                 "date", "national_cumulative_confirmed_deaths")
    uga_cases = read_cumulative(ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv",
                                "date", "cumulative_confirmed_cases")
    uga_deaths = read_cumulative(ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv",
                                 "date", "cumulative_deaths")
    assert drc_cases[0] == drc_deaths[0] == dt.date(2026, 8, 1)
    anchors = {"DRC": drc_cases[0], "Uganda": uga_cases[0]}
    assert drc_cases[1] == 3748 and drc_deaths[1] == 1657
    assert uga_cases[1] == 20 and uga_deaths[1] == 2

    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            for i, horizon_date in enumerate(next_sundays(FORECAST_DATE)):
                plateau, peak, reacceleration = E[(country, metric)][i]
                change = round(plateau + peak + reacceleration, 2)
                distribution = [
                    ("continued_trend", round(1 - change, 2)),
                    ("any_substantial_change", change),
                    ("plateau", plateau),
                    ("peak_decline", peak),
                    ("reacceleration", reacceleration),
                ]
                for event, probability in distribution:
                    rows.append({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchors[country].isoformat(),
                        "days_from_anchor": (horizon_date - anchors[country]).days,
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probability:.2f}",
                    })

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
            "event", "horizon", "horizon_date", "probability"])
        writer.writeheader()
        writer.writerows(rows)

    # Contract checks.
    assert len(rows) == 80
    grouped = defaultdict(dict)
    for row in rows:
        p = float(row["probability"])
        assert 0 <= p <= 1
        grouped[(row["country"], row["metric"], row["horizon"])][row["event"]] = p
    for key, p in grouped.items():
        assert abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= 0.01, key
        assert abs(p["any_substantial_change"] - p["plateau"] - p["peak_decline"] - p["reacceleration"]) <= 0.01, key
    for country in ("DRC", "Uganda"):
        for horizon in ("+1", "+2", "+3", "+4"):
            assert grouped[(country, "deaths", horizon)]["any_substantial_change"] <= grouped[(country, "cases", horizon)]["any_substantial_change"]
    print(f"wrote {OUT} ({len(rows)} rows); anchors: DRC {drc_cases}, {drc_deaths}; Uganda {uga_cases}, {uga_deaths}")


if __name__ == "__main__":
    main()
