import csv
from datetime import date
from pathlib import Path

forecast_date = date(2026, 9, 1)
horizons = [
    ("+1", date(2026, 9, 6)),
    ("+2", date(2026, 9, 13)),
    ("+3", date(2026, 9, 20)),
    ("+4", date(2026, 9, 27)),
]
events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]

probabilities = {
    "DRC": {
        "anchor_date": date(2026, 8, 30),
        "cases": [
            {"continued_trend": .44, "any_substantial_change": .56, "plateau": .29, "peak_decline": .10, "reacceleration": .17},
            {"continued_trend": .38, "any_substantial_change": .62, "plateau": .31, "peak_decline": .16, "reacceleration": .15},
            {"continued_trend": .34, "any_substantial_change": .66, "plateau": .32, "peak_decline": .20, "reacceleration": .14},
            {"continued_trend": .30, "any_substantial_change": .70, "plateau": .33, "peak_decline": .24, "reacceleration": .13},
        ],
        "deaths": [
            {"continued_trend": .52, "any_substantial_change": .48, "plateau": .25, "peak_decline": .12, "reacceleration": .11},
            {"continued_trend": .45, "any_substantial_change": .55, "plateau": .27, "peak_decline": .18, "reacceleration": .10},
            {"continued_trend": .40, "any_substantial_change": .60, "plateau": .29, "peak_decline": .21, "reacceleration": .10},
            {"continued_trend": .35, "any_substantial_change": .65, "plateau": .30, "peak_decline": .25, "reacceleration": .10},
        ],
    },
    "Uganda": {
        "anchor_date": date(2026, 7, 28),
        "cases": [
            {"continued_trend": .96, "any_substantial_change": .04, "plateau": .01, "peak_decline": .01, "reacceleration": .02},
            {"continued_trend": .94, "any_substantial_change": .06, "plateau": .01, "peak_decline": .01, "reacceleration": .04},
            {"continued_trend": .92, "any_substantial_change": .08, "plateau": .01, "peak_decline": .01, "reacceleration": .06},
            {"continued_trend": .90, "any_substantial_change": .10, "plateau": .01, "peak_decline": .01, "reacceleration": .08},
        ],
        "deaths": [
            {"continued_trend": .97, "any_substantial_change": .03, "plateau": .01, "peak_decline": .01, "reacceleration": .01},
            {"continued_trend": .95, "any_substantial_change": .05, "plateau": .01, "peak_decline": .01, "reacceleration": .03},
            {"continued_trend": .93, "any_substantial_change": .07, "plateau": .01, "peak_decline": .01, "reacceleration": .05},
            {"continued_trend": .91, "any_substantial_change": .09, "plateau": .01, "peak_decline": .01, "reacceleration": .07},
        ],
    },
}

out_dir = Path("forecasts/turning_points")
out_dir.mkdir(parents=True, exist_ok=True)
out_csv = out_dir / f"{forecast_date.isoformat()}_full.csv"
version = 2
while out_csv.exists():
    out_csv = out_dir / f"{forecast_date.isoformat()}_full_v{version}.csv"
    version += 1

rows = []
for country, metrics in probabilities.items():
    anchor = metrics["anchor_date"]
    for metric in ("cases", "deaths"):
        for h_index, (horizon, horizon_date) in enumerate(horizons):
            p = metrics[metric][h_index]
            assert round(p["continued_trend"] + p["any_substantial_change"], 2) == 1.00
            assert round(p["plateau"] + p["peak_decline"] + p["reacceleration"], 2) == p["any_substantial_change"]
            assert all(0.0 <= v <= 1.0 for v in p.values())
            if metric == "deaths":
                assert p["any_substantial_change"] <= metrics["cases"][h_index]["any_substantial_change"]
            for event in events:
                rows.append({
                    "forecast_date": forecast_date.isoformat(),
                    "anchor_date": anchor.isoformat(),
                    "days_from_anchor": (horizon_date - anchor).days,
                    "country": country,
                    "metric": metric,
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{p[event]:.2f}",
                })

with out_csv.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
    writer.writeheader()
    writer.writerows(rows)

print(out_csv)
print(f"rows={len(rows)}")

