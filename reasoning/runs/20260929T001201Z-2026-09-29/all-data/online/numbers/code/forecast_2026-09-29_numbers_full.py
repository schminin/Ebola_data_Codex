#!/usr/bin/env python3
"""Create and validate the 2026-09-29 DRC reported-count forecast.

This is deliberately a reported-count model.  All inputs to the fitted centre
come from the frozen national cumulative series; qualitative evidence only
sets the named uncertainty/scenario parameters below.
"""
from __future__ import annotations

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path


# Runtime-contract constants.
FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
COUNTRY = "DRC"
INPUT = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT = Path("forecasts/numbers/2026-09-29_full.csv")
SEED = 20260929
N_PATHS = 200_000

# Central future increments.  The first value is an 8-day bridge, while the
# rest are seven-day increments.  They are a deliberately modest continuation
# of the latest decline in annualised reported increments (see reasoning).
BASE_INCREMENTS = {
    "cases": [450.0, 355.0, 315.0, 280.0],
    "deaths": [230.0, 200.0, 180.0, 160.0],
}

# Coherent uncertainty parameters, all named judgment calls.  A common shock
# induces dependence between weeks and the two metrics.  Metric-specific
# common shocks retain uncertainty in the reported case/death relationship;
# week shocks add reporting/trajectory variation.  The rare escalation state
# is not an assertion of a turn: it represents unresolved access, surveillance
# and geographic uncertainty in the upper tail.
SHARED_LOG_SD = 0.18
METRIC_COMMON_LOG_SD = {"cases": 0.17, "deaths": 0.15}
WEEK_LOG_SD = {
    "cases": [0.15, 0.17, 0.19, 0.21],
    "deaths": [0.14, 0.16, 0.18, 0.20],
}
ESCALATION_PROBABILITY = 0.08
ESCALATION_MULTIPLIER = {"cases": 1.70, "deaths": 1.60}

HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "lo90", "lo80", "lo70", "lo60",
    "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20",
    "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
PROBS = [.05, .10, .15, .20, .25, .30, .35, .40, .45, .50,
         .55, .60, .65, .70, .75, .80, .85, .90, .95]
QUANTILE_NAMES = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30",
                  "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40",
                  "hi50", "hi60", "hi70", "hi80", "hi90"]


def load_anchor() -> tuple[date, dict[str, int]]:
    """Return latest row on/before issue date reporting both required metrics."""
    with INPUT.open(newline="") as f:
        rows = list(csv.DictReader(f))
    candidates = [r for r in rows if r["nom"] == COUNTRY and date.fromisoformat(r["date"]) <= FORECAST_DATE
                  and r["national_cumulative_confirmed_cases"]
                  and r["national_cumulative_confirmed_deaths"]]
    if not candidates:
        raise ValueError("No complete DRC confirmed-count anchor")
    row = max(candidates, key=lambda r: r["date"])
    return date.fromisoformat(row["date"]), {
        "cases": int(row["national_cumulative_confirmed_cases"]),
        "deaths": int(row["national_cumulative_confirmed_deaths"]),
    }


def sundays_after(day: date) -> list[date]:
    first = day + timedelta(days=(6 - day.weekday()) % 7)
    if first <= day:
        first += timedelta(days=7)
    return [first + timedelta(days=7 * i) for i in range(4)]


def paths() -> dict[str, list[list[int]]]:
    """Draw coherent future reported increments, with shape (metric, path, week)."""
    rng = random.Random(SEED)
    # Same event affects all weeks and metrics, making cumulative intervals the
    # marginal summaries of actual paths rather than independently assembled bands.
    shared = [rng.gauss(0, SHARED_LOG_SD) for _ in range(N_PATHS)]
    escalation = [rng.random() < ESCALATION_PROBABILITY for _ in range(N_PATHS)]
    out: dict[str, list[list[int]]] = {}
    for metric in ("cases", "deaths"):
        metric_common = [rng.gauss(0, METRIC_COMMON_LOG_SD[metric]) for _ in range(N_PATHS)]
        metric_paths: list[list[int]] = []
        for i in range(N_PATHS):
            scenario = ESCALATION_MULTIPLIER[metric] if escalation[i] else 1.0
            metric_paths.append([
                round(BASE_INCREMENTS[metric][k] * scenario * math.exp(
                    shared[i] + metric_common[i] + rng.gauss(0, WEEK_LOG_SD[metric][k])
                ))
                for k in range(4)
            ])
        out[metric] = metric_paths
    return out


