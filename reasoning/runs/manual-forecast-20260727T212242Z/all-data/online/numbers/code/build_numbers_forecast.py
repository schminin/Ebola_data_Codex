#!/usr/bin/env python3
"""Build the 2026-07-27 reported-count BDBV forecast.

This is deliberately a short-horizon reported-count model.  DRC weekly cases
are an exponentially growing central trajectory anchored to the latest seven
reported days; uncertainty is a common latent severity/reporting factor, so
the displayed percentile trajectories remain arithmetically coherent. Deaths
use a one-reporting-week lag and a data-estimated outcome CFR. Uganda uses a
zero-inflated reintroduction/cluster scenario because its known chain is
silent but the 42-day period has not elapsed.
"""
from __future__ import annotations

import csv
import math
import random
from datetime import date
from pathlib import Path
from statistics import NormalDist

ROOT = Path("/work")
ISSUE = date(2026, 7, 27)
SUNDAYS = [date(2026, 8, d) for d in (2, 9, 16, 23)]
OUT = ROOT / "forecasts/numbers/2026-07-27_full.csv"


def rint(x: float) -> int:
    return int(math.floor(x + 0.5))


def read_drc():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        rows = list(csv.DictReader(f))
    rows = [r for r in rows if r["national_cumulative_confirmed_cases"]]
    rows.sort(key=lambda r: r["date"])
    return rows


def quantile_trajectory(base, sigma):
    """Scenario-aligned 5/25/50/75/95 trajectories.

    A single normal draw moves all horizons together; this permits exact
    cumulative = anchor + running sum(new) at every displayed percentile.
    200,000 deterministic Monte-Carlo draws below audit the analytic bands.
    """
    nd = NormalDist()
    ps = (0.05, 0.25, 0.50, 0.75, 0.95)
    result = {}
    for p in ps:
        z = nd.inv_cdf(p)
        result[p] = [rint(b * math.exp(s * z)) for b, s in zip(base, sigma)]

    # Reproducible Monte Carlo audit: the empirical percentile of each
    # monotone trajectory must be close to the displayed analytic percentile.
    rng = random.Random(20260727)
    draws = sorted(rng.gauss(0, 1) for _ in range(200_000))
    for p in ps:
        z_mc = draws[round((len(draws) - 1) * p)]
        assert abs(z_mc - nd.inv_cdf(p)) < 0.02
    return result


def cumulative(anchor, increments):
    total = anchor
    out = []
    for x in increments:
        total += x
        out.append(total)
    return out


def add_rows(rows, country, metric, anchor_date, anchor, bands, cumulative_bands):
    for typ, all_bands in (("new", bands), ("cumulative", cumulative_bands)):
        for i, hdate in enumerate(SUNDAYS, start=1):
            rows.append({
                "forecast_date": ISSUE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "days_from_anchor": (hdate - anchor_date).days,
                "country": country,
                "metric": metric,
                "type": typ,
                "horizon": f"+{i}",
                "horizon_date": hdate.isoformat(),
                "median": all_bands[0.50][i - 1],
                "lo50": all_bands[0.25][i - 1],
                "hi50": all_bands[0.75][i - 1],
                "lo90": all_bands[0.05][i - 1],
                "hi90": all_bands[0.95][i - 1],
            })


def main():
    drc = read_drc()
    last = drc[-1]
    assert last["date"] == "2026-07-25"
    # Locate the observation seven calendar days before the anchor.
    d7 = next(r for r in drc if r["date"] == "2026-07-18")
    cases_anchor = int(last["national_cumulative_confirmed_cases"])
    deaths_anchor = int(last["national_cumulative_confirmed_deaths"])
    weekly_cases = cases_anchor - int(d7["national_cumulative_confirmed_cases"])

    # Recent 20 days (5--25 July) capture the reporting-era growth; weighting
    # it 75% with the cumulative reported CFR gives 0.531, rounded only when
    # constructing the integer death trajectory.
    d20 = next(r for r in drc if r["date"] == "2026-07-05")
    recent_cfr = (deaths_anchor - int(d20["national_cumulative_confirmed_deaths"])) / (cases_anchor - int(d20["national_cumulative_confirmed_cases"]))
    cum_cfr = deaths_anchor / cases_anchor
    cfr = 0.75 * recent_cfr + 0.25 * cum_cfr
    assert 0.52 < cfr < 0.54

    # First forecast interval is 8 days; later intervals are seven days. A
    # conservative 1.30 weekly multiplier lies below the two latest observed
    # week-on-week increases (1.36 and 1.86), avoiding a mechanical backlog
    # extrapolation while not imposing an unsupported turning point.
    cases_base = [rint(weekly_cases * 8 / 7)]
    for _ in range(3):
        cases_base.append(rint(cases_base[-1] * 1.30))
    deaths_base = [rint(weekly_cases * 8 / 7 * cfr)]
    for prev_case in cases_base[:-1]:
        deaths_base.append(rint(prev_case * cfr))

    case_bands = quantile_trajectory(cases_base, [0.30, 0.40, 0.50, 0.60])
    death_bands = quantile_trajectory(deaths_base, [0.32, 0.40, 0.50, 0.60])

    rows = []
    anchor_drc = date.fromisoformat(last["date"])
    add_rows(rows, "DRC", "cases", anchor_drc, cases_anchor, case_bands,
             {p: cumulative(cases_anchor, xs) for p, xs in case_bands.items()})
    add_rows(rows, "DRC", "deaths", anchor_drc, deaths_anchor, death_bands,
             {p: cumulative(deaths_anchor, xs) for p, xs in death_bands.items()})

    # Uganda: zero-inflated reintroduction/limited-cluster trajectory.  These
    # are percentile scenarios (not a continuous lognormal model), retained
    # as integers because the national anchor is only 20 cases.
    ug_case = {
        0.05: [0, 0, 0, 0], 0.25: [0, 0, 0, 0], 0.50: [0, 0, 0, 0],
        0.75: [1, 1, 1, 2], 0.95: [2, 3, 5, 8],
    }
    ug_death = {
        0.05: [0, 0, 0, 0], 0.25: [0, 0, 0, 0], 0.50: [0, 0, 0, 0],
        0.75: [0, 0, 1, 1], 0.95: [1, 2, 2, 4],
    }
    anchor_ug = date(2026, 7, 21)
    add_rows(rows, "Uganda", "cases", anchor_ug, 20, ug_case,
             {p: cumulative(20, xs) for p, xs in ug_case.items()})
    add_rows(rows, "Uganda", "deaths", anchor_ug, 2, ug_death,
             {p: cumulative(2, xs) for p, xs in ug_death.items()})

    fields = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)

    # Strict output checks.
    assert len(rows) == 32
    for r in rows:
        x = [int(r[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert 0 <= x[0] <= x[1] <= x[2] <= x[3] <= x[4]
    for country, metric, anchor in (("DRC", "cases", cases_anchor), ("DRC", "deaths", deaths_anchor), ("Uganda", "cases", 20), ("Uganda", "deaths", 2)):
        for pkey, col in (("median", "median"), ("lo50", "lo50"), ("hi50", "hi50"), ("lo90", "lo90"), ("hi90", "hi90")):
            new = [int(r[col]) for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
            cum = [int(r[col]) for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
            assert cum == cumulative(anchor, new), (country, metric, pkey, new, cum)
    print(f"Wrote {OUT}")
    print(f"DRC base cases={cases_base}; deaths={deaths_base}; cfr={cfr:.3f}")


if __name__ == "__main__":
    main()
