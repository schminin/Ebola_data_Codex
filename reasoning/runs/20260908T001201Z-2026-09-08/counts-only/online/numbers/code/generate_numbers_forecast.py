"""Generate and validate the 2026-09-08 reported-count forecast artifact."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

FORECAST_DATE = date.fromisoformat("2026-09-08")
HORIZON_DATES = [date.fromisoformat(x) for x in ("2026-09-13", "2026-09-20", "2026-09-27", "2026-10-04")]
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
    "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Values are weekly-period increments.  Cumulative quantiles are constructed
# from the corresponding running increment quantiles, not separately rounded.
INPUTS = {
    "DRC": {
        "anchor_date": date.fromisoformat("2026-09-05"),
        "anchors": {"cases": 6604, "deaths": 3175},
        "increments": {
            "cases": {
                "median": [660, 570, 550, 530], "lo50": [570, 455, 410, 375],
                "hi50": [770, 710, 720, 735], "lo90": [470, 350, 300, 260],
                "hi90": [900, 900, 980, 1060],
            },
            "deaths": {
                "median": [300, 275, 265, 255], "lo50": [250, 205, 180, 155],
                "hi50": [355, 355, 365, 385], "lo90": [210, 155, 125, 100],
                "hi90": [425, 465, 520, 590],
            },
        },
    },
    "Uganda": {
        "anchor_date": date.fromisoformat("2026-07-28"),
        "anchors": {"cases": 20, "deaths": 2},
        "increments": {
            "cases": {
                "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
                "hi50": [4, 6, 8, 12], "lo90": [0, 0, 0, 0],
                "hi90": [14, 22, 33, 48],
            },
            "deaths": {
                "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
                "hi50": [1, 1, 2, 2], "lo90": [0, 0, 0, 0],
                "hi90": [2, 3, 4, 7],
            },
        },
    },
}


def records():
    rows = []
    for country, spec in INPUTS.items():
        anchor_date = spec["anchor_date"]
        for metric, quantiles in spec["increments"].items():
            running = {q: 0 for q in ("median", "lo50", "hi50", "lo90", "hi90")}
            for index, horizon_date in enumerate(HORIZON_DATES, start=1):
                row_common = {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (horizon_date - anchor_date).days,
                    "country": country,
                    "metric": metric,
                    "horizon": f"+{index}",
                    "horizon_date": horizon_date.isoformat(),
                }
                increment = {q: quantiles[q][index - 1] for q in running}
                rows.append({**row_common, "type": "new", **increment})
                for q, value in increment.items():
                    running[q] += value
                cumulative = {q: spec["anchors"][metric] + running[q] for q in running}
                rows.append({**row_common, "type": "cumulative", **cumulative})
    return rows


def validate(rows):
    assert len(rows) == 32
    assert all(d.weekday() == 6 for d in HORIZON_DATES)  # Sunday week endings
    groups = {}
    for row in rows:
        assert set(row) == set(HEADER)
        values = [row[q] for q in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(isinstance(v, int) and v >= 0 for v in values)
        assert values == sorted(values)
        groups.setdefault((row["country"], row["metric"], row["type"]), []).append(row)
    assert all(len(v) == 4 for v in groups.values())
    for (country, metric, kind), series in groups.items():
        anchor = INPUTS[country]["anchors"][metric]
        for quantile in ("median", "lo50", "hi50", "lo90", "hi90"):
            series_values = [r[quantile] for r in series]
            if kind == "cumulative":
                assert all(v >= anchor for v in series_values)
                assert series_values == sorted(series_values)
            widths = [r["hi90"] - r["lo90"] for r in series]
            assert widths == sorted(widths)
        if kind == "cumulative":
            increment_rows = groups[(country, metric, "new")]
            for index, row in enumerate(series):
                for quantile in ("median", "lo50", "hi50", "lo90", "hi90"):
                    assert row[quantile] == anchor + sum(r[quantile] for r in increment_rows[: index + 1])
    assert [r for r in rows if r["country"] == "DRC"] and [r for r in rows if r["country"] == "Uganda"]
    # DRC matched-quantile cumulative CFRs stay in a conservative observed-data band.
    drc_cases = groups[("DRC", "cases", "cumulative")]
    drc_deaths = groups[("DRC", "deaths", "cumulative")]
    for case_row, death_row in zip(drc_cases, drc_deaths):
        for quantile in ("median", "lo50", "hi50", "lo90", "hi90"):
            cfr = death_row[quantile] / case_row[quantile]
            assert 0.46 <= cfr <= 0.51, (quantile, cfr)


def main():
    rows = records()
    validate(rows)
    target = Path("forecasts/numbers/2026-09-08_full.csv")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise FileExistsError(f"Refusing to overwrite existing forecast: {target}")
    with target.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {target} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
