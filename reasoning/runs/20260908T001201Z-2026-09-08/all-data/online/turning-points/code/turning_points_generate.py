#!/usr/bin/env python3
import csv
import datetime as dt
from pathlib import Path

FORECAST_DATE = dt.date(2026, 9, 8)
ANCHORS = {
    "DRC": (dt.date(2026, 9, 5), {"cases": 6604, "deaths": 3175}),
    "Uganda": (dt.date(2026, 7, 28), {"cases": 20, "deaths": 2}),
}

# Components are continued_trend, plateau, peak_decline, reacceleration.
COMPONENTS = {
    ("DRC", "cases"): {
        "+1": (0.47, 0.27, 0.08, 0.18),
        "+2": (0.42, 0.29, 0.13, 0.16),
        "+3": (0.37, 0.31, 0.16, 0.16),
        "+4": (0.32, 0.34, 0.19, 0.15),
    },
    ("DRC", "deaths"): {
        "+1": (0.55, 0.23, 0.08, 0.14),
        "+2": (0.48, 0.26, 0.12, 0.14),
        "+3": (0.42, 0.29, 0.16, 0.13),
        "+4": (0.37, 0.32, 0.19, 0.12),
    },
    ("Uganda", "cases"): {
        "+1": (0.96, 0.01, 0.01, 0.02),
        "+2": (0.94, 0.01, 0.01, 0.04),
        "+3": (0.92, 0.01, 0.01, 0.06),
        "+4": (0.90, 0.01, 0.01, 0.08),
    },
    ("Uganda", "deaths"): {
        "+1": (0.97, 0.01, 0.01, 0.01),
        "+2": (0.95, 0.01, 0.01, 0.03),
        "+3": (0.93, 0.01, 0.01, 0.05),
        "+4": (0.91, 0.01, 0.01, 0.07),
    },
}
EVENTS = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]

def sunday_horizons():
    d = FORECAST_DATE
    while d.weekday() != 6:
        d += dt.timedelta(days=1)
    return [(f"+{i}", d + dt.timedelta(days=7 * (i - 1))) for i in range(1, 5)]

def check_components():
    for key, horizons in COMPONENTS.items():
        for h, vals in horizons.items():
            assert all(0 < x < 1 for x in vals)
            assert abs(sum(vals) - 1) <= 0.001, (key, h, vals)
    for country in ANCHORS:
        for h, _ in sunday_horizons():
            c = COMPONENTS[(country, "cases")][h]
            d = COMPONENTS[(country, "deaths")][h]
            assert sum(d[1:]) <= sum(c[1:]) + 1e-9, (country, h)

def build_rows():
    rows = []
    for country in ["DRC", "Uganda"]:
        anchor_date, _ = ANCHORS[country]
        for metric in ["cases", "deaths"]:
            for horizon, horizon_date in sunday_horizons():
                continued, plateau, peak_decline, reacceleration = COMPONENTS[(country, metric)][horizon]
                values = {
                    "continued_trend": continued,
                    "any_substantial_change": plateau + peak_decline + reacceleration,
                    "plateau": plateau,
                    "peak_decline": peak_decline,
                    "reacceleration": reacceleration,
                }
                for event in EVENTS:
                    rows.append({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": (horizon_date - anchor_date).days,
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{values[event]:.2f}",
                    })
    return rows

def main():
    check_components()
    rows = build_rows()
    out_dir = Path("forecasts/turning_points")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
    if out.exists():
        i = 2
        while (out_dir / f"{FORECAST_DATE.isoformat()}_full_v{i}.csv").exists():
            i += 1
        out = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{i}.csv"
    fields = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(out)
    print(f"rows={len(rows)}")

if __name__ == "__main__":
    main()
