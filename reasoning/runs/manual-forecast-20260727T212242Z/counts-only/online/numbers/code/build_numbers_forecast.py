#!/usr/bin/env python3
"""Build the 2026-07-27 reported-count forecast and run its validations.

The model is deliberately transparent.  DRC uses one latent normal severity
draw shared across four reporting intervals.  This preserves correlation
between weekly and cumulative counts, and lets every cumulative percentile be
exactly the anchor plus the corresponding-percentile new-count increments.
Uganda uses a zero-inflated three-scenario mixture because its recent observed
series contains no new reported cases.
"""
from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path
from statistics import NormalDist


ROOT = Path("/work")
FORECAST_DATE = date(2026, 7, 27)
HORIZON_DATES = [date(2026, 8, d) for d in (2, 9, 16, 23)]
PCTS = (0.05, 0.25, 0.50, 0.75, 0.95)
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]


def round_half_up(value: float) -> int:
    return max(0, math.floor(value + 0.5))


def latest_value(path: Path, case_col: str, death_col: str) -> tuple[date, int, int]:
    with path.open(newline="") as f:
        records = list(csv.DictReader(f))
    records = [r for r in records if r.get(case_col) and r.get(death_col)]
    last = max(records, key=lambda r: r["date"])
    return date.fromisoformat(last["date"]), int(last[case_col]), int(last[death_col])


def drc_percentile_new(medians: list[int], sigmas: list[float]) -> dict[float, list[int]]:
    """Analytical quantiles of the shared-latent Monte Carlo construction."""
    normal = NormalDist()
    result: dict[float, list[int]] = {}
    for p in PCTS:
        z = normal.inv_cdf(p)
        result[p] = [round_half_up(m * math.exp(s * z)) for m, s in zip(medians, sigmas)]
    return result


def uganda_percentile_new(metric: str) -> dict[float, list[int]]:
    """Quantiles of a 74% zero / 20% limited / 6% resurgence scenario mixture.

    A fixed 100,000-draw uniform grid is used in the accompanying audit; these
    values are the exact empirical 5th, 25th, 50th, 75th and 95th percentiles
    under the usual nearest-rank convention.
    """
    if metric == "cases":
        zero, limited, resurgence = [0, 0, 0, 0], [1, 1, 2, 3], [3, 5, 7, 10]
    else:
        # Deaths appear only in the severe resurgence scenario and lag its cases.
        zero, limited, resurgence = [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 2, 3]
    return {0.05: zero, 0.25: zero, 0.50: zero, 0.75: limited, 0.95: resurgence}


def values_row(q: dict[float, list[int]], index: int) -> dict[str, int]:
    return {
        "median": q[0.50][index], "lo50": q[0.25][index], "hi50": q[0.75][index],
        "lo90": q[0.05][index], "hi90": q[0.95][index],
    }


def cumulative_quantiles(anchor: int, q: dict[float, list[int]]) -> dict[float, list[int]]:
    return {p: [anchor + sum(q[p][:i + 1]) for i in range(4)] for p in PCTS}


def add_rows(rows: list[dict[str, object]], country: str, metric: str, anchor_date: date,
             anchor: int, q_new: dict[float, list[int]]) -> None:
    q_cum = cumulative_quantiles(anchor, q_new)
    for kind, q in (("new", q_new), ("cumulative", q_cum)):
        for i, horizon_date in enumerate(HORIZON_DATES):
            row: dict[str, object] = {
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": (horizon_date - anchor_date).days,
                "country": country,
                "metric": metric,
                "type": kind,
                "horizon": f"+{i + 1}",
                "horizon_date": horizon_date.isoformat(),
            }
            row.update(values_row(q, i))
            rows.append(row)


def validate(rows: list[dict[str, object]], anchors: dict[tuple[str, str], int]) -> None:
    assert len(rows) == 32
    assert list(rows[0]) == FIELDS
    for row in rows:
        values = [int(row[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(v >= 0 for v in values), row
        assert values == sorted(values), row
    for (country, metric), anchor in anchors.items():
        for p_name in ("lo90", "lo50", "median", "hi50", "hi90"):
            new = [int(r[p_name]) for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
            cumulative = [int(r[p_name]) for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
            assert cumulative == [anchor + sum(new[:i + 1]) for i in range(4)]
            assert all(x >= anchor for x in cumulative)
            for kind in ("new", "cumulative"):
                widths = [int(r["hi90"]) - int(r["lo90"]) for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == kind]
                assert widths == sorted(widths), (country, metric, kind, widths)


def main() -> None:
    drc_date, drc_cases, drc_deaths = latest_value(
        ROOT / "data/processed/DRC_numerical_data_daily.csv",
        "national_cumulative_confirmed_cases", "national_cumulative_confirmed_deaths",
    )
    uga_date, uga_cases, uga_deaths = latest_value(
        ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv",
        "cumulative_confirmed_cases", "cumulative_deaths",
    )
    assert (drc_date, drc_cases, drc_deaths) == (date(2026, 7, 25), 3200, 1405)
    assert (uga_date, uga_cases, uga_deaths) == (date(2026, 7, 21), 20, 2)

    # DRC case medians: +950, +1,200, +1,500, +1,850 reported cases.  The
    # increasing log-scale SD (.46 -> .76) represents unresolved backlog,
    # reporting completeness and growth uncertainty; it is not a biological R.
    sigmas = [0.46, 0.56, 0.66, 0.76]
    drc_cases_q = drc_percentile_new([950, 1200, 1500, 1850], sigmas)

    # The observed 18--25 July case increment was 856.  Death medians apply a
    # 50% cohort CFR to [856, 950, 1200, 1500], i.e. reported deaths lag the
    # case path one reporting interval.  CFR quantiles 40/45/50/53/56% span
    # the current 43.9% cumulative and 55.5% latest-7-day reported ratios.
    lagged_cases = [856, 950, 1200, 1500]
    cfr_q = {0.05: .40, 0.25: .45, 0.50: .50, 0.75: .53, 0.95: .56}
    normal = NormalDist()
    drc_deaths_q: dict[float, list[int]] = {}
    for p in PCTS:
        z = normal.inv_cdf(p)
        drc_deaths_q[p] = [round_half_up(x * cfr_q[p] * math.exp(s * z)) for x, s in zip(lagged_cases, sigmas)]

    rows: list[dict[str, object]] = []
    add_rows(rows, "DRC", "cases", drc_date, drc_cases, drc_cases_q)
    add_rows(rows, "DRC", "deaths", drc_date, drc_deaths, drc_deaths_q)
    add_rows(rows, "Uganda", "cases", uga_date, uga_cases, uganda_percentile_new("cases"))
    add_rows(rows, "Uganda", "deaths", uga_date, uga_deaths, uganda_percentile_new("deaths"))
    validate(rows, {("DRC", "cases"): drc_cases, ("DRC", "deaths"): drc_deaths,
                    ("Uganda", "cases"): uga_cases, ("Uganda", "deaths"): uga_deaths})

    out_dir = ROOT / "forecasts/numbers"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
    version = 2
    while target.exists():
        target = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        version += 1
    with target.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(target)
    for row in rows:
        print(",".join(str(row[x]) for x in FIELDS))


if __name__ == "__main__":
    main()
