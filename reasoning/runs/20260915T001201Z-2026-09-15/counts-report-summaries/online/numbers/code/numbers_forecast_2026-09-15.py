"""Build and validate the 2026-09-15 reported-count forecast."""

import csv
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = date(2026, 9, 15)
OUT = Path("forecasts/numbers/2026-09-15_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")


def latest_drc_anchor():
    with open("data/processed/DRC_numerical_data_daily.csv", newline="") as handle:
        rows = list(csv.DictReader(handle))
    row = max(rows, key=lambda r: r["date"])
    return date.fromisoformat(row["date"]), {
        "cases": int(row["national_cumulative_confirmed_cases"]),
        "deaths": int(row["national_cumulative_confirmed_deaths"]),
    }


def latest_uganda_anchor():
    with open("data/processed/uganda/numerical_data_uganda_numerical_values.csv", newline="") as handle:
        rows = list(csv.DictReader(handle))
    row = max(rows, key=lambda r: r["date"])
    return date.fromisoformat(row["date"]), {
        "cases": int(row["cumulative_confirmed_cases"]),
        "deaths": int(row["cumulative_deaths"]),
    }


ANCHORS = {"DRC": latest_drc_anchor(), "Uganda": latest_uganda_anchor()}

# Quantiles are weekly reported increments, ordered median, 50% low/high, 90% low/high.
NEW = {
    "DRC": {
        "cases": [(600, 530, 690, 420, 850), (605, 515, 715, 360, 930),
                  (610, 500, 740, 300, 1020), (615, 485, 765, 240, 1120)],
        "deaths": [(300, 250, 340, 200, 485), (305, 255, 390, 140, 490),
                   (310, 255, 420, 135, 500), (315, 255, 430, 150, 510)],
    },
    "Uganda": {
        "cases": [(0, 0, 1, 0, 8), (0, 0, 4, 0, 12),
                  (0, 0, 6, 0, 16), (0, 0, 8, 0, 20)],
        "deaths": [(0, 0, 0, 0, 1), (0, 0, 0, 0, 1),
                   (0, 0, 1, 0, 2), (0, 0, 1, 0, 2)],
    },
}


def as_dict(values):
    return dict(zip(QUANTILES, values))


rows = []
for country, (anchor_date, anchors) in ANCHORS.items():
    running = {metric: {q: anchors[metric] for q in QUANTILES} for metric in anchors}
    for week in range(4):
        horizon_date = date(2026, 9, 20) + timedelta(days=7 * week)
        for metric in ("cases", "deaths"):
            new = as_dict(NEW[country][metric][week])
            for q in QUANTILES:
                running[metric][q] += new[q]
            common = {
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": (horizon_date - anchor_date).days,
                "country": country,
                "metric": metric,
                "horizon": f"+{week + 1}",
                "horizon_date": horizon_date.isoformat(),
            }
            rows.append({**common, "type": "new", **new})
            rows.append({**common, "type": "cumulative", **running[metric]})


def validate():
    assert len(rows) == 32
    assert set(rows[0]) == set(HEADER)
    assert Counter(r["country"] for r in rows) == {"DRC": 16, "Uganda": 16}
    for row in rows:
        numbers = [int(row[q]) for q in QUANTILES]
        median, lo50, hi50, lo90, hi90 = numbers
        assert all(n >= 0 for n in numbers)
        assert lo90 <= lo50 <= median <= hi50 <= hi90
        assert date.fromisoformat(row["horizon_date"]).weekday() == 6
        if row["type"] == "cumulative":
            assert median >= ANCHORS[row["country"]][1][row["metric"]]
    for country in ANCHORS:
        for metric in ("cases", "deaths"):
            selected = [r for r in rows if r["country"] == country and r["metric"] == metric]
            for q in QUANTILES:
                new = [int(r[q]) for r in selected if r["type"] == "new"]
                cumulative = [int(r[q]) for r in selected if r["type"] == "cumulative"]
                anchor = ANCHORS[country][1][metric]
                assert cumulative == [anchor + sum(new[: i + 1]) for i in range(4)]
            cumulative_rows = [r for r in selected if r["type"] == "cumulative"]
            for lower, upper in (("lo50", "hi50"), ("lo90", "hi90")):
                widths = [int(r[upper]) - int(r[lower]) for r in cumulative_rows]
                assert widths == sorted(widths)
    # Paired cumulative case/death quantiles retain a reported-CFR band supported
    # by each country's observed anchor, while allowing uncertainty in counts.
    for country, lower, upper in (("DRC", 0.45, 0.56), ("Uganda", 0.075, 0.14)):
        case_rows = [r for r in rows if r["country"] == country and r["metric"] == "cases" and r["type"] == "cumulative"]
        death_rows = [r for r in rows if r["country"] == country and r["metric"] == "deaths" and r["type"] == "cumulative"]
        for cases, deaths in zip(case_rows, death_rows):
            for q in QUANTILES:
                cfr = int(deaths[q]) / int(cases[q])
                assert lower <= cfr <= upper


validate()
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(rows)
print(f"wrote {OUT} ({len(rows)} rows)")
