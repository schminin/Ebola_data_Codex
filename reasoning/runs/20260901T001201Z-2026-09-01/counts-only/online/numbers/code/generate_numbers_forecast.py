from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-09-01"
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Quantiles are forecast increments to each successive Sunday reporting ending.
# They are scenarios for reported confirmed counts, not infections.
SERIES = {
    "DRC": {
        "anchor_date": "2026-08-28", "anchor": {"cases": 5945, "deaths": 2862},
        "days": [9, 16, 23, 30], "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "cases": {
            "median": [640, 500, 480, 460], "lo50": [520, 390, 350, 310],
            "hi50": [800, 670, 700, 750], "lo90": [420, 300, 240, 180],
            "hi90": [1080, 1050, 1220, 1420],
        },
        "deaths": {
            "median": [345, 270, 260, 250], "lo50": [280, 200, 175, 150],
            "hi50": [430, 360, 375, 410], "lo90": [215, 150, 115, 80],
            "hi90": [600, 560, 650, 750],
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28", "anchor": {"cases": 20, "deaths": 2},
        "days": [40, 47, 54, 61], "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "cases": {
            "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
            "hi50": [3, 5, 7, 9], "lo90": [0, 0, 0, 0],
            "hi90": [10, 15, 22, 30],
        },
        "deaths": {
            "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
            "hi50": [0, 1, 1, 2], "lo90": [0, 0, 0, 0],
            "hi90": [1, 2, 4, 6],
        },
    },
}


def make_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for country, spec in SERIES.items():
        for metric in ("cases", "deaths"):
            increments = spec[metric]
            running = {q: 0 for q in ("median", "lo50", "hi50", "lo90", "hi90")}
            for i in range(4):
                base = {
                    "forecast_date": FORECAST_DATE, "anchor_date": spec["anchor_date"],
                    "days_from_anchor": spec["days"][i], "country": country, "metric": metric,
                    "horizon": f"+{i + 1}", "horizon_date": spec["dates"][i],
                }
                new = {q: increments[q][i] for q in running}
                for q in running:
                    running[q] += new[q]
                rows.append({**base, "type": "new", **new})
                cumulative = {q: spec["anchor"][metric] + running[q] for q in running}
                rows.append({**base, "type": "cumulative", **cumulative})
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    assert len(rows) == 32 and set(rows[0]) == set(FIELDS)
    for country in SERIES:
        assert sum(row["country"] == country for row in rows) == 16
    previous_widths: dict[tuple[str, str, str], int] = {}
    cumulatives: dict[tuple[str, str], dict[str, int]] = {}
    for row in rows:
        values = [int(row[q]) for q in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(value >= 0 for value in values)
        assert values == sorted(values)
        key = (str(row["country"]), str(row["metric"]), str(row["type"]))
        width = int(row["hi90"]) - int(row["lo90"])
        assert width >= previous_widths.get(key, -1)
        previous_widths[key] = width
        if row["type"] == "cumulative":
            anchor = SERIES[row["country"]]["anchor"][row["metric"]]
            assert int(row["lo90"]) >= anchor
            key2 = (str(row["country"]), str(row["metric"]))
            prior = cumulatives.get(key2)
            if prior:
                for q in prior:
                    assert int(row[q]) >= prior[q]
            cumulatives[key2] = {q: int(row[q]) for q in ("median", "lo50", "hi50", "lo90", "hi90")}
    # The matching cumulative quantiles preserve DRC's count-derived CFR band.
    drc_cases = cumulatives[("DRC", "cases")]
    drc_deaths = cumulatives[("DRC", "deaths")]
    for q in drc_cases:
        cfr = drc_deaths[q] / drc_cases[q]
        assert 0.48 <= cfr <= 0.51


rows = make_rows()
validate(rows)
out = Path("forecasts/numbers/2026-09-01_full.csv")
out.parent.mkdir(parents=True, exist_ok=True)
if out.exists():
    raise FileExistsError(f"Refusing to overwrite {out}; use a versioned filename on rerun.")
with out.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
print(out)
