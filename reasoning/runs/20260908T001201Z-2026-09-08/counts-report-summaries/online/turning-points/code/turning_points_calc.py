#!/usr/bin/env python3
"""Create and validate the 2026-09-08 turning-point forecast CSV."""

import csv
import datetime as dt
import math
from pathlib import Path


FORECAST_DATE = dt.date(2026, 9, 8)
EVENTS = (
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
)
HORIZON_DATES = [dt.date(2026, 9, 13), dt.date(2026, 9, 20), dt.date(2026, 9, 27), dt.date(2026, 10, 4)]


def load_drc():
    path = Path("data/processed/DRC_numerical_data_daily.csv")
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh))


def load_uganda_cases():
    path = Path("data/processed/uganda/numerical_data_uganda_cases.csv")
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh))


def load_uganda_dashboard():
    path = Path("data/processed/uganda/numerical_data_uganda_numerical_values.csv")
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh))


def latest_drc_anchor(rows):
    row = max(rows, key=lambda r: r["date"])
    return row["date"], int(row["national_cumulative_confirmed_cases"]), int(row["national_cumulative_confirmed_deaths"])


def latest_uganda_anchor(case_rows, dashboard_rows):
    case_row = max(case_rows, key=lambda r: r["date"])
    dash_row = max(dashboard_rows, key=lambda r: r["date"])
    assert case_row["date"] == dash_row["date"] == "2026-07-28"
    return dash_row["date"], int(case_row["cumulative_confirmed_cases"]), int(dash_row["cumulative_deaths"])


def growth_read(rows_by_date, column, anchor_date, lags=(7, 14, 21)):
    anchor = dt.date.fromisoformat(anchor_date)
    out = []
    for lag in lags:
        prior_date = anchor - dt.timedelta(days=lag)
        x = float(rows_by_date[anchor_date][column])
        y = float(rows_by_date[prior_date.isoformat()][column])
        r = math.log(x / y) / lag
        out.append({
            "lag": lag,
            "prior_date": prior_date.isoformat(),
            "ratio": x / y,
            "r": r,
            "doubling_days": math.log(2) / r if r > 0 else None,
            "rt14": math.exp(14 * r),
        })
    return out


# Values are endpoint regime probabilities, not cumulative emergence probabilities.
# Each tuple is continued_trend, plateau, peak_decline, reacceleration.
PROBS = {
    ("DRC", "cases"): [
        (0.50, 0.22, 0.18, 0.10),
        (0.45, 0.24, 0.20, 0.11),
        (0.42, 0.24, 0.23, 0.11),
        (0.40, 0.25, 0.24, 0.11),
    ],
    ("DRC", "deaths"): [
        (0.62, 0.13, 0.17, 0.08),
        (0.57, 0.15, 0.20, 0.08),
        (0.53, 0.16, 0.22, 0.09),
        (0.50, 0.18, 0.22, 0.10),
    ],
    ("Uganda", "cases"): [
        (0.77, 0.04, 0.02, 0.17),
        (0.73, 0.05, 0.02, 0.20),
        (0.69, 0.05, 0.02, 0.24),
        (0.65, 0.06, 0.02, 0.27),
    ],
    ("Uganda", "deaths"): [
        (0.90, 0.03, 0.01, 0.06),
        (0.88, 0.03, 0.01, 0.08),
        (0.85, 0.04, 0.02, 0.09),
        (0.82, 0.05, 0.02, 0.11),
    ],
}


def output_path():
    out_dir = Path("forecasts/turning_points")
    out_dir.mkdir(parents=True, exist_ok=True)
    base = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def main():
    drc_rows = load_drc()
    uganda_case_rows = load_uganda_cases()
    uganda_dashboard_rows = load_uganda_dashboard()
    drc_anchor_date, drc_cases, drc_deaths = latest_drc_anchor(drc_rows)
    uganda_anchor_date, uganda_cases, uganda_deaths = latest_uganda_anchor(uganda_case_rows, uganda_dashboard_rows)

    assert (drc_anchor_date, drc_cases, drc_deaths) == ("2026-09-05", 6604, 3175)
    assert (uganda_anchor_date, uganda_cases, uganda_deaths) == ("2026-07-28", 20, 2)

    drc_by_date = {r["date"]: r for r in drc_rows}
    drc_growth = {
        "cases": growth_read(drc_by_date, "national_cumulative_confirmed_cases", drc_anchor_date),
        "deaths": growth_read(drc_by_date, "national_cumulative_confirmed_deaths", drc_anchor_date),
    }
    uganda_case_by_date = {r["date"]: r for r in uganda_case_rows}
    # All available recent Uganda endpoints are flat; no positive r is estimated.
    uganda_last_case_date = max(uganda_case_by_date)
    assert uganda_last_case_date == "2026-07-28"
    assert all(int(r["new_confirmed_cases"]) == 0 for r in uganda_case_rows if r["date"] > "2026-06-21")

    anchors = {"DRC": drc_anchor_date, "Uganda": uganda_anchor_date}
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            probs = PROBS[(country, metric)]
            for i, (continued, plateau, peak_decline, reacceleration) in enumerate(probs):
                any_change = round(plateau + peak_decline + reacceleration, 2)
                horizon_date = HORIZON_DATES[i]
                days = (horizon_date - dt.date.fromisoformat(anchors[country])).days
                values = {
                    "continued_trend": continued,
                    "any_substantial_change": any_change,
                    "plateau": plateau,
                    "peak_decline": peak_decline,
                    "reacceleration": reacceleration,
                }
                for event in EVENTS:
                    rows.append({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchors[country],
                        "days_from_anchor": days,
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{values[event]:.2f}",
                    })

    # Self-checks before writing.
    assert len(rows) == 80
    for country in ("DRC", "Uganda"):
        assert sum(1 for r in rows if r["country"] == country) == 40
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            for h in range(1, 5):
                d = {r["event"]: float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == metric and r["horizon"] == f"+{h}"}
                assert abs(d["continued_trend"] + d["any_substantial_change"] - 1) <= 0.01
                assert abs(d["any_substantial_change"] - d["plateau"] - d["peak_decline"] - d["reacceleration"]) <= 0.01
                assert all(0 <= value <= 1 for value in d.values())
                if metric == "deaths":
                    cases = {r["event"]: float(r["probability"]) for r in rows if r["country"] == country and r["metric"] == "cases" and r["horizon"] == f"+{h}"}
                    assert d["any_substantial_change"] <= cases["any_substantial_change"] + 0.01

    path = output_path()
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"output={path}")
    print(f"DRC anchor={drc_anchor_date} cases={drc_cases} deaths={drc_deaths}")
    print(f"Uganda anchor={uganda_anchor_date} cases={uganda_cases} deaths={uganda_deaths}")
    for metric, stats in drc_growth.items():
        print(f"DRC {metric} growth=" + "; ".join(f"{x['lag']}d ratio={x['ratio']:.6f} r={x['r']:.8f} doubling={x['doubling_days']:.2f} Rt14={x['rt14']:.6f}" for x in stats))


if __name__ == "__main__":
    main()
