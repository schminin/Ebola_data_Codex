#!/usr/bin/env python3
"""Construct the 2026-07-28 recoverable reporting-delay nowcast.

This deliberately uses no current-outbreak data outside the frozen repository.
The central mass vectors are an evidence-elicited Bayesian prior because no
onset-by-report-date reporting triangle or data vintages are present.  Random
draws from a Beta total-missing distribution and a conditional Dirichlet
allocation provide marginal 50%/90% uncertainty intervals.
"""
from __future__ import annotations

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-07-28"
CURRENT_WEEK_ENDING = date(2026, 7, 25)
OUT = Path("forecasts/future_underreporting/2026-07-28_full.csv")

# U0, then incremental recoverable report mass at +1,...,+4, then residual
# after four weeks.  Each vector sums exactly to U0.  `u_strength` captures
# the evidence strength for same-week completeness; `delay_strength` the
# conditional delay-shape precision.  Lower values deliberately widen Uganda.
SPECS = {
    ("DRC", "cases"): {
        "anchor": "2026-07-25", "masses": [0.580, 0.290, 0.140, 0.070, 0.040, 0.040],
        "u_strength": 18, "delay_strength": 52,
    },
    ("DRC", "deaths"): {
        "anchor": "2026-07-25", "masses": [0.680, 0.270, 0.180, 0.110, 0.070, 0.050],
        "u_strength": 17, "delay_strength": 46,
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-21", "masses": [0.380, 0.190, 0.090, 0.050, 0.025, 0.025],
        "u_strength": 8, "delay_strength": 25,
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-21", "masses": [0.500, 0.200, 0.130, 0.080, 0.050, 0.040],
        "u_strength": 7, "delay_strength": 22,
    },
}


def q(values, p):
    values = sorted(values)
    x = (len(values) - 1) * p
    lo, hi = math.floor(x), math.ceil(x)
    return values[lo] if lo == hi else values[lo] * (hi - x) + values[hi] * (x - lo)


def intervals(draws, median):
    # Individual marginal intervals; mass conservation is enforced on the
    # reported medians, not on independently rounded marginal quantiles.
    raw = [q(draws, x) for x in (0.05, 0.25, 0.75, 0.95)]
    lo90, lo50, hi50, hi90 = [round(min(max(x, 0.001), 0.999), 3) for x in raw]
    m = round(median, 3)
    # Preserve the specified quantile ordering after rounding even in a tail.
    lo90 = min(lo90, lo50, m)
    lo50 = min(max(lo50, lo90), m)
    hi90 = max(hi90, hi50, m)
    hi50 = max(min(hi50, hi90), m)
    return m, lo50, hi50, lo90, hi90


def draw_component_samples(spec, n=60000):
    masses = spec["masses"]
    u0 = masses[0]
    shares = [x / u0 for x in masses[1:]]
    alpha_u, beta_u = u0 * spec["u_strength"], (1 - u0) * spec["u_strength"]
    alphas = [s * spec["delay_strength"] for s in shares]
    late = [[] for _ in range(4)]
    still = [[] for _ in range(4)]
    total = []
    for _ in range(n):
        u = random.betavariate(alpha_u, beta_u)
        gammas = [random.gammavariate(a, 1.0) for a in alphas]
        denom = sum(gammas)
        pieces = [u * x / denom for x in gammas]
        total.append(u)
        running = 0.0
        for k in range(4):
            late[k].append(pieces[k])
            running += pieces[k]
            still[k].append(u - running)
    return total, late, still


def main():
    random.seed(20260728)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for (country, metric), spec in SPECS.items():
        masses = spec["masses"]
        total, late_draws, still_draws = draw_component_samples(spec)
        m, lo50, hi50, lo90, hi90 = intervals(total, masses[0])
        rows.append([FORECAST_DATE, spec["anchor"], CURRENT_WEEK_ENDING.isoformat(), country, metric,
                     "unreported_this_week", "0", CURRENT_WEEK_ENDING.isoformat(),
                     f"{m:.3f}", f"{lo50:.3f}", f"{hi50:.3f}", f"{lo90:.3f}", f"{hi90:.3f}"])
        cumulative = 0.0
        for k in range(1, 5):
            horizon_date = CURRENT_WEEK_ENDING + timedelta(days=7 * k)
            med = masses[k]
            m, lo50, hi50, lo90, hi90 = intervals(late_draws[k - 1], med)
            rows.append([FORECAST_DATE, spec["anchor"], CURRENT_WEEK_ENDING.isoformat(), country, metric,
                         "late_report_fraction", f"+{k}", horizon_date.isoformat(),
                         f"{m:.3f}", f"{lo50:.3f}", f"{hi50:.3f}", f"{lo90:.3f}", f"{hi90:.3f}"])
            cumulative += med
            still_median = masses[0] - cumulative
            m, lo50, hi50, lo90, hi90 = intervals(still_draws[k - 1], still_median)
            rows.append([FORECAST_DATE, spec["anchor"], CURRENT_WEEK_ENDING.isoformat(), country, metric,
                         "still_unreported_fraction", f"+{k}", horizon_date.isoformat(),
                         f"{m:.3f}", f"{lo50:.3f}", f"{hi50:.3f}", f"{lo90:.3f}", f"{hi90:.3f}"])
    with OUT.open("w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity",
                         "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"])
        writer.writerows(rows)
    validate(rows)


def validate(rows):
    assert len(rows) == 36
    seen = set()
    for row in rows:
        country, metric, quantity, horizon = row[3], row[4], row[5], row[6]
        seen.add((country, metric, quantity, horizon))
        values = list(map(float, row[8:]))
        assert all(0.0 <= x <= 1.0 for x in values), row
        med, lo50, hi50, lo90, hi90 = values
        assert lo90 <= lo50 <= med <= hi50 <= hi90, row
    assert len(seen) == 36
    for country, metric in SPECS:
        group = [r for r in rows if r[3] == country and r[4] == metric]
        u = next(float(r[8]) for r in group if r[5] == "unreported_this_week")
        late = [float(next(r[8] for r in group if r[5] == "late_report_fraction" and r[6] == f"+{k}")) for k in range(1, 5)]
        still = [float(next(r[8] for r in group if r[5] == "still_unreported_fraction" and r[6] == f"+{k}")) for k in range(1, 5)]
        assert abs(u - sum(late) - still[-1]) <= 0.001, (country, metric)
        assert all(abs(still[k] - (u - sum(late[:k + 1]))) <= 0.001 for k in range(4))
        assert all(still[k] >= still[k + 1] for k in range(3))
    print(f"validated {len(rows)} rows: {OUT}")


if __name__ == "__main__":
    main()