def quantiles(values: list[int]) -> list[int]:
    """Linear empirical percentiles, rounded only after interpolation."""
    x = sorted(values)
    n = len(x)
    output = []
    for p in PROBS:
        where = p * (n - 1)
        lo, hi = math.floor(where), math.ceil(where)
        output.append(round(x[lo] + (where - lo) * (x[hi] - x[lo])))
    return output


def make_rows(anchor_day: date, anchors: dict[str, int]) -> list[dict[str, object]]:
    horizons = sundays_after(FORECAST_DATE)
    assert all(d.weekday() == 6 and d > FORECAST_DATE for d in horizons)
    assert [(d - anchor_day).days for d in horizons] == [8, 15, 22, 29]
    simulated = paths()
    rows: list[dict[str, object]] = []
    for metric in ("cases", "deaths"):
        increments = simulated[metric]
        cumulatives = []
        for p in increments:
            running = anchors[metric]
            cumulative_path = []
            for increment in p:
                running += increment
                cumulative_path.append(running)
            cumulatives.append(cumulative_path)
        for kind, series in (("new", increments), ("cumulative", cumulatives)):
            for k, horizon_day in enumerate(horizons):
                values = quantiles([p[k] for p in series])
                row: dict[str, object] = {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_day.isoformat(),
                    "days_from_anchor": (horizon_day - anchor_day).days,
                    "country": COUNTRY, "metric": metric, "type": kind,
                    "horizon": f"+{k + 1}", "horizon_date": horizon_day.isoformat(),
                }
                row.update(dict(zip(QUANTILE_NAMES, values)))
                rows.append(row)
    return rows


def validate(rows: list[dict[str, object]], anchors: dict[str, int]) -> None:
    assert len(rows) == 16
    by_key = {(r["metric"], r["type"], r["horizon"]): r for r in rows}
    assert len(by_key) == 16
    for row in rows:
        horizon_day = date.fromisoformat(str(row["horizon_date"]))
        assert horizon_day.weekday() == 6 and horizon_day > FORECAST_DATE
        q = [int(row[n]) for n in QUANTILE_NAMES]
        assert min(q) >= 0 and q == sorted(q), row
        if row["type"] == "cumulative":
            assert min(q) >= anchors[str(row["metric"])], row
    for metric in ("cases", "deaths"):
        last = [-1] * len(QUANTILE_NAMES)
        for k in range(1, 5):
            new = by_key[(metric, "new", f"+{k}")]
            cumulative = by_key[(metric, "cumulative", f"+{k}")]
            cq = [int(cumulative[n]) for n in QUANTILE_NAMES]
            assert all(a <= b for a, b in zip(last, cq))
            last = cq
        # Required exact bridge identity at +1, after output rounding.
        new = by_key[(metric, "new", "+1")]
        cumulative = by_key[(metric, "cumulative", "+1")]
        assert all(int(cumulative[n]) == anchors[metric] + int(new[n]) for n in QUANTILE_NAMES)


def versioned_output() -> Path:
    """Honor the pipeline convention without overwriting a prior run."""
    if not OUTPUT.exists():
        return OUTPUT
    version = 2
    while True:
        candidate = OUTPUT.with_name(f"{OUTPUT.stem}_v{version}{OUTPUT.suffix}")
        if not candidate.exists():
            return candidate
        version += 1


def main() -> None:
    anchor_day, anchors = load_anchor()
    rows = make_rows(anchor_day, anchors)
    validate(rows, anchors)
    target = versioned_output()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {target}; anchor {anchor_day}: {anchors}")


if __name__ == "__main__":
    main()
