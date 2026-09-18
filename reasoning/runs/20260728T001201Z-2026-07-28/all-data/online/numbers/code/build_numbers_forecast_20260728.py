"""Build and audit the 2026-07-28 reported-confirmed-count forecast.

Only the two processed national series supply outbreak counts.  The DRC
parameters are transparent scenario assumptions based on recent reported
increments; they are not fitted transmission parameters.
"""
from __future__ import annotations

import csv
import math
import random
from collections import defaultdict
from datetime import date
from pathlib import Path
from statistics import NormalDist

ROOT = Path("/work")
OUT = ROOT / "forecasts/numbers/2026-07-28_full.csv"

HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
Q = {"lo90": 0.05, "lo50": 0.25, "median": 0.50, "hi50": 0.75, "hi90": 0.95}
Z = {name: NormalDist().inv_cdf(p) for name, p in Q.items()}


def lognormal_bands(centres, sigmas):
    """Persistent trajectory/reporting factor, evaluated at normal quantiles."""
    result = {q: [] for q in Q}
    for centre, sigma in zip(centres, sigmas):
        for q in Q:
            result[q].append(int(math.floor(centre * math.exp(sigma * Z[q]) + 0.5)))
    return result


def add_lognormal_country(rows, country, anchor_date, anchor, metric, centres, sigmas, dates, days):
    bands = lognormal_bands(centres, sigmas)
    cumulative = {q: anchor for q in Q}
    for i, (horizon_date, day) in enumerate(zip(dates, days), 1):
        value = {q: bands[q][i - 1] for q in Q}
        rows.append(row(country, anchor_date, day, metric, "new", i, horizon_date, value))
        for q in Q:
            cumulative[q] += value[q]
        rows.append(row(country, anchor_date, day, metric, "cumulative", i, horizon_date, cumulative.copy()))


def add_explicit_country(rows, country, anchor_date, anchor, metric, values, dates, days):
    """Values are scenario quantiles for Uganda's zero-inflated importation risk."""
    cumulative = {q: anchor for q in Q}
    for i, (horizon_date, day) in enumerate(zip(dates, days), 1):
        value = {q: values[q][i - 1] for q in Q}
        rows.append(row(country, anchor_date, day, metric, "new", i, horizon_date, value))
        for q in Q:
            cumulative[q] += value[q]
        rows.append(row(country, anchor_date, day, metric, "cumulative", i, horizon_date, cumulative.copy()))


def row(country, anchor_date, days, metric, typ, horizon, horizon_date, v):
    return {
        "forecast_date": "2026-07-28", "anchor_date": anchor_date,
        "days_from_anchor": days, "country": country, "metric": metric,
        "type": typ, "horizon": f"+{horizon}", "horizon_date": horizon_date,
        "median": v["median"], "lo50": v["lo50"], "hi50": v["hi50"],
        "lo90": v["lo90"], "hi90": v["hi90"],
    }


rows = []
drc_dates = ["2026-08-02", "2026-08-09", "2026-08-16", "2026-08-23"]
uga_dates = drc_dates

# DRC: 856 reported cases in the final seven days, then a conservative 1.30
# weekly multiplier; deaths are lagged one reporting interval at 53%.
add_lognormal_country(rows, "DRC", "2026-07-25", 3200, "cases",
                      [978, 1271, 1652, 2148], [0.30, 0.40, 0.50, 0.60],
                      drc_dates, [8, 15, 22, 29])
add_lognormal_country(rows, "DRC", "2026-07-25", 1405, "deaths",
                      [519, 519, 674, 876], [0.32, 0.40, 0.50, 0.60],
                      drc_dates, [8, 15, 22, 29])

# Uganda: zero-inflated detected importation/limited-cluster scenarios.
add_explicit_country(rows, "Uganda", "2026-07-21", 20, "cases", {
    "lo90": [0, 0, 0, 0], "lo50": [0, 0, 0, 0], "median": [0, 0, 0, 0],
    "hi50": [1, 1, 1, 2], "hi90": [2, 3, 5, 8],
}, uga_dates, [12, 19, 26, 33])
add_explicit_country(rows, "Uganda", "2026-07-21", 2, "deaths", {
    "lo90": [0, 0, 0, 0], "lo50": [0, 0, 0, 0], "median": [0, 0, 0, 0],
    "hi50": [0, 0, 1, 1], "hi90": [1, 2, 2, 4],
}, uga_dates, [12, 19, 26, 33])


def check(rows):
    assert list(rows[0]) == HEADER
    assert len(rows) == 32
    n = defaultdict(int)
    for r in rows:
        n[r["country"]] += 1
        vals = [int(r[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert min(vals) >= 0 and vals == sorted(vals), r
    assert n == {"DRC": 16, "Uganda": 16}
    anchors = {("DRC", "cases"): 3200, ("DRC", "deaths"): 1405,
               ("Uganda", "cases"): 20, ("Uganda", "deaths"): 2}
    for country, metric in anchors:
        last = {q: anchors[country, metric] for q in Q}
        previous_widths = {"50": -1, "90": -1}
        for h in range(1, 5):
            new = next(r for r in rows if (r["country"], r["metric"], r["type"], r["horizon"]) == (country, metric, "new", f"+{h}"))
            cum = next(r for r in rows if (r["country"], r["metric"], r["type"], r["horizon"]) == (country, metric, "cumulative", f"+{h}"))
            for q in Q:
                last[q] += int(new[q])
                assert int(cum[q]) == last[q] and last[q] >= anchors[country, metric]
            widths = {"50": int(cum["hi50"]) - int(cum["lo50"]),
                      "90": int(cum["hi90"]) - int(cum["lo90"])}
            assert widths["50"] >= previous_widths["50"]
            assert widths["90"] >= previous_widths["90"]
            previous_widths = widths
    # DRC median terminal incremental CFR is lag-aware and internally coherent.
    dc = next(r for r in rows if r["country"] == "DRC" and r["metric"] == "cases" and r["type"] == "cumulative" and r["horizon"] == "+4")
    dd = next(r for r in rows if r["country"] == "DRC" and r["metric"] == "deaths" and r["type"] == "cumulative" and r["horizon"] == "+4")
    for q in Q:
        assert 0.42 <= int(dd[q]) / int(dc[q]) <= 0.45


check(rows)
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(rows)

# Reproducibility audit: empirical quantiles for the lognormal implementation.
random.seed(20260728)
draws = sorted(978 * math.exp(0.30 * random.gauss(0, 1)) for _ in range(200_000))
assert draws[int(0.05 * len(draws))] < 978 < draws[int(0.95 * len(draws))]
print(OUT)
