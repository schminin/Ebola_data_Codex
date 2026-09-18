from pathlib import Path
import csv
from datetime import date

FORECAST_DATE = date.fromisoformat("2026-08-12")
HORIZON_DATES = [date.fromisoformat(x) for x in ("2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06")]

# Probabilities are endpoint classifications and are deliberately not forced to
# be monotone across horizons. The three change regimes sum to any_change.
probabilities = {
    ("DRC", "cases"): [
        {"continued_trend": .50, "plateau": .22, "peak_decline": .10, "reacceleration": .18},
        {"continued_trend": .42, "plateau": .25, "peak_decline": .18, "reacceleration": .15},
        {"continued_trend": .37, "plateau": .24, "peak_decline": .26, "reacceleration": .13},
        {"continued_trend": .40, "plateau": .23, "peak_decline": .24, "reacceleration": .13},
    ],
    ("DRC", "deaths"): [
        {"continued_trend": .62, "plateau": .15, "peak_decline": .10, "reacceleration": .13},
        {"continued_trend": .53, "plateau": .19, "peak_decline": .16, "reacceleration": .12},
        {"continued_trend": .47, "plateau": .20, "peak_decline": .22, "reacceleration": .11},
        {"continued_trend": .46, "plateau": .19, "peak_decline": .24, "reacceleration": .11},
    ],
    ("Uganda", "cases"): [
        {"continued_trend": .90, "plateau": .01, "peak_decline": .01, "reacceleration": .08},
        {"continued_trend": .87, "plateau": .02, "peak_decline": .02, "reacceleration": .09},
        {"continued_trend": .84, "plateau": .03, "peak_decline": .03, "reacceleration": .10},
        {"continued_trend": .86, "plateau": .03, "peak_decline": .02, "reacceleration": .09},
    ],
    ("Uganda", "deaths"): [
        {"continued_trend": .96, "plateau": .01, "peak_decline": .01, "reacceleration": .02},
        {"continued_trend": .94, "plateau": .02, "peak_decline": .01, "reacceleration": .03},
        {"continued_trend": .92, "plateau": .03, "peak_decline": .02, "reacceleration": .03},
        {"continued_trend": .91, "plateau": .03, "peak_decline": .02, "reacceleration": .04},
    ],
}

anchors = {
    ("DRC", "cases"): (date.fromisoformat("2026-08-10"), 4449),
    ("DRC", "deaths"): (date.fromisoformat("2026-08-10"), 2061),
    ("Uganda", "cases"): (date.fromisoformat("2026-07-28"), 20),
    ("Uganda", "deaths"): (date.fromisoformat("2026-07-28"), 2),
}

out_dir = Path("forecasts/turning_points")
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
if out_path.exists():
    version = 2
    while (out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv").exists():
        version += 1
    out_path = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"

events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
rows = []
for country, metric in (("DRC", "cases"), ("DRC", "deaths"), ("Uganda", "cases"), ("Uganda", "deaths")):
    anchor_date, _ = anchors[(country, metric)]
    for i, horizon_date in enumerate(HORIZON_DATES, start=1):
        p = probabilities[(country, metric)][i - 1]
        any_change = round(p["plateau"] + p["peak_decline"] + p["reacceleration"], 2)
        values = {"continued_trend": p["continued_trend"], "any_substantial_change": any_change,
                  "plateau": p["plateau"], "peak_decline": p["peak_decline"],
                  "reacceleration": p["reacceleration"]}
        assert round(values["continued_trend"] + values["any_substantial_change"], 2) == 1.00
        assert round(values["plateau"] + values["peak_decline"] + values["reacceleration"], 2) == values["any_substantial_change"]
        for event in events:
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": (horizon_date - anchor_date).days,
                "country": country,
                "metric": metric,
                "event": event,
                "horizon": f"+{i}",
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{values[event]:.2f}",
            })

with out_path.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"])
    writer.writeheader()
    writer.writerows(rows)

assert len(rows) == 80
print(out_path)
