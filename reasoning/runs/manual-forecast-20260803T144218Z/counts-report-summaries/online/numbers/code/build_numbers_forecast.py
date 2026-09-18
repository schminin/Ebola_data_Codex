#!/usr/bin/env python3
"""Build the 2026-08-03 reported-count forecast from coherent quantile paths.

The paths represent persistent reporting/transmission regimes: the same regime
quantile is used through all horizons, so every cumulative quantile is exactly
the anchor plus its corresponding weekly-new quantiles.  Values are intentionally
integer reported counts, not estimates of infections.
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

ISSUE = "2026-08-03"
HORIZONS = [
    ("+1", "2026-08-09"),
    ("+2", "2026-08-16"),
    ("+3", "2026-08-23"),
    ("+4", "2026-08-30"),
]
QCOLS = ("lo90", "lo50", "median", "hi50", "hi90")

# Quantiles for weekly *reported* new counts.  DRC paths use a mildly rising
# central weekly flow with growing log-scale dispersion.  Uganda is a
# zero-inflated reintroduction mixture: no reported new case is central, but
# a cross-border chain is retained in upper quantiles.
MODEL = {
    "DRC": {
        "anchor_date": "2026-08-01",
        "anchors": {"cases": 3748, "deaths": 1657},
        "new": {
            "cases": {
                "lo90": [350, 341, 335, 328],
                "lo50": [490, 514, 539, 565],
                "median": [620, 680, 750, 825],
                "hi50": [785, 900, 1044, 1205],
                "hi90": [1098, 1355, 1679, 2076],
            },
            # One reporting week of case-to-death lag.  The median is 44% of
            # the preceding observed/forecast weekly case flow; lower/upper
            # paths combine 35/40/44/48/55% CFRs with their case regimes.
            "deaths": {
                "lo90": [130, 123, 119, 117],
                "lo50": [188, 196, 206, 216],
                "median": [250, 273, 299, 330],
                "hi50": [336, 377, 432, 501],
                "hi90": [468, 604, 745, 923],
            },
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28",
        "anchors": {"cases": 20, "deaths": 2},
        "new": {
            "cases": {
                "lo90": [0, 0, 0, 0],
                "lo50": [0, 0, 0, 0],
                "median": [0, 0, 0, 0],
                "hi50": [1, 1, 2, 2],
                "hi90": [5, 7, 10, 14],
            },
            "deaths": {
                "lo90": [0, 0, 0, 0],
                "lo50": [0, 0, 0, 0],
                "median": [0, 0, 0, 0],
                "hi50": [0, 0, 0, 1],
                "hi90": [1, 1, 2, 3],
            },
        },
    },
}


def cumulative(anchor: int, values: list[int]) -> list[int]:
    running = anchor
    out = []
    for value in values:
        running += value
        out.append(running)
    return out


def ordered(q: dict[str, list[int]], i: int) -> bool:
    values = [q[key][i] for key in QCOLS]
    return values == sorted(values) and values[0] >= 0


def build_rows() -> list[dict[str, object]]:
    rows = []
    for country, spec in MODEL.items():
        anchor_date = date.fromisoformat(spec["anchor_date"])
        for metric in ("cases", "deaths"):
            weekly = spec["new"][metric]
            assert all(ordered(weekly, i) for i in range(4))
            cumulative_q = {
                key: cumulative(spec["anchors"][metric], weekly[key])
                for key in QCOLS
            }
            for typ, q in (("new", weekly), ("cumulative", cumulative_q)):
                for i, (horizon, horizon_date) in enumerate(HORIZONS):
                    assert ordered(q, i)
                    row = {
                        "forecast_date": ISSUE,
                        "anchor_date": spec["anchor_date"],
                        "days_from_anchor": (date.fromisoformat(horizon_date) - anchor_date).days,
                        "country": country,
                        "metric": metric,
                        "type": typ,
                        "horizon": horizon,
                        "horizon_date": horizon_date,
                        "median": q["median"][i],
                        "lo50": q["lo50"][i],
                        "hi50": q["hi50"][i],
                        "lo90": q["lo90"][i],
                        "hi90": q["hi90"][i],
                    }
                    rows.append(row)
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    assert len(rows) == 32
    header = [
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
        "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
    ]
    assert list(rows[0]) == header
    for country in MODEL:
        assert sum(r["country"] == country for r in rows) == 16
    for r in rows:
        assert r["lo90"] <= r["lo50"] <= r["median"] <= r["hi50"] <= r["hi90"]
        assert all(r[k] >= 0 for k in ("median", "lo50", "hi50", "lo90", "hi90"))
    # Exact quantile-path accounting: cumulative equals anchor + summed new.
    for country, spec in MODEL.items():
        for metric in ("cases", "deaths"):
            new_rows = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
            cum_rows = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
            for key in ("median", "lo50", "hi50", "lo90", "hi90"):
                running = spec["anchors"][metric]
                for n, c in zip(new_rows, cum_rows):
                    running += n[key]
                    assert c[key] == running


def main() -> None:
    rows = build_rows()
    validate(rows)
    destination = Path("forecasts/numbers/2026-08-03_full.csv")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {destination} ({len(rows)} rows; validation passed)")


if __name__ == "__main__":
    main()
